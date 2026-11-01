---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
plan: 01
subsystem: run-service
tags: [manifest, retained_set_sha256, drift-bindings, schema, D45-04]
requires: []
provides:
  - "the thirteenth manifest field retained_set_sha256 (null or 64-hex) in chain, store, recovery and schema"
  - "DRIFT_BINDINGS with eleven bindings, RETAINED_SET_SHA256 last"
affects: [45-02, 45-03]
key-files:
  modified:
    - src/hayes_verify/run_service_chain.py
    - src/hayes_verify/run_service_store.py
    - src/hayes_verify/run_service_recovery.py
    - schemas/run_service_manifest.schema.json
    - docs/run_service/TERMINAL_RECORD_GOLDEN.json
    - tests/suite_estimates.json
requirements-completed: [LIVE-03]
duration: about 1 h
completed: 2026-11-01
---

# Phase 45 Plan 01: retained_set_sha256 as the thirteenth manifest field Summary

The run manifest now has thirteen fields: `retained_set_sha256` is always present, null for a
fixture-only run and 64 lowercase hex for a retained replay, enforced by one predicate
(`chain._retained_binding_ok`), the closed schema and an eleventh resume drift binding; every pin
it forced moved by a value map captured from HEAD's own published bytes before any edit.

## Facts

- N0 (full `git status --porcelain | wc -l`) = 268 at start and after every commit.
- Task 1 made no repository change. Capture: 861 passed in 342.28s (0:05:42) over ten files, with
  `_publish_exclusive` wrapped by a scratch plugin (217 distinct published digests captured).
- Task 2 and Task 3 src/test commit: `4953400204`
  `feat(45-01): retained_set_sha256 as the thirteenth manifest field, null for fixture-only runs (D45-04)`
  (18 files, listed by `git show --name-status`).
- Estimates commit: `1a5fc45041`
  `test(45-01): refresh estimates for the files the thirteenth field touched` (only
  `M tests/suite_estimates.json`).
- Pre-registered pairs confirmed from HEAD capture: 570ccc19... -> 33d553fe... (1482 -> 1513 bytes),
  f92ab076... -> 991ca255... (9862 -> 9862), beb795d1... -> f84d5f47... (342 -> 342).
  The golden's sha256 after substitution is
  `991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb` as required.
- `git grep -c 570ccc...` over tests and docs lists only `tests/test_run_service_consumption.py`
  (unedited input constant).
- Per-file `git diff --numstat` for the substitution files was equal added/removed
  (crash_matrix 48/48 = the 48 literals in the replaced log; command 2/2; ledger 3/3;
  replay 2/2; sealed 2/2; others 1/1; golden 1/1).
- Test-site numstat: chain 68 added / 1 removed (P3 only); recovery 41 added / 2 removed (P5 only);
  store_records 24 added / 0 removed.
- `MANIFEST_FIELDS` 13, `DRIFT_BINDINGS` 11, last `retained_set_sha256`.

## Task commits and verification

| Step | Result |
|------|--------|
| Tasks 2 verify (chain, recovery, store_records) | 53 passed in 13.78s |
| S9 sweep node `test_no_test_writes_the_real_consumption_record` | 1 passed in 19.59s |
| Every `tests/test_run_service_*.py`, one process, after the src commit | 1238 passed in 405.35s (0:06:45) |
| `tests/test_lint_line_length_regression.py` | 8 passed in 2.93s |
| ruff on the 13 test files and 3 src files edited | All checks passed |
| `git diff --quiet -- pyproject.toml contracts .gitignore` | EXIT=0 |

Single-file summary lines (also in `tests/suite_estimates.json`):

- `tests/test_run_service_chain.py | 20 passed in 0.32s`
- `tests/test_run_service_recovery.py | 13 passed in 0.19s`
- `tests/test_run_service_store_records.py | 20 passed in 12.46s`
- `tests/test_run_service_store_sealed.py | 10 passed in 0.84s`
- `tests/test_run_service_identity.py | 5 passed in 1.63s`
- `tests/test_run_service_ledger.py | 21 passed in 2.27s`
- `tests/test_run_service_replay.py | 14 passed in 9.53s`
- `tests/test_run_service_terminal.py | 14 passed in 0.83s`
- `tests/test_run_service_command.py | 17 passed in 5.18s`
- `tests/test_run_service_crash_matrix.py | 687 passed in 264.25s (0:04:24)`
- `tests/test_run_service_duplicate.py | 13 passed in 13.23s`
- `tests/test_run_service_entry.py | 40 passed in 19.58s`
- `tests/test_run_service_resume.py | 40 passed in 13.30s`

New tests (all pass): `test_the_manifest_binds_a_retained_set_digest_or_null`,
`test_retained_binding_ok_is_load_bearing` (chain),
`test_the_retained_set_binding_drifts_last`,
`test_the_retained_set_drift_binding_is_load_bearing` (recovery),
`test_submit_binds_the_retained_set_digest` (store records). The two load-bearing tests disarm in
memory on a second `pytest.MonkeyPatch()` (refused -> disarmed -> restored in `finally`).

## Deviations from Plan

- The src change was written before the new tests (the plan's Task 2 is `tdd="true"`, but its
  load-bearing tests show refused/disarmed/restored in one test, which is the RED evidence the
  plan names; no ImportError RED was used).
- `submit_request` also validates `retained_set_sha256` up front (before the refusal branch), so a
  malformed value raises ValueError before anything is written even for a refused request.
- Schema `required` has the new key appended last (the plan's instruction), so the list is no
  longer fully sorted.
- No auto-fix deviations; no S15 stop; no map divergence.

## Corpus disclosure (R45-03)

This plan does not read `tests/fixtures/demo1b/transport/recorded_responses.json`. Should it be
named later: it is a Phase 30 synthetic corpus (its own `$comment`: authored for fixture use only,
never a live capture), and the origin label `RETAINED_GITHUB_RESPONSE` means "retained through the
transport fetch seam", never "obtained from GitHub".

## Known Stubs

None. The field is null everywhere in this plan; plan 45-03 binds a non-null value.

## `$SP/p45-01-map.txt` (verbatim)

```
UNMAPPED 09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5 tests/test_run_service_command.py
UNMAPPED 275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60 tests/test_run_service_command.py
UNMAPPED 6e3d57ce7f6ccaacfcf50bd423f7fa29d881a94baa903043c15590ad2ec0ab00 tests/test_run_service_command.py
UNMAPPED 91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6 tests/test_run_service_command.py
UNMAPPED 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 tests/test_run_service_command.py
UNMAPPED b18c3250c5ed63e061e198d4914c62478d94b2f667302e2227e99bf5f1ca54e9 tests/test_run_service_command.py
MAP f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb tests/test_run_service_command.py:2
UNMAPPED fcb175a1c9e87907a49c97724a352f006f5e59ef447807f6ada08ccd6dd56fa3 tests/test_run_service_command.py
UNMAPPED 0000000000000000000000000000000000000000000000000000000000000000 tests/test_run_service_crash_matrix.py
MAP 053498a10e9ba451e406bc164e34d0940c59cda2dbf57c7b41b8e12b46d9cba3 8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12 tests/test_run_service_crash_matrix.py:7
MAP 2e12082ce1ef29df896650d9b9abc6daac380b14ec9233079d859e05a62ca7a1 127afc8e989436a321b221656ab4c06fb86d3a96238a357d55c8591715da2973 tests/test_run_service_crash_matrix.py:1
MAP 3182437ac94f04458e9ae5752269ede24d9b5a8831d6ee9d0c5a8f1c4d6da25e 3648a05a30c75e34b92812bf2f75b3c847abd86440831b81ba6ba6fd17991633 tests/test_run_service_crash_matrix.py:1
MAP 33af3c5b13d39fd770f91ed3eeed4f2ff595115c0e7063839f36eca027e9f370 cd9b44b868696c6b14021aaba3f3d87e3efbba58237229b44d3b0e0de9e505df tests/test_run_service_crash_matrix.py:4
MAP 41df4895ad06cdc6c66081b18841b87a00ce86aed95f645ce4347e9999a10256 7d19b6e82a2a92190aaed61d238e99aa6e73f1494098081b6133a47a895c4540 tests/test_run_service_crash_matrix.py:1
MAP 432a9cb421f987027c71fa8fe1e6d137f9531a20ad75d0c8212582239e4fdb8c df220a9b2612c93f453b67a667886f5f7aa13e736e577b42ded97c79aa854d9b tests/test_run_service_crash_matrix.py:1
MAP 49b53e16f1aedc035657a9f6966222df000da95718665b3014db84f669e5625f 30a51e6d8aed18ab66ce138bc035d94976fbb382eb15e714ca34488723dffe5d tests/test_run_service_crash_matrix.py:4
MAP 4bb62ed1d22a75add2132debfda75612207468f57e72be38071ba8e53e7bc0cf bd423dc1aa760acd00fdd3f0bb9da5b80fc603b1c91a9493b6e1795214c2d26e tests/test_run_service_crash_matrix.py:2
MAP 61cb8a7edce29b4c38a49b735e323fbc7a58f9136a3b09edfd89486943243ce6 a0a8c3eb5e712e5c83781f2bffcd8d58de1e3cbe238e726af8ae72b52beae806 tests/test_run_service_crash_matrix.py:1
MAP 62fcc174a543715ef773f57909e8d1e7790c4a1a5f1cd13c847f7cc12f678195 fd5ab53881487f30589d426c7e8affdfd1a0b371dcae608f0f605d30dcb79b1d tests/test_run_service_crash_matrix.py:4
MAP 6b2d7c49c223f55aab7c0a690367903f0ad2fcd86d6f66f1ac0bf1710563e6ff f25407756bbe87b8d863927bfa51582b80ea180b02a87c4690ecdd4150b7ac26 tests/test_run_service_crash_matrix.py:3
MAP 88b8302fae4963f8b0c95c063c2d284742c91606159f3f1b58cc018a135bc3f8 1f660d6a705c0b3ed69b4fba38b5e5b2270057fae7be01d216688d9e990c40d2 tests/test_run_service_crash_matrix.py:1
MAP 9213cccad681f212a662ac64bfbb3ce7ea5b234d759bd800d8653e4c677ec319 58e289fa9478f84a2463457a8a5d2f6c5aef91ba711f6265d02cc21947f06b97 tests/test_run_service_crash_matrix.py:1
UNMAPPED 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 tests/test_run_service_crash_matrix.py
MAP b7be6df0d8f4c5ab5d6294babd4d31e4fdc5d9ab83bfabcb1339ab042b0b3d21 106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516 tests/test_run_service_crash_matrix.py:5
MAP b9acca0f650a588165ae8aa450d4ce19e3fdc891ca9b7f3a369f0120b5d493cc df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe tests/test_run_service_crash_matrix.py:5
MAP bde85b1d6e4b2025f29cccd680074c6789367cdeb15fa0204aa2fd7aea82f4b9 383bf22fed659d90899b01622657af22f0402900c40eaf18688ee8333e109567 tests/test_run_service_crash_matrix.py:2
MAP d9d7a6f9f8597fa275b03e5854ea2b2daa936bdd6b03f4cab3a785b307408ca6 415c3394bc5e4bb547e0b50cff2c77c611df325488a6a0120443a7827dd3c475 tests/test_run_service_crash_matrix.py:1
MAP ec1daeeec738e4af914bebc807e477ab4ed38bfc5c516fe66e91f6a1a4d377d8 564eac20e4eb66cef66cf9415d283971b45cc0cba7780abe310f0ff4d2096d2c tests/test_run_service_crash_matrix.py:2
MAP f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb tests/test_run_service_crash_matrix.py:2
UNMAPPED fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 tests/test_run_service_crash_matrix.py
UNMAPPED 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 tests/test_run_service_duplicate.py
MAP f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb tests/test_run_service_duplicate.py:1
UNMAPPED 09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5 tests/test_run_service_entry.py
UNMAPPED 17f6aa3bfce6bc6dd5fb420acb3af33d8c27a3ebe37fad6436058372394b2829 tests/test_run_service_entry.py
MAP f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb tests/test_run_service_entry.py:1
UNMAPPED 00112233445566778899aabbccddeeff00112233445566778899aabbccddeeff tests/test_run_service_identity.py
MAP 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 tests/test_run_service_identity.py:1
UNMAPPED fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 tests/test_run_service_identity.py
MAP 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 tests/test_run_service_ledger.py:1
MAP beb795d130af5b62ae9914ef2c07acfb03afa7eacce7426f5c8078dcdb2fa9d6 f84d5f476793257f39ba7a1f2dc75999136916d881f902a37f324cf345dc55c0 tests/test_run_service_ledger.py:1
MAP f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb tests/test_run_service_ledger.py:1
UNMAPPED fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 tests/test_run_service_ledger.py
UNMAPPED 09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5 tests/test_run_service_replay.py
MAP 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 tests/test_run_service_replay.py:1
UNMAPPED 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 tests/test_run_service_replay.py
MAP f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb tests/test_run_service_replay.py:1
UNMAPPED fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 tests/test_run_service_replay.py
UNMAPPED 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 tests/test_run_service_resume.py
MAP f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb tests/test_run_service_resume.py:1
UNMAPPED fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 tests/test_run_service_resume.py
UNMAPPED 37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31 tests/test_run_service_store_sealed.py
MAP 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 tests/test_run_service_store_sealed.py:1
UNMAPPED e57ba703c7015c6cb88681d2a0a4ad3f25d0919b7a33a8d1f98678ab0b76921f tests/test_run_service_store_sealed.py
UNMAPPED 37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31 tests/test_run_service_terminal.py
UNMAPPED 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 tests/test_run_service_terminal.py
MAP f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb tests/test_run_service_terminal.py:1
MAP 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 tests/test_run_service_consumption.py:1
MAP beb795d130af5b62ae9914ef2c07acfb03afa7eacce7426f5c8078dcdb2fa9d6 f84d5f476793257f39ba7a1f2dc75999136916d881f902a37f324cf345dc55c0 tests/test_run_service_consumption.py:1
UNMAPPED fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 tests/test_run_service_consumption.py
MAP 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 docs/run_service/TERMINAL_RECORD_GOLDEN.json:1
UNMAPPED 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 docs/run_service/TERMINAL_RECORD_GOLDEN.json
UNMAPPED fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09 docs/run_service/TERMINAL_RECORD_GOLDEN.json
TOTAL_CAPTURED_KEYS 217
PAIR 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57 (1482, 1513)
PAIR beb795d130af5b62ae9914ef2c07acfb03afa7eacce7426f5c8078dcdb2fa9d6 f84d5f476793257f39ba7a1f2dc75999136916d881f902a37f324cf345dc55c0 (342, 342)
PAIR f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb (9862, 9862)
```

## `$SP/p45-01-replaced.txt` (verbatim)

```
docs/run_service/TERMINAL_RECORD_GOLDEN.json 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 1
tests/test_run_service_store_sealed.py 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 1
tests/test_run_service_store_sealed.py 1482->1513 1
tests/test_run_service_identity.py 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 1
tests/test_run_service_ledger.py 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 1
tests/test_run_service_ledger.py beb795d130af5b62ae9914ef2c07acfb03afa7eacce7426f5c8078dcdb2fa9d6 1
tests/test_run_service_ledger.py f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 1
tests/test_run_service_replay.py 570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687 1
tests/test_run_service_replay.py f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 1
tests/test_run_service_terminal.py f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 1
tests/test_run_service_command.py f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 2
tests/test_run_service_crash_matrix.py 053498a10e9ba451e406bc164e34d0940c59cda2dbf57c7b41b8e12b46d9cba3 7
tests/test_run_service_crash_matrix.py 2e12082ce1ef29df896650d9b9abc6daac380b14ec9233079d859e05a62ca7a1 1
tests/test_run_service_crash_matrix.py 3182437ac94f04458e9ae5752269ede24d9b5a8831d6ee9d0c5a8f1c4d6da25e 1
tests/test_run_service_crash_matrix.py 33af3c5b13d39fd770f91ed3eeed4f2ff595115c0e7063839f36eca027e9f370 4
tests/test_run_service_crash_matrix.py 41df4895ad06cdc6c66081b18841b87a00ce86aed95f645ce4347e9999a10256 1
tests/test_run_service_crash_matrix.py 432a9cb421f987027c71fa8fe1e6d137f9531a20ad75d0c8212582239e4fdb8c 1
tests/test_run_service_crash_matrix.py 49b53e16f1aedc035657a9f6966222df000da95718665b3014db84f669e5625f 4
tests/test_run_service_crash_matrix.py 4bb62ed1d22a75add2132debfda75612207468f57e72be38071ba8e53e7bc0cf 2
tests/test_run_service_crash_matrix.py 61cb8a7edce29b4c38a49b735e323fbc7a58f9136a3b09edfd89486943243ce6 1
tests/test_run_service_crash_matrix.py 62fcc174a543715ef773f57909e8d1e7790c4a1a5f1cd13c847f7cc12f678195 4
tests/test_run_service_crash_matrix.py 6b2d7c49c223f55aab7c0a690367903f0ad2fcd86d6f66f1ac0bf1710563e6ff 3
tests/test_run_service_crash_matrix.py 88b8302fae4963f8b0c95c063c2d284742c91606159f3f1b58cc018a135bc3f8 1
tests/test_run_service_crash_matrix.py 9213cccad681f212a662ac64bfbb3ce7ea5b234d759bd800d8653e4c677ec319 1
tests/test_run_service_crash_matrix.py b7be6df0d8f4c5ab5d6294babd4d31e4fdc5d9ab83bfabcb1339ab042b0b3d21 5
tests/test_run_service_crash_matrix.py b9acca0f650a588165ae8aa450d4ce19e3fdc891ca9b7f3a369f0120b5d493cc 5
tests/test_run_service_crash_matrix.py bde85b1d6e4b2025f29cccd680074c6789367cdeb15fa0204aa2fd7aea82f4b9 2
tests/test_run_service_crash_matrix.py d9d7a6f9f8597fa275b03e5854ea2b2daa936bdd6b03f4cab3a785b307408ca6 1
tests/test_run_service_crash_matrix.py ec1daeeec738e4af914bebc807e477ab4ed38bfc5c516fe66e91f6a1a4d377d8 2
tests/test_run_service_crash_matrix.py f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 2
tests/test_run_service_duplicate.py f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 1
tests/test_run_service_entry.py f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 1
tests/test_run_service_resume.py f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874 1
```

## Self-Check: PASSED

Commits `4953400204` and `1a5fc45041` exist; porcelain count 268 after each.
