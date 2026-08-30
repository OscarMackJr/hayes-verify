"""D5-15's committed structural-map generator.

**What this module produces.** `build_structural_map()` returns a plain dict holding exactly four
things that do **not** drift with unrelated (Wave 2D) work: the 75-code reason-code-to-covering-test
correspondence (or the literal `"UNCOVERED"`), the per-module code counts derived from
`module_owned_reason_codes` rather than written down, D5-12's credential-sweep exclusion set with a
reason for each entry read from `tests/test_aa4_suite_credential_sweep.py`'s own pinned tuple rather
than restated here, and the two derived AA4 file surfaces (the D5-07 lint glob's surface and D5-02's
coverage-analyser test surface), each a sorted list of repo-relative POSIX paths.

**What must never appear here (D5-15), stated as a hard rule, not a style preference.** No suite
pass count, no `ruff --version` string, no blocked-run result, no `git status` count, no total
scanned-path count, no timestamp, no duration. Every one of those is volatile: it changes with an
unrelated Wave 2D commit, a ruff upgrade, or the wall clock, and if it lived in this file it would
break `test_structural_map_matches_the_golden_byte_for_byte` for a reason that has nothing to do with
Phase 5. Those numbers belong in the plan SUMMARYs instead. `VOLATILE_KEY_MARKERS` and
`contains_volatile_measurement` below are the executable form of this rule --
`tests/test_aa4_suite_structural_map.py::test_the_map_contains_no_volatile_measurement` asserts the
committed map never carries a key matching one of these markers, with a synthetic-offender control
proving the predicate can actually fire.

**Determinism is a hard constraint on every field.** `analyse_coverage()`, `module_owned_reason_codes`,
`_derive_aa4_lint_surface`, and `derive_test_surface` are all pure static-analysis reads of the tree;
none consults the clock, the environment, or any prior run's output. `serialize_structural_map` fixes
the exact bytes with one serializer (`json.dumps(..., indent=2, sort_keys=True, ensure_ascii=False)`
plus a trailing newline) so two fresh builds in the same session are byte-identical. If a future
golden-comparison failure appears, the correct response is to find which field stopped being purely
derived from the tree -- never to relax the comparison to a structural one (the same discipline
`tests/test_aa4_run_orchestration.py:474-505`'s docstring states for D4-03's golden record).

**`GOLDEN_PATH` collision check (D5-16), confirmed rather than assumed.** `tests/fixtures/aa4_suite/`
matches neither Phase 4 fixture-directory prefix (`tests/fixtures/aa4_run_orchestration/`,
`tests/fixtures/aa4_runs/`), and `aa4_suite_governance_map.json` contains none of the eleven
prior-phase name markers (`aa4_ctrl039`, `aa4_live_runtime`, `aa4_git_object_provider`,
`aa4_governed_result`, `aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`,
`aa4_one_run_authorization`, `aa4_run_orchestration`, `aa4_run_record_sink`, `aa4_sealed_run_record`).
`tests/test_aa4_suite_structural_map.py`'s acceptance criteria re-run the two prior-phase
file-surface gates that would catch a collision, rather than trusting this confirmation alone.

**The generation command (named, per `CLAUDE.md`):**

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import aa4_suite_structural_map as m; m.GOLDEN_PATH.write_text(m.serialize_structural_map(m.build_structural_map()), encoding='utf-8')"
```

Import only the standard library, `aa4_suite_coverage_analyser` (this phase's own analyser, plan
05-02), and the two Phase-5-owned test modules whose private constants/helpers it reuses rather than
duplicates (`test_aa4_suite_credential_sweep`'s pinned exclusion tuple, `test_aa4_suite_lint`'s
derived lint-surface function). No `pytest` import -- this is a support module consumed by
`tests/test_aa4_suite_structural_map.py`, not a test module itself.
"""

from __future__ import annotations

import json
from pathlib import Path

from aa4_suite_coverage_analyser import (
    MODULE_REASON_PREFIXES,
    analyse_coverage,
    derive_test_surface,
    module_owned_reason_codes,
)
from test_aa4_suite_credential_sweep import _PINNED_EXCLUDED_FILES
from test_aa4_suite_lint import _derive_aa4_lint_surface

REPO_ROOT = Path(__file__).resolve().parents[1]
GOLDEN_PATH = REPO_ROOT / "tests" / "fixtures" / "aa4_suite" / "aa4_suite_governance_map.json"

# D5-15's volatile-measurement rule, made executable. Any key anywhere in the structural map whose
# name contains one of these markers is an unrelated-commit landmine waiting to break the golden
# byte comparison, and must never enter the map.
VOLATILE_KEY_MARKERS: tuple[str, ...] = (
    "passed",
    "pass_count",
    "failed",
    "ruff_version",
    "tool_version",
    "timestamp",
    "duration",
    "blocked_run",
    "scanned_path_count",
    "suite_count",
)


def contains_volatile_measurement(value: object) -> bool:
    """True when any dict key anywhere inside `value` contains one of `VOLATILE_KEY_MARKERS`.
    Recurses through nested dicts, lists, and tuples so a volatile key buried under a derived
    sub-structure is still caught."""
    if isinstance(value, dict):
        for key, sub_value in value.items():
            if isinstance(key, str) and any(marker in key for marker in VOLATILE_KEY_MARKERS):
                return True
            if contains_volatile_measurement(sub_value):
                return True
        return False
    if isinstance(value, (list, tuple)):
        return any(contains_volatile_measurement(item) for item in value)
    return False


def _credential_sweep_exclusion_reasons() -> dict[str, str]:
    """D5-12's exclusion set, read directly from `test_aa4_suite_credential_sweep._PINNED_EXCLUDED_
    FILES` -- never restated as a second literal tuple here. Each entry's reason is derived from its
    own path shape (a prior-phase test file, a committed governance record, or this phase's own
    planning document), never a hand-written per-file sentence, so the reason cannot silently drift
    from the entry it describes."""
    reasons: dict[str, str] = {}
    for entry in _PINNED_EXCLUDED_FILES:
        if entry.startswith("tests/"):
            reasons[entry] = (
                "prior-phase gate test file: carries the known synthetic PEM control as its own "
                "non-vacuity proof"
            )
        elif entry.endswith("SUMMARY.md"):
            reasons[entry] = "committed governance record: quotes the known synthetic PEM control"
        else:
            reasons[entry] = (
                "this phase's own planning document: quotes the known synthetic PEM control while "
                "documenting this very sweep"
            )
    return reasons


def build_structural_map() -> dict[str, object]:
    """Assemble the four non-volatile sections. Every value is derived fresh from the tree; nothing
    is trusted from a prior run or hand-copied from a plan or SUMMARY."""
    report = analyse_coverage()
    owning_codes: set[str] = set()
    for module_name in MODULE_REASON_PREFIXES:
        owning_codes |= module_owned_reason_codes(module_name)

    reason_codes: dict[str, str] = {
        code: report.covered.get(code, "UNCOVERED") for code in sorted(owning_codes)
    }
    module_code_counts: dict[str, int] = {
        module_name: len(module_owned_reason_codes(module_name))
        for module_name in MODULE_REASON_PREFIXES
    }
    coverage_test_surface = sorted(
        path.resolve().relative_to(REPO_ROOT).as_posix() for path in derive_test_surface()
    )

    return {
        "reason_codes": reason_codes,
        "module_code_counts": module_code_counts,
        "credential_sweep_exclusions": _credential_sweep_exclusion_reasons(),
        "file_surfaces": {
            "lint_surface": sorted(_derive_aa4_lint_surface()),
            "coverage_test_surface": coverage_test_surface,
        },
    }


def serialize_structural_map(mapping: dict[str, object]) -> str:
    """The one fixed serializer every comparison in this phase uses. `sort_keys=True` makes byte
    ordering independent of any dict's insertion order; the trailing newline matches
    `tests/test_aa4_run_orchestration.py`'s golden-fixture convention."""
    return json.dumps(mapping, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
