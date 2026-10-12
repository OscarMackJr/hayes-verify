---
phase: 39-address-tech-debt-33-38
plan: 03
requirements: [TD-02]
key-files:
  created: [tests/test_demo3_debt_closure_allowlist.py]
  modified: [tests/suite_shards.json]
---

# Phase 39 Plan 03: Import-closure allowlist for the Phase 38 builders (D39-06) Summary

An allowlist over the whole import closure of the seven Phase 38 builders replaces the denylist as
the evidence for CR38-W3, with ten planted controls and an in-memory load-bearing leg.

## Commits

- 9d6bb935aa682136d75fbaffbad8dab831504cc9 (Task 1): `A tests/test_demo3_debt_closure_allowlist.py`, `M tests/suite_shards.json`
- 4ac74406d7cc51d5ec5f207dbea37e0c5f349bec (Task 2): `M tests/test_demo3_debt_closure_allowlist.py`

## Measured closure per builder (equal to the pre-registration)

| Builder | Files | Tops |
|---|---|---|
| demo3_run_request_builder | 3 | `__future__ ast collections copy hashlib json pathlib re typing` |
| demo3_run_request_draft | 4 | same nine |
| demo3_run_request_endpoints | 1 | `__future__ ast hashlib pathlib typing` |
| demo3_run_request_gate | 20 | the nine plus `argparse dataclasses datetime fnmatch glob itertools jsonschema os referencing subprocess sys yaml` |
| demo3_run_request_imports | 1 | `__future__ ast pathlib typing` |
| demo3_run_request_packet | 21 | same as gate |
| demo3_run_request_ruling_builder | 21 | same as gate |

Third-party union: `jsonschema`, `referencing`, `yaml`. No network-capable top; no dynamic-import
reference in any closure file; function-local import sites exist (gate 1, packet 1, ruling builder 2).

## Planted forms (CR38-W3 gaps)

Gap 1 (dynamic in a sibling): `dynamic_in_sibling`. Gap 2 (unlisted heads): `unlisted_network_head`,
`new_third_party_top`, `hayes_side_module`, `function_local_in_sibling`. Gap 3 (packages):
`package_directory`. Gap 4 (aliasing): `aliased_dynamic_reference`, `aliased_importlib`. Gap 5
(relative level 2+): `relative_level_two`; plus `relative_sibling`. Ten nodes, four more than the
plan's six; the walker also resolves packages and relative levels, and flags a bare reference to a
dynamic-import name, not only a call.

## Verification

- `tests/test_demo3_debt_closure_allowlist.py`: 21 passed (task 2 run, 4.70s).
- Shard partition: 11 passed; manifest figures command prints `True True`; numstat on the manifest `1 0`, no CR byte.
- Line-length node, consumption-record node, credential sweep: 31 passed in 90.75s.
- Import list of the new file: `__future__ ast inspect pathlib pytest sys typing`.
- BASE diff of src, schemas, contracts, docs, .gitignore, pyproject.toml, CLAUDE.md, imports module, 38-SECURITY.md: EXIT=0.

## Limit

The insides of `jsonschema`, `referencing` and `yaml` are not walked (T-39-19, accept).

## Deviations

- `allowlist_problems` was created in Task 1 (the driving test needs it), not Task 2. Task 2 added the helper tree, the planted nodes and the load-bearing leg.
- `ruff format --check` would reformat three spots; format is not the stated contract and was not applied. `ruff check` is clean.
- No stops, denials or forbidden commands attempted.

## Self-Check: PASSED
