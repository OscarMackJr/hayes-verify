# Phase 67 -- files left unchanged (R67-08)

Written by plan 67-05, Task 3. PLAN_BASE = `e02f8faa8d1616d067b4b0473095ef56eed930fc` (C67-R2, HEAD when 67-05
started). Each sha256 below is `git show "$PLAN_BASE:<path>" | sha256sum` over the committed blob bytes, with the
blob size from `git cat-file -s`, so a later check can prove each file unchanged. The reasons are agent-prepared
wording; the ruling is R67-08.

**Ruling.** R67-08, recorded in `67-PLAN-RULINGS.md` § R67-08, copied verbatim:

**Question (verbatim):** "OQ7 — Per-file dispositions that D67-08 leaves open. Which of these stay unchanged, with the reason recorded? Measured: the 3 phase26 demo1a goldens are blob-pinned by DEMO_1A_CERTIFICATION.json. scripts/preflight.ps1 cannot be written and stays true under the new-file option. Leaving docs/demo3/PER_CONTROL_DESIGN_RECORD.json and W01 bindings.ems_pin unchanged keeps W01 byte-identical. Selected items stay unchanged; unselected items get regenerated or edited under a ruling."

**Options offered, in order:** `3 phase26 goldens`; `scripts/preflight.ps1`; `demo3 design record + W01 ems_pin`.

**Selected (verbatim):** "3 phase26 goldens, scripts/preflight.ps1, demo3 design record + W01 ems_pin"

All three items were selected, so all three stay unchanged. No item was left unselected, and none is regenerated
or edited in Phase 67.

## tests/fixtures/demo1a/golden/phase26-*/package.json

Stays unchanged. Reason (agent-prepared wording; the ruling is R67-08): these goldens are blob- and
canonical-sha-pinned by the never-edited `docs/demo1a/DEMO_1A_CERTIFICATION.json`, and they are produced by
byte-pinned DEMO-1A code at 62a8955. They are DEMO-1A history (67-RESEARCH.md § 2.3, C3). They carry 62a8955 and
`347364b8...`, and under either checkpoint-1 option they must not change.

| Path | Bytes at PLAN_BASE | sha256 at PLAN_BASE |
|------|--------------------|---------------------|
| `tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json` | 40536 | `b31a0b1b68f2c739c5c8bd0f292f2419049e19e79407906ba733172bc44cbc20` |
| `tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json` | 39428 | `1793448e9ed4509191e41571d93fffc432b1e0b344a4d4e1a0f9116e4fc97aa8` |
| `tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json` | 12001 | `eda601d4edfaab9ada1833bacb26f88a99ad82f58c41e38cbec4f9412cbb6ba8` |

The pinning record itself, also unchanged: `docs/demo1a/DEMO_1A_CERTIFICATION.json`, 28204 bytes, sha256
`6f81d976daa5d002c380704a69d3de47583c0a71e3cfb58dd607a9872ef302e7` at PLAN_BASE.

## scripts/preflight.ps1

Stays unchanged. Reason (agent-prepared wording; the ruling is R67-08): `scripts/` is never written. The script
measures the DEMO-1A profile (`EmsPin`, `ProfilePath`, `ProfileSha256 = '347364b8...'`, `ProfileBytes = 8107`;
67-RESEARCH.md § 2.3, C2). Checkpoint 1 selected the new-file option: C67-R1
`d3d1d04f9a26791035933cd97188b5481006edef`, `67-CHECKPOINT-1-FILE-CHOICE.md`, **Selected (verbatim):**
"New profile file (Recommended)". Under that selection the 2.0.3 profile is the new file
`docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json`, and the DEMO-1A profile stays 8107 bytes with sha256
`347364b8...`, so what the script measures stays true. Under "edit existing" this reason would not hold; that is the
R67-02 path, and it was not selected.

| Path | Bytes at PLAN_BASE | sha256 at PLAN_BASE |
|------|--------------------|---------------------|
| `scripts/preflight.ps1` | 11936 | `c01ec08de843611c046a58c203b82c886dd2ded8e0f511b82d0d2c9990ad7a0d` |

The profile it measures, at PLAN_BASE: `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, 8107 bytes,
sha256 `347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74`. That equals the script's pinned
`ProfileSha256` and `ProfileBytes`.

## docs/demo3/PER_CONTROL_DESIGN_RECORD.json and W01 bindings.ems_pin

Stays unchanged. Reason (agent-prepared wording; the ruling is R67-08): the design record and W01
`bindings.ems_pin` are sha-pinned by the demo3 gates and by W01's own bindings. The design record feeds W01
`bindings.ems_pin` through byte-pinned `demo3_fixture_run.py`. Leaving both keeps W01 byte-identical, at
`500a8e73d6b0...` and 28818 bytes (67-RESEARCH.md § 5.2). 67-PREREG.md and 67-PREREG-2.md both measured W01
UNCHANGED under the moved constants. Moving W01's pin to 2.0.3 is a separate, larger change (§ 2.3, C4).

| Path | Bytes at PLAN_BASE | sha256 at PLAN_BASE |
|------|--------------------|---------------------|
| `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` | 38881 | `275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60` |
| `docs/ems_v2/ems_v2_run_service_package_golden.json` (W01) | 28818 | `500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704` |

W01 `bindings.ems_pin` at PLAN_BASE: `"62a8955dc28d9458cd1167fad314926e057c31fc"`.
