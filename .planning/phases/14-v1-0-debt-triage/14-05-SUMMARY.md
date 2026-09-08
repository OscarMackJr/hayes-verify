---
phase: 14-v1-0-debt-triage
plan: 05
subsystem: testing
tags: [pytest, schema-enum-correspondence, derived-constant, totality-assertion, aa4]

# Dependency graph
requires:
  - phase: 14-v1-0-debt-triage
    provides: "14-DEBT-TRIAGE.md's row V1-03 (W2) classification and evidence, from plan 14-01"
provides:
  - "CHECK_NAMES: Final[tuple[str, ...]] constant in src/hayes_verify/aa4_github_app_launcher.py, with the checks list derived from it"
  - "test_the_launcher_emits_check_names_in_order_and_each_is_in_the_schema_enum (tests/test_aa4_github_app_launcher.py) -- Phase 1's forward correspondence gate"
  - "test_every_governed_check_enum_value_is_emitted_by_exactly_one_module (tests/test_aa4_suite_analyser.py) -- the cross-module reverse-direction gate"
affects: [14-06, 14-07]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Derived-not-hand-listed check-name constant, list-comprehension zip(CHECK_NAMES, codes, strict=True) construction -- same discipline as aa4_real_evidence.py's fresh literal and aa4_run_orchestration.py's GATE_NAMES alias, applied to the one module that lacked it"
    - "Three-leg forward-correspondence test (literal-pinned constant / schema-enum subset / runtime emission-order equality), same shape as the Phase 2/3/4 siblings"
    - "Cross-module reverse-direction totality: union of all governed modules' CHECK_NAMES asserted equal (not subset) to the schema's check enum, both set differences plus a disjointness leg plus exact counts plus a synthetic non-vacuity control"

key-files:
  created: []
  modified:
    - src/hayes_verify/aa4_github_app_launcher.py
    - tests/test_aa4_github_app_launcher.py
    - tests/test_aa4_suite_analyser.py

key-decisions:
  - "The reorder RED capture (Task 2) fires leg 1 (the literal-pinned constant), not leg 3 (emission order) -- because Task 1's derivation makes emission read the same monkeypatched CHECK_NAMES attribute the production code itself uses, so reordering the constant reorders the emission self-consistently and leg 3 stays green. Determined empirically, not assumed."
  - "The 'not_a_schema_enum_member' RED capture (Task 2) also fires leg 1 first in the full shipped test function, since any value that differs from the pinned literal breaks leg 1 before leg 2 runs. Leg 2's own predicate (set(CHECK_NAMES) <= set(enum)) was additionally exercised in isolation, outside the shipped function, to prove it independently discriminates -- see RED captures below."
  - "Task 3's per-module CHECK_NAMES union is built from a literal dict (module name -> set), not a comprehension over an existing registry, so the totality assertion cannot inherit blind spots from any pre-existing module-name list"

requirements-completed: [DEBT-02]

duration: ~45min
completed: 2026-09-08
---

# Phase 14 Plan 05: Phase 1's derived CHECK_NAMES and the enum-coverage totality gate Summary

**`aa4_github_app_launcher.py` gains a derived `CHECK_NAMES` constant (output-preserving, sha256-identical envelope before/after), and two new named tests close both halves of V1-03 (W2): Phase 1's own forward correspondence to the schema enum, and the cross-module proof that all four governed modules' `CHECK_NAMES` cover the schema's 18-value check enum exactly, in both directions.**

## Performance

- **Duration:** ~45 min
- **Tasks:** 3
- **Files modified:** 3

## Accomplishments

- `src/hayes_verify/aa4_github_app_launcher.py` now has `CHECK_NAMES: Final[tuple[str, ...]] = ("identity", "scope", "permissions", "credential")`, matching the shape already present in `aa4_real_evidence.py` and `aa4_run_orchestration.py`. The `checks` list in `build_github_app_binding` is derived from it via `zip(CHECK_NAMES, (...codes...), strict=True)` instead of four hand-written `"check": "<literal>"` entries.
- Output preservation proved directly: the same fixture-driven envelope was serialised with sorted keys before and after the edit and compared byte-for-byte (sha256 `588c036d4b6f00b0f5357e05f056f26ac18fb2143a499d3ff1e56dca3f147ff5` on both sides, 1656 bytes both sides).
- `tests/test_aa4_github_app_launcher.py::test_the_launcher_emits_check_names_in_order_and_each_is_in_the_schema_enum` -- the exact test named by V1-03's first half, three legs (literal / schema-subset / emission-order).
- `tests/test_aa4_suite_analyser.py::test_every_governed_check_enum_value_is_emitted_by_exactly_one_module` -- the exact test named by V1-03's second half, closing the direction the audit states was "derived nowhere."
- Four RED captures recorded below, all observed directly in this session, none reconstructed.

## Task Commits

1. **Task 1: Give Phase 1 a CHECK_NAMES constant and derive its checks list from it** - `c35190c1eb` (feat)
2. **Task 2: The forward correspondence gate for Phase 1** - `b06d94cb0b` (test)
3. **Task 3: The reverse direction -- every enum value is emitted by some module** - `dd34d406da` (test)

_No plan-metadata commit issued separately; STATE.md/ROADMAP.md/REQUIREMENTS.md updates land in the closing commit below._

## Files Created/Modified

- `src/hayes_verify/aa4_github_app_launcher.py` - added the `CHECK_NAMES` constant (module constants block) and replaced the four hand-written `checks` entries with a `zip(CHECK_NAMES, codes, strict=True)`-derived list comprehension. No import added.
- `tests/test_aa4_github_app_launcher.py` - added a `module` import alias, a `_governed_schema()` helper (factored out of the existing `_validator()`), and `test_the_launcher_emits_check_names_in_order_and_each_is_in_the_schema_enum`.
- `tests/test_aa4_suite_analyser.py` - added imports for the three modules not already imported (`aa4_github_app_launcher`, `aa4_live_runtime`, `aa4_run_orchestration`), plus `test_every_governed_check_enum_value_is_emitted_by_exactly_one_module`. Wave 4's `_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST` and `test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope` were not touched.

## Output-preservation proof (Task 1)

Command run before the edit and again after, against the identical fixture inputs `_build()` uses in `tests/test_aa4_github_app_launcher.py` (compliant state, credential available, well-formed provenance):

```
./.venv/Scripts/python.exe -c "... build_github_app_binding(...); json.dumps(result, sort_keys=True, indent=2) ..."
```

- Pre-edit: `check names emitted: ['identity', 'scope', 'permissions', 'credential']`, sha256 `588c036d4b6f00b0f5357e05f056f26ac18fb2143a499d3ff1e56dca3f147ff5`
- Post-edit: `check names emitted: ['identity', 'scope', 'permissions', 'credential']`, sha256 `588c036d4b6f00b0f5357e05f056f26ac18fb2143a499d3ff1e56dca3f147ff5` (identical)
- Comparison command: `open(pre,'rb').read() == open(post,'rb').read()` → `byte-identical: True`, `lengths: 1656 1656`
- Both capture files were written outside the repository, in the session scratch directory, and are not part of this commit.

## `git diff --stat` for the production file (Task 1, reviewed by hand)

```
src/hayes_verify/aa4_github_app_launcher.py | 41 ++++++++++++++++-------------
 1 file changed, 22 insertions(+), 19 deletions(-)
```

Confined to two hunks: the new `CHECK_NAMES` constant block (+13 lines, inserted between `MODE` and `APP_ID`), and the `checks` list construction (four literal dict entries replaced by one `zip(..., strict=True)`-driven comprehension). No other line in the file changed. `git diff --quiet -- schemas/` exited `0` throughout all three tasks.

## RED captures -- verbatim, all four, observed directly in this session

**Task 2, capture 1 -- reordered `CHECK_NAMES` (swap `"scope"`/`"permissions"`).**

Monkeypatched `module.CHECK_NAMES` to `("identity", "permissions", "scope", "credential")` in a scratch pytest file (`.pytest-temp/_red_capture_1.py`, deleted before commit) and called the shipped test function directly:

```
    def test_the_launcher_emits_check_names_in_order_and_each_is_in_the_schema_enum():
        ...
        # Leg 1: the constant, spelled as a literal -- not read from the module.
>       assert module.CHECK_NAMES == ("identity", "scope", "permissions", "credential")
E       AssertionError: assert ('identity', ... 'credential') == ('identity', ... 'credential')
E
E         At index 1 diff: 'permissions' != 'scope'
E         Use -v to get more diff

tests\test_aa4_github_app_launcher.py:637: AssertionError
1 failed in 0.26s
```

**Which leg fired and why:** Leg 1 (the literal-pinned constant), not leg 3 (emission order) as a naive prediction might expect. Because Task 1's derivation makes `build_github_app_binding` read `CHECK_NAMES` from the same module attribute the monkeypatch replaced, reordering the constant reorders the emission in lockstep -- the emission leg stays self-consistent and green. Leg 1 is what actually catches a reorder, because it is the one leg whose expected value is an independent literal rather than something re-derived from the (now-monkeypatched) module. This was determined by running it, not assumed in advance, per the plan's own instruction.

**Task 2, capture 2 -- `CHECK_NAMES` widened to include `"not_a_schema_enum_member"`.**

First run, through the full shipped test function (`.pytest-temp/_red_capture_2.py`, deleted before commit): leg 1 fired first, for the same structural reason as capture 1 -- any tuple that differs from the pinned literal breaks leg 1 before leg 2 or leg 3 execute:

```
>       assert module.CHECK_NAMES == ("identity", "scope", "permissions", "credential")
E       AssertionError: assert ('identity', ..._enum_member') == ('identity', ... 'credential')
E
E         At index 3 diff: 'not_a_schema_enum_member' != 'credential'
1 failed in 0.28s
```

To prove leg 2's own predicate (`set(module.CHECK_NAMES) <= set(schema_enum)`) genuinely discriminates rather than being unreachable dead code, it was additionally exercised in isolation (`.pytest-temp/_red_capture_2_isolated.py`, deleted before commit), with leg 1's literal comparison removed from the call path entirely:

```
    def test_temp_red_schema_leg_isolated(monkeypatch):
        ...
>       assert set(module.CHECK_NAMES) <= set(schema_enum)
E       AssertionError: assert {'identity', ...ons', 'scope'} <= {'authorizati...llision', ...}
E
E         Extra items in the left set:
E         'not_a_schema_enum_member'
1 failed in 0.14s
```

Both runs are recorded because the plan text names "the schema leg" as what should fail for this case, and the honest result in the full-function run is that leg 1 fires first (same structural reason as capture 1); the isolated run is what proves leg 2 itself is a real, non-vacuous check rather than dead code shadowed by leg 1.

**Task 3, capture 1 -- forward direction (an enum value no module emits).** `aa4_run_orchestration.CHECK_NAMES` monkeypatched to drop `"record_persistence"`:

```
        unemitted = set(enum) - emitted
>       assert not unemitted, f"enum value(s) emitted by no module: {sorted(unemitted)}"
E       AssertionError: enum value(s) emitted by no module: ['record_persistence']
E       assert not {'record_persistence'}

tests\test_aa4_suite_analyser.py:688: AssertionError
1 failed in 0.16s
```

**Task 3, capture 2 -- reverse direction (an emitted name absent from the enum).** Same module's `CHECK_NAMES` monkeypatched to add `"not_a_schema_enum_member"` on top of its real five names:

```
        unschemad = emitted - set(enum)
>       assert not unschemad, f"emitted name(s) absent from the schema enum: {sorted(unschemad)}"
E       AssertionError: emitted name(s) absent from the schema enum: ['not_a_schema_enum_member']
E       assert not {'not_a_schema_enum_member'}

tests\test_aa4_suite_analyser.py:692: AssertionError
1 failed in 0.20s
```

All six scratch files (`.pytest-temp/_red_capture_1.py`, `_red_capture_2.py`, `_red_capture_2_isolated.py`, `_red_capture_t3_a.py`, `_red_capture_t3_b.py`) were deleted before any commit; `git status --short` confirmed no residual monkeypatch or scratch file survived into the tree at any commit boundary.

## Decisions Made

- The reverse-direction test (Task 3) builds its per-module union from a literal `dict[str, set[str]]` (module name -> `set(module.CHECK_NAMES)`) rather than a comprehension over `analyser.MODULE_REASON_PREFIXES` or any other pre-existing registry, so a bug or narrowing in that registry cannot silently narrow this test's population too.
- Disjointness (no check name claimed by two modules) is asserted as an explicit fourth leg in Task 3, beyond what the plan's <behavior> block strictly required by name, because the exact-count assertion (18 = 4+4+5+5) only proves the arithmetic works out, not that no name is double-counted by coincidence; the disjointness leg closes that gap directly.
- `test_the_launcher_emits_check_names_in_order_and_each_is_in_the_schema_enum`'s leg order (literal, then schema-subset, then emission) follows the plan's own numbering; the RED-capture investigation above documents that this ordering means leg 1 is the practical discriminator for most CHECK_NAMES tampering, with leg 2's independent value proven separately by isolation rather than by reordering the shipped assertions (reordering them was rejected -- it would not match either sibling test file's own leg order and would not change what the shipped test verifies).

## Deviations from Plan

None - plan executed exactly as written. Both plan-anticipated ambiguities (Task 2's "determine which leg fires" instruction, and the schema-leg capture's actual behaviour in the full function) were investigated empirically as instructed rather than assumed, and both outcomes are recorded above rather than smoothed over.

## Issues Encountered

None.

## User Setup Required

None - no external service configuration required.

## Verification (plan-level)

- `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_github_app_launcher.py tests/test_aa4_launcher_purity.py tests/test_aa4_suite_analyser.py tests/test_aa4_run_orchestration.py tests/test_aa4_real_evidence.py --basetemp=.pytest-temp` -> `210 passed in 21.66s`
- `./.venv/Scripts/python.exe -m ruff check --no-cache src/hayes_verify/aa4_github_app_launcher.py tests/test_aa4_github_app_launcher.py tests/test_aa4_suite_analyser.py` -> `All checks passed!`
- `git diff --quiet -- schemas/; echo "schemas-unchanged-exit=$?"` -> `schemas-unchanged-exit=0`
- `git diff --stat -- src/hayes_verify/aa4_github_app_launcher.py` -> reviewed by hand above, confined to the constant block and the `checks` construction
- `git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md; echo "audit-unchanged-exit=$?"` -> `audit-unchanged-exit=0`
- Worktree-baseline command (`14-01-PLAN.md` Task 2's own) -> `untracked: 250 >=245: True`, `wave2d_modified_tracked: 7 ==7: True` -- the same seven pre-existing Wave 2D files as the plan's stated baseline, none of them touched
- The Wave 2 governance gate for this phase (`tests/test_governance_coverage_phase_fourteen_checkpoint.py`) re-run after this plan's edits -> `3 passed in 0.08s`, undisturbed
- No full-suite run was taken in this plan, per its own `<verification>` section and the standing budget note (1307 passed / 0 failed / 214.42s at HEAD, cited unchanged and not re-measured here)

## Next Phase Readiness

Both halves of V1-03 (W2) are now discharged by two named, RED-observed, non-circular tests:
`tests/test_aa4_github_app_launcher.py::test_the_launcher_emits_check_names_in_order_and_each_is_in_the_schema_enum`
(forward, Phase 1's own correspondence) and
`tests/test_aa4_suite_analyser.py::test_every_governed_check_enum_value_is_emitted_by_exactly_one_module`
(reverse, cross-module totality). Plan 14-07's closing record can cite both test names against row V1-03. This was the phase's only planned production edit; `src/` returns to being touched by no further plan in this phase unless a future wave finds new cause.

---
*Phase: 14-v1-0-debt-triage*
*Completed: 2026-09-08*

## Self-Check: PASSED

- FOUND: `src/hayes_verify/aa4_github_app_launcher.py`
- FOUND: `tests/test_aa4_github_app_launcher.py`
- FOUND: `tests/test_aa4_suite_analyser.py`
- FOUND: `.planning/phases/14-v1-0-debt-triage/14-05-SUMMARY.md`
- FOUND: commit `c35190c1eb`
- FOUND: commit `b06d94cb0b`
- FOUND: commit `dd34d406da`
