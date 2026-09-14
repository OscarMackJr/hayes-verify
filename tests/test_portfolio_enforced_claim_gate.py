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

**What this file carries, and what it does not (updated by plan 11-03).** Plan 11-02 built the
eight-module discovery pin (D11-14), the module-level-constant-plus-attached-claim-text analyser,
the frozen claim-phrase vocabulary (D11-09), and the `# enforced-by:` marker parser. Plan 11-03
(this addition) built marker *resolution* against the real collected test surface
(`_marker_resolution_failure`) and the constant-name reference walk (D11-10,
`_constant_is_referenced_by`), following helpers the named test calls -- proven against the real
historical WARNING-1 citation, which resolves cleanly and is still caught, discharging
`11-VALIDATION.md`'s first historical regression case. Each of these carries its own non-vacuity
leg, per this repository's standing rule that a control never observed to fire proves nothing
(`CLAUDE.md`). Plan 11-07 (below) runs the analyser, resolver, and reference walk together against
the real eight-module surface as an *enforcing* (not merely measuring) sweep.

**Plan 11-07: this file's own interpreter-binding check, and the disclosed verdict-token
non-coverage.** Run this file with
`./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q` -- always
bound to this repository's own venv, never bare `python` (T-1-28): a sibling worktree at
`C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src` shadows `hayes_verify` on the system
interpreter, so a bare invocation silently analyses and tests the wrong tree. This file names its
own bare-`python` check, `test_this_gate_file_names_no_bare_python_invocation` below, rather than
inheriting one, because D11-12's premise that Phase 9's sweeps already reach a new
`portfolio_`-stemmed test file is only true for the name-marker-collision sweep documented above;
Phase 9's interpreter-binding sweep is scoped to its own `09-*-PLAN.md` documents and does not
reach this file. The check imports `_bare_python_invocations`/`_python_invocations` bare from
`tests/test_d8_closure_interpreter_binding.py` and scopes them to this one file, never widening
Phase 6's or Phase 9's scanner onto `tests/` generally. Phase 9's two verdict-token sweeps
(rooted at `src/` and `schemas/`) are separately, deliberately **not** reproduced here -- an
`accept` disposition, recorded in `11-CLAIM-INVENTORY.md` and plan 11-08's decision record: D9-05's
ban exists so production artifacts and schemas never emit a portfolio verdict, and a test file
emits no artifact and reaches no reader of a verdict, so extending that ban to `tests/` would widen
a closed phase's rationale rather than copy-and-scope it.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import Final, NamedTuple

from test_aa4_suite_lint import _PRIOR_PHASE_NAME_MARKERS
from test_d8_closure_interpreter_binding import _bare_python_invocations, _python_invocations

# Imported rather than re-derived (11-PATTERNS.md's import-don't-copy rule): these four are
# generic analysis primitives with no phase-specific knowledge baked in -- 10-06's call-graph
# closure and 10-08's citation-resolution trio. `_CITATION_SOURCE_FILES` is deliberately NOT
# imported alongside them: it is scope-specific to Phase 10's own citations (10-BOUNDARY-
# DECISIONS.md's cross-file resolution surface), and this gate's markers always name their own
# file explicitly, so it needs no equivalent.
from test_portfolio_envelope_boundary_agreement import (
    _called_names_within,
    _cited_test_names,
    _collected_test_function_names,
    _test_module_stems,
)

# ---------------------------------------------------------------------------------------------
# Task 1: the swept-module discovery pin (D11-14)
# ---------------------------------------------------------------------------------------------

_ENFORCED_CLAIM_REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

# The three glob stems D11-11's module surface spans. Kept as its own named constant so the
# three literal `.glob(...)` calls inside `_swept_module_files` below can be asserted, at runtime,
# never to have drifted from what this tuple declares -- a fresh `Path.glob` per D11-14's own
# discipline, never an import of `_portfolio_module_files()` (`tests/test_portfolio_phase_
# governance.py`), which only reaches the `portfolio_*.py` half of this surface.
# `demo0_*.py` was added by Phase 15 plan `15-09` to bring `src/hayes_verify/demo0_*.py` inside
# this sweep (D15-12) -- a widening of coverage, which is a strengthening TEST-03 permits, not a
# weakening it forbids.
_SWEPT_MODULE_STEM_GLOBS: Final[tuple[str, str, str]] = (
    "portfolio_*.py",
    "stream_*.py",
    "demo0_*.py",
)

# D11-14's declared side of the discovery pin: the eight modules this phase's own retrofit-blast-
# radius measurement (11-RESEARCH.md § Retrofit Blast Radius) swept, typed out by hand rather than
# derived -- a pin that compared a derivation to itself would prove nothing. The five `demo0_*`
# stems below were added by Phase 15 plan `15-09` (D15-12), typed out by hand for the same reason.
# Phase 16 plan `16-01` added `demo0_control_support_matrix`, a widening of coverage that TEST-03
# permits -- the count below moves from thirteen to fourteen in the same commit.
# Phase 17 plan `17-01` added `demo0_execution_path_reconciliation`, a further widening of
# coverage TEST-03 permits -- the count below moves from fourteen to fifteen in the same commit.
# Phase 17 plan `17-04` added `demo0_external_target_criteria`, a further widening of coverage
# TEST-03 permits -- the count below moves from fifteen to sixteen in the same commit.
# Phase 18 plan `18-01` added `demo0_component_reuse_matrix`, a further widening of coverage
# TEST-03 permits -- the count below moves from sixteen to seventeen in the same commit.
# Phase 18 plan `18-03` added `demo0_runtime_gap_matrix`, a further widening of coverage TEST-03
# permits -- the count below moves from seventeen to eighteen in the same commit.
# Phase 19 plan `19-01` added `demo0_summary` and `demo0_report`, a further widening of coverage
# TEST-03 permits -- the count below moves from eighteen to twenty in the same commit.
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
        "demo0_git_reader",
        "demo0_source_classifier",
        "demo0_population_gate",
        "demo0_component_discovery",
        "demo0_authority_record",
        "demo0_control_support_matrix",
        "demo0_execution_path_reconciliation",
        "demo0_external_target_criteria",
        "demo0_component_reuse_matrix",
        "demo0_runtime_gap_matrix",
        "demo0_summary",
        "demo0_report",
    }
)


def _swept_module_files() -> tuple[Path, ...]:
    """Every `src/hayes_verify/portfolio_*.py`, `src/hayes_verify/stream_*.py`, or
    `src/hayes_verify/demo0_*.py` module, derived from the tree rather than a hand-written
    enumeration -- the "derive from a glob, assert it non-empty" discipline
    `tests/test_portfolio_phase_governance.py::_portfolio_module_files` already uses, widened to
    all three stems (the third by Phase 15 plan `15-09`, D15-12). The `set()` union is required
    because a file could in principle match more than one glob at once, which would otherwise
    double-count it."""
    src_dir = _ENFORCED_CLAIM_REPO_ROOT / "src" / "hayes_verify"
    discovered = (
        set(src_dir.glob("portfolio_*.py"))
        | set(src_dir.glob("stream_*.py"))
        | set(src_dir.glob("demo0_*.py"))
    )
    assert _SWEPT_MODULE_STEM_GLOBS == ("portfolio_*.py", "stream_*.py", "demo0_*.py"), (
        "the three literal glob calls above drifted from the declared "
        "_SWEPT_MODULE_STEM_GLOBS tuple"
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
    caught rather than passing green over nothing. The separate `len(...) == 20` assertion catches
    the orthogonal failure mode: a stem that gained a second, duplicate path on disk.

    **On the "eight" in this function's name.** "Eight" is the historical Phase 11 surface this
    test was named for. Phase 15 plan `15-09` (D15-12) widened `_SWEPT_MODULE_STEM_GLOBS` to add
    a third glob, `demo0_*.py`, bringing the swept surface to 13 modules (the original eight plus
    five `demo0_*` modules); Phase 16 plan `16-01` added a sixth `demo0_*` module, bringing the
    swept surface to 14; Phase 17 plan `17-01` added a seventh `demo0_*` module, bringing the
    swept surface to 15; Phase 17 plan `17-04` added an eighth `demo0_*` module, bringing the
    swept surface to 16; Phase 18 plan `18-01` added a ninth `demo0_*` module, bringing the swept
    surface to 17; Phase 18 plan `18-03` added a tenth `demo0_*` module, bringing the swept
    surface to 18; Phase 19 plan `19-01` added an eleventh and twelfth `demo0_*` module
    (`demo0_summary`, `demo0_report`), bringing the swept surface to 20. The name is deliberately
    **not** renamed to match: it is cited by identifier in five closed Phase 11 planning
    documents -- `11-02-PLAN.md` (twice, including the T-11-02-a threat register row),
    `11-CLAIM-INVENTORY.md`, `11-SECURITY.md` (the T-11-02-a mitigation cell), `11-VALIDATION.md`,
    and `11-VERIFICATION.md`. Renaming it would invalidate five closed citations, the same class
    of breakage the Lane E append-only rule exists to avoid. The T-11-02-a threat this test
    enforces -- a swept surface that silently narrows or widens without the constant being updated
    to match -- is unchanged by the widening; this test still enforces it, now over 20 modules
    instead of 8."""
    discovered_files = _swept_module_files()
    discovered_stems = frozenset(path.stem for path in discovered_files)
    missing, unexpected = _discovery_drift(discovered_stems, _SWEPT_MODULE_STEMS)
    assert (missing, unexpected) == (frozenset(), frozenset()), (
        f"swept module surface drifted from the declared twenty -- missing: {sorted(missing)}, "
        f"unexpected: {sorted(unexpected)}"
    )
    assert len(discovered_files) == 20, (
        f"expected exactly 20 swept module files, found {len(discovered_files)}: "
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


# ---------------------------------------------------------------------------------------------
# Task 2: the constant-plus-attached-claim-text analyser, the frozen claim vocabulary (D11-09),
# and the `# enforced-by:` marker parser
# ---------------------------------------------------------------------------------------------


class ModuleConstant(NamedTuple):
    """One top-level `UPPER_SNAKE`/`_leading_underscore` constant found in a swept module, paired
    with the whole prose that claims something about it -- the contiguous `#` comment block
    immediately above it, plus any attribute docstring immediately below it, joined by a single
    space. `claim_text` is `""` when neither is present."""

    module_stem: str
    name: str
    lineno: int
    claim_text: str


# D11-09's frozen vocabulary: the ten word-boundary-anchored stems 11-RESEARCH.md validated,
# adopted verbatim (11-CONTEXT.md D11-09, recorded in this plan's own frontmatter and again in
# `11-02-SUMMARY.md`). Typed out, in this order, so `test_the_claim_vocabulary_is_frozen_and_
# word_boundary_anchored` has a declared side to pin `==` against -- narrowing this tuple to make
# the gate tractable later is exactly the failure mode this phase exists to prevent.
_CLAIM_PHRASE_STEMS: Final[tuple[str, ...]] = (
    r"cross-check\w*",
    r"duplicat\w*",
    r"enforc\w*",
    r"prove[sd]?",
    r"proven",
    r"proving",
    r"verif\w*",
    r"guarant\w*",
    r"assert(?:ed|s)?",
    r"consumed",
)

# The `\b` anchors are load-bearing, not stylistic: an unanchored `verif` root self-matches this
# project's own package name `hayes_verify` -- underscore is a `\w` character, so "hayes_verify"
# carries no internal word boundary for an unanchored root to land on, but the *anchored* pattern
# below still correctly refuses to match inside it, because `\bverif` requires the character
# immediately before "verif" to be a non-word character or the start of the string, and in
# "hayes_verify" that character is "_" -- itself a word character. This false positive was
# demonstrated in 11-RESEARCH.md against `stream_git_object_provider.py`'s
# `ALLOWED_GIT_ENV_NAMES` comment.
_CLAIM_PHRASE_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"\b(?:" + "|".join(_CLAIM_PHRASE_STEMS) + r")\b", re.IGNORECASE
)

# Four verbatim claim texts frozen as string literals, transcribed from the pre-retrofit tree
# (each comment block's lines, `#` markers preserved, joined by a single space -- exactly the
# shape `_contiguous_comment_block_above` below produces). Frozen copies, deliberately not
# re-read from the tree, precisely because plans 11-05 through 11-07 reword the originals; a
# vocabulary later narrowed to stop matching these would be caught here, not discovered live
# against a tree that has already changed out from under it.
_HISTORICAL_CLAIM_TEXTS: Final[tuple[str, ...]] = (
    # `_REASON_PREFIX_BY_STREAM`, src/hayes_verify/stream_portfolio_reader.py:123-127
    (
        "# D7-07's reason-code namespace prefixes, one per stream. Disjointness and totality "
        "(every code in # every stream's PRIMARY_REASON_PRECEDENCE starts with exactly its own "
        "prefix) is asserted and # shipped as tests/test_stream_portfolio_reader.py:: # "
        "test_the_reason_vocabularies_do_not_overlap_across_streams -- this module reuses that "
        "already- # proven prefix table rather than building a second one."
    ),
    # `PINNED_COMMIT`, src/hayes_verify/stream_adapter_aa4.py:52-55
    (
        '# Pinned identically to schemas/stream_manifest.json\'s own "aa4" entry (D7-01/D7-05). '
        "This module # cannot read that file -- it is pure -- so the pinned commit and artifact "
        "paths are declared here # as their own literal constants, deliberately duplicating the "
        "manifest's data rather than # deriving from it. Task 2's own fixture suite "
        "cross-checks these constants against the manifest."
    ),
    # `MODULE_NAME_BY_STREAM`, src/hayes_verify/stream_identity_authority.py:48-53
    (
        "# Duplicated here rather than imported from the three adapters, because importing any "
        "adapter (or # the reader) would break this module's own import closure of exactly "
        "`{__future__, typing}`. # `test_the_stream_tables_match_the_adapters` "
        "(tests/test_stream_identity_authority.py, created by # plan 08-06 Task 2) cross-checks "
        "all three of these tables against the adapters' own constants -- # the same "
        "duplicate-then-cross-check discipline `PINNED_COMMIT` and `ARTIFACT_PATHS` already "
        "carry # on every stream adapter."
    ),
    # `ENVELOPE_SCHEMA_VERSION`, src/hayes_verify/portfolio_certification_gate.py:73-81
    (
        "# Pinned to the value every stream adapter's own SCHEMA_VERSION constant carries "
        "# (stream_adapter_{aa4,ruby,cpp3}.py), and to the same value "
        "portfolio_coverage_matrix.py's own # ENVELOPE_SCHEMA_VERSION pins. This module cannot "
        "import an adapter without breaking its own # import closure of exactly {__future__, "
        "typing}, so the value is duplicated here rather than # derived, and cross-checked "
        "against the adapters' own constants by # tests/test_portfolio_certification_gate.py::"
        "test_the_certification_gate_tables_match_the_adapters # -- the same "
        "duplicate-then-cross-check discipline stream_identity_authority.py's own STREAM_IDS/ "
        "# MODULE_NAME_BY_STREAM tables (and portfolio_coverage_matrix.py's own copies of them) "
        "already # carry."
    ),
)

# D11-09's marker spelling (Claude's discretion, recorded in `11-02-SUMMARY.md`): explicit file
# plus test name, one test per marker line, the line repeatable if a constant ever needs more
# than one citation.
_ENFORCED_BY_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"#\s*enforced-by:\s*(tests/[A-Za-z0-9_]+\.py)::(test_[a-z0-9_]+)"
)


class MarkerCitation(NamedTuple):
    """One `# enforced-by: tests/<module>.py::<test_name>` marker match, in source order."""

    test_file: str
    test_name: str


def _contiguous_comment_block_above(lineno: int, source_lines: list[str]) -> str:
    """Starting at the line immediately above the constant at `lineno` (1-indexed AST `.lineno`,
    so index `lineno - 2` 0-indexed), walk upward while each line, stripped, still starts with
    `#`; collect the stripped lines (the `#` itself is kept -- `_enforced_by_markers_in` below
    needs it still present in the returned text to find an `# enforced-by:` marker inside a claim
    block), reverse to restore source order, and join with a single space. Joining with a space
    rather than concatenating is what keeps a claim word intact even when the original comment
    hyphen-wraps it across two lines (`already-` / `proven` on adjacent lines still reads as the
    separate token "proven" after the join, which is what the word-boundary claim-phrase pattern
    needs to see). Returns `""` when the line immediately above the constant is not a comment
    line at all -- a blank line or a code line stops the walk before it starts, and this is the
    only way a constant's `claim_text` half can come back empty from this helper."""
    index = lineno - 2
    if index < 0 or not source_lines[index].strip().startswith("#"):
        return ""
    collected: list[str] = []
    while index >= 0 and source_lines[index].strip().startswith("#"):
        collected.append(source_lines[index].strip())
        index -= 1
    collected.reverse()
    return " ".join(collected)


def _attribute_docstring_below(index: int, body: list[ast.stmt]) -> str:
    """`body[index]` is the constant's own statement inside `tree.body`; returns the string value
    of `body[index + 1]` when that next top-level statement is a bare string-literal `ast.Expr`
    (an attribute docstring), else `""`. This form has zero instances across the eight swept
    modules today, and is covered anyway because ROADMAP criterion 3 says a claim may be carried
    "by comment *or docstring*" -- leaving this form uncovered would create a one-line evasion
    path: move a claim below the assignment instead of above it, and a comment-only extractor
    would never see it again."""
    if index + 1 >= len(body):
        return ""
    following = body[index + 1]
    if (
        isinstance(following, ast.Expr)
        and isinstance(following.value, ast.Constant)
        and isinstance(following.value.value, str)
    ):
        return following.value.value
    return ""


def _module_level_constants(source_text: str, module_stem: str) -> tuple[ModuleConstant, ...]:
    """Every top-level `ast.Assign`/`ast.AnnAssign` in `source_text` whose target is an
    `ast.Name` that is `UPPER_SNAKE` or a leading-underscore upper name (`id.isupper() or
    (id.startswith("_") and id.lstrip("_").isupper())`), paired with its attached claim text.
    Iterates `tree.body` **by index only** -- never `ast.walk` -- so a same-named constant
    assigned inside a nested function or class body never leaks into the returned tuple; lowercase
    module-level assignments and non-`Name` targets (e.g. a tuple-unpacking assignment) are
    skipped the same way. `claim_text` is the comment block above joined with the attribute
    docstring below, separated by a single space when both are present, and `""` when neither
    is."""
    tree = ast.parse(source_text)
    source_lines = source_text.splitlines()
    constants: list[ModuleConstant] = []
    for index, stmt in enumerate(tree.body):
        if isinstance(stmt, ast.Assign):
            targets: list[ast.expr] = list(stmt.targets)
        elif isinstance(stmt, ast.AnnAssign):
            targets = [stmt.target]
        else:
            continue
        for target in targets:
            if not isinstance(target, ast.Name):
                continue
            name = target.id
            if not (name.isupper() or (name.startswith("_") and name.lstrip("_").isupper())):
                continue
            comment_block = _contiguous_comment_block_above(stmt.lineno, source_lines)
            docstring = _attribute_docstring_below(index, tree.body)
            claim_text = " ".join(part for part in (comment_block, docstring) if part)
            constants.append(
                ModuleConstant(
                    module_stem=module_stem, name=name, lineno=stmt.lineno, claim_text=claim_text
                )
            )
    return tuple(constants)


def _claim_phrases_in(text: str) -> frozenset[str]:
    """Lowercased set of every `_CLAIM_PHRASE_PATTERN` match found in `text`."""
    return frozenset(match.lower() for match in _CLAIM_PHRASE_PATTERN.findall(text))


def _enforced_by_markers_in(text: str) -> tuple[MarkerCitation, ...]:
    """Every `_ENFORCED_BY_PATTERN` match in `text`, in source order, as `MarkerCitation`
    values."""
    return tuple(
        MarkerCitation(test_file=match.group(1), test_name=match.group(2))
        for match in _ENFORCED_BY_PATTERN.finditer(text)
    )


def test_the_claim_vocabulary_is_frozen_and_word_boundary_anchored() -> None:
    """T-11-02-c and T-11-02-d's enforcing check. Pins `_CLAIM_PHRASE_STEMS` `==` to a literal
    written out again here, so narrowing the vocabulary later to make the gate tractable -- the
    exact failure mode this phase exists to prevent -- fails this test, not merely a code-review
    read; any genuine change to this tuple must be disclosed in the phase's decision record.
    Then proves the frozen pattern still fires on all four `_HISTORICAL_CLAIM_TEXTS`, naming
    whichever one failed, and proves the word-boundary anchoring holds against the demonstrated
    `hayes_verify` self-match regression."""
    assert _CLAIM_PHRASE_STEMS == (
        r"cross-check\w*",
        r"duplicat\w*",
        r"enforc\w*",
        r"prove[sd]?",
        r"proven",
        r"proving",
        r"verif\w*",
        r"guarant\w*",
        r"assert(?:ed|s)?",
        r"consumed",
    ), (
        "the claim-phrase vocabulary drifted from its frozen ten-stem pin -- narrowing this "
        "vocabulary to make the gate tractable is the exact failure mode this phase exists to "
        "prevent, and any genuine change here must be disclosed in the phase's decision record"
    )

    for historical_text in _HISTORICAL_CLAIM_TEXTS:
        assert _claim_phrases_in(historical_text), (
            f"the frozen claim-phrase pattern no longer fires on a historical claim text: "
            f"{historical_text!r}"
        )

    assert _claim_phrases_in("hayes_verify") == frozenset(), (
        "the vocabulary self-matched this project's own package name -- the word-boundary "
        "anchoring regressed"
    )
    assert (
        _claim_phrases_in("Copied verbatim from src/hayes_verify/aa4_git_object_provider.py")
        == frozenset()
    ), "the vocabulary self-matched a path containing this project's own package name"


def test_the_claim_text_extractor_reads_a_block_a_blank_line_boundary_and_an_attribute_docstring(
) -> None:
    """T-11-02-e and T-11-02-f's enforcing check. Drives `_module_level_constants` over an
    in-test Python source string (D11-13) containing: a constant with a six-line comment block
    above it; a second constant separated from that block by a blank line; a third constant with
    no comment but a bare string literal immediately below it; a lowercase module-level
    assignment; and a constant assigned inside a function body. Asserts the first constant's
    `claim_text` carries wording from the first of its six comment lines (proving the walker
    reaches all the way up, not just one line), the second's is `""` (proving the blank line
    stops the walk), the third's carries the docstring text (proving the attribute-docstring form
    is covered), and neither the lowercase name nor the function-scoped name appears in the
    returned tuple at all (proving the module-scope-only, by-index iteration)."""
    source = (
        "# Line one of a six-line comment block, claiming this table is cross-checked against\n"
        "# the adapter's own values so a drift here would be caught immediately by a paired\n"
        "# test rather than silently drifting apart from what it claims to duplicate, and this\n"
        "# same block keeps going for six total lines so the walker is proven not to stop\n"
        "# early at some arbitrary line count -- it must walk all the way from the assignment\n"
        "# below back up through every one of these six lines without skipping any.\n"
        "FIRST_CONSTANT: Final[int] = 1\n"
        "\n"
        "SECOND_CONSTANT: Final[int] = 2\n"
        "\n"
        "THIRD_CONSTANT: Final[int] = 3\n"
        '"claim text carried as an attribute docstring below the assignment, not a comment '
        'above it"\n'
        "\n"
        "lowercase_name = 4\n"
        "\n"
        "\n"
        "def _synthetic_function() -> None:\n"
        "    FUNCTION_SCOPED_CONSTANT = 5\n"
        "    return FUNCTION_SCOPED_CONSTANT\n"
    )
    constants = _module_level_constants(source, "synthetic_module")
    by_name = {constant.name: constant for constant in constants}

    assert set(by_name) == {"FIRST_CONSTANT", "SECOND_CONSTANT", "THIRD_CONSTANT"}, (
        f"expected exactly the three module-level upper-name constants, got {sorted(by_name)} "
        f"-- the lowercase and/or function-scoped names leaked into the returned tuple"
    )
    assert "Line one of a six-line comment block" in by_name["FIRST_CONSTANT"].claim_text, (
        by_name["FIRST_CONSTANT"].claim_text
    )
    assert by_name["SECOND_CONSTANT"].claim_text == "", (
        f"a blank line above the constant should stop the walk, got: "
        f"{by_name['SECOND_CONSTANT'].claim_text!r}"
    )
    assert (
        "attribute docstring below the assignment" in by_name["THIRD_CONSTANT"].claim_text
    ), by_name["THIRD_CONSTANT"].claim_text


def test_the_analyser_fires_on_a_synthetic_unmarked_claim() -> None:
    """T-11-02-g's enforcing check, D11-13's own required non-vacuity leg, its own separate
    adjacent function. Builds an in-test source string declaring `SYNTHETIC_TABLE` under a
    comment claiming it is cross-checked against the adapters, with no `# enforced-by:` marker,
    and proves the analyser classifies it as an unmarked claim -- non-empty `_claim_phrases_in`,
    empty `_enforced_by_markers_in` -- before plan 11-07 ever trusts this analyser against a real
    module. Then proves the detector discriminates rather than always firing: the same source
    with an `# enforced-by:` marker added returns exactly one `MarkerCitation` naming the marker's
    two field values."""
    unmarked_source = (
        "# This table is cross-checked against the adapters, keeping the two in agreement.\n"
        "SYNTHETIC_TABLE: Final[dict[str, str]] = {}\n"
    )
    unmarked_constants = _module_level_constants(unmarked_source, "synthetic_module")
    assert len(unmarked_constants) == 1, unmarked_constants
    unmarked_claim_text = unmarked_constants[0].claim_text
    assert _claim_phrases_in(unmarked_claim_text), (
        "the synthetic unmarked claim did not fire the claim-phrase detector -- the analyser is "
        "not proven capable of catching it"
    )
    assert _enforced_by_markers_in(unmarked_claim_text) == (), (
        "the unmarked synthetic source should carry no enforced-by marker"
    )

    marked_source = (
        "# This table is cross-checked against the adapters, keeping the two in agreement.\n"
        "# enforced-by: tests/test_synthetic.py::test_synthetic_check\n"
        "SYNTHETIC_TABLE: Final[dict[str, str]] = {}\n"
    )
    marked_constants = _module_level_constants(marked_source, "synthetic_module")
    assert len(marked_constants) == 1, marked_constants
    marked_claim_text = marked_constants[0].claim_text
    assert _claim_phrases_in(marked_claim_text), (
        "adding the marker line should not remove the claim phrase from the block"
    )
    citations = _enforced_by_markers_in(marked_claim_text)
    assert citations == (
        MarkerCitation(test_file="tests/test_synthetic.py", test_name="test_synthetic_check"),
    ), citations


# ---------------------------------------------------------------------------------------------
# Plan 11-03 Task 1: marker resolution against the real collected test surface
# ---------------------------------------------------------------------------------------------


def _resolution_cache_for(test_file: str) -> frozenset[str]:
    """Every top-level `test_`-prefixed function name collected from `test_file` (a `tests/...`
    relative path string, matching a marker's own `test_file` field, resolved against
    `_ENFORCED_CLAIM_REPO_ROOT`), or an empty frozenset when that path does not exist. A real file
    with zero `test_` functions would also return an empty frozenset, indistinguishable from a
    missing file from this helper alone -- `_marker_resolution_failure` below makes the
    file-exists check itself, once, and does not infer it from this return value."""
    path = _ENFORCED_CLAIM_REPO_ROOT / test_file
    if not path.is_file():
        return frozenset()
    return _collected_test_function_names(path.read_text(encoding="utf-8"))


def _marker_resolution_failure(citation: MarkerCitation) -> str | None:
    """`None` when `citation.test_file` exists under `_ENFORCED_CLAIM_REPO_ROOT` **and**
    `citation.test_name` is among that file's collected top-level `test_` function names.
    Otherwise a one-line, human-readable failure string naming which half failed -- so plan
    11-07's real-surface offender report can tell a missing file apart from a present file whose
    collected names simply do not include the cited test (which is also what a marker naming a
    real test in the *wrong* file looks like: the file exists, the name just is not in it)."""
    path = _ENFORCED_CLAIM_REPO_ROOT / citation.test_file
    if not path.is_file():
        return (
            f"enforced-by marker names a file that does not exist: {citation.test_file} "
            f"(cited test: {citation.test_name})"
        )
    collected = _resolution_cache_for(citation.test_file)
    if citation.test_name not in collected:
        return (
            f"enforced-by marker names a test not found in {citation.test_file}: "
            f"{citation.test_name}"
        )
    return None


def test_the_imported_citation_helpers_still_behave_as_this_gate_assumes() -> None:
    """T-11-03-e's enforcing check. This gate depends on four helpers imported bare from Phase
    10's `test_portfolio_envelope_boundary_agreement.py`, a file this phase does not own and does
    not freeze -- so their contract is re-pinned at this file's own boundary, re-running 10-08's
    four non-vacuity legs (`test_portfolio_envelope_boundary_agreement.py:2501-2553`) against this
    gate's own `_marker_resolution_failure`, not merely re-reading Phase 10's own passing test.
    Leg 1: an invented, prefixed name is extracted and fails resolution. Leg 2: a real, shipped
    name resolves cleanly. Leg 3: an invented, *unprefixed* name is still extracted and still
    fails resolution -- proving the `\\btest_` widening is real rather than scoped to a fixed
    prefix. Leg 4: a comment block written in this repo's real citation style yields the function
    name and not the module stem it lives in. Also asserts `_test_module_stems()` is non-empty so
    leg 4 cannot pass vacuously over an empty stem set."""
    stems = _test_module_stems()
    assert stems, "the imported test-module-stem derivation found nothing -- vacuous derivation"

    # Leg 1: an invented, prefixed name is extracted and fails resolution.
    invented_name = "test_the_enforced_claim_gate_invented_name"
    offender_cited = _cited_test_names(
        f"this synthetic marker cites `{invented_name}` as its enforcing check.", stems
    )
    assert offender_cited == frozenset({invented_name}), offender_cited
    assert (
        _marker_resolution_failure(
            MarkerCitation(
                test_file="tests/test_stream_identity_authority.py", test_name=invented_name
            )
        )
        is not None
    ), "an invented test name must not resolve"

    # Leg 2: the real, shipped name resolves cleanly.
    real_name = "test_the_stream_tables_match_the_adapters"
    real_cited = _cited_test_names(
        f"this synthetic marker cites `{real_name}`, which genuinely exists.", stems
    )
    assert real_cited == frozenset({real_name}), real_cited
    assert (
        _marker_resolution_failure(
            MarkerCitation(test_file="tests/test_stream_identity_authority.py", test_name=real_name)
        )
        is None
    ), "a real, shipped test name in its own real file must resolve"

    # Leg 3: an invented, unprefixed name is still extracted and still fails resolution.
    invented_unprefixed = "test_nothing_here_at_all"
    unprefixed_cited = _cited_test_names(
        f"this synthetic marker cites `{invented_unprefixed}` as its enforcing check.", stems
    )
    assert unprefixed_cited == frozenset({invented_unprefixed}), unprefixed_cited
    assert (
        _marker_resolution_failure(
            MarkerCitation(
                test_file="tests/test_stream_identity_authority.py",
                test_name=invented_unprefixed,
            )
        )
        is not None
    ), "an invented unprefixed test name must not resolve either"

    # Leg 4: a comment block written in this repo's real citation style yields the function name,
    # not the module stem it lives in -- proving the stem exclusion discriminates.
    stem_and_function = (
        "# enforced-by: tests/test_stream_identity_authority.py::"
        "test_the_stream_tables_match_the_adapters"
    )
    stem_and_function_cited = _cited_test_names(stem_and_function, stems)
    assert "test_the_stream_tables_match_the_adapters" in stem_and_function_cited, (
        stem_and_function_cited
    )
    assert "test_stream_identity_authority" not in stem_and_function_cited, (
        stem_and_function_cited
    )


def test_a_marker_naming_a_real_test_in_the_wrong_file_is_not_resolved() -> None:
    """T-11-03-f's enforcing check. A marker's two halves -- its file and its test name -- must
    both resolve; the file half is load-bearing, not decorative. `test_the_stream_tables_match_
    the_adapters` is real and collected in `tests/test_stream_identity_authority.py`, but does not
    exist in `tests/test_stream_portfolio_reader.py`. A citation naming the right test in the
    wrong file must still fail resolution, or a spoofed marker pointing at an unrelated but real
    file would be silently accepted."""
    wrong_file_failure = _marker_resolution_failure(
        MarkerCitation(
            test_file="tests/test_stream_portfolio_reader.py",
            test_name="test_the_stream_tables_match_the_adapters",
        )
    )
    assert wrong_file_failure is not None, "naming the right test in the wrong file must fail"
    assert "test_stream_portfolio_reader.py" in wrong_file_failure, wrong_file_failure

    right_file_failure = _marker_resolution_failure(
        MarkerCitation(
            test_file="tests/test_stream_identity_authority.py",
            test_name="test_the_stream_tables_match_the_adapters",
        )
    )
    assert right_file_failure is None, right_file_failure


# ---------------------------------------------------------------------------------------------
# Plan 11-03 Task 2: the constant-name reference walk (D11-10)
# ---------------------------------------------------------------------------------------------


def _constant_is_referenced_by(test_source_text: str, test_name: str, constant_name: str) -> bool:
    """`True` only when `test_name`'s own body, or the body of any helper function reachable
    through `_called_names_within`'s transitive call-graph closure, contains an `ast.Name` whose
    `id == constant_name` or an `ast.Attribute` whose `attr == constant_name` -- both forms are
    checked because a constant may be reached either as a bare name (a direct import) or as
    `module.CONSTANT` (a module-alias attribute access). Returns `False` when `test_name` is
    absent from the module's own top-level def table; an unresolvable test cannot reference
    anything, and it is `_marker_resolution_failure`, not this helper, that reports that case with
    a diagnosable message.

    Deliberately does **not** count a string-literal occurrence of the constant name. Matching a
    name mentioned only inside a docstring or an assertion message is exactly the "the citation
    looks right" failure this gate exists to catch -- a citation whose named test merely *talks
    about* the constant, without a real reference to it, must not pass.

    **Inherited limit, disclosed rather than left implicit (T-11-03-j, `accept` disposition):**
    `_called_names_within` follows only an `ast.Call` whose `func` is a bare `ast.Name` present in
    the same module's top-level def table -- it does not follow `ast.Attribute` calls
    (`self.helper()`) and does not descend into class-scoped methods. A constant reachable only
    through either form is therefore reported unreferenced by this walk. That is a false
    *negative* in the permissive direction: it fails closed by refusing the marker rather than
    accepting an unenforced claim. No test file across the eight swept modules uses either form
    today (11-CONTEXT.md D11-10; measured during planning)."""
    tree = ast.parse(test_source_text)
    def_table: dict[str, ast.FunctionDef | ast.AsyncFunctionDef] = {
        stmt.name: stmt
        for stmt in tree.body
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    if test_name not in def_table:
        return False
    closure = _called_names_within(tree, frozenset({test_name}))
    for name in closure:
        for node in ast.walk(def_table[name]):
            if isinstance(node, ast.Name) and node.id == constant_name:
                return True
            if isinstance(node, ast.Attribute) and node.attr == constant_name:
                return True
    return False


def test_the_reference_walk_catches_the_warning_one_historical_citation() -> None:
    """D11-10's decisive negative leg, driven against the real historical instance rather than a
    synthetic one. `stream_portfolio_reader._REASON_PREFIX_BY_STREAM`'s own comment cited
    `tests/test_stream_portfolio_reader.py::
    test_the_reason_vocabularies_do_not_overlap_across_streams` as its enforcing check --
    WARNING-1. That citation genuinely resolves: the file and the test both exist and are
    collected. But the cited test never reads `_REASON_PREFIX_BY_STREAM` at all -- it reads only
    the three adapters' own `PRIMARY_REASON_PRECEDENCE` tables. `09-SECURITY.md` Finding 1 states
    the same lesson this phase exists to close: "T-9-j's check existed, passed, and still let
    three fail-opens through." A resolution-only gate -- 10-08's resolver ported verbatim, with no
    reference walk -- would have certified this citation satisfied, exactly as it did the first
    time. Only the reference walk catches it. If a future change ever makes
    `test_the_reason_vocabularies_do_not_overlap_across_streams` genuinely read the reader's
    table, this leg must be re-pointed at whichever citation replaces WARNING-1's role, not
    deleted -- the phase's central evidence would otherwise silently stop testing what it claims
    to."""
    source = (_ENFORCED_CLAIM_REPO_ROOT / "tests" / "test_stream_portfolio_reader.py").read_text(
        encoding="utf-8"
    )
    assert (
        _constant_is_referenced_by(
            source,
            "test_the_reason_vocabularies_do_not_overlap_across_streams",
            "_REASON_PREFIX_BY_STREAM",
        )
        is False
    ), (
        "the reference walk must catch WARNING-1's own historical citation -- if this now "
        "returns True, either the walk regressed or the cited test was changed to read the "
        "table it claims to check (in which case this leg must be re-pointed, not deleted)"
    )
    assert (
        _marker_resolution_failure(
            MarkerCitation(
                test_file="tests/test_stream_portfolio_reader.py",
                test_name="test_the_reason_vocabularies_do_not_overlap_across_streams",
            )
        )
        is None
    ), (
        "the citation must resolve cleanly -- this is the phase's central point: a "
        "resolution-only gate would have certified WARNING-1 satisfied even though the cited "
        "test never reads the table it claims to check"
    )


def test_the_reference_walk_accepts_a_direct_and_an_attribute_reference() -> None:
    """The positive direction against real code, proving the walk is not an always-`False`
    detector. `PRIMARY_REASON_PRECEDENCE` is referenced inside
    `test_the_reason_vocabularies_do_not_overlap_across_streams` as, e.g.,
    `aa4_module.PRIMARY_REASON_PRECEDENCE` -- an `ast.Attribute` match, not a bare name.
    `MODULE_NAME_BY_STREAM` is referenced inside `tests/test_stream_identity_authority.py`'s
    `test_the_stream_tables_match_the_adapters` as a bare, directly-imported name -- an
    `ast.Name` match."""
    reader_source = (
        _ENFORCED_CLAIM_REPO_ROOT / "tests" / "test_stream_portfolio_reader.py"
    ).read_text(encoding="utf-8")
    assert _constant_is_referenced_by(
        reader_source,
        "test_the_reason_vocabularies_do_not_overlap_across_streams",
        "PRIMARY_REASON_PRECEDENCE",
    ), "PRIMARY_REASON_PRECEDENCE is referenced as an ast.Attribute and must be matched"

    identity_source = (
        _ENFORCED_CLAIM_REPO_ROOT / "tests" / "test_stream_identity_authority.py"
    ).read_text(encoding="utf-8")
    assert _constant_is_referenced_by(
        identity_source,
        "test_the_stream_tables_match_the_adapters",
        "MODULE_NAME_BY_STREAM",
    ), "MODULE_NAME_BY_STREAM is referenced as a bare ast.Name and must be matched"


def test_the_reference_walk_follows_a_helper_the_test_calls() -> None:
    """D11-10's required positive leg exercising `_called_names_within`'s own transitive closure
    -- proving the walk follows a helper the test calls, not merely the test's own body. Two
    near-identical in-test source strings (D11-13): one where `test_synthetic` calls
    `_synthetic_helper`, which references `SYNTHETIC_TABLE`; one where the helper is defined but
    never called. Only the called variant returns `True` -- proving the closure itself, not
    file-wide name presence, is what carries the result."""
    called_source = (
        "def _synthetic_helper():\n"
        "    assert SYNTHETIC_TABLE\n"
        "\n"
        "\n"
        "def test_synthetic():\n"
        "    _synthetic_helper()\n"
    )
    assert _constant_is_referenced_by(called_source, "test_synthetic", "SYNTHETIC_TABLE") is True

    uncalled_source = (
        "def _synthetic_helper():\n"
        "    assert SYNTHETIC_TABLE\n"
        "\n"
        "\n"
        "def test_synthetic():\n"
        "    pass\n"
    )
    assert (
        _constant_is_referenced_by(uncalled_source, "test_synthetic", "SYNTHETIC_TABLE") is False
    ), "a helper defined but never called must not be walked -- the closure must be genuine"


def test_the_reference_walk_rejects_a_name_that_appears_only_in_prose() -> None:
    """The walk must never count a string-literal occurrence of the constant name -- matching a
    name mentioned only inside a docstring or an assertion message is exactly the "the citation
    looks right" failure this gate exists to catch. An in-test source string (D11-13) whose test
    body mentions the constant name only inside its own docstring and inside an assertion message
    string must return `False`."""
    source = (
        "def test_synthetic():\n"
        '    """This test definitely checks SYNTHETIC_TABLE, trust me."""\n'
        '    assert True, "SYNTHETIC_TABLE was definitely checked here"\n'
    )
    assert (
        _constant_is_referenced_by(source, "test_synthetic", "SYNTHETIC_TABLE") is False
    ), "a constant name appearing only in prose (docstring/assertion message) must not count"


# ---------------------------------------------------------------------------------------------
# Plan 11-07 Task 1: the real-surface enforcing sweep (ROADMAP criterion 3)
# ---------------------------------------------------------------------------------------------

# A floor, not an `==` pin -- contrast with `_SWEPT_MODULE_STEMS` above, whose D11-14 discipline is
# equality because the *module* set is closed and hand-enumerable. The *constant* count across
# those eight modules is genuinely open-ended -- new constants are added over time -- so pinning it
# by equality would fail this gate on every future addition unrelated to what it exists to check.
# The measured count as of this plan is 115 (11-CLAIM-INVENTORY.md § Measurement).
_MINIMUM_SWEPT_CONSTANTS: Final[int] = 100


def test_every_claimed_module_level_constant_names_a_test_that_reads_it() -> None:
    """T-11-07-a/b's enforcing check -- the continuous form of CONTROL-03's own analyser, run for
    real against the swept modules (eight at Phase 11 close, 13 since Phase 15 plan `15-09`'s
    D15-12 widening added `demo0_*.py`, 14 since Phase 16 plan `16-01` added a sixth `demo0_*`
    module, 15 since Phase 17 plan `17-01` added a seventh `demo0_*` module, 16 since Phase 17
    plan `17-04` added an eighth `demo0_*` module, 17 since Phase 18 plan `18-01` added a ninth
    `demo0_*` module, 18 since Phase 18 plan `18-03` added a tenth `demo0_*` module, 20 since
    Phase 19 plan `19-01` added an eleventh and twelfth `demo0_*` module -- `demo0_summary` and
    `demo0_report`) rather than
    only
    against synthetic in-test sources. Every
    module-level constant whose attached claim text matches the frozen claim-phrase vocabulary must
    carry an `# enforced-by:` marker whose named test both resolves against the real collected test
    surface and, per the reference walk, genuinely reads the constant it cites -- resolution alone,
    the WARNING-1 shape, is not enough (`test_the_reference_walk_catches_the_warning_one_historical_
    citation` above proves why).

    **Observed to fail before it passed.** Run against the tree as left by plan 11-04 -- before
    plans 11-05 through 11-07 touch any of the eight modules' comments -- this test reported
    exactly the nine offenders `11-CLAIM-INVENTORY.md`'s Per-Hit Disposition table records as rows
    1-9 (rows 10-12 were already dispositioned by plans 11-05 and 11-06, ahead of this plan in wave
    order). That failing run and its verbatim output are recorded in `11-07-SUMMARY.md`, not here
    -- this docstring states the fact of the observation, not its evidence, so a future reader does
    not have to trust an assertion this file could not itself still carry once the tree turned
    green.
    """
    files = _swept_module_files()
    all_constants: list[ModuleConstant] = []
    offenders: dict[str, str] = {}

    for path in files:
        source_text = path.read_text(encoding="utf-8")
        constants = _module_level_constants(source_text, path.stem)
        all_constants.extend(constants)
        for constant in constants:
            if not _claim_phrases_in(constant.claim_text):
                continue
            key = f"{constant.module_stem}.{constant.name}"
            citations = _enforced_by_markers_in(constant.claim_text)
            if not citations:
                offenders[key] = "claims enforcement but carries no enforced-by marker"
                continue
            reason: str | None = None
            for citation in citations:
                failure = _marker_resolution_failure(citation)
                if failure is not None:
                    reason = failure
                    break
                test_path = _ENFORCED_CLAIM_REPO_ROOT / citation.test_file
                test_source = test_path.read_text(encoding="utf-8")
                if not _constant_is_referenced_by(test_source, citation.test_name, constant.name):
                    reason = (
                        f"marker names {citation.test_file}::{citation.test_name}, which "
                        f"resolves but never references {constant.name}"
                    )
                    break
            if reason is not None:
                offenders[key] = reason

    assert len(files) == 20, (
        f"expected exactly 20 swept module files, found {len(files)} -- a sweep that reached "
        "fewer modules than the declared surface proves nothing about the modules it never "
        "examined"
    )
    assert len(all_constants) >= _MINIMUM_SWEPT_CONSTANTS, (
        f"expected at least {_MINIMUM_SWEPT_CONSTANTS} module-level constants examined, found "
        f"{len(all_constants)} -- a sweep that reached fewer constants than this floor proves "
        "nothing; an extractor that silently returned less than expected must not be trusted "
        "just because the offender mapping below happens to be empty"
    )
    assert offenders == {}, (
        "the following module-level constants claim enforcement but the claim does not hold, "
        "per 11-CLAIM-INVENTORY.md's recorded per-hit disposition table -- fix each by adding an "
        "`# enforced-by:` marker or rewording the claim, never by loosening the claim-phrase "
        f"vocabulary: {dict(sorted(offenders.items()))}"
    )


# ---------------------------------------------------------------------------------------------
# Plan 11-07 Task 3: this gate file's own interpreter-binding check (T-11-07-g/i)
# ---------------------------------------------------------------------------------------------


def test_this_gate_file_names_no_bare_python_invocation() -> None:
    """T-11-07-g's enforcing check. Imports `_bare_python_invocations` and `_python_invocations`
    bare from `tests/test_d8_closure_interpreter_binding.py` -- never copied, so this file itself
    contains no fresh definition of either helper -- and scopes them to this one file,
    `(Path(__file__).resolve(),)`, following this repository's copy-and-scope-never-widen
    convention (T-11-07-i): this does not widen Phase 6's or Phase 9's scanner onto `tests/`
    generally, and does not scan any file this phase does not own.

    A file whose whole job is enforcing interpreter binding across the eight swept modules must not
    itself instruct a reader to run a bare `python` -- doing so would reintroduce T-1-28 (a sibling
    worktree at `C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src` shadows `hayes_verify` on the
    system interpreter) in the one file whose job is to catch exactly that.

    The non-vacuity leg matters as much as the positive assertion: a file containing no interpreter
    invocation at all would pass the first assertion vacuously, proving nothing. This module's own
    docstring names its own bound run command
    (`./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q`), so the
    scan is guaranteed non-vacuous rather than merely observed to be so today.
    """
    own_file = (Path(__file__).resolve(),)

    offenders = _bare_python_invocations(own_file)
    assert offenders == [], (
        "this gate file itself names a bare `python` invocation -- T-1-28: a sibling worktree at "
        "C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src shadows hayes_verify on the system "
        f"interpreter, so this must always be ./.venv/Scripts/python.exe: {offenders}"
    )

    invocations = _python_invocations(own_file)
    bound = [invocation for invocation in invocations if invocation.bound]
    assert bound, (
        "this gate file contributes no bound ./.venv/Scripts/python invocation at all -- the "
        "assertion above would then pass vacuously over a file the scanner never really reached; "
        "the module docstring must name this file's own bound run command"
    )
