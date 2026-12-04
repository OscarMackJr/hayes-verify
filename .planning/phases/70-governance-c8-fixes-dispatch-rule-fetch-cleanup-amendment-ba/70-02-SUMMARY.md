---
phase: 70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba
plan: 02
subsystem: closing-gate tests (v6.1 / v6.2)
tags: [D70-01, RFIX-02, SC5, re-pin, CLAUDE.md]
requires: [70-01]
provides: "the 8 swap-red CLAUDE.md checks read 1673c996d8 and are green"
affects: [tests/test_v61_closing_gate.py, tests/test_v62_closing_gate.py, tests/test_v61_closing_packet.py]
tech-stack:
  added: []
  patterns: ["in-memory function clone (types.FunctionType) with substituted globals, installed by pytest.MonkeyPatch.context() as patch"]
key-files:
  created: []
  modified: [tests/test_v61_closing_gate.py, tests/test_v62_closing_gate.py, tests/test_v61_closing_packet.py]
decisions:
  - "D70-01 applied as ruled: test-code edit only, CLAUDE.md read at 1673c996d801602c33cd48438fcc0d44299df653"
metrics:
  completed: 2026-12-04
  tasks: 3
  files: 3
---

# Phase 70 Plan 02: D70-01 re-pin of the 8 swap-red CLAUDE.md checks Summary

The 8 tests turned red by the developer's 8091-B CLAUDE.md swap `e1d67fed21` now read CLAUDE.md at the swap's
parent `1673c996d801602c33cd48438fcc0d44299df653` (`CLAUDE_PRE_SWAP_COMMIT`). Three test files were edited. No
R70-03 module and no committed v6.1/v6.2 record changed.

## Commits

| Name | Hash | Files |
|------|------|-------|
| C70-REPIN | `3a1865df5204f14269715c8d1a10b9d240494921` | `M tests/test_v61_closing_gate.py`, `M tests/test_v61_closing_packet.py`, `M tests/test_v62_closing_gate.py` |

## The 8 named nodes (SC5; the only outcomes this plan changes)

- `tests/test_v61_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees`
- `tests/test_v61_closing_gate.py::test_the_claude_md_pin_is_load_bearing`
- `tests/test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees`
- `tests/test_v62_closing_gate.py::test_the_claude_md_pin_is_load_bearing`
- `tests/test_v61_closing_packet.py::test_review_packet_is_the_renderers_output`
- `tests/test_v61_closing_packet.py::test_every_figure_traces_to_its_source`
- `tests/test_v61_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`
- `tests/test_v61_closing_packet.py::test_the_unfixed_review_ids_are_listed_with_their_rulings`

## RED evidence (PLAN_BASE bytes, real pytest output)

- `70-02-red.txt` (`-q --tb=line`, the plan's command): `8 failed in 44.09s`. The import/collection-error grep
  printed `0`. The failures were at the PLAN_BASE line numbers :849, :861 (v61 gate), :888, :907 (v62 gate), and
  :797, :914, :1241, :2700 (packet). `--tb=line` cuts the message lists to `['CLAUDE.md: ... pinned 9477']`.
- `70-02-red-vv.txt` (`-q -vv --tb=short`, all 8): `8 failed in 44.65s`, import-error grep `0`. The packet figure
  failure reads `'sc4_exit: 9626182ab3 is not the blob of CLAUDE.md'`. The other three packet nodes fail on render
  byte inequality.
- `70-02-red-gate-vv.txt` (`-vv --tb=short`, the 4 gate nodes): `4 failed in 0.90s`, import-error grep `0`. Each
  gate node lists the three pre-registered messages:
  - `'CLAUDE.md: the blob at HEAD differs from the blob at 1e84ed5e898910dccc3bcb19511db861d0011ad7'`
  - `'CLAUDE.md: the sha256 at HEAD is not the pinned digest'`
  - `'CLAUDE.md: 8091 bytes at HEAD, pinned 9477'`

## GREEN evidence

| Scratch file | Run | Summary line |
|--------------|-----|--------------|
| `70-02-gate-green.txt` | the 4 gate nodes | `4 passed in 1.25s` |
| `70-02-gate-files.txt` | whole `test_v61_closing_gate.py` + `test_v62_closing_gate.py` (38 + 23 tests) | `61 passed in 148.18s (0:02:28)` |
| `70-02-packet-green.txt` | the 4 packet nodes + `test_the_packet_primitives_are_imported_not_copied` | `5 passed in 60.54s (0:01:00)` |
| `70-02-packet-file.txt` | whole `test_v61_closing_packet.py` (41 tests) | `41 passed in 404.41s (0:06:44)` |
| `70-02-v62-sc1.txt` | `test_v62_closing_packet.py::test_the_v61_modules_differ_from_the_v62_opening_only_as_ruled` | `1 passed in 1.52s` |
| `70-02-lint.txt` | `tests/test_lint_line_length_regression.py` | `8 passed in 9.28s` |

Ruff on each edited file (no `--fix`) printed `All checks passed!`. The `def test_` counts are unchanged (38 / 23 /
41). The `as monkeypatch` count in the packet test is `0`, the same as at PLAN_BASE, and
`setattr(p, "blob_at"` occurs `0` times.

## Load-bearing legs still refuse (now naming the pinned commit)

- v61 planted-commit leg (`OPENING_COMMIT` set to `cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43`):
  `f"CLAUDE.md: the blob at {CLAUDE_PRE_SWAP_COMMIT} differs from the blob at {CLAUDE_PLANTED_COMMIT}"` and
  `f"CLAUDE.md: the sha256 at {CLAUDE_PLANTED_COMMIT} is not the pinned digest"`.
- v62 9476-byte leg: `[f"CLAUDE.md: 9477 bytes at {opening}, pinned 9476", f"CLAUDE.md: 9477 bytes at
  {CLAUDE_PRE_SWAP_COMMIT}, pinned 9476"]`.
- v62 zero-digest leg: `[f"CLAUDE.md: the sha256 at {opening} is not the pinned digest", f"CLAUDE.md: the sha256 at
  {CLAUDE_PRE_SWAP_COMMIT} is not the pinned digest"]`.
- Packet W2 plant: unchanged, `f"sc4_plant: {ident} is not the blob of {p.CLAUDE_PATH} at HEAD"`. The data for
  CLAUDE.md is now read at the pre-swap commit, and the synthetic ident still differs from it.

## Blob ids

| File | Before (PLAN_BASE) | After (C70-REPIN) |
|------|--------------------|-------------------|
| `tests/test_v61_closing_gate.py` | `13c854889f9035fd980d87b679dd4d35c40e1cbe` | `b4f450f569ecfbc97b113df5d53466bb12da8090` |
| `tests/test_v62_closing_gate.py` | `b3195c4e6f04e0beed11767ab26e58e3bcba3737` | `ff6e679c8189b9278e00da1328df558653c335ad` |
| `tests/test_v61_closing_packet.py` | `7d9d84cc4aa83508f84d94988ae6a78c2246f667` | `ff188292f080fd1de4e6cbf1b551670122d3387f` |

The five frozen modules (R70-03), re-read at C70-REPIN with `git rev-parse`:
- `tests/v61_closing_gate.py` `ec4ed8f081e5ab1b7cbbc27ff57247be4eb71b35`
- `tests/v61_closing_packet.py` `3630605e026d82ba9c1225da590a72b4e0fe0232`
- `tests/v62_closing_gate.py` `aee3dde7929aa4ff5710896da89e09b835195153`
- `tests/v62_closing_packet.py` `11b6e6755090cebd9bdea0489884c602aca1d9ba`
- `tests/test_v62_closing_packet.py` `97aced919cbd60ab005e4f8c6aa7113d5d8145db`

`git diff --quiet C70-REPIN^ C70-REPIN -- <five frozen paths>` exits 0, and so does the same diff from e1d67fed21 to
HEAD. Packets: `git diff --quiet e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1 C70-REPIN -- .../51-REVIEW-PACKET.md`
exits 0, and the same for `.../55-REVIEW-PACKET.md`. The dispatch check prints `PLANS 4`, `PROBLEMS 0`.

## D70-01 disclosure

The committed packet's sc4_exit figure reads `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md`. These tests execute
it with HEAD read as the pre-swap commit `1673c996d8`. The packet still describes the pre-swap state it recorded, and
no committed record changes. The same sentence is a code comment at `CLAUDE_PRE_SWAP_COMMIT` and at the `HEAD`
substitution in `fig_value_problems` in `tests/test_v61_closing_packet.py`.

## Porcelain

Before: 266 (PORC0). After C70-REPIN: 266.

## Deviations from Plan

- **RED message evidence (process, no code change).** The plan's RED command (`--tb=line`) truncates the message
  lists, so `70-02-red.txt` does not contain the literal `CLAUDE.md: 8091 bytes at HEAD, pinned 9477` that the
  acceptance criterion asks for. To get real pytest output, the two gate test files were written back to their
  PLAN_BASE bytes from `SCRATCH/70-02-<name>.before.bytes` (`git diff --quiet PLAN_BASE` exited 0). The RED run
  was repeated with `-vv` (`70-02-red-vv.txt`, `70-02-red-gate-vv.txt`), and the edited bytes were then restored
  from `SCRATCH/70-02-<name>.after.bytes`. `pathlib.Path.write_bytes` did all the swaps. No git verb was used.
- **Agent pick (line wrapping).** The constant comment and the disclosure comment are wrapped differently from
  the plan's one-line wording to keep each line at or under 100 columns. The words are the plan's.

## Known Stubs

None.

## Self-Check: PASSED

C70-REPIN `3a1865df52` exists. The three edited files and both packets are present.
