# Phase 67 -- pre-registration (67-02, placeholder digest)

Measured before any Phase 67 change outside `.planning/` (D67-01 order: seam 67-01, this record, then
checkpoint 1 at 67-03). The placeholder digest fixes only the SET of moved sites and red nodes; it is not a
profile and approves nothing. 67-05 re-measures the values with the checkpoint-2 digest. Written by code
(`67-02-prereg.py`, below) from the SCRATCH outputs, so no figure is hand-copied. No ruling is made here.

## Method

- PLAN_BASE = `a687a9f5d9bb7507b12fc7057833f4aa1709696d`; P0 = `bed63b0bfd852f8ff650ecaa330dcc268aa5b18d`; PLANS_COMMIT =
  `89b2ffca2d11ae7fc6c98de17ebf10d5991eeb76`; C67-S = `fad346c69f5b9b9dcf8ef542f69fba9ef8454dfd`; BASE65 =
  `.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-BASELINE.txt`.
- Constants move in memory only: `repin67_plugin` rebinds, on `hayes_verify.run_service_request` only,
  `AUTHORITY_PATH` = `APPLICABILITY_AUTHORITY_PATH`, `CONFIRMED_EMS_COMMIT` = `APPLICABILITY_EMS_COMMIT`,
  `CONFIRMED_AUTHORITY_BLOB` = `APPLICABILITY_AUTHORITY_BLOB`, `APPROVED_PROFILE_DIGEST` = sha256 hex of the bytes
  `67-02 placeholder profile digest`. Schemas are not moved on disk or in memory (schema-driven reds are `SCHEMA`).
  `repin67_runid_plugin` adds, after collection, the re-pointing of test-module `RUN_ID` / `BASELINE_RUN_ID`
  attributes equal to the old baseline run id to `run_id_for(VALID_REQUEST)` under the rebinding; it is used only
  for the crash matrix's third run.
- Every group ran twice, one pytest at a time, in the background: control (`none`) and moved (`repin67_plugin`);
  G4 also a third time with `repin67_runid_plugin`. `67-02-group.sh` took `git status --porcelain` before and after
  each run and compared them (every run: `PORC_RUN_SAME`).
- The harness ran as a script twice, `--work`/`--out` under SCRATCH: plain
  (`./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work ... --out .../67-02-regen-plain`) and through
  `67-02-regen-wrap.py` (same rebinding, then the harness `main`) to `.../67-02-regen-moved`. The two `regen.json`
  reports were compared site by site (`67-02-regen-compare.py`). This is a scratch-only measurement, not the D67-01
  regeneration; it writes nothing in the repository and approves nothing.
- Derived literals: `67-02-literals.py`, `git grep`/`git show` at PLAN_BASE.
- Run limit 900 s (67-02 § Dispatch). The first G4 moved run took 971 s on battery (pytest `970.01s`); by X67-03
  (67-EXECUTE-RULINGS.md at `814e467061`) the limit stays, its outcomes stand as measured, and the remaining runs
  (G4 run id, G5, the harness) ran on mains power, each held to 900 s. The power state before each run:
  - G1 control: not recorded per run (before X67-03); measured on battery (PowerOnline False) during G4 control and before G4 moved, not measured for G1-G3
  - G1 moved: not recorded per run (before X67-03); measured on battery (PowerOnline False) during G4 control and before G4 moved, not measured for G1-G3
  - G2 control: not recorded per run (before X67-03); measured on battery (PowerOnline False) during G4 control and before G4 moved, not measured for G1-G3
  - G2 moved: not recorded per run (before X67-03); measured on battery (PowerOnline False) during G4 control and before G4 moved, not measured for G1-G3
  - G3 control: not recorded per run (before X67-03); measured on battery (PowerOnline False) during G4 control and before G4 moved, not measured for G1-G3
  - G3 moved: not recorded per run (before X67-03); measured on battery (PowerOnline False) during G4 control and before G4 moved, not measured for G1-G3
  - G4 control: not recorded per run (before X67-03); measured on battery (PowerOnline False) during G4 control and before G4 moved, not measured for G1-G3
  - G4 moved: not recorded per run (before X67-03); measured on battery (PowerOnline False) during G4 control and before G4 moved, not measured for G1-G3
  - G4 runid: PowerOnline=True Charging=True at 2026-11-29T13:04:35.2839539-05:00
  - G5 control: PowerOnline=True Charging=True at 2026-11-29T13:09:54.4809700-05:00
  - G5 moved: PowerOnline=True Charging=True at 2026-11-29T13:11:08.1987931-05:00
  - regen plain: PowerOnline=True Charging=True at 2026-11-29T13:12:03.6795534-05:00
  - regen moved: PowerOnline=True Charging=True at 2026-11-29T13:13:05.5521038-05:00
- The record is written by `67-02-prereg.py` rather than the Write tool (orchestrator-accepted disclosed
  deviation); its sha256 is `a7e0f4d17458fe31430b029cfc22c76aef0d2fb1deef7eb22ea0340f1af9bc2a`.

### `repin67_plugin.py` (sha256 `c694fe0f4cb76484282fd4c2335bc310dac9901bdf4e15e605fcdce43bf85c24`)

```python
"""67-02 scratch pytest plugin: move the 2.0.3 constants in memory only.

At pytest_configure it rebinds, on the hayes_verify.run_service_request module object only:
AUTHORITY_PATH, CONFIRMED_EMS_COMMIT, CONFIRMED_AUTHORITY_BLOB to the APPLICABILITY_* triple,
and APPROVED_PROFILE_DIGEST to the sha256 hex of b"67-02 placeholder profile digest".
It writes no file and touches no schema, on disk or in memory.
"""

from __future__ import annotations

import hashlib

PLACEHOLDER_DIGEST = hashlib.sha256(b"67-02 placeholder profile digest").hexdigest()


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

### `repin67_runid_plugin.py` (sha256 `7139416dfa8c23d9e23fa4c3f4217ba596f29424acaa7d077ba6c9c29f65e5cc`)

```python
"""67-02 scratch pytest plugin, run-id variant (crash matrix third run only).

The same in-memory rebinding as repin67_plugin, then, after collection, every imported test
module whose module-level RUN_ID or BASELINE_RUN_ID equals the old baseline run id is re-pointed
to the run id the rebinding produces for VALID_REQUEST (RESEARCH section 5.4 row 1).
It writes no file.
"""

from __future__ import annotations

import sys

import repin67_plugin

OLD_BASELINE_RUN_ID = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"


def pytest_configure(config) -> None:
    repin67_plugin.pytest_configure(config)


def pytest_collection_finish(session) -> None:
    import hayes_verify.run_service_request as request
    import test_run_service_authorization as authorization_tests

    new_run_id = request.run_id_for(authorization_tests.VALID_REQUEST)
    moved = []
    for name, module in sorted(sys.modules.items()):
        if module is None or not name.split(".")[-1].startswith("test_"):
            continue
        for attribute in ("RUN_ID", "BASELINE_RUN_ID"):
            if getattr(module, attribute, None) == OLD_BASELINE_RUN_ID:
                setattr(module, attribute, new_run_id)
                moved.append(f"{name}.{attribute}")
    print(f"repin67_runid_plugin: {OLD_BASELINE_RUN_ID} -> {new_run_id}; re-pointed {moved}")
```

### `67-02-run.py` (sha256 `4a51ec781568bdf303a8465b18c2d89fc154b26b68171177e4162faa329b4425`)

```python
"""67-02 runner: pytest.main with the netblock plugin and optionally a repin67 plugin.

Usage (from the repository root): ./.venv/Scripts/python.exe <SCRATCH>/67-02-run.py <plugin|none> <files...>
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

SCRATCH = str(Path(__file__).resolve().parent)
REPO = os.path.normcase(os.path.abspath("C:/temp/standars/hayes-verify"))


def main(argv: list[str]) -> int:
    if os.path.normcase(os.path.abspath(os.getcwd())) != REPO:
        print(f"refused: cwd {os.getcwd()} is not the repository root", file=sys.stderr)
        return 2
    if len(argv) < 2 or argv[0] not in ("none", "repin67_plugin", "repin67_runid_plugin"):
        print("usage: 67-02-run.py <none|repin67_plugin|repin67_runid_plugin> <files...>", file=sys.stderr)
        return 2
    if SCRATCH in sys.path:
        sys.path.remove(SCRATCH)
    sys.path.insert(0, SCRATCH)
    sys.path.insert(1, os.getcwd())
    import pytest

    args = ["-q", "-rA", "-p", "tests.aa4_suite_netblock"]
    if argv[0] != "none":
        args += ["-p", argv[0]]
    args += argv[1:]
    print("67-02-run args: " + " ".join(args), flush=True)
    return int(pytest.main(args))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### `67-02-regen-wrap.py` (sha256 `21de0e6540063acf62b6113165c99375dc00d1bbc9ed07c6a5712bad4debfa5f`)

```python
"""67-02 regen wrapper: apply the repin67 rebinding in memory, then call the harness main.

Usage (from the repository root):
  ./.venv/Scripts/python.exe <SCRATCH>/67-02-regen-wrap.py --work <SCRATCH dir> --out <SCRATCH dir>
The tests directory is put first on sys.path, as when the harness runs as a script.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

SCRATCH = str(Path(__file__).resolve().parent)
REPO = os.path.normcase(os.path.abspath("C:/temp/standars/hayes-verify"))


def main(argv: list[str]) -> int:
    if os.path.normcase(os.path.abspath(os.getcwd())) != REPO:
        print(f"refused: cwd {os.getcwd()} is not the repository root", file=sys.stderr)
        return 2
    tests_dir = os.path.join(os.getcwd(), "tests")
    sys.path.insert(0, tests_dir)
    sys.path.insert(1, SCRATCH)
    import repin67_plugin

    before = repin67_plugin.rebind()
    import hayes_verify.run_service_request as request

    print(
        "67-02-regen-wrap: rebound "
        + ", ".join(f"{name} {before[name]} -> {getattr(request, name)}" for name in sorted(before)),
        flush=True,
    )
    import test_ems_v2_output_regen as harness

    return int(harness.main(argv))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

Helper scripts (SCRATCH, not reproduced; each scanned `grep -c '\.\./ems'` = 0):

- `67-02-group.sh` sha256 `1ec1e5a2068ca8ade594f1f7f11e0e5d00944a0d67b41741ed58d76f8fc6fda1`
- `67-02-regen.sh` sha256 `54e58a6e08e2cfc899136e9a70c805246770cdec61afe76d3188d494373b417f`
- `67-02-parse.py` sha256 `6b4276dec40f0ba2fb60b1d4fc4627816bd963715c5a0210f300e562eb8f8043`
- `67-02-classify.py` sha256 `31cca3ba8c54473f04393b63c37632c8cb77bf9faec4ce3411e89459c551292d`
- `67-02-literals.py` sha256 `de91497e8b49f8c1d5acb68eb69e54613952053659e0b675f75cb851fa0e5343`
- `67-02-regen-compare.py` sha256 `9d51cbde29b30f20204addd2890c24cd284b8e6b32c58fa52ceee52f75ee7740`
- `67-02-fileset.py` sha256 `178d7ca0ea323633d57f7c1a3785957c6819c7b66115dba4935cb4e5919d03a8`
- `67-02-prereg.py` sha256 `a7e0f4d17458fe31430b029cfc22c76aef0d2fb1deef7eb22ea0340f1af9bc2a`

## Harness sites

One line per site: id, path, E63 line, constant, `CHANGED` or `UNCHANGED` (plain vs moved `regen.json`), then the
tail of each regenerated value. W01 and W02 are the whole outputs.

W03 tests/test_run_service_entry.py E63:56 PACKAGE_GOLDEN_PATH UNCHANGED plain='_PATH = REPO_ROOT / "docs" / "ems_v2" / "ems_v2_run_service_package_golden.json"' moved='_PATH = REPO_ROOT / "docs" / "ems_v2" / "ems_v2_run_service_package_golden.json"'
W03 tests/test_run_service_entry.py E63:66 TERMINAL_SHA256 CHANGED plain=' Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"' moved=' Final[str] = "df45e1b87c640bf5d271b578c72558f3c68432d8e89ff130887e809ee454bba8"'
W03 tests/test_run_service_entry.py E63:67 TERMINAL_LENGTH UNCHANGED plain='TERMINAL_LENGTH: Final[int] = 7374' moved='TERMINAL_LENGTH: Final[int] = 7374'
W03 tests/test_run_service_entry.py E63:912 A2_PACKAGE_SHA256 UNCHANGED plain=' Final[str] = "6318554de26887c10ba8b97338d5acbb9eade6776507658c13d371d52526491e"' moved=' Final[str] = "6318554de26887c10ba8b97338d5acbb9eade6776507658c13d371d52526491e"'
W03 tests/test_run_service_entry.py E63:917 DISARMED_PACKAGE_SHA256 UNCHANGED plain='"afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"' moved='"afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"'
W04 tests/test_run_service_replay.py E63:61 TERMINAL_LENGTH UNCHANGED plain='TERMINAL_LENGTH: Final[int] = 7374' moved='TERMINAL_LENGTH: Final[int] = 7374'
W04 tests/test_run_service_replay.py E63:62 TERMINAL_SHA256 CHANGED plain=' Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"' moved=' Final[str] = "df45e1b87c640bf5d271b578c72558f3c68432d8e89ff130887e809ee454bba8"'
W04 tests/test_run_service_replay.py E63:64 PACKAGE_SHA256 UNCHANGED plain=' Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"' moved=' Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"'
W04 tests/test_run_service_replay.py E63:523 test_the_sealed_replay_bound_file_check_is_load_bearing UNCHANGED plain='"afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"' moved='"afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"'
W05 tests/test_run_service_resume.py E63:82 TERMINAL_SHA256 CHANGED plain=' Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"' moved=' Final[str] = "df45e1b87c640bf5d271b578c72558f3c68432d8e89ff130887e809ee454bba8"'
W05 tests/test_run_service_resume.py E63:83 PACKAGE_SHA256 UNCHANGED plain=' Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"' moved=' Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"'
W06 tests/test_run_service_retained_gaps.py E63:80 RETAINED_PACKAGE_SHA256 UNCHANGED plain='"4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"' moved='"4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"'
W07 tests/test_run_service_crash_matrix.py E63:456 TERMINAL_SHA256 CHANGED plain=' Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"' moved=' Final[str] = "df45e1b87c640bf5d271b578c72558f3c68432d8e89ff130887e809ee454bba8"'
W07 tests/test_run_service_crash_matrix.py E63:1567 VERIFY_TERMINAL_SHA256 CHANGED plain='"d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6"' moved='"527ca09ff81eddc62bfcb7dc84db159eb22fb8e584bbcf58717f133101c4ef2a"'
W07 tests/test_run_service_crash_matrix.py E63:1571 VERIFY_RESEALED_SHA256 CHANGED plain='"7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173"' moved='"4820520269c31afc8bfb44e064dd32491edef7f2fcd7e9c4b2ca0238970eea96"'
W07 tests/test_run_service_crash_matrix.py E63:1574 VERIFY_PACKAGE_SHA256 UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"'
W07 tests/test_run_service_crash_matrix.py E63:1967 SEAL_ENVELOPES CHANGED plain='"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd",' moved='"df45e1b87c640bf5d271b578c72558f3c68432d8e89ff130887e809ee454bba8",'
W07 tests/test_run_service_crash_matrix.py E63:1968 SEAL_ENVELOPES UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",'
W07 tests/test_run_service_crash_matrix.py E63:3891 EXTRA_SEAL_ENVELOPES CHANGED plain='"d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",' moved='"527ca09ff81eddc62bfcb7dc84db159eb22fb8e584bbcf58717f133101c4ef2a",'
W07 tests/test_run_service_crash_matrix.py E63:3892 EXTRA_SEAL_ENVELOPES UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",'
W07 tests/test_run_service_crash_matrix.py E63:3959 EXTRA_SEAL_NEXT CHANGED plain='"7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",' moved='"4820520269c31afc8bfb44e064dd32491edef7f2fcd7e9c4b2ca0238970eea96",'
W07 tests/test_run_service_crash_matrix.py E63:3960 EXTRA_SEAL_NEXT UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",'
W07 tests/test_run_service_crash_matrix.py E63:3986 EXTRA_SEAL_NEXT CHANGED plain='"7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",' moved='"4820520269c31afc8bfb44e064dd32491edef7f2fcd7e9c4b2ca0238970eea96",'
W07 tests/test_run_service_crash_matrix.py E63:3987 EXTRA_SEAL_NEXT UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",'
W07 tests/test_run_service_crash_matrix.py E63:4040 EXTRA_SEAL_NEXT CHANGED plain='"7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",' moved='"4820520269c31afc8bfb44e064dd32491edef7f2fcd7e9c4b2ca0238970eea96",'
W07 tests/test_run_service_crash_matrix.py E63:4041 EXTRA_SEAL_NEXT UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",'
W07 tests/test_run_service_crash_matrix.py E63:4046 EXTRA_SEAL_NEXT CHANGED plain='"7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",' moved='"4820520269c31afc8bfb44e064dd32491edef7f2fcd7e9c4b2ca0238970eea96",'
W07 tests/test_run_service_crash_matrix.py E63:4047 EXTRA_SEAL_NEXT UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",'
W07 tests/test_run_service_crash_matrix.py E63:4052 EXTRA_SEAL_NEXT CHANGED plain='"d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",' moved='"527ca09ff81eddc62bfcb7dc84db159eb22fb8e584bbcf58717f133101c4ef2a",'
W07 tests/test_run_service_crash_matrix.py E63:4053 EXTRA_SEAL_NEXT UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",'
W07 tests/test_run_service_crash_matrix.py E63:4058 EXTRA_SEAL_NEXT CHANGED plain='"d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",' moved='"527ca09ff81eddc62bfcb7dc84db159eb22fb8e584bbcf58717f133101c4ef2a",'
W07 tests/test_run_service_crash_matrix.py E63:4059 EXTRA_SEAL_NEXT UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",'
W07 tests/test_run_service_crash_matrix.py E63:4064 EXTRA_SEAL_NEXT CHANGED plain='"d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",' moved='"527ca09ff81eddc62bfcb7dc84db159eb22fb8e584bbcf58717f133101c4ef2a",'
W07 tests/test_run_service_crash_matrix.py E63:4065 EXTRA_SEAL_NEXT UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",'
W08 tests/test_run_service_retained_seal.py E63:54 RETAINED_PACKAGE_SHA256 UNCHANGED plain='"4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"' moved='"4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"'
W08 tests/test_run_service_retained_seal.py E63:56 BASE_PACKAGE_SHA256 UNCHANGED plain=' Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"' moved=' Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"'
W08 tests/test_run_service_retained_seal.py E63:58 FIXTURE_ONLY_TERMINAL_SHA256 CHANGED plain='"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"' moved='"df45e1b87c640bf5d271b578c72558f3c68432d8e89ff130887e809ee454bba8"'
W09 tests/test_run_service_command.py E63:527 test_every_command_outcome_prints_one_json_envelope CHANGED plain='"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"' moved='"df45e1b87c640bf5d271b578c72558f3c68432d8e89ff130887e809ee454bba8"'
W09 tests/test_run_service_command.py E63:530 test_every_command_outcome_prints_one_json_envelope UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"'
W09 tests/test_run_service_command.py E63:761 DISARMED_PACKAGE_SHA256 UNCHANGED plain='"afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"' moved='"afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"'
W09 tests/test_run_service_command.py E63:1226 test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing CHANGED plain='"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"' moved='"df45e1b87c640bf5d271b578c72558f3c68432d8e89ff130887e809ee454bba8"'
W09 tests/test_run_service_command.py E63:1229 test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"'
W10 tests/test_run_service_retained_recovery.py E63:55 RETAINED_PACKAGE_SHA256 UNCHANGED plain='"4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"' moved='"4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"'
W11 tests/test_run_service_retained_entry.py E63:59 RETAINED_PACKAGE_SHA256 UNCHANGED plain='"4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"' moved='"4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"'
W11 tests/test_run_service_retained_entry.py E63:61 BASE_PACKAGE_SHA256 UNCHANGED plain=' Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"' moved=' Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"'
W12 tests/test_run_service_duplicate.py E63:179 test_a_duplicate_of_a_sealed_run_returns_the_existing_record CHANGED plain='"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"' moved='"df45e1b87c640bf5d271b578c72558f3c68432d8e89ff130887e809ee454bba8"'
W12 tests/test_run_service_duplicate.py E63:184 test_a_duplicate_of_a_sealed_run_returns_the_existing_record UNCHANGED plain='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"' moved='"500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"'
W13 tests/test_run_service_ledger.py E63:496 test_a_run_publishes_its_ledger_record_before_consumed CHANGED plain='"06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"' moved='"df45e1b87c640bf5d271b578c72558f3c68432d8e89ff130887e809ee454bba8"'
W14 tests/test_run_service_retained_gaps_two.py E63:63 RETAINED_VARIANT_PACKAGE UNCHANGED plain='"32924ff632642a1114e65ad99a2be6fa206963d997bddd922e59c2e7d60c6bf7"' moved='"32924ff632642a1114e65ad99a2be6fa206963d997bddd922e59c2e7d60c6bf7"'
W01 docs/ems_v2/ems_v2_run_service_package_golden.json whole UNCHANGED plain=500a8e73d6b0/28818 moved=500a8e73d6b0/28818 old=None/None
W02 docs/run_service/TERMINAL_RECORD_GOLDEN.json whole CHANGED plain=06fbadbde2cb/7374 moved=df45e1b87c64/7374 old=991ca255a333/9862
TOTAL sites 49 CHANGED 20 UNCHANGED 29 modules_changed 8

## Derived literals

One line per hit at PLAN_BASE: `path:line old-value class`. Classes: `DERIVED_RUN_ID` / `DERIVED_MANIFEST_SHA` /
`DERIVED_SEALED_RECORD` (RESEARCH section 5.4 rows 1-3), `HARNESS_SITE` (a regen site, CHANGED or UNCHANGED),
`PACKAGE_SHA_UNCHANGED`, `NON_DIGEST_ID`, `OTHER_TERMINAL_DIGEST` (section 5.4 row 4),
`HARNESS_WHOLE_OUTPUT W02`, `SYNTHETIC_ID_NO_EDIT`.

docs/run_service/TERMINAL_RECORD_GOLDEN.json:200 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 HARNESS_WHOLE_OUTPUT W02
docs/run_service/TERMINAL_RECORD_GOLDEN.json:205 SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 HARNESS_WHOLE_OUTPUT W02
tests/test_run_service_consumption.py:55 SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 SYNTHETIC_ID_NO_EDIT (RESEARCH 5.4 row 1: green in both rehearsals)
tests/test_run_service_crash_matrix.py:52 fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 NON_DIGEST_ID (baseline run id, also DERIVED_RUN_ID RESEARCH 5.4 row 1)
tests/test_run_service_crash_matrix.py:456 06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd HARNESS_SITE W07 E63:456 PLAN_BASE:456 CHANGED
tests/test_run_service_crash_matrix.py:1567 d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6 HARNESS_SITE W07 E63:1567 PLAN_BASE:1567 CHANGED
tests/test_run_service_crash_matrix.py:1571 7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173 HARNESS_SITE W07 E63:1571 PLAN_BASE:1571 CHANGED
tests/test_run_service_crash_matrix.py:1574 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 PACKAGE_SHA_UNCHANGED [harness site W07 E63:1574 PLAN_BASE:1574 UNCHANGED]
tests/test_run_service_crash_matrix.py:1886 0000000000000000000000000000000000000000000000000000000000000000 NON_DIGEST_ID (zero hash)
tests/test_run_service_crash_matrix.py:1935 30a51e6d8aed18ab66ce138bc035d94976fbb382eb15e714ca34488723dffe5d OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:1943 a0a8c3eb5e712e5c83781f2bffcd8d58de1e3cbe238e726af8ae72b52beae806 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:1951 f25407756bbe87b8d863927bfa51582b80ea180b02a87c4690ecdd4150b7ac26 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:1959 df220a9b2612c93f453b67a667886f5f7aa13e736e577b42ded97c79aa854d9b OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:1967 06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd HARNESS_SITE W07 E63:1967 PLAN_BASE:1967 CHANGED
tests/test_run_service_crash_matrix.py:1968 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 PACKAGE_SHA_UNCHANGED [harness site W07 E63:1968 PLAN_BASE:1968 UNCHANGED]
tests/test_run_service_crash_matrix.py:1975 58e289fa9478f84a2463457a8a5d2f6c5aef91ba711f6265d02cc21947f06b97 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:1976 3648a05a30c75e34b92812bf2f75b3c847abd86440831b81ba6ba6fd17991633 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:1977 127afc8e989436a321b221656ab4c06fb86d3a96238a357d55c8591715da2973 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:1978 f25407756bbe87b8d863927bfa51582b80ea180b02a87c4690ecdd4150b7ac26 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:2010 0000000000000000000000000000000000000000000000000000000000000000 NON_DIGEST_ID (zero hash)
tests/test_run_service_crash_matrix.py:2019 0000000000000000000000000000000000000000000000000000000000000000 NON_DIGEST_ID (zero hash)
tests/test_run_service_crash_matrix.py:2758 564eac20e4eb66cef66cf9415d283971b45cc0cba7780abe310f0ff4d2096d2c OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:2766 7d19b6e82a2a92190aaed61d238e99aa6e73f1494098081b6133a47a895c4540 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:2774 564eac20e4eb66cef66cf9415d283971b45cc0cba7780abe310f0ff4d2096d2c OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:2782 415c3394bc5e4bb547e0b50cff2c77c611df325488a6a0120443a7827dd3c475 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:2790 cd9b44b868696c6b14021aaba3f3d87e3efbba58237229b44d3b0e0de9e505df OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:2797 8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:2798 1f660d6a705c0b3ed69b4fba38b5e5b2270057fae7be01d216688d9e990c40d2 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:2799 8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:2800 8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:2801 8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:3436 f25407756bbe87b8d863927bfa51582b80ea180b02a87c4690ecdd4150b7ac26 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:3895 8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:3903 d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6 HARNESS_SITE W07 E63:3891 PLAN_BASE:3903 CHANGED
tests/test_run_service_crash_matrix.py:3904 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 PACKAGE_SHA_UNCHANGED [harness site W07 E63:3892 PLAN_BASE:3904 UNCHANGED]
tests/test_run_service_crash_matrix.py:3911 30a51e6d8aed18ab66ce138bc035d94976fbb382eb15e714ca34488723dffe5d OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:3919 cd9b44b868696c6b14021aaba3f3d87e3efbba58237229b44d3b0e0de9e505df OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:3971 7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173 HARNESS_SITE W07 E63:3959 PLAN_BASE:3971 CHANGED
tests/test_run_service_crash_matrix.py:3972 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 PACKAGE_SHA_UNCHANGED [harness site W07 E63:3960 PLAN_BASE:3972 UNCHANGED]
tests/test_run_service_crash_matrix.py:3977 8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:3983 8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:3998 7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173 HARNESS_SITE W07 E63:3986 PLAN_BASE:3998 CHANGED
tests/test_run_service_crash_matrix.py:3999 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 PACKAGE_SHA_UNCHANGED [harness site W07 E63:3987 PLAN_BASE:3999 UNCHANGED]
tests/test_run_service_crash_matrix.py:4004 fd5ab53881487f30589d426c7e8affdfd1a0b371dcae608f0f605d30dcb79b1d OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4010 fd5ab53881487f30589d426c7e8affdfd1a0b371dcae608f0f605d30dcb79b1d OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4016 fd5ab53881487f30589d426c7e8affdfd1a0b371dcae608f0f605d30dcb79b1d OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4022 fd5ab53881487f30589d426c7e8affdfd1a0b371dcae608f0f605d30dcb79b1d OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4028 bd423dc1aa760acd00fdd3f0bb9da5b80fc603b1c91a9493b6e1795214c2d26e OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4034 bd423dc1aa760acd00fdd3f0bb9da5b80fc603b1c91a9493b6e1795214c2d26e OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4040 383bf22fed659d90899b01622657af22f0402900c40eaf18688ee8333e109567 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4046 383bf22fed659d90899b01622657af22f0402900c40eaf18688ee8333e109567 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4052 7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173 HARNESS_SITE W07 E63:4040 PLAN_BASE:4052 CHANGED
tests/test_run_service_crash_matrix.py:4053 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 PACKAGE_SHA_UNCHANGED [harness site W07 E63:4041 PLAN_BASE:4053 UNCHANGED]
tests/test_run_service_crash_matrix.py:4058 7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173 HARNESS_SITE W07 E63:4046 PLAN_BASE:4058 CHANGED
tests/test_run_service_crash_matrix.py:4059 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 PACKAGE_SHA_UNCHANGED [harness site W07 E63:4047 PLAN_BASE:4059 UNCHANGED]
tests/test_run_service_crash_matrix.py:4064 d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6 HARNESS_SITE W07 E63:4052 PLAN_BASE:4064 CHANGED
tests/test_run_service_crash_matrix.py:4065 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 PACKAGE_SHA_UNCHANGED [harness site W07 E63:4053 PLAN_BASE:4065 UNCHANGED]
tests/test_run_service_crash_matrix.py:4070 d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6 HARNESS_SITE W07 E63:4058 PLAN_BASE:4070 CHANGED
tests/test_run_service_crash_matrix.py:4071 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 PACKAGE_SHA_UNCHANGED [harness site W07 E63:4059 PLAN_BASE:4071 UNCHANGED]
tests/test_run_service_crash_matrix.py:4076 d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6 HARNESS_SITE W07 E63:4064 PLAN_BASE:4076 CHANGED
tests/test_run_service_crash_matrix.py:4077 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 PACKAGE_SHA_UNCHANGED [harness site W07 E63:4065 PLAN_BASE:4077 UNCHANGED]
tests/test_run_service_crash_matrix.py:4082 30a51e6d8aed18ab66ce138bc035d94976fbb382eb15e714ca34488723dffe5d OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4088 30a51e6d8aed18ab66ce138bc035d94976fbb382eb15e714ca34488723dffe5d OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4094 cd9b44b868696c6b14021aaba3f3d87e3efbba58237229b44d3b0e0de9e505df OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_crash_matrix.py:4100 cd9b44b868696c6b14021aaba3f3d87e3efbba58237229b44d3b0e0de9e505df OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
tests/test_run_service_identity.py:44 SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 DERIVED_RUN_ID (RESEARCH 5.4 row 1)
tests/test_run_service_identity.py:45 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 DERIVED_MANIFEST_SHA (RESEARCH 5.4 row 2)
tests/test_run_service_identity.py:91 SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 DERIVED_RUN_ID (RESEARCH 5.4 row 1)
tests/test_run_service_identity.py:214 SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 DERIVED_RUN_ID (RESEARCH 5.4 row 1)
tests/test_run_service_identity.py:217 SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb DERIVED_RUN_ID (RESEARCH 5.4 row 1)
tests/test_run_service_ledger.py:63 SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 DERIVED_RUN_ID (RESEARCH 5.4 row 1)
tests/test_run_service_ledger.py:65 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 DERIVED_MANIFEST_SHA (RESEARCH 5.4 row 2)
tests/test_run_service_replay.py:63 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 DERIVED_MANIFEST_SHA (RESEARCH 5.4 row 2)
tests/test_run_service_replay.py:65 SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 DERIVED_RUN_ID (RESEARCH 5.4 row 1)
tests/test_run_service_resume.py:79 SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 DERIVED_RUN_ID (RESEARCH 5.4 row 1)
tests/test_run_service_single_use.py:53 SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 DERIVED_RUN_ID (RESEARCH 5.4 row 1)
tests/test_run_service_store_sealed.py:65 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 DERIVED_MANIFEST_SHA (RESEARCH 5.4 row 2)
tests/test_run_service_terminal.py:84 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb DERIVED_SEALED_RECORD (RESEARCH 5.4 row 3)

CRASH_MATRIX hex lines 62
CRASH_MATRIX 1 HARNESS_SITE W07 E63:1567 PLAN_BASE:1567 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:1571 PLAN_BASE:1571 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:1967 PLAN_BASE:1967 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:3891 PLAN_BASE:3903 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:3959 PLAN_BASE:3971 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:3986 PLAN_BASE:3998 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:4040 PLAN_BASE:4052 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:4046 PLAN_BASE:4058 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:4052 PLAN_BASE:4064 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:4058 PLAN_BASE:4070 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:4064 PLAN_BASE:4076 CHANGED
CRASH_MATRIX 1 HARNESS_SITE W07 E63:456 PLAN_BASE:456 CHANGED
CRASH_MATRIX 1 NON_DIGEST_ID (baseline run id, also DERIVED_RUN_ID RESEARCH 5.4 row 1)
CRASH_MATRIX 3 NON_DIGEST_ID (zero hash)
CRASH_MATRIX 36 OTHER_TERMINAL_DIGEST (RESEARCH 5.4 row 4)
CRASH_MATRIX 10 PACKAGE_SHA_UNCHANGED
CRASH_MATRIX distinct values 22
CRASH_MATRIX distinct OTHER_TERMINAL_DIGEST values 16
SITE_LINES located 48
SITE_LINE W03 tests/test_run_service_entry.py E63:66 PLAN_BASE:66 TERMINAL_SHA256 CHANGED
SITE_LINE W03 tests/test_run_service_entry.py E63:67 PLAN_BASE:67 TERMINAL_LENGTH UNCHANGED
SITE_LINE W03 tests/test_run_service_entry.py E63:912 PLAN_BASE:924 A2_PACKAGE_SHA256 UNCHANGED
SITE_LINE W03 tests/test_run_service_entry.py E63:917 PLAN_BASE:929 DISARMED_PACKAGE_SHA256 UNCHANGED
SITE_LINE W04 tests/test_run_service_replay.py E63:61 PLAN_BASE:61 TERMINAL_LENGTH UNCHANGED
SITE_LINE W04 tests/test_run_service_replay.py E63:62 PLAN_BASE:62 TERMINAL_SHA256 CHANGED
SITE_LINE W04 tests/test_run_service_replay.py E63:64 PLAN_BASE:64 PACKAGE_SHA256 UNCHANGED
SITE_LINE W04 tests/test_run_service_replay.py E63:523 PLAN_BASE:528 test_the_sealed_replay_bound_file_check_is_load_bearing UNCHANGED
SITE_LINE W05 tests/test_run_service_resume.py E63:82 PLAN_BASE:82 TERMINAL_SHA256 CHANGED
SITE_LINE W05 tests/test_run_service_resume.py E63:83 PLAN_BASE:83 PACKAGE_SHA256 UNCHANGED
SITE_LINE W06 tests/test_run_service_retained_gaps.py E63:80 PLAN_BASE:80 RETAINED_PACKAGE_SHA256 UNCHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:456 PLAN_BASE:456 TERMINAL_SHA256 CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:1567 PLAN_BASE:1567 VERIFY_TERMINAL_SHA256 CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:1571 PLAN_BASE:1571 VERIFY_RESEALED_SHA256 CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:1574 PLAN_BASE:1574 VERIFY_PACKAGE_SHA256 UNCHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:1967 PLAN_BASE:1967 SEAL_ENVELOPES CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:1968 PLAN_BASE:1968 SEAL_ENVELOPES UNCHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:3891 PLAN_BASE:3903 EXTRA_SEAL_ENVELOPES CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:3892 PLAN_BASE:3904 EXTRA_SEAL_ENVELOPES UNCHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:3959 PLAN_BASE:3971 EXTRA_SEAL_NEXT CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:3960 PLAN_BASE:3972 EXTRA_SEAL_NEXT UNCHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:3986 PLAN_BASE:3998 EXTRA_SEAL_NEXT CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:3987 PLAN_BASE:3999 EXTRA_SEAL_NEXT UNCHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:4040 PLAN_BASE:4052 EXTRA_SEAL_NEXT CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:4041 PLAN_BASE:4053 EXTRA_SEAL_NEXT UNCHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:4046 PLAN_BASE:4058 EXTRA_SEAL_NEXT CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:4047 PLAN_BASE:4059 EXTRA_SEAL_NEXT UNCHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:4052 PLAN_BASE:4064 EXTRA_SEAL_NEXT CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:4053 PLAN_BASE:4065 EXTRA_SEAL_NEXT UNCHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:4058 PLAN_BASE:4070 EXTRA_SEAL_NEXT CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:4059 PLAN_BASE:4071 EXTRA_SEAL_NEXT UNCHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:4064 PLAN_BASE:4076 EXTRA_SEAL_NEXT CHANGED
SITE_LINE W07 tests/test_run_service_crash_matrix.py E63:4065 PLAN_BASE:4077 EXTRA_SEAL_NEXT UNCHANGED
SITE_LINE W08 tests/test_run_service_retained_seal.py E63:54 PLAN_BASE:54 RETAINED_PACKAGE_SHA256 UNCHANGED
SITE_LINE W08 tests/test_run_service_retained_seal.py E63:56 PLAN_BASE:56 BASE_PACKAGE_SHA256 UNCHANGED
SITE_LINE W08 tests/test_run_service_retained_seal.py E63:58 PLAN_BASE:58 FIXTURE_ONLY_TERMINAL_SHA256 CHANGED
SITE_LINE W09 tests/test_run_service_command.py E63:527 PLAN_BASE:527 test_every_command_outcome_prints_one_json_envelope CHANGED
SITE_LINE W09 tests/test_run_service_command.py E63:530 PLAN_BASE:530 test_every_command_outcome_prints_one_json_envelope UNCHANGED
SITE_LINE W09 tests/test_run_service_command.py E63:761 PLAN_BASE:761 DISARMED_PACKAGE_SHA256 UNCHANGED
SITE_LINE W09 tests/test_run_service_command.py E63:1226 PLAN_BASE:1226 test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing CHANGED
SITE_LINE W09 tests/test_run_service_command.py E63:1229 PLAN_BASE:1229 test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing UNCHANGED
SITE_LINE W10 tests/test_run_service_retained_recovery.py E63:55 PLAN_BASE:55 RETAINED_PACKAGE_SHA256 UNCHANGED
SITE_LINE W11 tests/test_run_service_retained_entry.py E63:59 PLAN_BASE:59 RETAINED_PACKAGE_SHA256 UNCHANGED
SITE_LINE W11 tests/test_run_service_retained_entry.py E63:61 PLAN_BASE:61 BASE_PACKAGE_SHA256 UNCHANGED
SITE_LINE W12 tests/test_run_service_duplicate.py E63:179 PLAN_BASE:179 test_a_duplicate_of_a_sealed_run_returns_the_existing_record CHANGED
SITE_LINE W12 tests/test_run_service_duplicate.py E63:184 PLAN_BASE:184 test_a_duplicate_of_a_sealed_run_returns_the_existing_record UNCHANGED
SITE_LINE W13 tests/test_run_service_ledger.py E63:496 PLAN_BASE:496 test_a_run_publishes_its_ledger_record_before_consumed CHANGED
SITE_LINE W14 tests/test_run_service_retained_gaps_two.py E63:63 PLAN_BASE:63 RETAINED_VARIANT_PACKAGE UNCHANGED

## Red nodes with the constants moved

One line per node red with `repin67_plugin` and PASSED in its control. Cause by RESEARCH section 6.1-6.4's lists
(`67-02-classify.py`); crash-matrix nodes by section 6.3's last bullet and 5.4 rows 1 and 4 (the plain-plugin run
is the real-tree expectation); a resume node outside section 6.3's five named families carries
`basis=6.3-resume-file-level-outside-the-named-families`, accepted as DERIVED by X67-04 (`814e467061`).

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

Cause totals: DERIVED 669, HARNESS 3, SCHEMA 7, SEMANTIC 11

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

Functions: 24. Nodes:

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

## Controls versus BASE65

Every control node whose outcome differs from BASE65, or that BASE65 does not hold. No BASE65 node of these files
was FAILED (the 15 BASE65 reds, R66-C01..C15, are all outside this file set).

G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_a_dict_subclass_with_an_overridden_get_is_refused_through_run -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_a_str_subclass_citation_is_refused_through_run -- added by e9e8bcbe84 test(65.1-03): never-raises and exact-str binding RED (DDEBT-01, DDEBT-02, D65.1-02)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_applicability_bound_uses_no_isinstance_on_its_inputs -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_field] -- added by 534a7d5922 test(65.1-04): one load-bearing leg per exact-type clause and every plant through run() (DDEBT-02, D65.1-03, CR65-W2)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_key] -- added by 534a7d5922 test(65.1-04): one load-bearing leg per exact-type clause and every plant through run() (DDEBT-02, D65.1-03, CR65-W2)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_record_key] -- added by 534a7d5922 test(65.1-04): one load-bearing leg per exact-type clause and every plant through run() (DDEBT-02, D65.1-03, CR65-W2)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_stamp] -- added by 534a7d5922 test(65.1-04): one load-bearing leg per exact-type clause and every plant through run() (DDEBT-02, D65.1-03, CR65-W2)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_value] -- added by 534a7d5922 test(65.1-04): one load-bearing leg per exact-type clause and every plant through run() (DDEBT-02, D65.1-03, CR65-W2)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[lying_get] -- added by 534a7d5922 test(65.1-04): one load-bearing leg per exact-type clause and every plant through run() (DDEBT-02, D65.1-03, CR65-W2)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[lying_list] -- added by 534a7d5922 test(65.1-04): one load-bearing leg per exact-type clause and every plant through run() (DDEBT-02, D65.1-03, CR65-W2)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[ne_dict] -- added by 534a7d5922 test(65.1-04): one load-bearing leg per exact-type clause and every plant through run() (DDEBT-02, D65.1-03, CR65-W2)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[raising_eq_stamp] -- added by 534a7d5922 test(65.1-04): one load-bearing leg per exact-type clause and every plant through run() (DDEBT-02, D65.1-03, CR65-W2)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[values_override] -- added by 534a7d5922 test(65.1-04): one load-bearing leg per exact-type clause and every plant through run() (DDEBT-02, D65.1-03, CR65-W2)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_finish_seal_over_hostile_applicability_records_is_refused_not_raised[raising_eq_stamp] -- added by e9e8bcbe84 test(65.1-03): never-raises and exact-str binding RED (DDEBT-01, DDEBT-02, D65.1-02)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_finish_seal_over_hostile_applicability_records_is_refused_not_raised[raising_eq_value] -- added by e9e8bcbe84 test(65.1-03): never-raises and exact-str binding RED (DDEBT-01, DDEBT-02, D65.1-02)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_finish_seal_over_hostile_applicability_records_is_refused_not_raised[raising_lt_key] -- added by e9e8bcbe84 test(65.1-03): never-raises and exact-str binding RED (DDEBT-01, DDEBT-02, D65.1-02)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms -- added by 375367d930 test(65-04): FINISH_SEAL binding stop on both arms -- RED (DDEBT-01, D65-01, D65-02)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[broad_except] -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[citation0_type] -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[citations_type] -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[field_str] -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[key_str] -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[record_key_str] -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[record_pair] -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[records_type] -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[stamp_str] -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[value_str] -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_finish_seal_applicability_stop_is_load_bearing -- added by 375367d930 test(65-04): FINISH_SEAL binding stop on both arms -- RED (DDEBT-01, D65-01, D65-02)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_finish_seal_stop_precedes_both_arms -- added by 375367d930 test(65-04): FINISH_SEAL binding stop on both arms -- RED (DDEBT-01, D65-01, D65-02)
G1 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_run_service_applicability_pin.py::test_the_verify_binding_clause_sits_only_in_verified_rebuild -- added by 77ef5316e9 test(65-05): exact-type binding RED and clause-specific 64.1 leg (DDEBT-02, DDEBT-03, D65-03)
G5 NEW_SINCE_BASE65 CONTROL=PASSED tests/test_ems_v2_output_regen.py::test_the_admission_chain_is_load_bearing -- added by e2ee743f1f fix(65.1-02): regen pin admits the R65-01 crash-matrix bytes by a ruled-commit chain (DDEBT-01, D65.1-01, R65-E1)

## Expected GONE and NEW

- GONE: `tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place` (RESEARCH section 6.1,
  replaced by the SC3 test).
- NEW: `tests/test_run_service_request.py::test_each_request_check_is_load_bearing[SVC_EMS_PIN_SUPERSEDED]` and every
  node of `tests/test_v67_repin.py` (R67-09).
- Kept id: `tests/test_run_service_store_journal.py::test_the_journal_stage_map_is_exactly_the_twenty_refusal_codes`
  (R67-10: name kept, docstring and count to 21; no GONE or NEW).

## Counts

| Group | Files | Research | Measured (moved red of control) | Seconds control / moved |
|-------|-------|----------|---------------------------------|-------------------------|
| G1 | request, authorization, chain, store_journal, applicability_pin, entry_sources, identity, single_use, store_sealed | 52 of 214 | 52 of 205 | 25 / 22 |
| G2 | replay, ledger, duplicate, entry, consumption, terminal | 12 of 119 | 12 of 119 | 41 / 41 |
| G3 | resume, command, retained_seal, retained_entry | 44 of 104 (together with store_sealed) | 42 of 92 | 41 / 69 |
| G4 | tests/test_run_service_crash_matrix.py | 175 of 696 (run id re-pointed) | 581 of 696 | 897 / 971 |
| G5 | tests/test_ems_v2_output_regen.py | 3 of 18 | 3 of 18 | 56 / 33 |
| G4 run id | crash matrix, run id re-pointed | 175 of 696 | 175 of 696 | - / 298 |
| G3 + store_sealed | research's grouping | 44 of 104 | 44 of 104 | - |

DIVERGES_FROM_RESEARCH G1 research 52 of 214 measured 52 of 205
DIVERGES_FROM_RESEARCH resume research 36 measured 39
Plain-plugin crash matrix (the real-tree expectation, no RESEARCH figure): 581 of 696.

## Not measured here

- The new digest values: they follow the checkpoint-2 profile digest and are re-measured by 67-05 with the approved
  digest; the placeholder values above (the `moved=` tails) are not pre-registered values.
- The residual red set after the derived literals are regenerated (RESEARCH section 5.4: not known until the
  producers or ruled hand derivations exist).
- The schema-driven reds after the schema edits (RESEARCH section 6.2 is an inference; schemas were not moved).
