"""CONTROL-03's continuous gate (D11-09): a module-level constant carrying a claim about being
enforced -- "cross-checked", "duplicated", "proven", and their siblings, word-boundary anchored so
the check never self-matches this project's own package name `hayes_verify` -- must carry a
`# enforced-by: tests/<module>.py::<test_name>` marker whose named test genuinely references the
constant. WARNING-1 is the defect this closes: `stream_portfolio_reader._REASON_PREFIX_BY_STREAM`'s
comment cited `tests/test_stream_portfolio_reader.py::
test_the_reason_vocabularies_do_not_overlap_across_streams`, a real, collected, passing test that
never reads the table it claimed to check.

**This file is Phase 11's own stem-scoped gate, written rather than widening Phase 9's or Phase
10's.** `tests/test_portfolio_phase_governance.py` (Phase 9) and
`tests/test_portfolio_envelope_boundary_agreement.py` (Phase 10) are both closed prior-phase gates;
this repository's standing convention (06-CONTEXT.md, restated at
`tests/test_portfolio_phase_governance.py`'s own module docstring) is to copy the sweep mechanism
and scope it to the new phase's own surface, never to extend a closed gate in place. This file is
that copy for CONTROL-03.

**Marker spelling (Claude's discretion, 11-CONTEXT.md D11-09/D11-13, recorded in
`11-02-SUMMARY.md`):** `# enforced-by: tests/<module>.py::<test_name>` -- the file half makes
resolution unambiguous, one test per marker line, the line repeatable if a constant ever needs more
than one citation.

**Premise correction (11-RESEARCH.md § Premise Conflicts #1, carried into this file so a future
reader does not have to re-derive it from a planning document).** Only one of Phase 9's three
sweeps reaches a new `tests/test_portfolio_*.py` file automatically: the name-marker-collision
sweep, `tests/test_portfolio_phase_governance.py::
test_no_phase_nine_file_name_collides_with_a_prior_phase_marker`, which globs `tests/test_portfolio_
*.py` live at collection time. Phase 9's interpreter-binding sweep and its two verdict-token sweeps
scope to `09-*-PLAN.md` under Phase 9's own planning directory and to `src/`/`schemas/`
respectively -- neither glob reaches this file. This file's own scoped bare-`python` check and its
verdict-token disposition are supplied later in this phase (plan 11-07), not here and not inherited.

**What this plan builds, and what it does not.** This file carries the eight-module discovery pin
(D11-14), the module-level-constant-plus-attached-claim-text analyser, the frozen claim-phrase
vocabulary (D11-09), and the `# enforced-by:` marker parser -- each with its own non-vacuity leg,
per this repository's standing rule that a control never observed to fire proves nothing
(`CLAUDE.md`). It does **not** yet resolve a marker's named test against the real collected test
surface, walk that test's own call graph for a genuine name-reference to the constant, or run the
analyser against the real eight-module surface -- those are plan 11-03's and plan 11-07's halves.
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

from test_aa4_suite_lint import _PRIOR_PHASE_NAME_MARKERS

# ---------------------------------------------------------------------------------------------
# Task 1: the swept-module discovery pin (D11-14)
# ---------------------------------------------------------------------------------------------

_ENFORCED_CLAIM_REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

# The two glob stems D11-11's eight-module surface spans. Kept as its own named constant so the
# two literal `.glob(...)` calls inside `_swept_module_files` below can be asserted, at runtime,
# never to have drifted from what this tuple declares -- a fresh `Path.glob` per D11-14's own
# discipline, never an import of `_portfolio_module_files()` (`tests/test_portfolio_phase_
# governance.py`), which only reaches the `portfolio_*.py` half of this surface.
_SWEPT_MODULE_STEM_GLOBS: Final[tuple[str, str]] = ("portfolio_*.py", "stream_*.py")

# D11-14's declared side of the discovery pin: the eight modules this phase's own retrofit-blast-
# radius measurement (11-RESEARCH.md § Retrofit Blast Radius) swept, typed out by hand rather than
# derived -- a pin that compared a derivation to itself would prove nothing.
_SWEPT_MODULE_STEMS: Final[frozenset[str]] = frozenset(
    {
        "portfolio_certification_gate",
        "portfolio_coverage_matrix",
        "stream_adapter_aa4",
        "stream_adapter_cpp3",
        "stream_adapter_ruby",
        "stream_git_object_provider",
        "stream_identity_authority",
        "stream_portfolio_reader",
    }
)


def _swept_module_files() -> tuple[Path, ...]:
    """Every `src/hayes_verify/portfolio_*.py` or `src/hayes_verify/stream_*.py` module, derived
    from the tree rather than a hand-written enumeration -- the "derive from a glob, assert it
    non-empty" discipline `tests/test_portfolio_phase_governance.py::_portfolio_module_files`
    already uses, widened to both stems. The `set()` union is required because a file could in
    principle match both globs at once, which would otherwise double-count it."""
    src_dir = _ENFORCED_CLAIM_REPO_ROOT / "src" / "hayes_verify"
    discovered = set(src_dir.glob("portfolio_*.py")) | set(src_dir.glob("stream_*.py"))
    assert _SWEPT_MODULE_STEM_GLOBS == ("portfolio_*.py", "stream_*.py"), (
        "the two literal glob calls above drifted from the declared _SWEPT_MODULE_STEM_GLOBS tuple"
    )
    files = tuple(sorted(discovered))
    assert files, "swept module surface derivation found nothing -- vacuous derivation"
    return files


def _discovery_drift(
    discovered: frozenset[str], expected: frozenset[str]
) -> tuple[frozenset[str], frozenset[str]]:
    """`(missing, unexpected)` -- `expected - discovered` and `discovered - expected`. Factoring
    the comparison out of `_swept_module_files` is what lets the non-vacuity leg below drive it
    against synthetic sets without touching the filesystem at all."""
    return (expected - discovered, discovered - expected)


def test_the_swept_module_surface_equals_the_declared_eight_modules() -> None:
    """T-11-02-a's enforcing check. Pins the real, glob-derived surface `==` to `_SWEPT_MODULE_
    STEMS` via `_discovery_drift`, so a swept surface that silently shrinks to zero -- the
    WARNING-1 shape reproduced inside its own fix -- or that quietly narrows by even one module is
    caught rather than passing green over nothing. The separate `len(...) == 8` assertion catches
    the orthogonal failure mode: a stem that gained a second, duplicate path on disk."""
    discovered_files = _swept_module_files()
    discovered_stems = frozenset(path.stem for path in discovered_files)
    missing, unexpected = _discovery_drift(discovered_stems, _SWEPT_MODULE_STEMS)
    assert (missing, unexpected) == (frozenset(), frozenset()), (
        f"swept module surface drifted from the declared eight -- missing: {sorted(missing)}, "
        f"unexpected: {sorted(unexpected)}"
    )
    assert len(discovered_files) == 8, (
        f"expected exactly 8 swept module files, found {len(discovered_files)}: "
        f"{[str(path) for path in discovered_files]} -- a stem that silently gained a duplicate "
        f"path would inflate this count without changing the stem set checked above"
    )


def test_the_swept_module_discovery_pin_is_not_vacuous() -> None:
    """T-11-02-b's enforcing check, D11-14's own required non-vacuity leg -- its own adjacent
    function, never inlined into the positive test above, per this repository's house rule. Drives
    `_discovery_drift` over two in-test synthetic sets, touching no filesystem: a narrowed
    *discovered* set must report exactly the dropped stem missing and nothing unexpected; a
    widened *discovered* set must report exactly the added stem unexpected and nothing missing."""
    narrowed = _SWEPT_MODULE_STEMS - {"stream_portfolio_reader"}
    missing, unexpected = _discovery_drift(narrowed, _SWEPT_MODULE_STEMS)
    assert missing == frozenset({"stream_portfolio_reader"}), sorted(missing)
    assert unexpected == frozenset(), sorted(unexpected)

    widened = _SWEPT_MODULE_STEMS | {"portfolio_synthetic_ninth"}
    missing, unexpected = _discovery_drift(widened, _SWEPT_MODULE_STEMS)
    assert missing == frozenset(), sorted(missing)
    assert unexpected == frozenset({"portfolio_synthetic_ninth"}), sorted(unexpected)


def test_the_gate_file_name_clears_every_prior_phase_name_marker() -> None:
    """D11-12's own stated prerequisite, made a permanent check rather than a one-time planning
    observation. Importing `_PRIOR_PHASE_NAME_MARKERS` by name (T-11-02-k's enforcing check) means
    a rename or removal of that tuple fails this file at collection, not silently; the non-empty
    assertion means an emptied tuple fails loudly here too, rather than letting the collision check
    pass vacuously over nothing."""
    assert _PRIOR_PHASE_NAME_MARKERS, (
        "the imported prior-phase name marker tuple is empty -- this check would pass vacuously"
    )
    this_file_name = Path(__file__).name
    colliding = [marker for marker in _PRIOR_PHASE_NAME_MARKERS if marker in this_file_name]
    assert colliding == [], (
        f"this gate file's own name collides with prior-phase marker(s): {colliding}"
    )
