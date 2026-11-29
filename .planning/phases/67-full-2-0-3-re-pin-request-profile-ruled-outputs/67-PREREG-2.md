# Phase 67 -- pre-registration 2 (67-05, the approved digest)

Measured after checkpoint 2 and before any Phase 67 change outside `.planning/` (D67-01). The 67-02
measurement of 67-PREREG.md is repeated with the checkpoint-2 approved profile digest in place of the
placeholder. The values below are the values the regeneration must produce (DOUT-01). Written by code
(`67-05-prereg2.py`, sha256 below) from the SCRATCH outputs, so no figure is hand-copied. No ruling is made here.

## Method

- The approval: `67-CHECKPOINT-2-DIGEST.md` at C67-R2 `e02f8faa8d1616d067b4b0473095ef56eed930fc`, selected
  (verbatim) "Approve the digest (Recommended)", digest shown
  `7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`; record-form check `RECORD_OK` (`67-05-recordform.py`, sha256
  `a87948e93ed992748310f427709a1bca65fbc739e7a2560d30537881f3bc10f5`, extracted from 67-03-SUMMARY.md).
- What changed against 67-PREREG.md: the digest only. `repin67_plugin.py` was extracted from 67-PREREG.md
  § Method (sha256 `c694fe0f4cb76484282fd4c2335bc310dac9901bdf4e15e605fcdce43bf85c24` as recorded), and one line
  was changed:
  `PLACEHOLDER_DIGEST = hashlib.sha256(b"67-02 placeholder profile digest").hexdigest()` ->
  `PLACEHOLDER_DIGEST = "7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c"`. The variable name and the docstring are
  kept as extracted, so the docstring still describes the 67-02 placeholder; the value bound is the approved digest
  (each moved run printed `APPROVED_PROFILE_DIGEST 347364b8...7a679d74 -> 7f1d625f...2baa9c`).
- `repin67_runid_plugin.py`, `67-02-run.py` and `67-02-regen-wrap.py` were extracted from 67-PREREG.md § Method
  byte-identical (sha256 equal to the recorded values), into `SCRATCH/67-05-bin/` beside the edited plugin, so
  the runner and wrapper load it by the same module name. The schemas are not moved, as in 67-02.
- The same runs as 67-02, one pytest at a time, backgrounded, porcelain compared before and after each
  (`67-05-group.sh`, `67-05-regen.sh`, chained by `67-05-all.sh`), G1..G5 control (`none`) and moved
  (`repin67_plugin`), G4 a third time with `repin67_runid_plugin`, and the harness as a script plain and wrapped.
  Group file lists are 67-02's (copied from the 67-02 run headers). Per run:
  - G1-control: PYTEST_EXIT=0 SECONDS=32 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:32:13.6882425-05:00; `205 passed in 30.52s`
  - G1-moved: PYTEST_EXIT=1 SECONDS=25 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:32:46.4965898-05:00; `52 failed, 153 passed in 24.33s`
  - G2-control: PYTEST_EXIT=0 SECONDS=48 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:33:12.7641999-05:00; `119 passed in 47.32s`
  - G2-moved: PYTEST_EXIT=1 SECONDS=51 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:34:01.9724284-05:00; `12 failed, 107 passed in 50.98s`
  - G3-control: PYTEST_EXIT=0 SECONDS=48 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:34:54.8674653-05:00; `92 passed in 47.99s`
  - G3-moved: PYTEST_EXIT=1 SECONDS=38 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:35:44.6171345-05:00; `42 failed, 50 passed in 37.21s`
  - G4-control: PYTEST_EXIT=0 SECONDS=324 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:36:23.9860039-05:00; `696 passed in 322.97s (0:05:22)`
  - G4-moved: PYTEST_EXIT=1 SECONDS=332 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:41:49.1448261-05:00; `581 failed, 115 passed in 331.30s (0:05:31)`
  - G4-runid: PYTEST_EXIT=1 SECONDS=299 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:47:22.4518547-05:00; `175 failed, 521 passed in 298.24s (0:04:58)`
  - G5-control: PYTEST_EXIT=0 SECONDS=59 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:52:22.5843493-05:00; `18 passed in 57.78s`
  - G5-moved: PYTEST_EXIT=1 SECONDS=34 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:53:22.9724987-05:00; `3 failed, 15 passed in 33.42s`
  - regen-plain: EXIT=0 SECONDS=19 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:53:58.1445978-05:00; `sites 49; whole ['docs/ems_v2/ems_v2_run_service_package_golden.json', 'docs/run_service/TERMINAL_RECORD_GOLDEN.json']`
  - regen-moved: EXIT=0 SECONDS=20 PORC_RUN_SAME; PowerOnline=True Charging=False at 2026-11-29T14:54:18.3360931-05:00; `sites 49; whole ['docs/ems_v2/ems_v2_run_service_package_golden.json', 'docs/run_service/TERMINAL_RECORD_GOLDEN.json']`

### `repin67_plugin.py` as run (sha256 `58a19ce427fb43033f3fb2bc1dfe1d8635ebf88375f7ff8085ef9b45dbdb5a28`)

```python
"""67-02 scratch pytest plugin: move the 2.0.3 constants in memory only.

At pytest_configure it rebinds, on the hayes_verify.run_service_request module object only:
AUTHORITY_PATH, CONFIRMED_EMS_COMMIT, CONFIRMED_AUTHORITY_BLOB to the APPLICABILITY_* triple,
and APPROVED_PROFILE_DIGEST to the sha256 hex of b"67-02 placeholder profile digest".
It writes no file and touches no schema, on disk or in memory.
"""

from __future__ import annotations

import hashlib

PLACEHOLDER_DIGEST = "7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c"


def rebind() -> dict:
    import hayes_verify.run_service_request as request

    before = {
        "AUTHORITY_PATH": request.AUTHORITY_PATH,
        "CONFIRMED_EMS_COMMIT": request.CONFIRMED_EMS_COMMIT,
        "CONFIRMED_AUTHORITY_BLOB": request.CONFIRMED_AUTHORITY_BLOB,
        "APPROVED_PROFILE_DIGEST": request.APPROVED_PROFILE_DIGEST,
    }
    request.AUTHORITY_PATH = request.APPLICABILITY_AUTHORITY_PATH
    request.CONFIRMED_EMS_COMMIT = request.APPLICABILITY_EMS_COMMIT
    request.CONFIRMED_AUTHORITY_BLOB = request.APPLICABILITY_AUTHORITY_BLOB
    request.APPROVED_PROFILE_DIGEST = PLACEHOLDER_DIGEST
    return before


def pytest_configure(config) -> None:
    before = rebind()
    import hayes_verify.run_service_request as request

    print(
        "repin67_plugin: rebound "
        + ", ".join(f"{name} {before[name]} -> {getattr(request, name)}" for name in sorted(before))
    )
```

Scripts (SCRATCH; each scanned by `67-05-noems.py`, `NO_EMS_TOKEN`, 0 `HIT`):

- `67-05-bin/repin67_plugin.py` sha256 `58a19ce427fb43033f3fb2bc1dfe1d8635ebf88375f7ff8085ef9b45dbdb5a28`
- `67-05-bin/repin67_runid_plugin.py` sha256 `7139416dfa8c23d9e23fa4c3f4217ba596f29424acaa7d077ba6c9c29f65e5cc`
- `67-05-bin/67-02-run.py` sha256 `4a51ec781568bdf303a8465b18c2d89fc154b26b68171177e4162faa329b4425`
- `67-05-bin/67-02-regen-wrap.py` sha256 `21de0e6540063acf62b6113165c99375dc00d1bbc9ed07c6a5712bad4debfa5f`
- `67-05-extract.py` sha256 `a4c3fd9fae711f988a5fa5f3187c0564a5de647be562fc8c4be0e4e7932dea1a`
- `67-05-recordform.py` sha256 `a87948e93ed992748310f427709a1bca65fbc739e7a2560d30537881f3bc10f5`
- `67-05-noems.py` sha256 `2bcd5e6cc315fd799bc443a207ced03ad1e2b649668cfbdc2ae11269e79e25b8`
- `67-05-group.sh` sha256 `b172c0f3d2c55fc9ec9a8508ad573082ae6e1eb410ff87bbb7867669cc57fefe`
- `67-05-regen.sh` sha256 `6b5d3505314c00c03b8953655ba570d108cab9c2473f39c0e1c34c0d5b3775da`
- `67-05-all.sh` sha256 `0b0f351778264039e95a0be062d57a5f3023871da5296fb0901f081e5a93fc2e`
- `67-05-prereg2.py` sha256 `5515f807487cabd9c87b97742250c67d0fb6bd81b9610d4b6739a83426101151`
- `67-02-parse.py` sha256 `6b4276dec40f0ba2fb60b1d4fc4627816bd963715c5a0210f300e562eb8f8043`
- `67-02-classify.py` sha256 `31cca3ba8c54473f04393b63c37632c8cb77bf9faec4ce3411e89459c551292d`

`67-02-parse.py` and `67-02-classify.py` are the 67-02 scripts, loaded read-only (sha256 equal to 67-PREREG.md).

## Set equality

- Moved harness sites: CHANGED 20, UNCHANGED 29, modules changed 8; W01 UNCHANGED, W02 CHANGED. Equal to 67-PREREG.md § Harness sites by (id, path, E63 line, constant) and state.
- Every CHANGED site value differs from the 67-02 placeholder run's: 20 of 20; every UNCHANGED site equals it.
- Red nodes (red with the plugin, PASSED in control), per group: node set and full line (BASE65 state,
  outcome, cause by `67-02-classify.py`) equal 67-PREREG.md § Red nodes; per-group counts equal its headings;
  the run-id residual equals 67-PREREG.md § Crash matrix residual line for line.
  - G1: 52 of 205 (67-PREREG.md 52 of 205)
  - G2: 12 of 119 (67-PREREG.md 12 of 119)
  - G3: 42 of 92 (67-PREREG.md 42 of 92)
  - G4: 581 of 696 (67-PREREG.md 581 of 696)
  - G5: 3 of 18 (67-PREREG.md 3 of 18)
  - G4 run id: 175 of 696
- Cause totals: DERIVED 669, HARNESS 3, SCHEMA 7, SEMANTIC 11

SITES_SAME True
REDS_SAME True

## Site values with the approved digest

One line per CHANGED site: id, path, E63 line, constant, then `old=` (the E63 value, regen.json `old`), `new=`
(the value the harness emits with the approved digest, regen.json `new` of the wrapped run) and `plain=` (the
harness's value with the constants unmoved), each JSON-quoted. Then W02 and W01 as whole outputs.

W03 tests/test_run_service_entry.py E63:66 TERMINAL_SHA256 old="TERMINAL_SHA256: Final[str] = \"991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb\"" new="TERMINAL_SHA256: Final[str] = \"6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755\"" plain="TERMINAL_SHA256: Final[str] = \"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd\""
W04 tests/test_run_service_replay.py E63:62 TERMINAL_SHA256 old="TERMINAL_SHA256: Final[str] = \"991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb\"" new="TERMINAL_SHA256: Final[str] = \"6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755\"" plain="TERMINAL_SHA256: Final[str] = \"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd\""
W05 tests/test_run_service_resume.py E63:82 TERMINAL_SHA256 old="TERMINAL_SHA256: Final[str] = \"991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb\"" new="TERMINAL_SHA256: Final[str] = \"6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755\"" plain="TERMINAL_SHA256: Final[str] = \"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd\""
W07 tests/test_run_service_crash_matrix.py E63:456 TERMINAL_SHA256 old="TERMINAL_SHA256: Final[str] = \"991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb\"" new="TERMINAL_SHA256: Final[str] = \"6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755\"" plain="TERMINAL_SHA256: Final[str] = \"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd\""
W07 tests/test_run_service_crash_matrix.py E63:1567 VERIFY_TERMINAL_SHA256 old="    \"df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe\"" new="    \"72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96\"" plain="    \"d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6\""
W07 tests/test_run_service_crash_matrix.py E63:1571 VERIFY_RESEALED_SHA256 old="    \"106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516\"" new="    \"f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6\"" plain="    \"7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173\""
W07 tests/test_run_service_crash_matrix.py E63:1967 SEAL_ENVELOPES old="        \"991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb\"," new="        \"6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755\"," plain="        \"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd\","
W07 tests/test_run_service_crash_matrix.py E63:3891 EXTRA_SEAL_ENVELOPES old="        \"df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe\"," new="        \"72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96\"," plain="        \"d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6\","
W07 tests/test_run_service_crash_matrix.py E63:3959 EXTRA_SEAL_NEXT old="        \"106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516\"," new="        \"f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6\"," plain="        \"7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173\","
W07 tests/test_run_service_crash_matrix.py E63:3986 EXTRA_SEAL_NEXT old="        \"106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516\"," new="        \"f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6\"," plain="        \"7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173\","
W07 tests/test_run_service_crash_matrix.py E63:4040 EXTRA_SEAL_NEXT old="        \"106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516\"," new="        \"f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6\"," plain="        \"7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173\","
W07 tests/test_run_service_crash_matrix.py E63:4046 EXTRA_SEAL_NEXT old="        \"106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516\"," new="        \"f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6\"," plain="        \"7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173\","
W07 tests/test_run_service_crash_matrix.py E63:4052 EXTRA_SEAL_NEXT old="        \"df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe\"," new="        \"72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96\"," plain="        \"d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6\","
W07 tests/test_run_service_crash_matrix.py E63:4058 EXTRA_SEAL_NEXT old="        \"df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe\"," new="        \"72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96\"," plain="        \"d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6\","
W07 tests/test_run_service_crash_matrix.py E63:4064 EXTRA_SEAL_NEXT old="        \"df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe\"," new="        \"72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96\"," plain="        \"d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6\","
W08 tests/test_run_service_retained_seal.py E63:58 FIXTURE_ONLY_TERMINAL_SHA256 old="    \"991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb\"" new="    \"6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755\"" plain="    \"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd\""
W09 tests/test_run_service_command.py E63:527 test_every_command_outcome_prints_one_json_envelope old="                \"991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb\"" new="                \"6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755\"" plain="                \"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd\""
W09 tests/test_run_service_command.py E63:1226 test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing old="        \"991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb\"" new="        \"6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755\"" plain="        \"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd\""
W12 tests/test_run_service_duplicate.py E63:179 test_a_duplicate_of_a_sealed_run_returns_the_existing_record old="        \"991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb\"" new="        \"6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755\"" plain="        \"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd\""
W13 tests/test_run_service_ledger.py E63:496 test_a_run_publishes_its_ledger_record_before_consumed old="        \"991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb\"" new="        \"6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755\"" plain="        \"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd\""
W01 docs/ems_v2/ems_v2_run_service_package_golden.json whole UNCHANGED new_length=28818 new_sha256=500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704
W02 docs/run_service/TERMINAL_RECORD_GOLDEN.json whole old_length=9862 old_sha256=991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb new_length=7374 new_sha256=6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755 plain_length=7374 plain_sha256=06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd
TOTAL sites 49 CHANGED 20 UNCHANGED 29 modules_changed 8

## Red nodes with the approved digest

Same line form and causes as 67-PREREG.md § Red nodes (equal line for line, above). A resume node outside
RESEARCH § 6.3's five named families carries `basis=6.3-resume-file-level-outside-the-named-families`,
accepted as DERIVED by X67-04 (`814e467061`).

### G1 (52 of 205)

tests/test_run_service_applicability_pin.py::test_a_dict_subclass_with_an_overridden_get_is_refused_through_run BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_a_str_subclass_citation_is_refused_through_run BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_a_v1_citing_records_file_is_refused_by_the_citation_check BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_field] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_key] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_record_key] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_stamp] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_value] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[lying_get] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[lying_list] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[ne_dict] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[raising_eq_stamp] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[values_override] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_resume_over_miscited_applicability_records_is_blocked_not_bound BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[broad_except] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[citation0_type] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[citations_type] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[field_str] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[key_str] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[record_key_str] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[record_pair] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[records_type] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[stamp_str] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[value_str] BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_the_run_service_triple_equals_the_builder_triple BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_applicability_pin.py::test_the_v1_negative_control_is_the_real_v1_bytes BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_applicability_pin.py::test_the_verify_applicability_binding_check_is_load_bearing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_applicability_pin.py::test_verify_over_miscited_applicability_records_seals_failed_interrupted BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_authorization.py::test_ems_authority_supplied_as_the_authorization_is_refused BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_chain.py::test_the_manifest_binds_a_retained_set_digest_or_null BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SCHEMA
tests/test_run_service_chain.py::test_the_manifest_builder_agrees_with_its_schema BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SCHEMA
tests/test_run_service_chain.py::test_the_manifest_schema_pins_the_authority_blob BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SCHEMA
tests/test_run_service_chain.py::test_the_manifest_schema_pins_the_control_set_and_the_ems_commit BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SCHEMA
tests/test_run_service_chain.py::test_the_run_id_digest_binding_is_hand_stricter_than_the_schema BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SCHEMA
tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_entry_sources.py::test_the_applicability_check_agrees_with_the_launcher_original BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_entry_sources.py::test_the_pin_split_record_check_is_load_bearing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_entry_sources.py::test_the_pin_split_record_names_both_pin_checks BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_entry_sources.py::test_the_pin_split_record_states_the_ruled_split BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_identity.py::test_a_planted_volatile_identity_member_is_detected BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_identity.py::test_each_bound_field_changes_the_identity_end_to_end BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_identity.py::test_fixture_run_ids_do_not_move_under_the_target_rule BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_identity.py::test_the_identity_is_the_same_across_two_submissions_at_different_times BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_identity.py::test_the_production_identity_is_load_bearing_end_to_end BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_request.py::test_an_unknown_field_is_refused_by_the_closed_schema BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SCHEMA
tests/test_run_service_request.py::test_hand_checks_agree_with_the_request_schema BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SCHEMA
tests/test_run_service_request.py::test_injected_constants_equal_their_sources BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_request.py::test_the_approved_profile_is_byte_unchanged BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=SEMANTIC
tests/test_run_service_single_use.py::test_a_failed_run_spends_its_authorization_and_a_further_attempt_is_a_new_request BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_single_use.py::test_a_new_authorization_is_a_new_identity BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_store_sealed.py::test_an_opened_run_binds_the_corpus_digest_in_its_manifest BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_store_sealed.py::test_the_manifest_binds_the_injected_fixture_corpus_digest BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED

### G2 (12 of 119)

tests/test_run_service_duplicate.py::test_a_duplicate_of_a_sealed_run_returns_the_existing_record BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_entry.py::test_a_second_seal_is_refused BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_replay.py::test_a_drift_blocked_run_replays_from_its_stored_record BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_replay.py::test_a_resume_authorization_blocked_run_replays_from_its_stored_record BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_replay.py::test_an_interrupted_failed_run_replays_from_its_stored_record BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_replay.py::test_the_terminal_golden_is_independently_consistent BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21 BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED

### G3 (42 of 92)

tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_command.py::test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_a_blocked_resume_is_final_and_its_duplicate_returns_30 BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_a_crash_between_the_ledger_record_and_consumed_appends_consumed_first BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_a_duplicate_of_a_failed_interrupted_run_beside_an_unmatched_package_is_not_intact BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_a_durable_package_is_verified_by_rebuilding_and_sealed BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_a_durable_package_that_differs_seals_failed_and_unbound_inputs_refuse BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_a_ledger_record_with_another_manifest_digest_is_not_intact BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_a_legacy_consumed_run_without_a_ledger_record_seals_failed_and_writes_no_ledger_record BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_a_recovery_store_refusal_is_exit_33_and_left_for_the_next_invocation BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_a_run_whose_authorization_another_run_spent_seals_blocked_at_resume BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_a_terminal_record_without_its_final_event_is_finished BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_an_inconsistent_terminal_record_is_refused_not_finished BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_an_uncoded_rebuild_error_is_sealed_not_raised BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_finishable_equals_the_post_append_seal_intact BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_resume_after_consumption_seals_failed_interrupted_without_acquiring BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_appends_then_compares_then_rechecks_the_authorization BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_continues_an_unconsumed_run_to_its_seal BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_raises_the_same_caller_errors_before_writing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_rechecks_the_authorization_at_the_resume_instant BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[authorization_record_sha256] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[commit_sha] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[control_ids] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[ems_authority_pin] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[fixture_corpus_sha256] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[hayes_code_commit] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[profile_document_sha256] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[request_digest] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[request_record_sha256] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[target_repository] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_resume_with_an_unreadable_fixture_directory_is_refused_35_writing_nothing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_the_drift_check_is_load_bearing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_the_ledger_race_loser_seals_blocked_at_once_and_consumes_nothing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED basis=6.3-resume-file-level-outside-the-named-families
tests/test_run_service_resume.py::test_the_race_loser_seal_is_load_bearing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_the_rebuild_error_guard_is_load_bearing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_the_resume_authorization_check_is_load_bearing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_the_verify_input_binding_check_is_load_bearing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_verify_over_a_bound_rebuild_that_differs_still_seals_failed BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_retained_seal.py::test_a_fixture_only_seal_is_unchanged BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED

### G4 (581 of 696)

tests/test_run_service_crash_matrix.py::test_a_fault_after_the_package_publish_never_seals_raised BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_a_stray_temp_is_ignored_and_never_deleted BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[01-manifest.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[02-manifest.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[03-0001-RECEIVED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[04-0001-RECEIVED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[05-0002-VALIDATED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[06-0002-VALIDATED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[07-0003-AUTHORIZED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[08-0003-AUTHORIZED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[09-RSA-PHASE41-TEST-01.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[10-RSA-PHASE41-TEST-01.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[11-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[12-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[13-0005-ACQUIRING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[14-0005-ACQUIRING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[15-0006-EVALUATING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[16-0006-EVALUATING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[17-package.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[18-package.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[19-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[20-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[21-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[22-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[01-manifest.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[02-manifest.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[03-0001-RECEIVED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[04-0001-RECEIVED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[05-0002-VALIDATED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[06-0002-VALIDATED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[07-0003-AUTHORIZED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[08-0003-AUTHORIZED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[09-RSA-PHASE41-TEST-01.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[10-RSA-PHASE41-TEST-01.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[11-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[12-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[13-0005-ACQUIRING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[14-0005-ACQUIRING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[15-0006-EVALUATING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[16-0006-EVALUATING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[17-package.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[18-package.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[19-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[20-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[21-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[22-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[01-manifest.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[02-manifest.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[03-0001-RECEIVED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[04-0001-RECEIVED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[05-0002-VALIDATED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[06-0002-VALIDATED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[07-0003-AUTHORIZED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[08-0003-AUTHORIZED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[09-RSA-PHASE41-TEST-01.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[10-RSA-PHASE41-TEST-01.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[11-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[12-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[13-0005-ACQUIRING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[14-0005-ACQUIRING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[15-0006-EVALUATING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[16-0006-EVALUATING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[17-package.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[18-package.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[19-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[20-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[21-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[22-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[01-manifest.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[02-manifest.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[03-0001-RECEIVED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[04-0001-RECEIVED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[05-0002-VALIDATED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[06-0002-VALIDATED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[07-0003-AUTHORIZED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[08-0003-AUTHORIZED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[09-RSA-PHASE41-TEST-01.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[10-RSA-PHASE41-TEST-01.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[11-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[12-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[13-0005-ACQUIRING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[14-0005-ACQUIRING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[15-0006-EVALUATING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[16-0006-EVALUATING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[17-package.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[18-package.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[19-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[20-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[21-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[22-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_changed] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_refused] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[bound_changed] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[finish] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[input] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[package_refused] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[race] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[raised] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[resume_auth] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[spent] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[bound_changed] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[package_refused] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[raised] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[resume] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[01-manifest.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[02-manifest.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[03-0001-RECEIVED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[04-0001-RECEIVED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[05-0002-VALIDATED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[06-0002-VALIDATED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[07-0003-AUTHORIZED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[08-0003-AUTHORIZED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[09-RSA-PHASE41-TEST-01.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[10-RSA-PHASE41-TEST-01.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[11-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[12-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[13-0005-ACQUIRING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[14-0005-ACQUIRING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[15-0006-EVALUATING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[16-0006-EVALUATING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[17-package.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[18-package.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[19-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[20-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[21-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[22-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[assembly_changed] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[assembly_refused] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[bound_changed] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[finish] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[input] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[package_refused] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[race] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[raised] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[resume_auth] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[spent] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_over_a_restored_case_tree BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_with_the_tree_checked BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_every_recovery_write_boundary_has_two_rows BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[100-resume-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[101-finish_blocked-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[102-finish_blocked-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[103-finish_failed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[104-finish_failed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[83-verify_failed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[84-verify_failed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[85-verify_failed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[86-verify_failed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[87-resume-RSA-PHASE41-TEST-01.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[88-resume-RSA-PHASE41-TEST-01.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[89-resume-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[90-resume-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[91-resume-0005-ACQUIRING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[92-resume-0005-ACQUIRING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[93-resume-0006-EVALUATING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[94-resume-0006-EVALUATING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[95-resume-package.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[96-resume-package.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[97-resume-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[98-resume-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[99-resume-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[100-resume-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[101-finish_blocked-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[102-finish_blocked-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[103-finish_failed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[104-finish_failed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[83-verify_failed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[84-verify_failed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[85-verify_failed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[86-verify_failed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[87-resume-RSA-PHASE41-TEST-01.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[88-resume-RSA-PHASE41-TEST-01.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[89-resume-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[90-resume-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[91-resume-0005-ACQUIRING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[92-resume-0005-ACQUIRING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[93-resume-0006-EVALUATING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[94-resume-0006-EVALUATING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[95-resume-package.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[96-resume-package.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[97-resume-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[98-resume-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[99-resume-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[100-resume-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[101-finish_blocked-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[102-finish_blocked-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[103-finish_failed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[104-finish_failed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[83-verify_failed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[84-verify_failed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[85-verify_failed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[86-verify_failed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[88-resume-RSA-PHASE41-TEST-01.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[89-resume-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[90-resume-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[91-resume-0005-ACQUIRING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[92-resume-0005-ACQUIRING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[93-resume-0006-EVALUATING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[94-resume-0006-EVALUATING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[95-resume-package.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[96-resume-package.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[97-resume-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[98-resume-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[99-resume-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[100-resume-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[101-finish_blocked-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[102-finish_blocked-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[103-finish_failed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[104-finish_failed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[83-verify_failed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[84-verify_failed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[85-verify_failed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[86-verify_failed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[87-resume-RSA-PHASE41-TEST-01.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[88-resume-RSA-PHASE41-TEST-01.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[89-resume-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[90-resume-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[91-resume-0005-ACQUIRING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[92-resume-0005-ACQUIRING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[93-resume-0006-EVALUATING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[94-resume-0006-EVALUATING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[95-resume-package.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[96-resume-package.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[97-resume-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[98-resume-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[99-resume-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[100-resume-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[101-finish_blocked-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[102-finish_blocked-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[103-finish_failed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[104-finish_failed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[83-verify_failed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[84-verify_failed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[85-verify_failed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[86-verify_failed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[88-resume-RSA-PHASE41-TEST-01.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[89-resume-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[90-resume-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[91-resume-0005-ACQUIRING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[92-resume-0005-ACQUIRING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[93-resume-0006-EVALUATING.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[94-resume-0006-EVALUATING.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[95-resume-package.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[96-resume-package.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[97-resume-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[98-resume-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[99-resume-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_finish_and_verify_paths_publish_only_missing_files BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[63-assembly_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[64-assembly_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[65-assembly_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[66-assembly_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[67-assembly_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[68-assembly_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[69-assembly_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[70-assembly_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[71-bound_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[72-bound_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[73-bound_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[74-bound_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[75-package_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[76-package_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[77-package_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[78-package_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[79-raised-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[80-raised-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[81-raised-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[82-raised-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[63-assembly_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[64-assembly_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[65-assembly_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[66-assembly_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[67-assembly_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[68-assembly_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[69-assembly_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[70-assembly_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[71-bound_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[72-bound_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[73-bound_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[74-bound_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[75-package_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[76-package_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[77-package_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[78-package_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[79-raised-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[80-raised-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[81-raised-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[82-raised-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[63-assembly_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[64-assembly_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[65-assembly_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[66-assembly_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[67-assembly_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[68-assembly_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[69-assembly_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[70-assembly_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[71-bound_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[72-bound_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[73-bound_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[74-bound_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[75-package_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[76-package_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[77-package_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[78-package_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[79-raised-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[80-raised-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[81-raised-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[82-raised-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[63-assembly_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[64-assembly_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[65-assembly_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[66-assembly_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[67-assembly_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[68-assembly_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[69-assembly_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[70-assembly_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[71-bound_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[72-bound_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[73-bound_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[74-bound_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[75-package_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[76-package_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[77-package_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[78-package_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[79-raised-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[80-raised-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[81-raised-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[82-raised-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[63-assembly_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[64-assembly_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[65-assembly_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[66-assembly_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[67-assembly_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[68-assembly_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[69-assembly_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[70-assembly_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[71-bound_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[72-bound_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[73-bound_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[74-bound_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[75-package_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[76-package_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[77-package_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[78-package_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[79-raised-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[80-raised-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[81-raised-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[82-raised-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[63-assembly_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[64-assembly_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[65-assembly_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[66-assembly_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[67-assembly_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[68-assembly_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[69-assembly_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[70-assembly_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[71-bound_changed-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[72-bound_changed-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[73-bound_changed-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[74-bound_changed-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[75-package_refused-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[76-package_refused-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[77-package_refused-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[78-package_refused-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[79-raised-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[80-raised-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[81-raised-0007-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[82-raised-0007-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_last_state_and_stopped_at_are_a_jointly_load_bearing_pair_under_r44_113 BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_no_row_is_exempted_from_the_final_event_check_under_r44_106 BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_no_row_yields_a_second_consumption_or_an_accepted_run_without_an_outcome BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[25-drift-0001-RECEIVED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[26-drift-0001-RECEIVED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[27-drift-0002-VALIDATED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[28-drift-0002-VALIDATED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[29-drift-0003-AUTHORIZED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[30-drift-0003-AUTHORIZED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[31-drift-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[32-drift-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[33-drift-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[34-drift-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[35-interrupted-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[36-interrupted-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[37-interrupted-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[38-interrupted-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[39-interrupted-0005-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[40-interrupted-0005-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[25-drift-0001-RECEIVED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[26-drift-0001-RECEIVED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[27-drift-0002-VALIDATED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[28-drift-0002-VALIDATED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[29-drift-0003-AUTHORIZED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[30-drift-0003-AUTHORIZED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[31-drift-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[32-drift-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[33-drift-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[34-drift-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[35-interrupted-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[36-interrupted-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[37-interrupted-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[38-interrupted-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[39-interrupted-0005-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[40-interrupted-0005-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[25-drift-0001-RECEIVED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[26-drift-0001-RECEIVED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[27-drift-0002-VALIDATED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[28-drift-0002-VALIDATED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[29-drift-0003-AUTHORIZED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[30-drift-0003-AUTHORIZED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[31-drift-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[32-drift-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[33-drift-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[34-drift-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[35-interrupted-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[36-interrupted-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[37-interrupted-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[38-interrupted-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[39-interrupted-0005-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[40-interrupted-0005-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[25-drift-0001-RECEIVED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[26-drift-0001-RECEIVED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[27-drift-0002-VALIDATED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[28-drift-0002-VALIDATED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[29-drift-0003-AUTHORIZED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[30-drift-0003-AUTHORIZED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[31-drift-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[32-drift-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[33-drift-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[34-drift-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[35-interrupted-0004-CONSUMED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[36-interrupted-0004-CONSUMED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[37-interrupted-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[38-interrupted-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[39-interrupted-0005-FAILED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[40-interrupted-0005-FAILED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106 BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[45-input-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[46-input-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[47-input-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[48-input-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[49-resume_auth-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[50-resume_auth-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[51-resume_auth-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[52-resume_auth-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[53-spent-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[54-spent-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[55-spent-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[56-spent-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[57-race-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[58-race-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[59-race-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[60-race-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[61-finish-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[62-finish-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[45-input-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[46-input-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[47-input-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[48-input-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[49-resume_auth-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[50-resume_auth-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[51-resume_auth-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[52-resume_auth-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[53-spent-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[54-spent-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[55-spent-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[56-spent-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[57-race-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[58-race-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[59-race-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[60-race-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[61-finish-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[62-finish-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[45-input-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[46-input-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[47-input-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[48-input-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[49-resume_auth-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[50-resume_auth-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[51-resume_auth-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[52-resume_auth-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[53-spent-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[54-spent-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[55-spent-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[56-spent-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[57-race-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[58-race-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[59-race-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[60-race-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[61-finish-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[62-finish-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[45-input-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[46-input-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[47-input-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[48-input-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[49-resume_auth-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[50-resume_auth-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[51-resume_auth-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[52-resume_auth-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[53-spent-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[54-spent-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[55-spent-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[56-spent-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[57-race-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[58-race-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[59-race-0004-BLOCKED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[60-race-0004-BLOCKED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[61-finish-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[62-finish-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_consumption_check_fires_on_a_real_second_consumed_event BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_crash_seam_leaves_only_a_temporary_on_the_before_side BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_dispatch_record_fires_on_a_misrouted_action BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_blocked] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_failed] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[verify_failed] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_changed] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_refused] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[bound_changed] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[package_refused] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[raised] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[10] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[1] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[21] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[25] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[26] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[2] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[35] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[36] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[10] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[1] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[21] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[25] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[26] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[2] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[35] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[36] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_pre_ledger_acquisition_exemption_is_row_87_only BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_recovery_completeness_check_fires_when_a_publish_is_added BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_row_check_fires_on_a_planted_divergence BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[10] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[1] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[21] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[25] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[26] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[2] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[35] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[36] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[input] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[race] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume_auth] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[spent] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_stray_package_finish_is_load_bearing BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_stray_package_finish_is_narrow_under_r44_106 BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[41-verify-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[42-verify-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[43-verify-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[44-verify-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[41-verify-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[42-verify-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[43-verify-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[44-verify-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[41-verify-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[42-verify-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[43-verify-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[44-verify-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[41-verify-terminal.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[42-verify-terminal.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[43-verify-0007-SEALED.json-before] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[44-verify-0007-SEALED.json-after] BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=DERIVED

### G5 (3 of 18)

tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=HARNESS
tests/test_ems_v2_output_regen.py::test_the_admission_chain_is_load_bearing BASE65=NEW CONTROL=PASSED MOVED=FAILED cause=HARNESS
tests/test_ems_v2_output_regen.py::test_the_regeneration_does_not_depend_on_the_helper_modules_edits BASE65=PASSED CONTROL=PASSED MOVED=FAILED cause=HARNESS

## Crash matrix residual with the run id re-pointed

Third G4 run (`repin67_runid_plugin`): 175 of 696 red, PASSED in control. By function:

- `test_extra_seal_matrix_rows` 21
- `test_extra_seal_matrix_rows_with_the_tree_checked` 21
- `test_fresh_failed_matrix_rows` 20
- `test_fresh_failed_rows_hold_over_a_restored_case_tree` 20
- `test_fresh_failed_rows_hold_with_the_tree_checked` 20
- `test_seal_matrix_rows` 18
- `test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged` 10
- `test_each_sited_seal_plant_fires_at_its_own_call_site_only` 10
- `test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish` 5
- `test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish` 5
- `test_each_moved_run_opened_seal_site_is_load_bearing` 4
- `test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish` 4
- `test_verify_matrix_rows` 4
- `test_crash_matrix_rows` 3
- `test_every_extra_seal_write_boundary_has_two_rows` 1
- `test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked` 1
- `test_every_fresh_failed_seal_write_boundary_has_two_rows` 1
- `test_every_fresh_failed_seal_write_boundary_has_two_rows_over_a_restored_case_tree` 1
- `test_every_fresh_failed_seal_write_boundary_has_two_rows_with_the_tree_checked` 1
- `test_every_seal_write_boundary_has_two_rows` 1
- `test_every_verify_seal_write_boundary_has_two_rows` 1
- `test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106` 1
- `test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not` 1
- `test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish` 1

tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[20-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[21-0007-SEALED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[22-0007-SEALED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_changed] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_refused] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[bound_changed] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[finish] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[input] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[package_refused] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[race] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[raised] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[resume_auth] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[spent] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[bound_changed] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[package_refused] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[raised] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[resume] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[assembly_changed] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[assembly_refused] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[bound_changed] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[finish] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[input] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[package_refused] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[race] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[raised] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[resume_auth] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[spent] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_over_a_restored_case_tree CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_with_the_tree_checked CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[100-resume-0007-SEALED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[101-finish_blocked-0004-BLOCKED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[102-finish_blocked-0004-BLOCKED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[103-finish_failed-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[104-finish_failed-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[83-verify_failed-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[84-verify_failed-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[85-verify_failed-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[87-resume-RSA-PHASE41-TEST-01.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[88-resume-RSA-PHASE41-TEST-01.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[89-resume-0004-CONSUMED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[90-resume-0004-CONSUMED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[91-resume-0005-ACQUIRING.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[92-resume-0005-ACQUIRING.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[93-resume-0006-EVALUATING.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[94-resume-0006-EVALUATING.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[95-resume-package.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[96-resume-package.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[97-resume-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[98-resume-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[99-resume-0007-SEALED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[100-resume-0007-SEALED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[101-finish_blocked-0004-BLOCKED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[102-finish_blocked-0004-BLOCKED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[103-finish_failed-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[104-finish_failed-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[83-verify_failed-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[84-verify_failed-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[85-verify_failed-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[88-resume-RSA-PHASE41-TEST-01.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[89-resume-0004-CONSUMED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[90-resume-0004-CONSUMED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[91-resume-0005-ACQUIRING.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[92-resume-0005-ACQUIRING.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[93-resume-0006-EVALUATING.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[94-resume-0006-EVALUATING.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[95-resume-package.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[96-resume-package.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[97-resume-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[98-resume-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[99-resume-0007-SEALED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[63-assembly_changed-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[64-assembly_changed-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[65-assembly_changed-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[66-assembly_changed-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[67-assembly_refused-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[68-assembly_refused-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[69-assembly_refused-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[70-assembly_refused-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[71-bound_changed-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[72-bound_changed-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[73-bound_changed-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[74-bound_changed-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[75-package_refused-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[76-package_refused-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[77-package_refused-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[78-package_refused-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[79-raised-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[80-raised-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[81-raised-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[82-raised-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[63-assembly_changed-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[64-assembly_changed-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[65-assembly_changed-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[66-assembly_changed-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[67-assembly_refused-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[68-assembly_refused-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[69-assembly_refused-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[70-assembly_refused-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[71-bound_changed-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[72-bound_changed-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[73-bound_changed-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[74-bound_changed-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[75-package_refused-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[76-package_refused-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[77-package_refused-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[78-package_refused-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[79-raised-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[80-raised-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[81-raised-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[82-raised-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[63-assembly_changed-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[64-assembly_changed-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[65-assembly_changed-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[66-assembly_changed-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[67-assembly_refused-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[68-assembly_refused-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[69-assembly_refused-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[70-assembly_refused-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[71-bound_changed-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[72-bound_changed-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[73-bound_changed-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[74-bound_changed-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[75-package_refused-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[76-package_refused-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[77-package_refused-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[78-package_refused-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[79-raised-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[80-raised-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[81-raised-0007-FAILED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[82-raised-0007-FAILED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106 CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[45-input-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[46-input-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[47-input-0004-BLOCKED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[48-input-0004-BLOCKED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[49-resume_auth-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[50-resume_auth-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[51-resume_auth-0004-BLOCKED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[52-resume_auth-0004-BLOCKED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[53-spent-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[54-spent-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[55-spent-0004-BLOCKED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[56-spent-0004-BLOCKED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[57-race-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[58-race-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[59-race-0004-BLOCKED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[60-race-0004-BLOCKED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[61-finish-0007-SEALED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[62-finish-0007-SEALED.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_blocked] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_failed] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[verify_failed] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_changed] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_refused] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[bound_changed] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[package_refused] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[raised] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[input] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[race] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume_auth] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[spent] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[41-verify-terminal.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[42-verify-terminal.json-after] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[43-verify-0007-SEALED.json-before] CONTROL=PASSED RUNID=FAILED
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[44-verify-0007-SEALED.json-after] CONTROL=PASSED RUNID=FAILED

## Controls

- Every control run passed in full (exit 0, no node other than PASSED), and each group's control outcomes
  equal the 67-02 control run's node for node (the controls carry no plugin, so the digest cannot reach them).
- The control nodes absent from BASE65 equal 67-PREREG.md § Controls versus BASE65 (the 31 NEW_SINCE_BASE65 nodes); no BASE65 node of these files is GONE.
- The harness run plain (`regen.json` with the constants unmoved) equals the 67-02 plain report exactly.

CONTROLS_SAME True
