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
unrelated Wave 2D commit, a ruff upgrade, or the wall clock, and if it lived in this file it
would break `test_structural_map_matches_the_golden_byte_for_byte` for a reason that has nothing
to do with Phase 5. Those numbers belong in the plan SUMMARYs instead. `VOLATILE_KEY_MARKERS` and
`contains_volatile_measurement` below are the executable form of this rule --
`tests/test_aa4_suite_structural_map.py::test_the_map_contains_no_volatile_measurement` asserts the
committed map never carries a key matching one of these markers, with a synthetic-offender control
proving the predicate can actually fire. WR-10 widened this to also inspect *values*, not only key
names: a git object id or an ISO-8601 timestamp committed as a value under an innocuous key (e.g.
`{"head": "<full sha>"}`) is caught even though no key-name marker fires.

**Determinism is a hard constraint on every field.** `analyse_coverage()`,
`module_owned_reason_codes`, `_derive_aa4_lint_surface`, and `derive_test_surface` are all pure
static-analysis reads of the tree; none consults the clock, the environment, or any prior run's
output. `serialize_structural_map` fixes the exact bytes with one serializer
(`json.dumps(..., indent=2, sort_keys=True, ensure_ascii=False)`
plus a trailing newline) so two fresh builds in the same session are byte-identical. If a future
golden-comparison failure appears, the correct response is to find which field stopped being purely
derived from the tree -- never to relax the comparison to a structural one (the same discipline
`tests/test_aa4_run_orchestration.py:474-505`'s docstring states for D4-03's golden record).

**`GOLDEN_PATH` collision check (D5-16), confirmed rather than assumed.**
`tests/fixtures/aa4_suite/` matches neither Phase 4 fixture-directory prefix
(`tests/fixtures/aa4_run_orchestration/`, `tests/fixtures/aa4_runs/`), and
`aa4_suite_governance_map.json` contains none of the eleven prior-phase name markers
(`aa4_ctrl039`, `aa4_live_runtime`, `aa4_git_object_provider`, `aa4_governed_result`,
`aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`, `aa4_one_run_authorization`,
`aa4_run_orchestration`, `aa4_run_record_sink`, `aa4_sealed_run_record`).
`tests/test_aa4_suite_structural_map.py`'s acceptance criteria re-run the two prior-phase
file-surface gates that would catch a collision, rather than trusting this confirmation alone.

**The generation command (named, per `CLAUDE.md`):**

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); \
import aa4_suite_structural_map as m; \
m.GOLDEN_PATH.write_text(m.serialize_structural_map(m.build_structural_map()), encoding='utf-8')"
```

Import only the standard library, `aa4_suite_coverage_analyser` (this phase's own analyser, plan
05-02), and the two Phase-5-owned test modules whose private constants/helpers it reuses rather than
duplicates (`test_aa4_suite_credential_sweep`'s pinned exclusion tuple, `test_aa4_suite_lint`'s
derived lint-surface function). No `pytest` import -- this is a support module consumed by
`tests/test_aa4_suite_structural_map.py`, not a test module itself.
"""

from __future__ import annotations

import json
import re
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
#
# WR-10 narrowing note on the two markers deliberately NOT added bare: `run` is not a marker at
# all, even though the review names it as reachable. Bare `run` is both a substring *and* an exact
# underscore-delimited token of the legitimate `aa4_run_orchestration` module-name key that
# genuinely belongs in `module_code_counts`, and of that module's own pinned credential-sweep
# exclusion path (`tests/test_aa4_run_orchestration_purity.py`) -- adding it would flag real,
# non-volatile map content. The one concretely-known volatile run-shaped field ("no blocked-run
# result", from this module's own docstring) is already caught by `blocked_run` below, so nothing
# is lost by the omission. `count` IS added, narrowed to token-exact matching (see
# `_key_matches_marker`) rather than omitted, because its collision (the legitimate top-level
# `module_code_counts` key, whose last token is the plural `counts`, not `count`) is fully resolved
# by that narrowing without dropping real coverage.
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
    "count",
    "total",
    "sha",
    "commit",
    "version",
    "elapsed",
    "generated",
)

# WR-G10: value shapes that are volatile regardless of the key they are stored under. Checked as a
# *full* match against the entire string -- never a substring search inside prose -- so a reason
# sentence or a repo-relative file path can never trip these; only a value that IS, in its
# entirety, one of these shapes can.
#
# The timestamp pattern now admits either date/time separator ("T" or a space) and either zone
# designator (a literal "Z" or a numeric UTC offset, with or without its colon) -- WR-G10 measured
# that every `collected_at_utc`/`window_start_utc` value this repository's own fixtures and
# provenance actually write uses the numeric-offset form (`+00:00`), which the prior Z-only pattern
# never matched, so the gap was invisible to the one control that used the Z form.
_ISO_TIMESTAMP_VALUE_PATTERN = re.compile(
    r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?"
)
# The two former hex ranges ({40,} and {7,12}) left a hole between 13 and 39 characters -- a git
# object id longer than the short `--short` default and shorter than a full id was invisible to
# both. Collapsed into one continuous range with no upper bound (WR-G10).
_HEX_ID_VALUE_PATTERN = re.compile(r"[0-9a-fA-F]{7,}")

# WR-G10's integer/float decision, made explicit rather than left silent: only string values are
# inspected by `contains_volatile_measurement`. An integer epoch or a float duration committed
# under an innocuous key (e.g. `{"stamp": 1756500000}`) therefore passes uninspected. This is a
# narrower guarantee than the string-shape checks above, accepted here because every concretely
# observed volatile numeric field in this map's own history (`module_code_counts`'s per-module
# integers, in particular) is legitimate derived content, not a measurement landmine -- widening to
# a numeric epoch-range check would risk flagging those. If a genuinely volatile bare integer or
# float is ever found in the committed map, extend this function with a numeric shape check and its
# own control rather than reworking this narrower rule silently.
#
# WR-G10's false-positive allowlist: none was needed. The reverse-control below proves the widened
# hex range still does not flag the four classes of value the map legitimately contains (a test
# node id, a governed-stop reason code, a repo-relative POSIX path, a credential-sweep reason
# sentence), so no pinned allowlist of literal non-volatile hex-letter words was required.


def _key_matches_marker(key: str, marker: str) -> bool:
    """A multi-word marker (one already containing `_`, e.g. `pass_count`) matches anywhere as a
    substring, exactly as before this widening. A single bare-word marker (e.g. `count`, `run`)
    matches only a whole underscore-delimited token, never a substring -- this is what lets `count`
    catch a genuinely volatile `test_count` key while leaving the legitimate `module_code_counts`
    key (whose last token is `counts`, plural, not `count`) alone. See the `VOLATILE_KEY_MARKERS`
    comment above for why bare `run` is not a marker at all rather than narrowed this way."""
    if "_" in marker:
        return marker in key
    return marker in key.split("_")


def _value_looks_volatile(text: str) -> bool:
    """WR-G10: an ISO-8601-shaped timestamp (either separator, either zone designator) or a hex
    git object id of any length from 7 characters up, committed as a value under any key name at
    all -- the exact gap a key-name-only predicate cannot see."""
    return bool(
        _ISO_TIMESTAMP_VALUE_PATTERN.fullmatch(text) or _HEX_ID_VALUE_PATTERN.fullmatch(text)
    )


def contains_volatile_measurement(value: object) -> bool:
    """True when any dict key anywhere inside `value` matches one of `VOLATILE_KEY_MARKERS`, or any
    string value anywhere inside `value` has one of the volatile shapes `_value_looks_volatile`
    recognises. Recurses through nested dicts, lists, and tuples so a volatile key or value buried
    under a derived sub-structure is still caught."""
    if isinstance(value, dict):
        for key, sub_value in value.items():
            if isinstance(key, str) and any(
                _key_matches_marker(key, marker) for marker in VOLATILE_KEY_MARKERS
            ):
                return True
            if contains_volatile_measurement(sub_value):
                return True
        return False
    if isinstance(value, (list, tuple)):
        return any(contains_volatile_measurement(item) for item in value)
    if isinstance(value, str):
        return _value_looks_volatile(value)
    return False


def _classify_credential_sweep_exclusion(entry: str) -> str:
    """WR-09: derive each entry's reason from its own real phase -- never assume one from a
    coincidence of which entries happen to be pinned today. An entry under `.planning/phases/05-`
    is this phase's own planning document. An entry under any other `.planning/phases/<phase>/` is
    a prior-phase governance record, and the phase it belongs to is named directly from that path
    segment, not merely labelled "prior-phase" without saying which one. An entry under `tests/` is
    a gate test file carrying the known synthetic PEM control. An entry matching none of these
    shapes raises rather than receiving an invented reason -- a silent default is exactly how a
    wrong reason enters a governance record Phase 6 reads."""
    if entry.startswith(".planning/phases/05-"):
        return (
            "this phase's own planning document: quotes the known synthetic PEM control while "
            "documenting this very sweep"
        )
    if entry.startswith(".planning/phases/"):
        phase_segment = entry.split("/")[2]
        return (
            f"prior-phase governance record ({phase_segment}): quotes the known synthetic PEM "
            "control"
        )
    if entry.startswith("tests/"):
        return (
            "gate test file: carries the known synthetic PEM control as its own non-vacuity "
            "proof"
        )
    raise AssertionError(f"unclassifiable credential-sweep exclusion entry: {entry!r}")


def _credential_sweep_exclusion_reasons() -> dict[str, str]:
    """D5-12's exclusion set, read directly from `test_aa4_suite_credential_sweep._PINNED_EXCLUDED_
    FILES` -- never restated as a second literal tuple here. Each entry's reason is derived by
    `_classify_credential_sweep_exclusion` from its own real phase (WR-09): this phase's own
    planning document, a prior phase's governance record naming that phase, or a gate test file --
    never a hand-written per-file sentence. All five entries pinned today happen to receive the
    same category of reason under both the old three-branch guess this replaced and this
    derivation; what changed is that the reason is now actually *derived* from each entry's path,
    not merely coincidentally correct for the five entries that happen to be pinned right now."""
    return {entry: _classify_credential_sweep_exclusion(entry) for entry in _PINNED_EXCLUDED_FILES}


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
