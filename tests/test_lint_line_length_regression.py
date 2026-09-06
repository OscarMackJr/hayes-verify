"""D12-14/15/16 line-length regression gate for LINT-03 (W6's gate half).

This file imports `subprocess`. The only verb it invokes is `git ls-files`, read-only, against
the real repository root (`REPO_ROOT`) -- it never invokes a mutating verb, so it carries no
monkeypatch-sentinel section of the kind `tests/test_aa4_git_object_provider.py` needs for its
own mutating-verb subprocess calls. No gate constrains this file's imports: its basename does
not begin `aa4_` or `test_aa4_`, so `test_aa4_suite_offline._derive_aa4_suite_surface()` never
discovers it, and `test_aa4_suite_offline.test_suite_wide_network_capable_imports_are_confined`'s
exact-dict-equality assertion is structurally unaffected by this file's own import (D12-19).
Task 3 below asserts that exemption directly, against the real derivation, rather than relying
on it as an unverified fact.

This gate exists to close LINT-03 -- the ROADMAP.md finding W6, re-derived by plan `12-01`
against the live tree rather than quoted from the v1.0 audit. D12-14 puts every tracked `.py`
file under `src/` and `tests/` inside one gate rather than only W6's own six `d8_*` names, so
the regression door closes on the whole ungated set, not a fraction of it. D12-15 makes the
check a pure-Python line-length sweep -- no ruff subprocess, so ruff's own version-dependence
(the reason D12-01 rejected an in-suite ruff gate) does not apply here -- with a mandatory
synthetic non-vacuity control. Plan `12-17` corrected that sweep's own line-splitting: every
site below that once split with Python's built-in per-line split now splits with
`_physical_lines`, on `\n`, `\r\n` and `\r` only -- the same three terminators ruff itself
uses -- because the built-in split additionally breaks on eight other code points that ruff
does not treat as line terminators, and a line carrying one of them could previously hide an
over-length line from this gate entirely (GR-05). D12-16 derives that sweep's surface from
`git ls-files` rather
than a filesystem walk, so an untracked Wave 2D `.py` path can never enter it: this is not a
reversal of D12-01, because `git ls-files` returns a deterministic tracked-file list, while
ruff's diagnostics and rule set move between versions.

`_scratch_git`'s hardening (`tests/test_stream_mutation_proof.py:131-149`: a rebuilt `env`,
`GIT_CONFIG_OVERRIDES`, an explicit timeout) exists to close the `core.fsmonitor` hook-execution
vector on *mutating* verbs run against a throwaway decoy repository. That vector genuinely does
not apply here: this gate issues exactly one verb, `ls-files`, read-only, against the real,
already-checked-out repository index, with no decoy and no hook surface.

That argument, though, never addressed the two things `_git_ls_files` below adds regardless
(T-12G-19/T-12G-20, plan `12-13` Task 1): a `timeout=30`, because a blocked index read would
otherwise hang the whole pytest run with no diagnostic, and an `env` rebuilt to drop every
`GIT_`-prefixed variable, because `GIT_INDEX_FILE`/`GIT_DIR`/`GIT_WORK_TREE` decide which index
defines the surface every downstream assertion in this file rests on -- a redirected or
truncated index would otherwise shrink the swept surface silently. `_tracked_python_surface`'s
`>= 100` floor assertion is the check that makes a shrunken surface loud rather than silent; it
was observed firing under a redirected `GIT_INDEX_FILE` (`12-13-SUMMARY.md` carries the verbatim
failure). The simpler `_git` shape at `tests/test_stream_git_object_provider.py:385-386` remains
the correct level of ceremony for the *verb itself* -- no `-C`, no `GIT_CONFIG_OVERRIDES` -- this
file adds only the two defenses above, not the full `_scratch_git` treatment.

Twelve tracked lines are real, accepted E501 debt as of this phase's final measurement
(`.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md`): three irreducible zero-parameter
test-function signatures in `tests/test_portfolio_envelope_boundary_agreement.py` (D12-20), and
nine irreducible `# enforced-by:` CONTROL-03 marker lines (Q12-A, ruled `accept-nine`). Both
classes are exempted below by a named, load-bearing predicate -- never by a blanket skip, and
never by a `# noqa` (D12-08's no-new-suppression rule is untouched by this file).

A third class exists for a different reason: it is not debt at all. Sixteen tracked lines
reduce, after `.split()`, to a single whitespace-delimited token -- the rule
`_is_single_unsplittable_token` actually implements is broader than an earlier version of this
paragraph claimed (WR-09): not "a quoted string or a bare identifier ... sitting inside a
docstring paragraph or a bracketed multi-line literal," but any physical line with fewer than
two whitespace-delimited chunks, wherever it occurs and whatever the chunk contains -- ruff
0.16.3 never reports such a line as E501 (`12-REVIEW.md` WR-09 verified this directly against
the running ruff version, not merely inferred from the naive length count). Every one of today's
sixteen instances happens to be a quoted path or test name (`12-RESEARCH.md` Q1 enumerates all
16), but that is an observation about this tree, not the rule ruff or
`_is_single_unsplittable_token` actually applies. A naive per-physical-line length count, taken
alone -- exactly
`_over_length_line_numbers` below, exactly as D12-15 specifies it -- cannot know this and flags
all 16 as false positives; measured directly against the live tree while building this gate,
confirming `12-RESEARCH.md` Q1's own count. Exempting this shape is not a suppression of real
debt: it is what makes this pure-Python sweep agree with what real ruff actually enforces,
rather than with a stricter invariant nobody asked for and no wave's reflow ever satisfied
(plans `12-06`/`12-07`/`12-08` each confirmed specific instances of this exact shape "absent
from ruff's own --select E501 output" and deliberately left them untouched). Exempted by
*shape*, never by line number, and its count is pinned so a future, unrelated single-token line
cannot silently join it unnoticed.
"""

from __future__ import annotations

import os
import re
import subprocess
import unicodedata
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def _multiset_symmetric_difference_message(
    found: tuple[tuple[str, str], ...], expected: tuple[tuple[str, str], ...]
) -> str:
    """A WR-03 failure message naming what arrived and what left, respecting multiplicity --
    `Counter`, not a bare set difference, because `_Q12A_EXEMPT_MARKER_CITATIONS` deliberately
    carries one pair twice and a plain set would hide a substitution of the duplicate.
    """
    found_counts, expected_counts = Counter(found), Counter(expected)
    arrived = sorted((found_counts - expected_counts).elements())
    left = sorted((expected_counts - found_counts).elements())
    return f"arrived: {arrived}; left: {left}"


def _git_ls_files(*pathspecs: str) -> list[str]:
    """The one hardened `git ls-files` invocation shape this file uses, shared by
    `_tracked_python_surface` and `_ungated_tracked_python_surface` (Task 1/Task 2 of plan
    `12-13`) so there is exactly one git-invocation shape in this file, not two that could drift
    apart.

    Built as an argv list, never `shell=True`; `cwd` pinned to `REPO_ROOT` explicitly rather than
    relying on the process's ambient working directory; `capture_output=True` and `check=True`,
    matching this codebase's house `_git` shape (`tests/test_stream_git_object_provider.py:
    380-381`). Two defenses this simpler analog does not carry are added regardless (T-12G-19/
    T-12G-20, see the module docstring for why): `timeout=30`, so a blocked index read cannot
    hang the whole pytest run silently, and `env` rebuilt to drop every `GIT_`-prefixed variable
    from `os.environ`, so `GIT_INDEX_FILE`/`GIT_DIR`/`GIT_WORK_TREE` cannot redirect which index
    defines the surface every downstream assertion in this file rests on. `stdout` is `bytes`
    (no `text=True`), decoded explicitly with `.decode("utf-8", errors="replace")`, matching this
    tree's other git call sites.
    """
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    result = subprocess.run(
        ["git", "ls-files", "--", *pathspecs],
        cwd=str(REPO_ROOT),
        capture_output=True,
        check=True,
        timeout=30,
        env=env,
    )
    decoded = result.stdout.decode("utf-8", errors="replace")
    return [line for line in decoded.split("\n") if line]


def _tracked_python_surface() -> set[str]:
    """Every tracked `.py` file under `src/` and `tests/`, derived from `_git_ls_files` rather
    than from a filesystem walk (D12-16). This is what makes exclusion of the 24 untracked
    Wave 2D `.py` paths structural rather than a promise about how this gate is used: `git
    ls-files` can only ever return paths the repository's index actually tracks.

    This is not a reversal of D12-01's rejection of an in-suite `ruff` subprocess -- D12-01
    rejected shelling out to *ruff* because ruff's diagnostics and rule set move between
    versions; `git ls-files` returns a deterministic file list keyed on the tracked index, not
    on any tool's own evolving behaviour. It also means this gate and the phase's documented
    `git ls-files`-piped ruff command (`12-LINT-MEASUREMENT.md`) share one definition of the
    surface, so the two cannot drift apart.

    The `>= 100` floor below (T-12G-19, plan `12-13` Task 1) is a floor, not an equality --
    matching this file's own `>= 52` precedent elsewhere -- so a legitimately-tracked new file
    does not redden this gate merely by existing. It is what makes a redirected `GIT_INDEX_FILE`
    or a truncated index loud rather than quiet: the 100-file count measured this session is the
    lowest this surface should ever legitimately read.
    """
    surface = set(_git_ls_files("src/*.py", "tests/*.py"))
    assert len(surface) >= 100, (
        f"tracked Python surface has only {len(surface)} entries, fewer than the 100 measured "
        "this session -- this gate would sweep less than it claims to; a redirected or "
        "truncated git index is one way this can happen"
    )
    return surface


_RUFF_PHYSICAL_LINE_SPLIT = re.compile(r"\r\n|\r|\n")


def _physical_lines(text: str) -> list[str]:
    """Split `text` into physical lines the way ruff 0.16.3 does -- on carriage-return-newline,
    carriage-return and newline only (`\\r\\n` matched first in the alternation, so a CRLF
    terminator counts as one break, not two). Python's built-in `str.splitlines` method
    additionally breaks on eight other code points ruff does not treat as line terminators:
    line/paragraph separators, the vertical/form-feed pair, three C1 control codes, and next
    line (chr(0x0B), chr(0x0C), chr(0x1C), chr(0x1D), chr(0x1E), chr(0x85), chr(0x2028),
    chr(0x2029) -- see `_DIVERGENT_LINE_TERMINATORS`, which pins their absence). GR-05, measured
    (ruff 0.16.3): a 147-column physical line carrying one form feed is
    `E501 Line too long (146 > 100)` to ruff and two sub-limit pieces (75 and 71 characters) to
    that built-in method -- the gate was silent on a line ruff reports, the wrong direction for
    a regression gate. A trailing empty element produced when `text` ends in a terminator is
    dropped, so line numbering here matches the built-in method's on any file with no divergent
    terminator -- i.e. every file this gate has ever swept until this function existed.
    """
    lines = _RUFF_PHYSICAL_LINE_SPLIT.split(text)
    if lines and lines[-1] == "":
        return lines[:-1]
    return lines


def _over_length_line_numbers(text: str, limit: int = 100) -> list[int]:
    """The 1-indexed numbers of every line in `text` whose length exceeds `limit`, splitting the
    way ruff splits (`_physical_lines`, GR-05) rather than with Python's built-in per-line split.
    A pure function -- no I/O, no `Path`, no subprocess -- so it can be driven directly by both
    the real sweep below and its inline synthetic non-vacuity control.
    """
    return [
        number
        for number, line in enumerate(_physical_lines(text), start=1)
        if len(line) > limit
    ]


def _ungated_tracked_python_surface() -> set[str]:
    """Every tracked `.py` file the project-root `[tool.ruff.lint] extend-select = ["E501"]`
    (`pyproject.toml`) governs and this gate does not sweep, derived from an *independent*
    exclude pathspec (`git ls-files -- :(exclude)src/*.py :(exclude)tests/*.py *.py`) rather
    than as `all - gated`.

    GW-01: constructing this set by subtraction (`set(_git_ls_files("*.py")) -
    _tracked_python_surface()`) would make `test_the_gate_surface_and_the_ruff_config_reach_
    agree`'s totality (`gated | ungated == all_tracked`) and disjointness (`not (gated &
    ungated)`) assertions true *by definition* of set difference, for any pathspec narrowing of
    the same tracked index -- neither assertion could ever fail, on any input. That test names
    those two assertions "the executable statement of the boundary itself"; a boundary claim an
    assertion cannot fail is not a control, it is a restatement of how one of its operands was
    built (the same defect class WR-04 closed four commits earlier in this phase, for a
    different pair of sets). Deriving this surface from its own independent pathspec instead
    means a tracked `.py` file matched by *neither* `_tracked_python_surface`'s `src/*.py`/
    `tests/*.py` pathspec nor this function's exclude pathspec is possible in principle, and
    `test_the_gate_surface_and_the_ruff_config_reach_agree`'s totality assertion is what would
    catch it -- Task 2 of plan `12-17` observed that assertion fail red under a monkeypatched
    fabricated path, which the pre-fix subtraction-built version could never have done.

    This is the boundary CR-02 found unstated: the config's repository-wide reach and this
    gate's `src/`+`tests/` reach were two independent numbers that happened to be measured on
    the same day, never checked as one invariant (plan `12-13` Task 2, T-12G-17).
    """
    surface = set(_git_ls_files(":(exclude)src/*.py", ":(exclude)tests/*.py", "*.py"))
    assert len(surface) >= _PINNED_UNGATED_FILE_FLOOR, (
        f"independently-derived ungated surface has only {len(surface)} entries, fewer than "
        f"the pinned floor of {_PINNED_UNGATED_FILE_FLOOR} -- this gate would consider less of "
        "the repository ungated than it claims to; a redirected or truncated git index is one "
        "way this can happen"
    )
    return surface


# ---- Task 2 of plan 12-13: CR-02's boundary pin -- the ungated remainder the repo-wide config
# governs but this gate does not sweep --------------------------------------------------------
#
# `[tool.ruff.lint] extend-select = ["E501"]` at the project root applies to every tracked `.py`
# file, not only the `src/`+`tests/` surface `_tracked_python_surface` sweeps. The 137 files
# below are governed by that rule and swept by nothing. The developer's 2026-09-06 ruling
# ("Disposition in writing") requires this boundary pinned so it cannot diverge silently again;
# `12-LINT-MEASUREMENT.md` § Accepted residuals (written by plan `12-14`) is the written
# disposition these pins encode -- cited here by section name, not by line number, because this
# plan runs before that section exists.
_PINNED_UNGATED_FILE_FLOOR = 137
_PINNED_UNGATED_E501_LINE_COUNT = 345
_PINNED_UNGATED_E501_FILE_COUNT = 94


# ---- D12-20: the three irreducible zero-parameter test-function signatures ---------------------
#
# `tests/test_portfolio_envelope_boundary_agreement.py`'s three names below are dispositioned
# `accept` (D12-20, written up in `12-LINT-MEASUREMENT.md`): each one's minimal `def <name>():`
# form, with zero parameters and no return annotation, already exceeds 100 columns from the
# identifier alone -- 107/105/104 characters, the arithmetic this pin's load-bearing test still
# checks. No reflow technique reaches them. The line actually present in the tree is longer still
# -- each signature is written with the return-type-continuation trick, `def <name>() -> (`, at
# 111/109/108 characters -- and the exemption is pinned to that *exact* physical form, not to a
# `def <name>(` prefix: a prefix match would inherit the exemption for a future edit that adds
# parameters to the same name, which is a different line for a different reason (WR-01). Exempted
# by *exact form*, never by line number, because a reflow elsewhere in the file can move these
# lines but never their names or their `() -> (` suffix.

_D12_20_IRREDUCIBLE_FILE = "tests/test_portfolio_envelope_boundary_agreement.py"

_D12_20_IRREDUCIBLE_TEST_NAMES: frozenset[str] = frozenset(
    {
        (
            "test_the_envelope_boundary_permissive_mirror_differs_from_the_real_gate_only_"
            "on_the_read_state_check"
        ),
        (
            "test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_both_"
            "portfolio_test_files"
        ),
        (
            "test_the_envelope_boundary_field_read_set_collector_reports_a_dynamic_key_"
            "rather_than_dropping_it"
        ),
    }
)

# ---- Q12-A: the nine irreducible `# enforced-by:` CONTROL-03 marker lines -----------------------
#
# Q12-A (`.planning/phases/12-lint-enforcement/12-CONTEXT.md` "Q12-A -- RULING PERFORMED,
# 2026-09-05") was genuinely performed: the developer selected `accept-nine`, verbatim, at plan
# time. Under `accept-nine` (as under `split-nine` or `RULING NOT PERFORMED`) all nine marker
# lines matching the shape below are dispositioned `accept`, in writing, in
# `12-LINT-MEASUREMENT.md`; under `docstring-nine` this class is empty. This gate carries the
# ruling as given -- it does not re-open, re-rule, or re-present it (CLAUDE.md "Never re-open a
# genuinely-performed checkpoint").
#
# Exempted by *shape*, not by enumeration: `_ENFORCED_BY_MARKER_PATTERN` matches the marker's
# structure, not any one file's line number, so a reflow that moves a marker line intact stays
# exempt. A cardinality pin alone (`_PINNED_ENFORCED_BY_EXEMPT_COUNT == 9`) catches growth and
# shrinkage but not a one-out-one-in substitution -- WR-03. `_Q12A_EXEMPT_MARKER_CITATIONS`
# below pins the class by *identity*, as a sorted tuple of `(file, cited-test)` pairs; that is
# what genuinely cannot be silently absorbed -- Task 2's load-bearing test asserts the live-tree
# sweep equals this tuple exactly, not merely that its length matches.
_ENFORCED_BY_MARKER_PATTERN = re.compile(
    r"#\s*enforced-by:\s*tests/[A-Za-z0-9_]+\.py::test_[a-z0-9_]+"
)
_PINNED_ENFORCED_BY_EXEMPT_COUNT = 9

# The nine marker citations Q12-A's accept-nine ruling covers, by (file, cited-test) pair,
# enumerated from the live tree (never hand-transcribed from a document). A sorted tuple, not a
# frozenset: `src/hayes_verify/stream_adapter_ruby.py` carries the identical citation
# `tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values` on
# two separate physical lines, so there are 9 occurrences but only 8 distinct pairs. A frozenset
# would collapse the class to 8 and understate it. Anyone tempted to "clean this up" to a set
# should find that reason here, not rediscover it. Line numbers stay out of both tuples below,
# per this file's own stated principle -- they key on (file, text) alone.
_Q12A_EXEMPT_MARKER_CITATIONS: tuple[tuple[str, str], ...] = (
    (
        "src/hayes_verify/portfolio_certification_gate.py",
        (
            "tests/test_portfolio_certification_gate.py::"
            "test_the_certification_gate_tables_match_the_adapters"
        ),
    ),
    (
        "src/hayes_verify/portfolio_certification_gate.py",
        (
            "tests/test_portfolio_certification_gate.py::"
            "test_the_gates_read_state_enum_matches_the_matrix_and_the_envelope_schema"
        ),
    ),
    (
        "src/hayes_verify/portfolio_coverage_matrix.py",
        (
            "tests/test_portfolio_envelope_boundary_agreement.py::"
            "test_the_envelope_boundary_duplicated_constants_match_across_both_modules"
        ),
    ),
    (
        "src/hayes_verify/stream_adapter_aa4.py",
        (
            "tests/test_stream_adapter_aa4.py::"
            "test_module_constants_match_the_manifest_pinned_values"
        ),
    ),
    (
        "src/hayes_verify/stream_adapter_cpp3.py",
        (
            "tests/test_stream_adapter_cpp3.py::"
            "test_module_constants_match_the_manifest_pinned_values"
        ),
    ),
    (
        "src/hayes_verify/stream_adapter_ruby.py",
        (
            "tests/test_stream_adapter_ruby.py::"
            "test_module_constants_match_the_manifest_pinned_values"
        ),
    ),
    (
        "src/hayes_verify/stream_adapter_ruby.py",
        (
            "tests/test_stream_adapter_ruby.py::"
            "test_module_constants_match_the_manifest_pinned_values"
        ),
    ),
    (
        "src/hayes_verify/stream_adapter_ruby.py",
        (
            "tests/test_stream_portfolio_reader.py::"
            "test_the_reason_vocabularies_do_not_overlap_across_streams"
        ),
    ),
    (
        "src/hayes_verify/stream_portfolio_reader.py",
        (
            "tests/test_stream_portfolio_reader.py::"
            "test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes"
        ),
    ),
)
assert len(_Q12A_EXEMPT_MARKER_CITATIONS) == _PINNED_ENFORCED_BY_EXEMPT_COUNT

# ---- The pycodestyle/ruff single-unsplittable-token E501 carve-out (12-RESEARCH.md Q1) ---------
#
# This class is not accepted debt -- it is not a real E501 violation at all. Real ruff 0.16.3
# never reports a physical line that reduces, after `.split()`, to exactly one
# whitespace-delimited token (a quoted string or a bare identifier, no other syntax on that
# physical line), wherever it occurs and whatever the chunk contains -- not scoped to a
# docstring paragraph or a bracketed multi-line literal, per WR-09's correction above.
# `12-RESEARCH.md` Q1 reproduces this exact shape directly against this ruff version with a
# minimal repro and enumerates all 16 live-tree instances by file and line. A per-physical-line
# length count taken alone -- `_over_length_line_numbers` above, exactly as D12-15 specifies it,
# with no shape awareness -- cannot see this carve-out and reports all 16 as violations; measured
# directly against the live tree while building this gate, reproducing `12-RESEARCH.md` Q1's own
# count exactly. Exempting this shape is what makes this pure-Python sweep agree with what real
# ruff actually enforces, not a suppression of anything real.
#
# Exempted by *shape*, never by line number, matching Q12-A's own precedent immediately above:
# `_is_single_unsplittable_token` recognises the shape directly from the line's own text. A
# cardinality pin alone (`_PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT == 16`) catches growth and
# shrinkage but not a one-out-one-in substitution -- WR-03, the same defect class as Q12-A's
# marker pin above. `_SINGLE_TOKEN_CARVE_OUT_LINES` below pins the class by *identity*, as a
# sorted tuple of `(file, stripped-line-text)` pairs -- all 16 distinct, so a plain tuple is
# used here for symmetry with the marker pin rather than because a set would misbehave.
_PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT = 16

# The sixteen single-unsplittable-token lines `12-RESEARCH.md` Q1 measured, by
# (file, stripped-line-text) pair, enumerated from the live tree (never hand-transcribed from a
# document). Line numbers stay out of this tuple, per this file's own stated principle.
_SINGLE_TOKEN_CARVE_OUT_LINES: tuple[tuple[str, str], ...] = (
    (
        "src/hayes_verify/portfolio_certification_gate.py",
        (
            "`tests/test_portfolio_certification_gate.py::"
            "test_a_malformed_envelope_is_refused_rather_than_raising`,"
        ),
    ),
    (
        "src/hayes_verify/stream_adapter_ruby.py",
        (
            "`tests/test_stream_adapter_ruby.py::"
            "test_a_vanished_stated_hash_claim_blocks_rather_than_reading_as_no_claim`"
        ),
    ),
    (
        "src/hayes_verify/stream_identity_authority.py",
        (
            "`tests/test_stream_adapters_purity.py::"
            "test_stream_identity_authority_import_closure_is_allowlisted`,"
        ),
    ),
    (
        "tests/d8_closure_structural_map.py",
        (
            '"tests/test_aa4_run_orchestration_purity.py::'
            'test_orchestration_import_closure_is_allowlisted",'
        ),
    ),
    (
        "tests/d8_closure_structural_map.py",
        (
            '"tests/test_aa4_run_orchestration_purity.py::'
            'test_sink_module_is_the_only_writer_in_phase_four",'
        ),
    ),
    (
        "tests/test_aa4_run_orchestration_purity.py",
        (
            '"tests/fixtures/aa4_run_orchestration/'
            'authorization_synthetic_consumed_FIXTURE_NOT_A_REAL_GRANT.json",'
        ),
    ),
    (
        "tests/test_aa4_run_orchestration_purity.py",
        (
            '"tests/fixtures/aa4_run_orchestration/'
            'evidence_envelope_blocked_tier_two_FIXTURE_NOT_A_REAL_RUN.json",'
        ),
    ),
    (
        "tests/test_aa4_run_orchestration_purity.py",
        (
            '"tests/fixtures/aa4_run_orchestration/'
            'evidence_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json",'
        ),
    ),
    (
        "tests/test_aa4_run_orchestration_purity.py",
        (
            '"tests/fixtures/aa4_run_orchestration/'
            'launcher_envelope_blocked_tier_one_FIXTURE_NOT_A_REAL_RUN.json",'
        ),
    ),
    (
        "tests/test_aa4_run_orchestration_purity.py",
        (
            '"tests/fixtures/aa4_run_orchestration/'
            'launcher_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json",'
        ),
    ),
    (
        "tests/test_aa4_run_orchestration_purity.py",
        (
            '"tests/fixtures/aa4_run_orchestration/'
            'runtime_envelope_blocked_tier_two_FIXTURE_NOT_A_REAL_RUN.json",'
        ),
    ),
    (
        "tests/test_aa4_run_orchestration_purity.py",
        (
            '"tests/fixtures/aa4_run_orchestration/'
            'runtime_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json",'
        ),
    ),
    (
        "tests/test_portfolio_certification_gate.py",
        (
            "test_the_envelope_boundary_permissive_mirror_differs_from_the_real_gate_only"
            "_on_the_read_state_check,"
        ),
    ),
    (
        "tests/test_portfolio_envelope_boundary_agreement.py",
        (
            "`tests/test_portfolio_phase_governance.py::"
            'test_the_arithmetic_visitor_fires_on_synthetic_offenders`."""'
        ),
    ),
    (
        "tests/test_stream_anchor_reachability_guard.py",
        (
            "`tests/test_stream_portfolio_reader.py::"
            "test_the_layer_created_no_ref_naming_any_pinned_stream_commit`"
        ),
    ),
    (
        "tests/test_stream_identity_authority.py",
        (
            "`tests/test_stream_portfolio_reader.py::"
            "test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code`."
        ),
    ),
)
assert len(_SINGLE_TOKEN_CARVE_OUT_LINES) == _PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT


def _is_single_unsplittable_token(line_text: str) -> bool:
    """True if `line_text`, stripped, reduces to exactly one whitespace-delimited token -- the
    exact rule ruff 0.16.3 applies to skip E501 on such a line, wherever it occurs and whatever
    the chunk contains, not scoped to a docstring paragraph or a bracketed multi-line literal
    (`12-REVIEW.md` WR-09 verified this directly against the running ruff version;
    `12-RESEARCH.md` Q1 measured the shape and enumerated all 16 live-tree instances). A pure
    function: no I/O, works from the line's own text, no knowledge of surrounding lines needed (a
    lone token cannot itself contain a splitting whitespace character).
    """
    return len(line_text.split()) == 1


def _is_exempt_line(path: str, line_text: str) -> bool:
    """True if `line_text` (a physical line from `path`, a repo-relative POSIX path) is exempt
    under one of the three named classes above. All three are recognisable from the line's own
    text, with no AST walk needed: class 1 is recognised by exact equality against the measured
    zero-parameter return-type-continuation form `def <name>() -> (`, scoped to the one file it
    lives in -- equality, not a prefix, so a future edit adding parameters to one of these three
    names loses the exemption rather than inheriting one granted for a different reason (WR-01);
    class 2 is recognised by the marker's shape, scoped to nothing (the shape itself is the
    scope); class 3 is recognised by reducing to a single token, likewise scoped to nothing. Kept
    pure -- no I/O -- so it can be driven directly by the tests below.
    """
    stripped = line_text.strip()
    if path == _D12_20_IRREDUCIBLE_FILE:
        for name in _D12_20_IRREDUCIBLE_TEST_NAMES:
            if stripped == f"def {name}() -> (":
                return True
    if _ENFORCED_BY_MARKER_PATTERN.match(stripped):
        return True
    return _is_single_unsplittable_token(stripped)


def test_no_tracked_python_file_carries_an_over_length_line() -> None:
    """D12-14/15: no tracked `.py` file under `src/` or `tests/` may carry a non-exempt line
    over 100 columns. This is LINT-03's regression gate -- it is what turns a reintroduced
    over-length line red, closing the door D8's own closure left open (W6, re-derived).
    """
    surface = _tracked_python_surface()
    assert surface, "tracked Python surface derivation found nothing -- vacuous derivation"

    offenders: list[str] = []
    single_token_carve_out_hits: list[tuple[str, str]] = []
    for entry in sorted(surface):
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        lines = _physical_lines(text)
        for number in _over_length_line_numbers(text):
            line_text = lines[number - 1]
            stripped = line_text.strip()
            if _is_single_unsplittable_token(stripped):
                single_token_carve_out_hits.append((entry, stripped))
            if not _is_exempt_line(entry, line_text):
                offenders.append(f"{entry}:{number}")
    assert not offenders, f"non-exempt over-length line(s): {offenders}"

    # Pin the single-token carve-out class by *identity* (WR-03), not merely by count: a
    # one-out-one-in substitution inside this class is invisible to a length check but not to
    # tuple equality against the enumerated pin. The failure message names the symmetric
    # difference -- what arrived and what left -- rather than just the counts, because that
    # visibility is the entire point of this class of fix.
    found = tuple(sorted(single_token_carve_out_hits))
    expected = tuple(sorted(_SINGLE_TOKEN_CARVE_OUT_LINES))
    assert found == expected, (
        "single-unsplittable-token carve-out class drifted from the pinned identity set -- "
        f"{_multiset_symmetric_difference_message(found, expected)}"
    )

    # Non-vacuity, mandatory (D12-15/D10-04/D11-02): a synthetic 101-character line must be
    # reported at its 1-indexed position, and an exactly-100-character line must not be -- Shape
    # A per `12-PATTERNS.md` section 3½, proving the predicate discriminates at the boundary
    # rather than merely proving it can say something.
    assert _over_length_line_numbers("x = 1\n" + "a" * 101 + "\n") == [2]
    assert _over_length_line_numbers("a" * 100) == []

    # Non-vacuity, mandatory (GR-05's own closed hole): a 147-character physical line carrying
    # one form feed -- built with chr(0x0C), never as a source literal, so this file's own text
    # never joins the divergent-terminator population it sweeps -- is now reported at position 1.
    # Driving the pre-fix sweep (built on Python's built-in per-line split) on the identical
    # line returned [] (its length pinned as evidence: raw physical length 147, the boundary
    # limit above it 100).
    form_feed_line = 'x = "' + "a" * 70 + chr(0x0C) + "b" * 70 + '"'
    assert len(form_feed_line) == 147
    assert _over_length_line_numbers(form_feed_line) == [1]

    # Non-vacuity, mandatory, for the single-token carve-out specifically: a synthetic
    # over-length line that IS a single unsplittable token must be recognised as that shape,
    # and a synthetic over-length line that is NOT (it has an assignment prefix, so multiple
    # whitespace-delimited chunks) must not be -- proving the shape check discriminates rather
    # than exempting every over-length line it sees.
    assert _is_single_unsplittable_token('"' + "a" * 101 + '",')
    assert not _is_single_unsplittable_token("x = " + '"' + "a" * 101 + '"')

    # D12-16's locked property, made executable rather than merely asserted in prose: no member
    # of the derived surface can be one of the untracked Wave 2D evaluator-registry modules,
    # because `git ls-files` structurally cannot return an untracked path.
    assert not [p for p in surface if "evaluator_famil" in p or "evaluator_registry" in p]

    # `_glob_segment_match` (`tests/test_aa4_suite_lint.py:146-167`) was considered and is not
    # applicable here: it exists to cross-check a derived surface against a second,
    # glob-pattern-based command, and this gate's surface *is* the documented command's surface
    # (`git ls-files -- 'src/*.py' 'tests/*.py'`) -- there is no second glob to check it against.


# ---- Task 2: every exemption this gate grants is proved still load-bearing ----------------------


def test_the_irreducible_line_exemptions_are_still_load_bearing() -> None:
    """D12-20: each of the three exempt function names must still be present in
    `tests/test_portfolio_envelope_boundary_agreement.py` in the exact, physical
    return-type-continuation form `def <name>() -> (` that `_is_exempt_line` actually exempts --
    membership of the exact line, not a substring check on the name -- and the minimal
    zero-parameter, no-annotation form `def <name>():` must still exceed 100 columns. This is
    the executable form of D12-20's measured rationale (107/105/104 characters,
    `12-LINT-MEASUREMENT.md`); it turns red the day a rename or a shortening makes the exemption
    unnecessary, catching a stale exemption rather than inheriting it silently.
    """
    source = (REPO_ROOT / _D12_20_IRREDUCIBLE_FILE).read_text(encoding="utf-8")
    source_lines = _physical_lines(source)
    for name in _D12_20_IRREDUCIBLE_TEST_NAMES:
        exact_form = f"def {name}() -> ("
        assert exact_form in source_lines, (
            f"D12-20 exempt name no longer carries the exact exempted physical line: {name}"
        )
        minimal_length = len("def ") + len(name) + len("():")
        assert minimal_length > 100, (
            f"D12-20 exemption for {name!r} is no longer load-bearing -- minimal signature "
            f"length {minimal_length} no longer exceeds 100"
        )

    # Non-vacuity, mandatory: the identical arithmetic applied to a short synthetic name must
    # NOT exceed 100, proving this is a real threshold test rather than one that always passes.
    synthetic_short_name = "test_short"
    synthetic_length = len("def ") + len(synthetic_short_name) + len("():")
    assert synthetic_length <= 100

    # Non-vacuity, mandatory (WR-01's own closed hole): a signature built from one of the three
    # real exempt names with parameters inserted -- the 177-column shape 12-REVIEW.md measured --
    # must NOT be exempt, proving the exact-form pin no longer inherits an exemption granted for
    # the minimal zero-parameter form.
    a_real_name = min(_D12_20_IRREDUCIBLE_TEST_NAMES)
    parameterised_signature = (
        f"def {a_real_name}(alpha, beta, gamma, delta, epsilon, zeta, eta, theta, iota, "
        "kappa) -> None:"
    )
    assert len(parameterised_signature) > 100
    assert not _is_exempt_line(_D12_20_IRREDUCIBLE_FILE, parameterised_signature)


def test_the_enforced_by_marker_exemptions_are_still_load_bearing() -> None:
    """Q12-A: the number of exempt `# enforced-by:` marker lines found across the derived
    surface must equal the pinned count for the recorded ruling (9, under `accept-nine`) --
    `12-LINT-MEASUREMENT.md`. For each one found, the marker must be the *whole* stripped line --
    proving trailing prose cannot be silently carried into the exemption and counted into the
    length that is supposed to prove irreducibility (WR-02) -- and the shortest legal comment
    form the marker pattern will still match, `#enforced-by:<citation>`, must still exceed 100
    characters, proving the line genuinely cannot be brought under the limit as a comment, not
    merely that it happens not to be today.
    """
    surface = _tracked_python_surface()
    marker_lines: list[tuple[str, str]] = []
    citation_pairs: list[tuple[str, str]] = []
    for entry in sorted(surface):
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        for number in _over_length_line_numbers(text):
            line_text = _physical_lines(text)[number - 1]
            stripped = line_text.strip()
            match = _ENFORCED_BY_MARKER_PATTERN.match(stripped)
            if match is not None:
                marker_lines.append((f"{entry}:{number}", stripped))
                assert match.group(0) == stripped, (
                    f"{entry}:{number}: the enforced-by marker line carries text beyond the "
                    f"marker itself, so its length is not evidence of irreducibility: "
                    f"{stripped!r}"
                )
                citation = match.group(0).split("enforced-by:", 1)[1].strip()
                citation_pairs.append((entry, citation))

    assert len(marker_lines) == _PINNED_ENFORCED_BY_EXEMPT_COUNT, (
        f"expected {_PINNED_ENFORCED_BY_EXEMPT_COUNT} exempt enforced-by marker line(s) "
        f"under the recorded Q12-A ruling (accept-nine), found {len(marker_lines)}: "
        f"{marker_lines}"
    )

    # Pin the marker citation class by *identity* (WR-03), not merely by count: a
    # one-out-one-in substitution inside this class is invisible to a length check but not to
    # tuple equality against the enumerated pin. The failure message names the symmetric
    # difference -- what arrived and what left -- rather than just the counts.
    found_citations = tuple(sorted(citation_pairs))
    expected_citations = tuple(sorted(_Q12A_EXEMPT_MARKER_CITATIONS))
    assert found_citations == expected_citations, (
        "Q12-A enforced-by marker citation class drifted from the pinned identity set -- "
        f"{_multiset_symmetric_difference_message(found_citations, expected_citations)}"
    )

    for entry, citation in citation_pairs:
        shortest_legal_form_length = len("#enforced-by:") + len(citation)
        assert shortest_legal_form_length > 100, (
            f"{entry}'s enforced-by marker is no longer load-bearing -- shortest legal "
            f"comment form length {shortest_legal_form_length} no longer exceeds 100"
        )

    # Non-vacuity, mandatory: the identical arithmetic applied to a short synthetic token must
    # NOT exceed 100, proving this is a real threshold test rather than one that always passes.
    synthetic_short_token = "tests/x.py::test_x"
    synthetic_length = len("#enforced-by:") + len(synthetic_short_token)
    assert synthetic_length <= 100

    # Non-vacuity, mandatory (WR-02's own closed hole): a synthetic marker line with prose
    # appended must fail the whole-line-match condition, driven directly against the pattern
    # rather than by calling this test -- proving appended prose can no longer inflate the
    # length that is supposed to prove the marker irreducible.
    a_real_marker_line = marker_lines[0][1]
    synthetic_marker_with_prose = a_real_marker_line + " and more prose"
    synthetic_match = _ENFORCED_BY_MARKER_PATTERN.match(synthetic_marker_with_prose)
    assert synthetic_match is not None
    assert synthetic_match.group(0) != synthetic_marker_with_prose


# ---- Task 2 of plan 12-13: CR-02's executable half -- the config's reach and the gate's reach
# are one invariant, not two independently-measured numbers ---------------------------------


def test_the_gate_surface_and_the_ruff_config_reach_agree() -> None:
    """CR-02's executable half. `pyproject.toml`'s repository-wide `[tool.ruff.lint]
    extend-select = ["E501"]` governs every tracked `.py` file, not only the `src/`+`tests/`
    surface this gate sweeps. The 137 files under `scripts/` this gate does not sweep carry 345
    E501 violations across 94 files -- accepted, undischarged debt per the developer's
    2026-09-06 ruling (`12-LINT-MEASUREMENT.md` § Accepted residuals, written by plan `12-14`),
    not corrected here and not implied clean. `ruff check .` and `ruff check scripts/` both fail
    today because of these 345 lines; this test pins the boundary and the count so neither can
    grow silently -- it does not fix them, and it must not be read as saying the repository is
    lint-clean.

    GW-01, closed by plan `12-17`: `gated` and `ungated` below now come from two *independent*
    pathspecs (`_tracked_python_surface`'s `src/*.py`/`tests/*.py` and
    `_ungated_tracked_python_surface`'s own exclude pathspec), not from `ungated = all_tracked -
    gated`. Deriving `ungated` by subtraction would make item 1's totality and disjointness
    assertions true *by definition* of set difference for any pathspec narrowing of the same
    tracked index -- neither could ever fail, on any input, which is the defect this replaces.
    With two independent pathspecs, a tracked `.py` file matched by *neither* fails the totality
    assertion, and a file matched by both fails the disjointness assertion.
    """
    gated = _tracked_python_surface()
    ungated = _ungated_tracked_python_surface()
    all_tracked = set(_git_ls_files("*.py"))

    # 1. The boundary is total and disjoint -- now an assertion that can fail, because `gated`
    # and `ungated` are derived from two independent pathspecs rather than one being built as
    # `all_tracked - gated`. The counts below are the disposition.
    assert gated | ungated == all_tracked, (
        "the gated and ungated surfaces no longer union to every tracked .py file -- the "
        "boundary between what the config governs and what this gate sweeps is no longer total"
    )
    assert not (gated & ungated), (
        "the gated and ungated surfaces overlap -- the boundary between what the config governs "
        "and what this gate sweeps is no longer disjoint"
    )

    # Non-vacuity, mandatory (GW-01's own closed hole): the identical two operations applied to
    # a synthetic pair of surfaces that neither covers nor partitions the whole must report
    # exactly that -- a union that does not cover the whole, and a non-empty intersection --
    # proving these operations discriminate rather than being tautologies of how `ungated` was
    # built. Under the pre-fix `all_tracked - gated` construction there is no synthetic input
    # that could ever fail the real assertions above; this control exercises the operations
    # directly instead.
    synthetic_all = {"a.py", "b.py", "c.py"}
    synthetic_gated = {"a.py"}
    synthetic_ungated_incomplete = {"b.py"}
    synthetic_ungated_overlapping = {"a.py", "b.py"}
    assert synthetic_gated | synthetic_ungated_incomplete != synthetic_all
    assert synthetic_gated & synthetic_ungated_overlapping

    # 2. The remainder is where the record says it is.
    not_under_scripts = sorted(entry for entry in ungated if not entry.startswith("scripts/"))
    assert not not_under_scripts, (
        "the ungated remainder is no longer entirely under scripts/, so "
        "12-LINT-MEASUREMENT.md's fourth accepted residual is stale and must be re-measured: "
        f"{not_under_scripts}"
    )

    # 3. File-count floor -- a floor, not an equality, so an unrelated new tracked script does
    # not redden this test by existing.
    assert len(ungated) >= _PINNED_UNGATED_FILE_FLOOR, (
        f"ungated remainder shrank to {len(ungated)} files, below the pinned floor of "
        f"{_PINNED_UNGATED_FILE_FLOOR} -- re-measure and update 12-LINT-MEASUREMENT.md"
    )

    # 4. The violation counts are exact -- this is the "cannot grow silently" the developer's
    # ruling asks for. Uses only `_is_single_unsplittable_token`, never `_is_exempt_line`: the
    # ungated population was never ruled on under D12-20/Q12-A, and applying those exemptions
    # here would silently import a disposition into a population it was never given for.
    offending_lines: list[str] = []
    offending_files: set[str] = set()
    for entry in sorted(ungated):
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        lines = _physical_lines(text)
        for number in _over_length_line_numbers(text):
            stripped = lines[number - 1].strip()
            if not _is_single_unsplittable_token(stripped):
                offending_lines.append(f"{entry}:{number}")
                offending_files.add(entry)
    assert len(offending_lines) == _PINNED_UNGATED_E501_LINE_COUNT, (
        f"ungated E501 line count drifted from the pinned {_PINNED_UNGATED_E501_LINE_COUNT} to "
        f"{len(offending_lines)} -- either new E501 debt entered scripts/ (investigate it) or a "
        "correction landed (re-measure and re-pin, recording the new figure in "
        "12-LINT-MEASUREMENT.md); this count is accepted, undischarged debt, not a clean "
        "result, and `ruff check .` fails today because of it"
    )
    assert len(offending_files) == _PINNED_UNGATED_E501_FILE_COUNT, (
        f"ungated E501 file count drifted from the pinned {_PINNED_UNGATED_E501_FILE_COUNT} to "
        f"{len(offending_files)} -- either new E501 debt entered scripts/ (investigate it) or a "
        "correction landed (re-measure and re-pin, recording the new figure in "
        "12-LINT-MEASUREMENT.md)"
    )

    # 5. Non-vacuity, mandatory -- Shape A per 12-PATTERNS.md section 3½: a synthetic
    # over-length multi-token line must be reported by the counting predicate, and a synthetic
    # over-length single-token line must not be.
    synthetic_multi_token_line = "x = " + '"' + "a" * 101 + '"'
    synthetic_single_token_line = '"' + "a" * 101 + '",'
    assert len(synthetic_multi_token_line) > 100
    assert not _is_single_unsplittable_token(synthetic_multi_token_line)
    assert len(synthetic_single_token_line) > 100
    assert _is_single_unsplittable_token(synthetic_single_token_line)


# W6's six d8_* basenames, verified present in the derived tracked surface this session
# (`12-12-PLAN.md` <interfaces>) and declared here independently of `tracked` -- never
# constructed by comprehension over it (WR-04). This is the only shape of this constant that can
# make the membership check below fail.
_W6_D8_BASENAMES: frozenset[str] = frozenset(
    {
        "d8_closure_structural_map.py",
        "test_d8_closure_checkpoint_d4_15.py",
        "test_d8_closure_checkpoint_d5_13.py",
        "test_d8_closure_interpreter_binding.py",
        "test_d8_closure_records.py",
        "test_d8_closure_structural_map.py",
    }
)


def test_the_tracked_surface_covers_w6s_ungated_population() -> None:
    """D12-14: LINT-03's coverage claim, made executable. W6's own `d8_*` population must be
    (a) inside this gate's derived surface and (b) outside the shipped AA4 lint surface
    (`test_aa4_suite_lint._derive_aa4_lint_surface`, imported rather than reimplemented, because
    the comparison is only meaningful against the *same* derivation the shipped gate uses) --
    together, "W6's population was ungated and is now gated," stated as an assertion that can
    fail on both legs (WR-04, WR-05): leg (a) is checked against `_W6_D8_BASENAMES`, declared
    independently of `tracked` rather than derived from it by comprehension, so a missing member
    is visible; leg (b) is checked two-sidedly, proving the set-difference operation
    discriminates in both directions rather than only ever returning non-empty. The remainder of
    the tracked surface outside the shipped AA4 surface is pinned as a floor of 52, not an
    equality (plan `10-09`'s precedent), so this test catches shrinkage without breaking the day
    unrelated Wave 2D work becomes tracked and legitimately grows the surface.
    """
    from test_aa4_suite_lint import _derive_aa4_lint_surface

    tracked = _tracked_python_surface()
    aa4_lint_surface = _derive_aa4_lint_surface()

    assert len(_W6_D8_BASENAMES) == 6, f"expected 6 d8_* basenames, found {len(_W6_D8_BASENAMES)}"
    d8_population = {f"tests/{name}" for name in _W6_D8_BASENAMES}
    missing = d8_population - tracked
    assert not missing, f"W6's d8_* population is not inside this gate's surface: {sorted(missing)}"
    assert not (d8_population & aa4_lint_surface), (
        "d8_* population overlaps the shipped AA4 lint surface -- W6's population must remain "
        "outside it"
    )

    outside_aa4 = tracked - aa4_lint_surface
    assert len(outside_aa4) >= 52, (
        f"tracked-surface-minus-AA4-lint-surface floor breached: {len(outside_aa4)} < 52"
    )

    # Non-vacuity, mandatory (WR-04's own closed hole): a synthetic d8_-named entry that is NOT
    # tracked must produce a non-empty difference against `tracked`, proving the membership
    # check can fail rather than being a restatement of "this is a subset of itself."
    synthetic_untracked_d8_population = {"tests/d8_not_actually_tracked_anywhere.py"}
    assert synthetic_untracked_d8_population - tracked

    # Non-vacuity, mandatory (WR-05's own closed hole): the same set-difference operation must
    # yield EMPTY for a real AA4-surface member and non-empty for a genuine non-member --
    # discrimination in both directions, which the single-sided form did not prove.
    a_real_aa4_member = next(iter(aa4_lint_surface))
    assert not ({a_real_aa4_member} - aa4_lint_surface)
    synthetic_outside = {"tests/not_in_the_aa4_surface_at_all.py"} - aa4_lint_surface
    assert synthetic_outside


# ---- Task 3 of plan 12-13: WR-06 -- the display-width assumption made executable --------------


def _has_tab_or_wide_character(line: str) -> bool:
    """True if `line` contains a tab character or a character whose `unicodedata.east_asian_width`
    is `W` (wide) or `F` (fullwidth) -- the two cases where a Unicode code-point count
    (`_over_length_line_numbers`'s own measurement) and ruff's own display-column count diverge
    (WR-06). A pure function, no I/O.
    """
    return any(char == "\t" or unicodedata.east_asian_width(char) in ("W", "F") for char in line)


# The eight code points Python's built-in per-line split treats as a line terminator but ruff
# 0.16.3 does not (GR-05, `_physical_lines`'s own docstring). Built from `chr()` calls, never as
# source literals
# -- one of these characters written literally into this file's own text would make the sweep
# below report this very file, the same reason `_has_tab_or_wide_character`'s synthetic control
# uses `chr(0xFF21)` rather than a literal fullwidth character.
_DIVERGENT_LINE_TERMINATORS: frozenset[str] = frozenset(
    {
        chr(0x0B),
        chr(0x0C),
        chr(0x1C),
        chr(0x1D),
        chr(0x1E),
        chr(0x85),
        chr(0x2028),
        chr(0x2029),
    }
)


def _has_divergent_line_terminator(line: str) -> bool:
    """True if `line` contains one of the eight code points in `_DIVERGENT_LINE_TERMINATORS` --
    the characters Python's built-in per-line split breaks on that ruff does not (GR-05). A pure
    function, no I/O, so it can be driven directly by both the real sweep below and its inline
    synthetic non-vacuity control.
    """
    return any(char in _DIVERGENT_LINE_TERMINATORS for char in line)


def test_the_swept_surfaces_contain_no_tab_or_wide_character() -> None:
    """WR-06/GR-05: this test now pins two independent measurement divergences as absent from
    both the gated (`src/`+`tests/`) and ungated (`scripts/`) surfaces, driven by two named
    predicates. WR-06: `_over_length_line_numbers` counts Unicode code points, but ruff's own
    E501 counts display columns -- the two agree only while every swept line is tab-free and
    single-width; measured this session: zero tabs and zero East-Asian-wide/fullwidth characters
    across both surfaces. GR-05: `_physical_lines` (used throughout this file since plan `12-17`)
    still leaves one channel where the sweep and ruff could disagree about where a line *ends*
    if one of the eight divergent terminator code points arrived inside a line's own text
    without itself being a terminator ruff recognises -- measured this session: zero occurrences
    across both surfaces (`_has_divergent_line_terminator`). A tab-indented or wide-character
    line, or a line carrying a divergent terminator character, would be silent to this gate's
    code-point count while ruff itself reports it -- the wrong direction for a regression gate --
    and would also make `_PINNED_UNGATED_E501_LINE_COUNT`/`_PINNED_UNGATED_E501_FILE_COUNT`
    under-report.
    """
    tab_or_wide_offenders: list[str] = []
    divergent_terminator_offenders: list[str] = []
    for entry in sorted(_tracked_python_surface() | _ungated_tracked_python_surface()):
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        for number, line in enumerate(_physical_lines(text), start=1):
            if _has_tab_or_wide_character(line):
                tab_or_wide_offenders.append(f"{entry}:{number}")
            if _has_divergent_line_terminator(line):
                divergent_terminator_offenders.append(f"{entry}:{number}")
    assert not tab_or_wide_offenders, (
        "tab or East-Asian-wide/fullwidth character found -- the code-point count no longer "
        f"equals display width and both the sweep and the ungated pin are now under-reporting: "
        f"{tab_or_wide_offenders}"
    )
    assert not divergent_terminator_offenders, (
        "a character Python's built-in per-line split treats as a line terminator but ruff "
        "does not was found inside a physical line -- this makes the sweep and ruff disagree "
        f"about where that line ends, and both the sweep and the ungated pin are now "
        f"unreliable near it: {divergent_terminator_offenders}"
    )

    # Non-vacuity, mandatory: the same predicate must fire on a synthetic tabbed string and on a
    # synthetic wide character, proving it discriminates rather than trivially passing. The wide
    # character is built via chr() rather than written as a literal, so this test's own source
    # line is never itself a member of the population the sweep above checks.
    synthetic_fullwidth_char = chr(0xFF21)  # FULLWIDTH LATIN CAPITAL LETTER A
    assert _has_tab_or_wide_character("has\ta\ttab")
    assert _has_tab_or_wide_character("has a wide " + synthetic_fullwidth_char + " character")
    assert not _has_tab_or_wide_character("no tab or wide character here")

    # Non-vacuity, mandatory (GR-05's own closed hole): the divergent-terminator predicate must
    # fire on a synthetic string carrying a form feed (chr(0x0C)) and must not fire on ordinary
    # text, proving it discriminates rather than trivially passing or trivially failing.
    assert _has_divergent_line_terminator("before" + chr(0x0C) + "after")
    assert not _has_divergent_line_terminator("no divergent terminator here")


# ---- Task 3: D12-19's naming exemption and its consequence, each asserted directly --------------


def test_this_gate_file_is_outside_the_aa4_suite_surface() -> None:
    """D12-19: this file's own `subprocess` import must stay structurally outside
    `test_aa4_suite_offline.test_suite_wide_network_capable_imports_are_confined`'s
    exact-dict-equality assertion, so `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` never has to be
    widened for this file. Pinned against the real derivation, `_derive_aa4_suite_surface()`,
    not merely against a restatement of the naming rule that governs it.
    """
    from test_aa4_suite_offline import _derive_aa4_suite_surface, _is_aa4_suite_member

    own_path = Path(__file__).resolve()
    own_entry = own_path.relative_to(REPO_ROOT).as_posix()
    own_name = own_path.name

    assert not own_name.startswith(("aa4_", "test_aa4_"))
    assert not _is_aa4_suite_member(own_entry, own_name)
    assert own_entry not in _derive_aa4_suite_surface()

    # Non-vacuity, mandatory: the same predicate and derivation must report the opposite for a
    # real AA4-surface member, proving they discriminate rather than always returning False.
    assert _is_aa4_suite_member("tests/test_aa4_suite_lint.py", "test_aa4_suite_lint.py")
    assert "tests/test_aa4_suite_lint.py" in _derive_aa4_suite_surface()


def _imported_top_level_modules(source_text: str) -> set[str]:
    """The set of top-level module names `source_text` imports -- the first dotted component of
    each `import` alias, and of each `from ... import` module where it is not `None`. A pure
    function: `ast.parse` plus a walk, no I/O.
    """
    import ast

    tree = ast.parse(source_text)
    modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                modules.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            modules.add(node.module.split(".")[0])
    return modules


def test_the_lint_config_pin_file_imports_no_subprocess() -> None:
    """D12-19's consequence: `tests/test_aa4_suite_lint.py` (the LINT-01 config pin file) must
    stay `subprocess`-free, so its sanctioned network-capable-import entry can remain
    `frozenset({"importlib"})` and nothing shipped is widened. The shipped
    `test_suite_wide_network_capable_imports_are_confined` catches a *spurious* widening of
    `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` by exact equality, but it cannot catch a genuine new
    import paired with a matching widening.

    This test only *narrows* that gap, it does not close it (WR-08): `_imported_top_level_
    modules` is a static `ast.Import`/`ast.ImportFrom` walk, and `importlib.import_module(
    "subprocess")` -- a dynamic import this file's own one sanctioned network-capable import,
    `importlib`, makes available -- evades a static walk entirely. The source-text assertion
    below blocks that one dynamic route directly (`import_module` and `__import__` are both
    source-text-absent from the pin file today), but a sufficiently indirect dynamic import
    (e.g. built from a concatenated or computed string) could still evade both checks.
    """
    pin_file = REPO_ROOT / "tests" / "test_aa4_suite_lint.py"
    source_text = pin_file.read_text(encoding="utf-8")
    modules = _imported_top_level_modules(source_text)
    assert "subprocess" not in modules, (
        "D12-19: tests/test_aa4_suite_lint.py must never import subprocess -- the "
        "subprocess-using line-length gate lives in this file instead, precisely so this one "
        "does not have to"
    )
    assert "import_module" not in source_text and "__import__" not in source_text, (
        "D12-19/WR-08: tests/test_aa4_suite_lint.py's source now contains a dynamic-import "
        "route (import_module or __import__) the static ast walk above cannot see -- "
        "investigate whether subprocess is now reachable dynamically"
    )

    # Non-vacuity, mandatory: the same extractor must report `subprocess` for both import
    # shapes on a synthetic source string, proving it sees both forms rather than only one.
    synthetic_source = "import subprocess\nfrom subprocess import run\n"
    assert "subprocess" in _imported_top_level_modules(synthetic_source)
