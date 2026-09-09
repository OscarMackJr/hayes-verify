"""Plan `14-07` Task 2's resolver over `14-DEBT-CLOSURE.md` -- the final disposition record for
v1.0's 19 `tech_debt` items.

**Self-contained.** No private helper is imported from
`tests/test_governance_coverage_phase_seven_security.py` (Phase 13's own citation resolver) or from
`tests/test_governance_coverage_phase_fourteen_checkpoint.py` (plan `14-02`'s checkpoint gate).
Every constant and function below is declared fresh in this module's own namespace, copying the
**repaired semantics** those two files' own review history established -- CR-03 (a malformed row
raises rather than being silently dropped), CR-04 (a citation written inside a backtick span is
extracted, not discarded), WR-07 (a `../` traversal is caught by `Path.resolve()` containment, not
by a hopeful regex), and **WR-01's repair** (a row-shaped line inside a fenced code block is never
a row candidate, copying `tests/test_governance_coverage_phase_fourteen_checkpoint.py`'s
`_fenced_line_mask` semantics -- declared fresh here, not imported, per this module's own
self-containment design; plan `14-13` deliberately adds a fenced row-shaped line to
`14-DEBT-CLOSURE.md` as a live regression pin -- GD-05, `14-REVIEW-WAVE12.md` found this sentence
claimed an artifact that did not exist in the committed record; see
`test_the_closure_record_carries_its_own_fenced_row_regression_pin`) -- in behaviour, not in code.

**What this gate proves.** `14-DEBT-CLOSURE.md`'s disposition table names, for every `discharged`
row, a `tests/<file>.py::<test_name>` citation. A citation is a sentence until something resolves
it: this module reads the citation, opens the named file, parses it with `ast`, and asserts a
function of that name is defined at module level there (an `ast.FunctionDef` or
`ast.AsyncFunctionDef` in the module's own top-level body) -- and, as of `14-10`, that the file's
own basename matches pytest's default `python_files` globs (`_matches_pytest_python_files`), a
*necessary but not sufficient* condition for pytest to collect it under the baseline command. It
also asserts every `accept` row carries a rationale that is not empty, and every
`requires-developer-disposition` row names a date and a next action -- so a row cannot close
Success Criterion 3 by assertion alone.

**What this gate does not prove.** A function defined at module level, in a file whose basename
matches `python_files`, is not proof that pytest would actually collect and run it -- that would
also require, among other things, the module to import cleanly and the function to take no
parameter pytest cannot resolve, conditions this static check does not evaluate. Proving those by
spawning a nested pytest collection run from inside this session is refused, and the refusal is
recorded with its reason in `_resolve_citation`'s own docstring, not merely here.

**What this gate does not do.** It does not judge whether an `accept` row's rationale is a *good*
rationale, and it does not execute any command the closure record cites as a reproducible-absence
check (`already-closed-deliberately` rows carrying no test citation, e.g. V1-14) -- those rows are
not covered by any test in this file, by design (GD-13: the count anchoring this sentence went
stale by a factor of three as tests were added, so the sentence is now the invariant, not a count):
the resolver's job is citations that claim to be tests, not every disposition value's own
evidentiary shape.

**Wave 13 (`14-13-PLAN.md`), closing `14-REVIEW-WAVE12.md`'s GD-02, GD-03, GD-05, GD-06, GD-07,
GD-08 and GD-13.** This module's own copy of `_fenced_line_mask` gets the identical semantic
repair `tests/test_governance_coverage_phase_fourteen_checkpoint.py` gets, declared fresh here per
this module's self-containment design: `_FENCE_OPEN_RE` bound to CommonMark's 0-3-space indent
limit, matched on `rstrip()` not `strip()` (GD-06), and `_FENCE_SPEC_CASES` widened to 14 cases,
five of them negative and each the sole named killer of one mutant (GD-03, GD-07). Leg 4 of
`test_the_closure_row_parser_handles_every_fence_delimiter_form` now indents only the fence
delimiters, not the impostor row, with a raw non-vacuity setup assertion (GD-02) -- previously it
indented the impostor row itself, invisible to `_ROW_LINE_PATTERN` whether or not the mask worked.
`14-DEBT-CLOSURE.md` now carries the fenced row-shaped regression pin this module's docstring used
to claim without it existing (GD-05), attributed here to this plan rather than to `14-11`, which
never added it; the record's own two embedded self-count commands are repaired with their own
inline fence mask so the pin does not silently break them (the trap this same gap-closure wave
found and fixed in the same edit). `_ROW_CANDIDATE_PATTERN` is widened to the ID shape so a
mistyped ID is diagnosed by its own reason rather than silently vanishing (GD-08).
"""

from __future__ import annotations

import ast
import fnmatch
import inspect
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Final

import pytest

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PHASE_FOURTEEN_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "14-v1-0-debt-triage"
CLOSURE_PATH: Final[Path] = PHASE_FOURTEEN_DIR / "14-DEBT-CLOSURE.md"
TESTS_DIR: Final[Path] = REPO_ROOT / "tests"

_ALLOWED_DISPOSITIONS: Final[frozenset[str]] = frozenset(
    {
        "already-closed-deliberately",
        "discharged",
        "accept",
        "requires-developer-disposition",
    }
)

_ROW_LINE_PATTERN: Final[re.Pattern[str]] = re.compile(r"^\| V1-\d\d \|.*\|\s*$")
# GD-08: widened from the exact-spacing shape (^\|\s*V1-\d\d\s*\|) to the ID shape, so a
# non-canonical spacing or a mistyped ID (`V1-5`, `V1-020`) is a genuine candidate that gets its
# own diagnosis in _closure_rows, rather than silently failing to match at all and vanishing before
# any check sees it.
_ROW_CANDIDATE_PATTERN: Final[re.Pattern[str]] = re.compile(r"^\|\s*V1-[\w-]+\s*\|")
_UNESCAPED_PIPE_PATTERN: Final[re.Pattern[str]] = re.compile(r"(?<!\\)\|")
# GD-06: bound to CommonMark's 0-3-space indentation limit for an OPENER -- a lone indented
# delimiter (4+ spaces, CommonMark code) can no longer open a phantom fence. Matched against
# line.rstrip(), never line.strip(), in _fenced_line_mask below.
_FENCE_OPEN_RE: Final[re.Pattern[str]] = re.compile(r"^ {0,3}(`{3,})[^`]*$|^ {0,3}(~{3,}).*$")
# GE-01's fix: the CLOSER is bounded to the same 0-3-space limit, matched on `line.rstrip()` --
# declared fresh in this module's own namespace, imported from nowhere. Kills mutant M-09
# (unbounded_closer_indent) together with the two new negative spec cases and the symmetry test.
_FENCE_CLOSE_RE: Final[re.Pattern[str]] = re.compile(r"^ {0,3}(`{3,}|~{3,})[ \t]*$")

# A `tests/` path (word characters, `.`, `/`, `-` -- deliberately permissive, including `.` so a
# `../` traversal probe still matches the pattern rather than being rejected by the regex itself;
# WR-07's containment fix, not the regex, is what must catch a traversal) followed by `::` and a
# `test_...` identifier.
_CITATION_PATTERN: Final[re.Pattern[str]] = re.compile(r"tests/[\w./-]+\.py::test_[A-Za-z0-9_]+")
_BACKTICK_SPAN_PATTERN: Final[re.Pattern[str]] = re.compile(r"`([^`]*)`")
_ISO_DATE_PATTERN: Final[re.Pattern[str]] = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")


def _closure_document_text() -> str:
    """GC-04's guard: a missing closure record raises `AssertionError`, naming the path, rather
    than the unguarded `FileNotFoundError` every other failure mode in this module avoids."""
    assert CLOSURE_PATH.is_file(), f"closure record not found: {CLOSURE_PATH}"
    return CLOSURE_PATH.read_text(encoding="utf-8")


def _split_row(line: str) -> tuple[str, ...]:
    """A markdown table row split on unescaped `|` only, matching Phase 13's own
    `_split_table_row` discipline -- a cell containing a shell pipe escapes it as `\\|`, and a
    naive split on every `|` would miscount such a row's cells."""
    cells = _UNESCAPED_PIPE_PATTERN.split(line)
    return tuple(cell.strip() for cell in cells[1:-1])


def _fenced_line_mask(lines: list[str]) -> list[bool]:
    """`True` at index `i` when `lines[i]` is either fence content or a fence delimiter line
    itself -- i.e. a line that must never be treated as a row candidate.

    WR-01's repair (`14-REVIEW.md`), re-repaired by plan `14-12` for the info-string, tilde-with-
    info, nested, indented and unclosed-at-EOF forms `14-10`'s bare-only version missed
    (`14-REVIEW-GAPCLOSURE.md` GC-01, this module's own copy of the checkpoint gate's defect --
    copying `tests/test_governance_coverage_phase_fourteen_checkpoint.py::_fenced_line_mask`'s
    **semantics**, never its code, per this module's self-containment design, declared fresh here):
    a line whose stripped text is a run of 3+ backtick characters followed by an info
    string containing no backtick, or a run of 3+ tilde characters followed by any info
    string, OPENS a fence when none is open -- `_FENCE_OPEN_RE`'s two alternatives, the run
    itself (never the whole matched line) supplying `fence_char`/`fence_len`.

    The **closer is bounded by GE-01 the same way the opener is bounded by GD-06** -- the
    CommonMark rule, load-bearing: a line CLOSES an open fence only if it matches
    `_FENCE_CLOSE_RE` on `line.rstrip()` -- 0-3 leading spaces, then a bare run of the *same* fence
    character of length greater than or equal to the opening run's length, then only trailing
    spaces or tabs to end of line; `indented_closer_still_closes` and
    `four_space_indented_closer_does_not_close` in `_FENCE_SPEC_CASES` are the inclusive-edge and
    exclusive-edge cases that fail if this bound is removed, and mutant M-09 in
    `tests/test_governance_gate_mutation_kills.py` is what proves they are load-bearing. Widening
    the closer to accept an info string would let a line that never opened a fence close one --
    the inversion direction `14-REVIEW-GAPCLOSURE.md` GC-01 exists to remove, where an
    unrecognised opener's own bare closer is misread as a fresh opener and masks everything after
    it. A shorter or differently-charactered run than the opener is ordinary fenced content, which
    is what makes nested fences of mismatched lengths resolve correctly rather than closing the
    outer fence early. A fence left open at end of document stays open for the rest of the
    document. Opener and closer are each independently bounded to CommonMark's leading-space
    limit, both matched on `line.rstrip()`, so a delimiter run past that limit is CommonMark code
    when no fence is open and CommonMark content when one is (GE-01, GE-12) -- see
    `test_the_opener_and_closer_indentation_bounds_are_symmetric` for the behavioural proof that
    needs no spec table at all.

    **Opener, bounded by GD-06.** Matched against `line.rstrip()`, never `line.strip()` -- a lone
    indented delimiter line, itself CommonMark code and not a fence opener, used to be read as
    opening a fence that then stayed open until the next bare delimiter or end of document, a
    phantom fence able to swallow a real row; `three_space_indented_fence` and
    `four_space_indent_is_code_not_a_fence` in `_FENCE_SPEC_CASES` are the inclusive-edge and
    exclusive-edge cases that fail if this bound is removed, and mutant M-06 in
    `tests/test_governance_gate_mutation_kills.py` is what proves they are load-bearing. Measured
    against the live corpus (`<measured_facts>` item 3 of `14-13-PLAN.md`): the bound changes the
    computed mask on zero lines across every `.md` file in the phase directory.
    """
    mask = [False] * len(lines)
    fence_char: str | None = None
    fence_len = 0
    for index, line in enumerate(lines):
        if fence_char is None:
            match = _FENCE_OPEN_RE.match(line.rstrip())
            if match:
                run = match.group(1) or match.group(2)
                fence_char, fence_len = run[0], len(run)
                mask[index] = True
            continue
        mask[index] = True
        closer = _FENCE_CLOSE_RE.match(line.rstrip())
        if closer and closer.group(1)[0] == fence_char and len(closer.group(1)) >= fence_len:
            fence_char = None
            fence_len = 0
    return mask


# `(name, lines, expected_mask)` triples, declared fresh in this module's own namespace and
# imported by nothing -- not even from
# `tests/test_governance_coverage_phase_fourteen_checkpoint.py`'s own independently-declared copy
# of the identical fourteen cases. `<measured_facts>` item 3: the two `_fenced_line_mask` bodies
# were byte-identical and both wrong, so agreement between them was never corroboration for either
# -- each module's mask is pinned against its own written specification instead.
#
# Fourteen cases (GD-03, GD-06, GD-07): nine positive, five negative. Wave 12's table carried only
# the eight positive cases, with ZERO negative cases -- so a lenient closer, a cross-character
# closer, a two-character run and a backtick-in-info-string opener each walked straight through it
# (`14-REVIEW-WAVE12.md` GD-03, GD-07). Wave 13 added five negative cases each the sole named
# killer of exactly one mutant; wave 14 (GE-01) adds two more,
# four_space_indented_closer_does_not_close and tab_indented_closer_does_not_close, both killed by
# the SAME mutant, M-09 (unbounded_closer_indent) -- measured, not tidy (`14-14-PLAN.md`
# `<measured_facts>` item 5). So the exclusivity claim is now: five cases each break for exactly
# one mutant, and the two closer cases both break for M-09.
# `tests/test_governance_gate_mutation_kills.py`'s `_MUTANTS` registry names each case's mutant in
# a comment beside the row. This table's duplication with
# `tests/test_governance_coverage_phase_fourteen_checkpoint.py`'s own, independently-declared copy
# is for SELF-CONTAINMENT, not corroboration (GD-07): two identical tables written by one author
# are the same evidence counted twice. The corroborating evidence is
# `tests/test_governance_gate_mutation_kills.py`'s mutation harness, not this table's sibling.
#
# `indented_info_string_fence` (a bare 4-space fence, expected all-`True`) is RETIRED: once the
# opener is bounded to CommonMark's 0-3 spaces (GD-06), a 4-space-indented delimiter is code, not a
# fence, so the old expectation was wrong under the repaired rule. Replaced by
# `three_space_indented_fence` (still a fence) and `four_space_indent_is_code_not_a_fence` (not
# one), both measured against the live corpus before being written here.
_FENCE_SPEC_CASES: tuple[tuple[str, tuple[str, ...], tuple[bool, ...]], ...] = (
    (
        "bare_backtick",
        ("```", "content", "```", "row follows"),
        (True, True, True, False),
    ),
    (
        "info_string_backtick",
        ("```python", "content", "```", "row follows"),
        (True, True, True, False),
    ),
    (
        "tilde_bare",
        ("~~~", "content", "~~~", "row follows"),
        (True, True, True, False),
    ),
    (
        "tilde_with_info",
        ("~~~text", "content", "~~~", "row follows"),
        (True, True, True, False),
    ),
    (
        "nested_with_info_string_on_outer_opener",
        ("````markdown", "outer", "```", "inner", "```", "more outer", "````", "row follows"),
        (True, True, True, True, True, True, True, False),
    ),
    (
        # A fence indented 3 spaces is still a fence -- the CommonMark bound is 0-3, inclusive.
        "three_space_indented_fence",
        ("   ```python", "   content", "   ```", "row follows"),
        (True, True, True, False),
    ),
    (
        # Kills mutant M-06 (unbounded_opener_indent): a 4-space-indented delimiter is CommonMark
        # CODE, never a fence opener -- the exact inversion GD-06 exists to close.
        "four_space_indent_is_code_not_a_fence",
        ("    ```", "row follows"),
        (False, False),
    ),
    (
        "unclosed_at_eof",
        ("```markdown", "content", "still open"),
        (True, True, True),
    ),
    (
        "no_fence_at_all",
        ("row one", "content", "row two"),
        (False, False, False),
    ),
    (
        # Kills mutant M-02 (lenient_closer): a closer carrying an info string never closes a
        # fence -- the "closer must stay bare" rule both this module's and the checkpoint module's
        # docstrings call load-bearing (GD-03), previously enforced by zero tests.
        "info_string_line_does_not_close_a_fence",
        ("```python", "content", "```ruby", "still inside", "```", "row follows"),
        (True, True, True, True, True, False),
    ),
    (
        # Kills mutant M-03 (cross_character_closer): a run of the OTHER fence character never
        # closes a fence, even at sufficient length.
        "closer_of_the_other_character_does_not_close",
        ("```", "content", "~~~", "still inside", "```", "row follows"),
        (True, True, True, True, True, False),
    ),
    (
        # Kills mutant M-04 (two_character_run): CommonMark requires three or more delimiter
        # characters; a two-character run never opens or closes a fence.
        "two_backticks_are_not_a_fence",
        ("``", "content", "``", "row follows"),
        (False, False, False, False),
    ),
    (
        # Kills mutant M-05 (backtick_in_info_string): a backtick opener's own info string must
        # not itself contain a backtick.
        "backtick_in_a_backtick_info_string_is_not_an_opener",
        ("```a`b", "content", "row follows"),
        (False, False, False),
    ),
    (
        # The closer's own indentation is independent of the opener's -- a closer indented 0-3
        # spaces still closes, unaffected by GD-06's bound on the OPENER alone.
        "indented_closer_still_closes",
        ("```", "content", "   ```", "row follows"),
        (True, True, True, False),
    ),
    (
        # Kills mutant M-09 (unbounded_closer_indent), together with
        # tab_indented_closer_does_not_close below: a 4-space-indented delimiter run inside an
        # open fence is CommonMark CONTENT, never a closer -- GD-06's bound applied to the CLOSER
        # (GE-01). Measured (`14-14-PLAN.md` <measured_facts> item 5): both new cases break under
        # today's shipped (unbounded) closer.
        "four_space_indented_closer_does_not_close",
        ("```", "content", "    ```", "still inside", "```", "row follows"),
        (True, True, True, True, True, False),
    ),
    (
        # Kills mutant M-09 as well -- the tab form of the same bound.
        "tab_indented_closer_does_not_close",
        ("```", "content", "\t```", "still inside", "```", "row follows"),
        (True, True, True, True, True, False),
    ),
)


# ---- The structural check (Task 3): every claimed bound registered, exercised on both sides,
# and no unregistered bound claim in either fence docstring -- see <the_structural_check> in
# 14-14-PLAN.md. Declared fresh in this module's own namespace, not imported from the checkpoint
# module's own copy.


@dataclass(frozen=True)
class DeclaredBound:
    construct: str  # "opener" or "closer"
    claim: str
    inclusive_case: str
    exclusive_case: str
    verdict_offset: int


_DECLARED_BOUNDS: tuple[DeclaredBound, ...] = (
    DeclaredBound(
        "opener",
        "A fence OPENER is bounded to CommonMark's 0-3-space indentation limit (GD-06).",
        "three_space_indented_fence",
        "four_space_indent_is_code_not_a_fence",
        verdict_offset=0,
    ),
    DeclaredBound(
        "closer",
        "A fence CLOSER is bounded to CommonMark's 0-3-space indentation limit (GE-01).",
        "indented_closer_still_closes",
        "four_space_indented_closer_does_not_close",
        verdict_offset=1,
    ),
)

_INCLUSIVE_DELIMITER_RE = re.compile(r"^ {3}(`{3,}|~{3,})")
_EXCLUSIVE_DELIMITER_RE = re.compile(r"^(?: {4,}|\t)(`{3,}|~{3,})")


def _spec_case(name: str) -> tuple[tuple[str, ...], tuple[bool, ...]] | None:
    for case_name, lines, mask in _FENCE_SPEC_CASES:
        if case_name == name:
            return lines, mask
    return None


def _declared_bound_problems(bounds: tuple[DeclaredBound, ...]) -> list[str]:
    """The checks Half 1 of the structural gate performs, factored out so both the real registry
    and the non-vacuity leg's synthetic registry can be driven through the same logic."""
    problems: list[str] = []
    for bound in bounds:
        inclusive = _spec_case(bound.inclusive_case)
        exclusive = _spec_case(bound.exclusive_case)
        if inclusive is None:
            problems.append(
                f"{bound.construct}: inclusive case {bound.inclusive_case!r} is not registered "
                f"in _FENCE_SPEC_CASES -- a phantom citation"
            )
        if exclusive is None:
            problems.append(
                f"{bound.construct}: exclusive case {bound.exclusive_case!r} is not registered "
                f"in _FENCE_SPEC_CASES -- a phantom citation"
            )
        if inclusive is None or exclusive is None:
            continue
        inc_lines, inc_mask = inclusive
        exc_lines, exc_mask = exclusive
        inc_idx = next(
            (i for i, l in enumerate(inc_lines) if _INCLUSIVE_DELIMITER_RE.match(l)), None
        )
        exc_idx = next(
            (i for i, l in enumerate(exc_lines) if _EXCLUSIVE_DELIMITER_RE.match(l)), None
        )
        if inc_idx is None:
            problems.append(
                f"{bound.construct}: inclusive case {bound.inclusive_case!r}'s own line data "
                f"carries no delimiter at exactly 3 leading spaces"
            )
        if exc_idx is None:
            problems.append(
                f"{bound.construct}: exclusive case {bound.exclusive_case!r}'s own line data "
                f"carries no delimiter at 4+ leading spaces or a tab"
            )
        if inc_idx is None or exc_idx is None:
            continue
        inc_verdict_idx = inc_idx + bound.verdict_offset
        exc_verdict_idx = exc_idx + bound.verdict_offset
        if inc_verdict_idx >= len(inc_mask) or exc_verdict_idx >= len(exc_mask):
            problems.append(
                f"{bound.construct}: verdict index out of range for "
                f"{bound.inclusive_case!r}/{bound.exclusive_case!r}"
            )
            continue
        if inc_mask[inc_verdict_idx] == exc_mask[exc_verdict_idx]:
            problems.append(
                f"{bound.construct}: {bound.inclusive_case!r} and {bound.exclusive_case!r} "
                f"declare the SAME verdict for the delimiter under test -- a pair that agrees "
                f"cannot satisfy the registry"
            )
    return problems


def test_every_declared_bound_is_exercised_on_both_sides() -> None:
    """Half 1 of the structural gate, declared fresh in this module's own namespace. For each
    registered bound: (a) both named cases resolve to a member of `_FENCE_SPEC_CASES`; (b) the
    inclusive case's own line data carries a delimiter at exactly the inclusive edge (3 spaces)
    and the exclusive case's carries one at the exclusive edge (4+ spaces or a tab); (c) the two
    cases' declared masks genuinely differ in the direction the bound predicts.

    **Non-vacuity leg.** The same checks, driven over a synthetic registry entry naming a case
    that does not exist, and over one whose "exclusive" case carries only a three-space
    delimiter (`three_space_indented_fence`, reused deliberately) -- both must be rejected.
    """
    problems = _declared_bound_problems(_DECLARED_BOUNDS)
    assert not problems, "\n".join(problems)

    phantom_case_bound = DeclaredBound(
        "opener", "synthetic", "does_not_exist_at_all", "four_space_indent_is_code_not_a_fence", 0
    )
    wrong_edge_bound = DeclaredBound(
        "closer", "synthetic", "indented_closer_still_closes", "three_space_indented_fence", 1
    )
    phantom_problems = _declared_bound_problems((phantom_case_bound,))
    wrong_edge_problems = _declared_bound_problems((wrong_edge_bound,))
    assert phantom_problems, "non-vacuity: a phantom-cited case must be rejected"
    assert wrong_edge_problems, (
        "non-vacuity: an 'exclusive' case carrying only a 3-space (inclusive-edge) delimiter "
        "must be rejected"
    )


_BOUND_QUANTIFIER_RE = re.compile(
    r"\b(0-3|0 to 3|four or more|4 or more|three or more|up to three)\b", re.IGNORECASE
)
_CONSTRUCT_WORD_RE = re.compile(r"\b(opener|closer|delimiter|fence)\b", re.IGNORECASE)
_INDENT_INVARIANCE_RE = re.compile(
    r"\b(identical|identically)\b|the same way|the same as|no different", re.IGNORECASE
)
_INDENT_WORD_RE = re.compile(r"\bindent", re.IGNORECASE)


def _sentences_of(text: str) -> tuple[str, ...]:
    return tuple(piece.strip() for piece in re.split(r"(?<=[.!?])\s+", text) if piece.strip())


def _family_a_sentences(text: str) -> tuple[str, ...]:
    return tuple(
        s
        for s in _sentences_of(text)
        if _BOUND_QUANTIFIER_RE.search(s) and _CONSTRUCT_WORD_RE.search(s)
    )


def _family_b_sentences(text: str) -> tuple[str, ...]:
    return tuple(
        s
        for s in _sentences_of(text)
        if _INDENT_WORD_RE.search(s)
        and _INDENT_INVARIANCE_RE.search(s)
        and _CONSTRUCT_WORD_RE.search(s)
    )


def _registered_case_names(bounds: tuple[DeclaredBound, ...]) -> frozenset[str]:
    names: set[str] = set()
    for bound in bounds:
        names.add(bound.inclusive_case)
        names.add(bound.exclusive_case)
    return frozenset(names)


def _cites_a_registered_case(sentence: str, registered: frozenset[str]) -> bool:
    cited = set(re.findall(r"`(\w+)`", sentence))
    return bool(cited & registered)


def test_no_unregistered_bound_claim_appears_in_the_fence_docstrings() -> None:
    """Half 2 of the structural gate, declared fresh in this module's own namespace -- the
    anti-drift half: every Family-A and Family-B sentence in the module docstring and in
    `_fenced_line_mask`'s own docstring must cite, by name in backticks, at least one spec case
    registered in `_DECLARED_BOUNDS`.

    **The accepted residual, stated rather than concealed.** The two families do not exhaust every
    conceivable prose bound claim -- a sentence phrased outside both patterns escapes. That
    residual is accepted, and the rationale is that the *behavioural* symmetry gate
    (`test_the_opener_and_closer_indentation_bounds_are_symmetric`) needs no prose parsing at all
    and is the primary closure of the class this plan exists to close; this half is a second,
    independent net over the failure mode that actually occurred four times. Both must be
    recorded as independent, and neither may be cited as the other's justification -- the same
    shape WR-02's and WR-10's residuals are documented in.

    **Non-vacuity leg.** Two synthetic docstrings, one Family-A sentence and one Family-B
    sentence, neither citing a case -- both must be flagged.
    """
    registered = _registered_case_names(_DECLARED_BOUNDS)
    module_doc = __doc__ or ""
    fn_doc = _fenced_line_mask.__doc__ or ""
    offenders = []
    for source_label, text in (
        ("module docstring", module_doc),
        ("_fenced_line_mask docstring", fn_doc),
    ):
        for sentence in _family_a_sentences(text) + _family_b_sentences(text):
            if not _cites_a_registered_case(sentence, registered):
                offenders.append(f"{source_label}: {sentence!r}")
    assert not offenders, (
        "a bound-quantifier or indentation-invariance sentence cites no registered spec case -- "
        "a bound claimed in prose must name the case that fails if the bound is removed:\n"
        + "\n".join(offenders)
    )

    synthetic_family_a = "A closer must be indented 0-3 spaces."
    synthetic_family_b = "An indented delimiter is handled identically to an unindented one."
    assert _family_a_sentences(synthetic_family_a) and not _cites_a_registered_case(
        synthetic_family_a, registered
    ), (
        "non-vacuity: a synthetic Family-A sentence with no citation must be detectable and "
        "flaggable"
    )
    assert _family_b_sentences(synthetic_family_b) and not _cites_a_registered_case(
        synthetic_family_b, registered
    ), (
        "non-vacuity: a synthetic Family-B sentence with no citation must be detectable and "
        "flaggable"
    )


# GE-02's mirror registry, declared fresh in this module's own namespace. Deliberately empty
# today: this module has no analogous corpus-duplicate helper the way the checkpoint gate's
# `_fence_opener_indices` does. A future mirror has a place it must be declared -- see
# `test_no_unregistered_fence_state_machine_mirror_exists` below, which is what makes this
# emptiness meaningful rather than merely convenient.
# Names, not callables -- see the checkpoint module's own copy of this comment for why (a tuple
# literal captures a callable object once, at module-load time, invisible to a later
# setattr-based mutant swap).
_MIRROR_REGISTRY: tuple[tuple[str, str, str], ...] = ()


def test_every_registered_mirror_agrees_with_the_function_it_mirrors() -> None:
    """GE-02's mirror registry, driven -- declared fresh in this module's own namespace.
    `_MIRROR_REGISTRY` is empty today (this module registers no mirror), so the loop below is
    vacuously true; the honest, non-vacuous half of that claim is asserted explicitly, and what
    makes the emptiness meaningful is `test_no_unregistered_fence_state_machine_mirror_exists`
    below, not this test passing silently over nothing.
    """
    assert _MIRROR_REGISTRY == (), (
        "this module's mirror registry is expected to be empty today -- if a mirror was added, "
        "register it here rather than leaving it unpinned"
    )
    for mirror_name, original_name, description in _MIRROR_REGISTRY:
        mirror = globals()[mirror_name]
        original = globals()[original_name]
        for name, lines, _expected_mask in _FENCE_SPEC_CASES:
            mask = original(list(lines))
            openers = mirror(list(lines))
            assert all(mask[i] for i in openers), (
                f"{description}: spec case {name!r} -- an opener index is not masked by the "
                f"original function"
            )


_FENCE_STATE_VARS: frozenset[str] = frozenset({"fence_char", "fence_len"})


def _module_level_functions_binding_fence_state(tree: ast.Module) -> list[str]:
    """Every module-level function in `tree` whose body binds (via assignment) both names in
    `_FENCE_STATE_VARS` -- the fence tracker's own state variables. Shared by the real and the
    synthetic non-vacuity leg of `test_no_unregistered_fence_state_machine_mirror_exists` below.
    Declared fresh in this module's own namespace, not imported from the checkpoint module's copy.
    """
    found = []
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        bound_names = {
            n.id
            for n in ast.walk(node)
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)
        }
        if _FENCE_STATE_VARS <= bound_names:
            found.append(node.name)
    return found


def test_no_unregistered_fence_state_machine_mirror_exists() -> None:
    """The AST gate, the second half of `<why_a_fifth_wave>` principle 2, declared fresh in this
    module's own namespace. Parses this module's own source file with `ast`, finds every
    module-level function whose body binds both of the fence tracker's own state variable names
    (`fence_char`, `fence_len`), and asserts the resulting set equals `{_fenced_line_mask}` plus
    the names of every function registered in `_MIRROR_REGISTRY` (today, none). This is what makes
    `_MIRROR_REGISTRY`'s emptiness a genuine guarantee rather than an unchecked assertion: if a
    future mirror is added to this module without being registered, this gate names it.

    **Non-vacuity leg.** The same detector, run over a small synthetic source string containing a
    function that binds both state variables, must find it by name.
    """
    module_path = Path(__file__).resolve()
    tree = ast.parse(module_path.read_text(encoding="utf-8"))
    found = _module_level_functions_binding_fence_state(tree)
    registered_mirrors = {mirror_name for mirror_name, _o, _d in _MIRROR_REGISTRY}
    registered = {_fenced_line_mask.__name__} | registered_mirrors
    assert set(found) == registered, (
        f"an unregistered fence state machine mirror exists: {set(found) - registered} -- a "
        f"helper re-running the mask's algorithm must be registered in _MIRROR_REGISTRY and "
        f"pinned to it, or deleted"
    )

    synthetic_source = (
        "def _planted_offender(lines):\n"
        "    fence_char = None\n"
        "    fence_len = 0\n"
        "    for line in lines:\n"
        "        fence_char = line\n"
        "        fence_len = len(line)\n"
        "    return fence_char, fence_len\n"
    )
    synthetic_tree = ast.parse(synthetic_source)
    synthetic_found = _module_level_functions_binding_fence_state(synthetic_tree)
    assert synthetic_found == ["_planted_offender"], (
        f"non-vacuity: the detector did not find the planted synthetic offender: {synthetic_found}"
    )


def _closure_rows(document_text: str) -> tuple[tuple[str, str, str, str], ...]:
    """Every `V1-NN` row in `document_text`, split into `(id, item, disposition, evidence)`.

    CR-03's repair, generalised to this document's own row shape: a row that does not split into
    exactly 4 cells **raises** `AssertionError` rather than being silently dropped -- a row missing
    a cell (an unescaped `|` inside a citation's command example, for instance) must fail loudly,
    not vanish from the 19-row count.

    GC-09's repair, widened by GD-08: a row-shaped line matching `_ROW_CANDIDATE_PATTERN` (the ID
    shape, module-level constant above) but not the stricter, fully-terminated `_ROW_LINE_PATTERN`
    also **raises**, rather than silently failing `_ROW_LINE_PATTERN` and vanishing before the
    cell-count check above ever sees it. GD-08's repair splits this into the two reasons a
    candidate can reach the raise without matching: a line not ending in a pipe is diagnosed as
    *missing its trailing pipe terminator*; anything else -- non-canonical cell spacing (`|V1-05|`,
    `|  V1-05  |`) or a malformed ID (`V1-5`, `V1-020`) -- is diagnosed as *not using the canonical
    `| V1-NN | ... |` cell spacing or ID form*. Before this widening, `_ROW_CANDIDATE_PATTERN`'s
    exact-spacing shape (the old module-level constant, requiring exactly two digits and single
    spaces) meant a spacing-variant row was misdiagnosed with the terminator reason it did not have,
    and a mistyped ID matched neither pattern and vanished before
    any check saw it at all -- the docstring's "raises rather than being silently dropped" promise
    held only for the wrong-cell-count shape and the terminator shape, never for this one.
    `test_a_row_shaped_line_missing_its_terminator_raises_rather_than_vanishing` and
    `test_a_row_shaped_line_names_which_defect_it_has` pin both raises (unfenced) and their absence
    (the same shapes inside a fence, per WR-01 below).

    WR-01's repair, re-repaired by plan `14-12` for the info-string, tilde-with-info, nested,
    indented and unclosed-at-EOF forms `14-10`'s bare-only version missed
    (`14-REVIEW-GAPCLOSURE.md` GC-01): a row-shaped line inside a fenced code block, opener bare or
    carrying an info string, is never a row candidate -- see `_fenced_line_mask`.
    `test_the_closure_row_parser_ignores_rows_inside_a_fenced_block` proves this over bare
    delimiters (legs 1, 3 and 5 pin the inflation/fabrication direction across a plain fence, a
    duplicate-ID fence and a nested fence; leg 4 proves a real row after a closed fence is still
    found; leg 6 proves CR-03's raise still fires for a genuinely unfenced malformed row while no
    longer firing for the same shape inside a fence), and
    `test_the_closure_row_parser_handles_every_fence_delimiter_form` extends the same proof to the
    five delimiter forms the original six legs never exercised.
    """
    all_lines = document_text.splitlines()
    fenced = _fenced_line_mask(all_lines)
    unfenced_lines = [line for index, line in enumerate(all_lines) if not fenced[index]]

    for line in unfenced_lines:
        if _ROW_CANDIDATE_PATTERN.match(line) and not _ROW_LINE_PATTERN.match(line):
            reason = (
                "missing its trailing pipe terminator"
                if not line.rstrip().endswith("|")
                else "does not use the canonical `| V1-NN | ... |` cell spacing or ID form"
            )
            raise AssertionError(f"row-shaped line {reason}: {line!r}")

    lines = [line for line in unfenced_lines if _ROW_LINE_PATTERN.match(line)]
    assert lines, "no V1-NN rows found in the closure record -- vacuous derivation"
    rows: list[tuple[str, str, str, str]] = []
    for line in lines:
        cells = _split_row(line)
        if len(cells) != 4:
            raise AssertionError(
                f"malformed closure row, expected 4 cells (ID | Item | Disposition | Evidence), "
                f"found {len(cells)}: {line!r}"
            )
        rows.append((cells[0], cells[1], cells[2], cells[3]))
    return tuple(rows)


def _rows() -> tuple[tuple[str, str, str, str], ...]:
    return _closure_rows(_closure_document_text())


def _backtick_spans(cell_text: str) -> tuple[tuple[int, int], ...]:
    return tuple(
        (match.start(1), match.end(1)) for match in _BACKTICK_SPAN_PATTERN.finditer(cell_text)
    )


def _inside_any_span(position: int, spans: tuple[tuple[int, int], ...]) -> bool:
    return any(start <= position < end for start, end in spans)


def _cell_citations(
    cell_text: str, *, discard_backtick_span_citations: bool = False
) -> frozenset[str]:
    """Every `tests/<path>.py::test_name` citation in `cell_text`, as whole `path::name` strings.

    `discard_backtick_span_citations`, when `True`, drops any citation whose match position falls
    inside a backtick-quoted span. **This parameter exists for exactly one purpose: this module's
    own mandatory RED capture, reproducing CR-04's original defect** (`_cell_citations` in
    `tests/test_governance_coverage_phase_seven_security.py` once discarded every citation written
    inside a command backtick span). It defaults to `False` and every call in this file's own four
    tests uses that default -- every citation in `14-DEBT-CLOSURE.md` is written inside backticks
    (Markdown convention for a code or test name), so a resolver that discarded backtick-span
    citations by default would validate nothing at all. See the RED-capture note in this module's
    own docstring history (recorded in `14-07-SUMMARY.md`) for the captured failure this parameter
    reproduces on demand.
    """
    spans = _backtick_spans(cell_text) if discard_backtick_span_citations else ()
    found: set[str] = set()
    for match in _CITATION_PATTERN.finditer(cell_text):
        if discard_backtick_span_citations and _inside_any_span(match.start(), spans):
            continue
        found.add(match.group(0))
    return frozenset(found)


_PYTEST_PYTHON_FILES_GLOBS: Final[tuple[str, ...]] = ("test_*.py", "*_test.py")


def _matches_pytest_python_files(basename: str) -> bool:
    """`True` when `basename` matches either of pytest's **default** `python_files` globs
    (`test_*.py`, `*_test.py`), matched case-sensitively via `fnmatch.fnmatchcase`.

    This is pytest's *default*, not a configured value: `pyproject.toml`'s
    `[tool.pytest.ini_options]` block (:25-28) declares only `testpaths` and `addopts`, no
    `python_files` override, so the default is what genuinely governs collection under this
    tree's baseline command. If a future `pyproject.toml` change adds a `python_files` override,
    this predicate becomes wrong -- and loudly so, because it is pinned directly by
    `test_the_python_files_predicate_discriminates_and_is_actually_called` (legs 1-3) against
    synthetic filename strings, not against the live configuration, so a drift is a test failure
    to investigate, not a silent divergence.

    `fnmatchcase` is stricter than pytest is on case-insensitive filesystems (e.g. Windows), a
    deliberate conservatism: every citation in `14-DEBT-CLOSURE.md` today, and every citation
    `14-11` adds, names a lowercase `test_*.py` file, so this conservatism never rejects a real
    citation in this tree.

    Matching is **necessary, not sufficient**, for pytest to collect a test from `basename` under
    the baseline command -- a matching file could still fail to import, or define no such
    function, or define it in a shape pytest does not collect as a test item.
    """
    return any(fnmatch.fnmatchcase(basename, glob) for glob in _PYTEST_PYTHON_FILES_GLOBS)


def _resolve_citation(citation: str) -> None:
    """Assert `citation` (a `tests/<path>.py::test_name` string) resolves to a function defined at
    module level, in a real file inside `tests/` whose basename also matches pytest's default
    `python_files` globs. Raises `AssertionError`, naming the citation and the reason, on a
    traversal escape, a missing file, a non-collectable basename, or a missing function --
    `ast.parse` is used for the function-definition check, not a text search, so a test name
    mentioned only in a docstring or a comment does not satisfy this.

    **Necessary, not sufficient.** This proves a module-level `ast.FunctionDef` or
    `ast.AsyncFunctionDef` of the cited name exists in a file pytest's default `python_files`
    globs would consider, via `_matches_pytest_python_files`
    (`test_the_python_files_predicate_discriminates_and_is_actually_called` proves that condition
    genuinely fires, and fires for its own reason, distinct from the pre-existing `ast` check).
    It does **not** prove pytest would actually collect and run the function.

    **The subprocess route is refused, in writing, with its reason.** Proving actual collection
    would mean spawning a nested pytest collection run, per citation, from inside this already
    running pytest session. That is refused: this tree pins a fixed `--basetemp=.pytest-temp`
    (`pyproject.toml:28`), shared by every pytest invocation in this working directory, so a
    nested run would collide with the running session's own live `tmp_path` and the two would
    delete each other's temporary state (`14-VALIDATION.md` § Concurrency hazard). The residual
    this leaves -- a cited function that is defined, correctly named, in a correctly-named file,
    and still not collectible for some other reason -- is accepted, not hidden."""
    file_part, separator, name = citation.partition("::")
    assert separator and name, f"citation has no ::name part: {citation}"
    candidate = (REPO_ROOT / file_part).resolve()
    assert candidate.is_relative_to(TESTS_DIR), (
        f"citation escapes tests/ after Path.resolve() (WR-07's containment fix): "
        f"{citation} resolves to {candidate}"
    )
    assert candidate.is_file(), f"citation names a file that does not exist: {citation}"
    assert _matches_pytest_python_files(candidate.name), (
        f"citation names a file whose basename does not match pytest's default python_files "
        f"globs {_PYTEST_PYTHON_FILES_GLOBS}, so pytest would never collect it: {citation}"
    )
    tree = ast.parse(candidate.read_text(encoding="utf-8"))
    defined = {
        node.name for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    assert name in defined, (
        f"citation names a function not defined at module level in {file_part}: {citation}"
    )


# GC-12: named rather than a bare magic number. 40 is chosen as roughly one short clause -- long
# enough that a bare citation-shaped token or a few words of filler cannot satisfy it, short
# enough not to reject a genuinely terse but substantive rationale. Boundary legs at 39 (rejected)
# and 40 (accepted) characters, in `test_the_closure_record_resolver_can_actually_fire`, make a
# future change to this constant a visible test change rather than a silent one.
_MIN_RATIONALE_CHARS: Final[int] = 40


def _is_substantive_rationale(evidence: str) -> bool:
    """`True` when `evidence` carries content beyond whitespace and beyond a bare citation-shaped
    token -- CLAUDE.md's own "Threat models" rule requires an `accept` row to carry a rationale,
    not merely a disposition value repeated as a citation."""
    stripped = evidence.strip()
    without_citations = _CITATION_PATTERN.sub("", stripped)
    without_markup = re.sub(r"[`|]", "", without_citations).strip()
    return len(without_markup) >= _MIN_RATIONALE_CHARS


def _names_date_and_next_action(evidence: str) -> bool:
    """`True` when `evidence` contains an ISO-shaped date (`YYYY-MM-DD`) and the phrase
    "next action" (case-insensitive) -- the two things a `requires-developer-disposition` row must
    state per this plan's own Task 1 action text."""
    return bool(_ISO_DATE_PATTERN.search(evidence)) and "next action" in evidence.lower()


def _synthetic_row_line(row_id: str, item: str, disposition: str, evidence: str) -> str:
    return f"| {row_id} | {item} | {disposition} | {evidence} |"


# --- Tests ------------------------------------------------------------------------------------


def test_the_closure_record_covers_all_nineteen_items() -> None:
    """The same 19-row, 19-distinct-ID count `14-DEBT-CLOSURE.md` § 2 asserts of itself, re-derived
    here from this file's own parse -- so a row dropped between that section's prose and the table
    itself fails here too, not only in the document's own self-count command."""
    rows = _rows()
    ids = [row[0] for row in rows]
    assert len(ids) == 19, f"expected 19 V1-NN rows, found {len(ids)}: {ids}"
    assert len(set(ids)) == 19, f"duplicate V1-NN id(s) present: {ids}"
    bad = [
        (row_id, disposition)
        for row_id, _item, disposition, _evidence in rows
        if disposition not in _ALLOWED_DISPOSITIONS
    ]
    assert not bad, f"row(s) with a disposition outside the four allowed values: {bad}"


def test_every_discharged_row_cites_a_resolvable_test() -> None:
    """Every `discharged` row carries at least one citation, and every citation it carries resolves
    to a function defined at module level, in a file whose basename matches pytest's default
    `python_files` globs -- necessary conditions for pytest to collect it, proved by `ast` and by
    `_matches_pytest_python_files`, not sufficient proof that pytest actually would. The assertion
    message names the row ID and the unresolvable citation, per this plan's own acceptance
    criteria."""
    problems: list[str] = []
    for row_id, _item, disposition, evidence in _rows():
        if disposition != "discharged":
            continue
        citations = _cell_citations(evidence)
        if not citations:
            problems.append(f"{row_id}: discharged row carries no citation at all")
            continue
        for citation in citations:
            try:
                _resolve_citation(citation)
            except AssertionError as exc:
                problems.append(f"{row_id}: {citation} -- {exc}")
    assert not problems, f"discharged row(s) with an unresolvable or missing citation: {problems}"


def test_every_accept_row_carries_a_nonempty_rationale() -> None:
    """Every `accept` row's evidence cell carries substantive content -- more than whitespace, more
    than a bare citation-shaped token repeated back."""
    thin = [
        row_id
        for row_id, _item, disposition, evidence in _rows()
        if disposition == "accept" and not _is_substantive_rationale(evidence)
    ]
    assert not thin, f"accept row(s) without a substantive rationale: {thin}"


def test_every_pending_row_names_a_date_and_a_next_action() -> None:
    """Every `requires-developer-disposition` row names an ISO-shaped date and a next action. If
    there are no such rows this test passes trivially -- paired with the mandatory non-vacuity
    control in `test_the_closure_record_resolver_can_actually_fire`, which drives this same
    predicate against a synthetic row so an empty `pending` list here is never mistaken for
    coverage."""
    incomplete = [
        row_id
        for row_id, _item, disposition, evidence in _rows()
        if disposition == "requires-developer-disposition"
        and not _names_date_and_next_action(evidence)
    ]
    assert not incomplete, (
        f"pending row(s) missing an ISO date or a named 'next action': {incomplete}"
    )


def test_the_closure_record_resolver_can_actually_fire() -> None:
    """The non-vacuity gate, mandatory. Drives the parser and resolver against **synthetic** table
    text, asserting each of six fabrication shapes fails individually, plus one positive control
    that resolves -- so this module is not simply rejecting everything.

    GC-03's repair: controls 1, 2 and 5 no longer merely assert *that* resolution failed via a
    bare-boolean swallow -- each pins its own measured failure-message substring via
    `_resolution_failure_message`, so a citation that starts failing for a different reason (e.g.
    control 2's cited file being renamed, degrading it to control 1's reason) fails the control
    that names the wrong reason, not the one that happened to still be true.
    """
    real_citation = (
        "tests/test_aa4_run_orchestration.py::"
        "test_every_sealed_record_passed_through_the_single_validation_site"
    )

    # Positive control: a real citation resolves cleanly, with no exception.
    _resolve_citation(real_citation)

    # Control 1: a `discharged` row citing a test file that does not exist at all.
    row1 = _synthetic_row_line(
        "V1-91",
        "synthetic control 1",
        "discharged",
        "closes via `tests/test_does_not_exist.py::test_nothing`.",
    )
    (row1_parsed,) = _closure_rows(row1)
    citations1 = _cell_citations(row1_parsed[3])
    assert citations1, "control 1 setup produced no citations to test against"
    assert any(
        "does not exist" in _resolution_failure_message(c) for c in citations1
    ), "control 1 (nonexistent test file) failed for the wrong reason"

    # Control 2: a `discharged` row citing a real file but a function name that file does not
    # define.
    row2 = _synthetic_row_line(
        "V1-92",
        "synthetic control 2",
        "discharged",
        "closes via `tests/test_aa4_run_orchestration.py::test_this_function_was_never_written`.",
    )
    (row2_parsed,) = _closure_rows(row2)
    citations2 = _cell_citations(row2_parsed[3])
    assert citations2, "control 2 setup produced no citations to test against"
    assert any(
        "not defined at module level" in _resolution_failure_message(c) for c in citations2
    ), "control 2 (undefined function in a real file) failed for the wrong reason"

    # Control 3: a `discharged` row with an entirely empty evidence cell.
    row3 = _synthetic_row_line("V1-93", "synthetic control 3", "discharged", "")
    (row3_parsed,) = _closure_rows(row3)
    citations3 = _cell_citations(row3_parsed[3])
    assert not citations3, "control 3 setup should have produced zero citations"

    # Control 4: an `accept` row whose evidence cell is whitespace-only.
    row4 = _synthetic_row_line("V1-94", "synthetic control 4", "accept", "   ")
    (row4_parsed,) = _closure_rows(row4)
    assert not _is_substantive_rationale(row4_parsed[3]), (
        "control 4 (whitespace-only accept cell) was wrongly accepted as substantive"
    )

    # GC-12 boundary legs: 39 surviving characters is rejected, 40 is accepted -- pins
    # _MIN_RATIONALE_CHARS's own boundary rather than only its interior.
    thirty_nine_chars = "x" * 39
    forty_chars = "x" * 40
    assert not _is_substantive_rationale(thirty_nine_chars), (
        "GC-12 boundary: 39 characters was wrongly accepted as substantive"
    )
    assert _is_substantive_rationale(forty_chars), (
        "GC-12 boundary: 40 characters was wrongly rejected as insubstantial"
    )

    # Control 5: a citation using `../` to point outside `tests/` -- WR-07's traversal probe.
    # GC-14's repair: routed through the real path (_cell_citations, not handed to
    # _resolve_citation directly) so the comment above _CITATION_PATTERN -- that the regex is
    # deliberately permissive enough to let a traversal probe through, and containment, not the
    # regex, is what must catch it -- is genuinely exercised rather than asserted in prose.
    traversal_cell = "closes via `tests/../../etc/passwd.py::test_nothing`."
    traversal_citations = _cell_citations(traversal_cell)
    assert traversal_citations, (
        "control 5 setup: the citation regex must still extract a traversal probe"
    )
    assert all(
        "escapes tests/" in _resolution_failure_message(c) for c in traversal_citations
    ), "control 5 (traversal) failed for the wrong reason"

    # Control 6: a row with the wrong column count -- must raise, not be silently dropped (CR-03).
    malformed_line = "| V1-95 | synthetic control 6 | discharged |"
    with pytest.raises(AssertionError, match="malformed closure row"):
        _closure_rows(malformed_line)

    # Non-vacuity control for test_every_pending_row_names_a_date_and_a_next_action: a synthetic
    # pending row missing its next-action phrase must be caught by the same predicate that test
    # calls, so an empty `requires-developer-disposition` set in the real document is never
    # mistaken for that test having covered anything.
    row7 = _synthetic_row_line(
        "V1-96", "synthetic control 7", "requires-developer-disposition", "presented 2026-09-08."
    )
    (row7_parsed,) = _closure_rows(row7)
    assert not _names_date_and_next_action(row7_parsed[3]), (
        "control 7 (pending row missing 'next action') was wrongly accepted as complete"
    )


def test_the_closure_row_parser_ignores_rows_inside_a_fenced_block() -> None:
    """WR-01 (`14-REVIEW.md`), the sibling defect to CR-01 in the checkpoint gate: a `V1-NN`
    row-shaped line inside a fenced code block must not be parsed as a real disposition row. Six
    legs, each asserted individually so a regression names exactly which shape broke.
    """
    row_a = _synthetic_row_line("V1-01", "Item A", "discharged", "closes via `tests/x.py::test_a`.")
    row_b = _synthetic_row_line("V1-02", "Item B", "accept", "a rationale, not a citation at all.")

    # Legs 1-2 (WR-01, the inflation direction; and the setup is real, not vacuous).
    fenced_impostor = _synthetic_row_line(
        "V1-91", "fenced impostor", "discharged", "closes via `tests/x.py::test_fake`."
    )
    leg1_doc = f"{row_a}\n{row_b}\n\n```\n{fenced_impostor}\n```\n"
    raw_row_shaped_lines = sum(
        1 for line in leg1_doc.splitlines() if _ROW_LINE_PATTERN.match(line)
    )
    assert raw_row_shaped_lines == 3, (
        "leg 2 (setup non-vacuity): the fixture must contain three row-shaped lines when scanned "
        "without fence awareness, or leg 1 could pass vacuously"
    )
    leg1_rows = _closure_rows(leg1_doc)
    leg1_ids = [row[0] for row in leg1_rows]
    assert len(leg1_rows) == 2, (
        f"leg 1 (WR-01 inflation direction): a fenced row-shaped line inflated the row count: "
        f"{leg1_ids}"
    )
    assert "V1-91" not in leg1_ids, (
        "leg 1 (WR-01 inflation direction): a fenced impostor row's ID was returned as real"
    )

    # Leg 3 (duplicate-ID direction). A fenced block repeats an ID that also appears as a real
    # row -- exactly one occurrence of that ID must survive the parse.
    fenced_duplicate = _synthetic_row_line(
        "V1-01", "fenced duplicate", "accept", "a fabricated duplicate of a real ID."
    )
    leg3_doc = f"{row_a}\n{row_b}\n\n```\n{fenced_duplicate}\n```\n"
    leg3_ids = [row[0] for row in _closure_rows(leg3_doc)]
    assert leg3_ids.count("V1-01") == 1, (
        f"leg 3 (duplicate-ID direction): a fenced block repeating a real row's ID inflated its "
        f"count: {leg3_ids}"
    )

    # Leg 4 (no over-suppression). A real row appearing after a closed fenced block is still
    # returned.
    row_c = _synthetic_row_line("V1-03", "Item C", "discharged", "closes via `tests/x.py::test_c`.")
    leg4_doc = f"{row_a}\n\n```\nno row-shaped line in here, just prose\n```\n\n{row_c}\n"
    leg4_ids = [row[0] for row in _closure_rows(leg4_doc)]
    assert leg4_ids == ["V1-01", "V1-03"], (
        f"leg 4 (no over-suppression): a real row after a closed fence went missing: {leg4_ids}"
    )

    # Leg 5 (nested fences). A four-backtick fence containing a three-backtick fence and a
    # row-shaped line -- that row must not be returned, and the inner fence must not
    # desynchronise the tracker and close the outer fence early.
    nested_impostor = _synthetic_row_line(
        "V1-92", "nested impostor", "discharged", "closes via `tests/x.py::test_nested`."
    )
    leg5_doc = (
        f"{row_a}\n\n"
        f"````\nouter fence opens\n\n```\ninner fence\n{nested_impostor}\n```\n\n"
        f"more outer content\n````\n"
    )
    leg5_ids = [row[0] for row in _closure_rows(leg5_doc)]
    assert leg5_ids == ["V1-01"], (
        f"leg 5 (nested fences): the inner three-backtick run desynchronised the tracker and "
        f"either closed the outer four-backtick fence early or dropped the real row: {leg5_ids}"
    )

    # Leg 6 (CR-03 preserved). A genuinely malformed unfenced row still raises; the same
    # malformed row inside a fence does not raise and is not returned.
    malformed_row = "| V1-95 | synthetic control 6 | discharged |"
    with pytest.raises(AssertionError, match="malformed closure row"):
        _closure_rows(malformed_row)

    leg6_fenced_doc = f"{row_a}\n\n```\n{malformed_row}\n```\n"
    leg6_ids = [row[0] for row in _closure_rows(leg6_fenced_doc)]
    assert leg6_ids == ["V1-01"], (
        f"leg 6 (fenced malformed): a malformed row inside a fence must not raise and must not "
        f"be counted: {leg6_ids}"
    )


def _resolution_failure_message(citation: str) -> str:
    """GC-03's repair (`14-REVIEW-GAPCLOSURE.md`): the replacement for `_fails_to_resolve`.
    Returns `_resolve_citation`'s own `AssertionError` message text, so a caller can assert *which*
    reason fired, not merely *that* one did. Itself raises `AssertionError`, naming `citation`, if
    resolution unexpectedly succeeds -- the same shape
    `test_the_python_files_predicate_discriminates_and_is_actually_called`'s legs 4-5 already use
    via `pytest.raises(..., match=...)`, generalised here to a value a caller can inspect directly.
    """
    try:
        _resolve_citation(citation)
    except AssertionError as exc:
        return str(exc)
    raise AssertionError(f"citation unexpectedly resolved: {citation}")


# GC-04's repair (`14-REVIEW-GAPCLOSURE.md`): the retired single-inflection ban
# (`_RETIRED_WORD_PATTERN = re.compile(r"\bcollected\b")`) is replaced with a word-family pattern
# plus a named qualifier tuple. `<measured_facts>` item 5 measured the review's own suggested
# replacement regex ships RED (it still matches this module's own qualified `__doc__` sentences),
# so it is deliberately not adopted; this sentence-scoped design is what was measured green.
_COLLECT_FAMILY_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"\bcollect(?:s|ed|ing|ion|able)?\b", re.IGNORECASE
)
_COLLECTION_QUALIFIERS: Final[tuple[str, ...]] = (
    "not sufficient",
    "not proof",
    "necessary",
    "refused",
    "does not",
    "never",
)


def _sentences(text: str) -> tuple[str, ...]:
    """A lexical, not grammatical, sentence split on `.`, `!` or `?` followed by whitespace --
    sufficient for a docstring-proximity proxy, not a claim of correctness on arbitrary prose."""
    return tuple(piece.strip() for piece in re.split(r"(?<=[.!?])\s+", text) if piece.strip())


def _unqualified_collection_claims(text: str) -> tuple[str, ...]:
    """Every sentence of `text` containing a collect-family token but none of
    `_COLLECTION_QUALIFIERS` (case-insensitive on both sides) -- a sentence-scoped
    qualifier-proximity check, not a whole-document one, so a qualifier in one sentence cannot
    launder an unqualified claim three sentences away."""
    offenders = []
    for sentence in _sentences(text):
        if not _COLLECT_FAMILY_PATTERN.search(sentence):
            continue
        lowered = sentence.lower()
        if not any(qualifier in lowered for qualifier in _COLLECTION_QUALIFIERS):
            offenders.append(sentence)
    return tuple(offenders)


def test_the_citation_resolvers_own_claim_matches_what_it_enforces() -> None:
    """IN-01 (`14-REVIEW.md`), re-repaired by plan `14-12` for GC-04
    (`14-REVIEW-GAPCLOSURE.md`): the resolver's own claim about what it proves must match what it
    actually enforces. Five legs, each asserted individually. `__doc__` attributes are read as
    attributes on the imported module and function objects -- never by grepping the file's text --
    so a comment or a string literal elsewhere in the file cannot satisfy this.

    Leg 3's scope is deliberately narrowed from the whole of `14-DEBT-CLOSURE.md`'s prose (GC-04's
    other half: a future row whose evidence cell legitimately says "evidence collected
    2026-09-08" must not fail this gate for a non-defect) to that record's own evidence cells via
    `_rows()`. This is a lexical proxy, not a semantic check -- it can only ever prove the *word*
    is used carefully, never that the underlying claim is true. The measured count of
    collect-family tokens in the record's evidence cells is zero today, which is exactly why leg 5's
    synthetic control -- proving the helper actually discriminates -- is mandatory rather than
    decorative.
    """
    module_doc = __doc__ or ""
    test_doc = test_every_discharged_row_cites_a_resolvable_test.__doc__ or ""

    # Leg 1: no unqualified collection claim in this module's own __doc__.
    assert _unqualified_collection_claims(module_doc) == (), (
        f"leg 1: this module's own __doc__ makes an unqualified collection claim: "
        f"{_unqualified_collection_claims(module_doc)}"
    )
    # Leg 2: none in test_every_discharged_row_cites_a_resolvable_test's own __doc__.
    assert _unqualified_collection_claims(test_doc) == (), (
        f"leg 2: test_every_discharged_row_cites_a_resolvable_test.__doc__ makes an unqualified "
        f"collection claim: {_unqualified_collection_claims(test_doc)}"
    )
    # Leg 3 (narrowed per GC-04): none of 14-DEBT-CLOSURE.md's own evidence cells, guarded so a
    # missing closure record raises AssertionError (via _closure_document_text/_rows), never
    # FileNotFoundError.
    evidence_cells_text = "\n".join(row[3] for row in _rows())
    assert _unqualified_collection_claims(evidence_cells_text) == (), (
        f"leg 3: an evidence cell in 14-DEBT-CLOSURE.md makes an unqualified collection claim: "
        f"{_unqualified_collection_claims(evidence_cells_text)}"
    )
    # Leg 4 (non-vacuity, kept from IN-01's original repair): the replacement phrase is genuinely
    # present in both __doc__ values -- without this, legs 1-2 would pass vacuously against an
    # empty docstring.
    assert "defined at module level" in module_doc, (
        "leg 4 (non-vacuity): replacement phrase 'defined at module level' missing from this "
        "module's own __doc__"
    )
    assert "defined at module level" in test_doc, (
        "leg 4 (non-vacuity): replacement phrase 'defined at module level' missing from "
        "test_every_discharged_row_cites_a_resolvable_test.__doc__"
    )
    # Leg 5 (non-vacuity, GC-04's own mandatory control): the helper catches all four synthetic
    # overclaim sentences measured in <measured_facts> item 5, and passes all three of this
    # module's own real qualified forms -- proving it discriminates rather than always agreeing.
    synthetic_overclaims = (
        "This proves pytest will collect it.",
        "The resolver proves collection occurs.",
        "Every cited test is collected by pytest.",
        "A matching basename is collectable.",
    )
    real_qualified_forms = (
        (
            "a necessary but not sufficient condition for pytest to collect it under the "
            "baseline command."
        ),
        "is not proof that pytest would actually collect and run it.",
        "spawning a nested pytest collection run from inside this session is refused.",
    )
    caught = [bool(_unqualified_collection_claims(s)) for s in synthetic_overclaims]
    not_caught = [bool(_unqualified_collection_claims(s)) for s in real_qualified_forms]
    assert caught == [True] * len(synthetic_overclaims), (
        f"leg 5: not every synthetic overclaim was caught: "
        f"{list(zip(synthetic_overclaims, caught))}"
    )
    assert not_caught == [False] * len(real_qualified_forms), (
        f"leg 5: a real qualified form was wrongly caught: "
        f"{list(zip(real_qualified_forms, not_caught))}"
    )


def test_the_python_files_predicate_discriminates_and_is_actually_called() -> None:
    """IN-01's genuine strengthening (`14-REVIEW.md`), and this plan's own repair of its first
    draft's vacuous control (`<measured_facts>` items 5-7). Six legs, each asserted individually.
    Legs 1-3 drive `_matches_pytest_python_files` against synthetic filename strings only -- no
    real file is opened, so no leg can be satisfied by a coincidence of some real file's contents.
    Legs 4-6 pin the resolver's actual call site, behaviourally and structurally.
    """
    accepts = ("test_x.py", "test_aa4_run_orchestration.py", "x_test.py", "governance_test.py")
    rejects = (
        "aa4_suite_netblock.py",
        "conftest.py",
        "d8_closure_structural_map.py",
        "testing.py",
        "mytest.py",
        "test_x.txt",
        "test_x.py.bak",
    )

    # Leg 1 (accepts). Every collectable basename returns True.
    accept_results = [_matches_pytest_python_files(name) for name in accepts]
    assert accept_results == [True] * len(accepts), (
        f"leg 1 (accepts): a collectable basename was rejected: "
        f"{list(zip(accepts, accept_results))}"
    )

    # Leg 2 (rejects). Every non-collectable basename returns False. These are filename strings;
    # no file is opened, so no leg can be satisfied by a coincidence of some real file's contents.
    reject_results = [_matches_pytest_python_files(name) for name in rejects]
    assert reject_results == [False] * len(rejects), (
        f"leg 2 (rejects): a non-collectable basename was accepted: "
        f"{list(zip(rejects, reject_results))}"
    )

    # Leg 3 (not a constant function). Both tuples are non-empty and the predicate returned True
    # for at least one input and False for at least one -- catches a predicate stubbed to a
    # constant, which legs 1 and 2 taken separately would not.
    assert accepts and rejects, "leg 3 setup: both literal tuples must be non-empty"
    assert any(accept_results), "leg 3: predicate never returned True -- looks like a constant"
    assert not all(reject_results), (
        "leg 3: predicate never returned False -- looks like a constant"
    )

    # Leg 4 (behavioural call-site pin, the discriminator). This citation names a real file
    # (`tests/aa4_suite_netblock.py`) whose basename does NOT match python_files, and which also
    # does not define a module-level `test_nothing` -- the pre-existing check would fail on it
    # too. Only the new check produces a message containing `python_files`; match= is the entire
    # point.
    with pytest.raises(AssertionError, match="python_files"):
        _resolve_citation("tests/aa4_suite_netblock.py::test_nothing")

    # Leg 5 (the discriminator's other side). This citation names a real file whose basename DOES
    # match python_files, so the new check passes and the pre-existing "not defined at module
    # level" check is what fires instead -- proving the two messages are distinct and that each
    # citation fails for its own stated reason.
    with pytest.raises(AssertionError, match="not defined at module level"):
        _resolve_citation(
            "tests/test_aa4_run_orchestration.py::test_this_function_was_never_written"
        )

    # Leg 6 (structural call-site pin, subordinate to leg 4). Walk _resolve_citation's own source
    # and assert it contains a real call to _matches_pytest_python_files -- makes a silently
    # deleted call site visible even if someone were to reproduce leg 4's message elsewhere.
    tree = ast.parse(inspect.getsource(_resolve_citation))
    called = any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "_matches_pytest_python_files"
        for node in ast.walk(tree)
    )
    assert called, (
        "leg 6 (structural pin): _resolve_citation's own source contains no call to "
        "_matches_pytest_python_files"
    )


def test_the_fence_mask_conforms_to_the_declared_specification() -> None:
    """`<measured_facts>` item 3: the two `_fenced_line_mask` copies were byte-identical and both
    wrong, so agreement between them was never corroboration. This module's mask is pinned against
    `_FENCE_SPEC_CASES`, a specification declared independently in this module's own namespace --
    written fresh here, not copied from
    `tests/test_governance_coverage_phase_fourteen_checkpoint.py`'s own, independently declared,
    copy of the same eight cases.

    GE-07's repair: every mismatch is collected and reported in one message, rather than asserting
    inside the loop and raising on only the first -- so the message is independent of
    `_FENCE_SPEC_CASES`' declaration order, and every existing `message_substring` in
    `tests/test_governance_gate_mutation_kills.py::_MUTANTS` continues to match because the
    per-case message text stays byte-identical.
    """
    mismatches = [
        f"fence mask spec case {name!r} did not conform to its declared specification"
        for name, lines, expected_mask in _FENCE_SPEC_CASES
        if _fenced_line_mask(list(lines)) != list(expected_mask)
    ]
    assert not mismatches, "\n".join(mismatches)


def test_the_opener_and_closer_indentation_bounds_are_symmetric() -> None:
    """The executable form of `<why_a_fifth_wave>` principle 1, declared fresh in this module's own
    namespace: when one side of a paired construct is bounded, the other must be bounded the same
    way. GE-01 *is* the violation of this principle. This check needs no spec table, no naming
    convention and no prose parsing, so it is independent of the structural gate
    `test_every_declared_bound_is_exercised_on_both_sides` adds -- and GE-01 is what it exists to
    make impossible.

    Drives the opener probe (`[pad + "```", "x", "```", "after"]`) and the closer probe
    (`["```", "x", pad + "```", "after"]`) over indents 0-4 and a tab; in both, `mask[3] is False`
    means the construct did its job. Every disagreement is collected and reported in one message.
    It must not import anything from `tests/test_governance_coverage_phase_fourteen_checkpoint.py`.
    """
    disagreements = []
    for indent_label, pad in ((0, ""), (1, " "), (2, "  "), (3, "   "), (4, "    "), ("tab", "\t")):
        opener_lines = [f"{pad}```", "x", "```", "after"]
        closer_lines = ["```", "x", f"{pad}```", "after"]
        opener_bounded = _fenced_line_mask(opener_lines)[3] is False
        closer_bounded = _fenced_line_mask(closer_lines)[3] is False
        if opener_bounded != closer_bounded:
            disagreements.append(
                f"indent {indent_label!r}: opener bounded={opener_bounded}, "
                f"closer bounded={closer_bounded} -- when one side of a paired construct is "
                f"bounded, the other must be bounded the same way"
            )
    assert not disagreements, "\n".join(disagreements)


def test_the_closure_row_parser_handles_every_fence_delimiter_form() -> None:
    """GC-01 (`14-REVIEW-GAPCLOSURE.md`), this module's own copy of the checkpoint gate's defect:
    the five delimiter forms `test_the_closure_row_parser_ignores_rows_inside_a_fenced_block`'s six
    bare-fence legs never exercised -- info-string backtick, tilde-with-info, nested with an info
    string on the outer opener, indented, and unclosed-at-EOF -- plus a no-over-suppression leg.
    Each leg is asserted individually and names its own delimiter form in its message.
    """
    row_a = _synthetic_row_line("V1-01", "Item A", "discharged", "closes via `tests/x.py::test_a`.")
    impostor = _synthetic_row_line(
        "V1-91", "fenced impostor", "discharged", "closes via `tests/x.py::test_fake`."
    )

    # Leg 1 (info-string backtick fence) -- and the setup is real, not vacuous.
    leg1_doc = f"{row_a}\n\n```markdown\n{impostor}\n```\n"
    raw_row_shaped_lines = sum(1 for line in leg1_doc.splitlines() if _ROW_LINE_PATTERN.match(line))
    assert raw_row_shaped_lines == 2, (
        "leg 1 setup (info-string backtick fence): the fixture must contain two row-shaped lines "
        "when scanned without fence awareness, or the leg could pass vacuously"
    )
    leg1_ids = [row[0] for row in _closure_rows(leg1_doc)]
    assert leg1_ids == ["V1-01"], (
        f"leg 1 (info-string backtick fence, e.g. ```markdown): a fenced impostor row was "
        f"admitted as real: {leg1_ids}"
    )

    # Leg 2 (tilde-with-info fence).
    leg2_doc = f"{row_a}\n\n~~~text\n{impostor}\n~~~\n"
    leg2_ids = [row[0] for row in _closure_rows(leg2_doc)]
    assert leg2_ids == ["V1-01"], (
        f"leg 2 (tilde-with-info fence, ~~~text): a fenced impostor row was admitted as real: "
        f"{leg2_ids}"
    )

    # Leg 3 (nested fence, an info-string outer opener containing a bare inner fence).
    leg3_doc = (
        f"{row_a}\n\n"
        f"````markdown\nouter fence opens\n\n```\ninner fence\n{impostor}\n```\n\n"
        f"more outer content\n````\n"
    )
    leg3_ids = [row[0] for row in _closure_rows(leg3_doc)]
    assert leg3_ids == ["V1-01"], (
        f"leg 3 (nested fence, info-string outer opener): the inner fence desynchronised the "
        f"tracker or admitted the impostor row: {leg3_ids}"
    )

    # Leg 4 (indented info-string fence, GD-02's repair). Only the fence DELIMITERS are indented
    # (3 spaces, within CommonMark's 0-3 bound) -- the impostor row itself stays at column 0, so it
    # is a genuine _ROW_LINE_PATTERN candidate whether or not the fence mask works. Wave 12's own
    # leg 4 indented the impostor row too, invisible to _ROW_LINE_PATTERN regardless of masking --
    # the leg passed identically with fence-awareness fully disabled (`14-REVIEW-WAVE12.md` GD-02).
    leg4_doc = f"{row_a}\n\n   ```markdown\n{impostor}\n   ```\n"
    leg4_raw_row_shaped = sum(1 for line in leg4_doc.splitlines() if _ROW_LINE_PATTERN.match(line))
    assert leg4_raw_row_shaped == 2, (
        "leg 4 setup (indented info-string fence): the fixture must contain two row-shaped lines "
        "when scanned without fence awareness, or the leg could pass vacuously"
    )
    leg4_ids = [row[0] for row in _closure_rows(leg4_doc)]
    assert leg4_ids == ["V1-01"], (
        f"leg 4 (indented info-string fence): an indented fenced impostor row was admitted as "
        f"real: {leg4_ids}"
    )

    # Leg 5 (info-string fence left unterminated at end of document).
    leg5_doc = f"{row_a}\n\n```markdown\n{impostor}\n"
    leg5_ids = [row[0] for row in _closure_rows(leg5_doc)]
    assert leg5_ids == ["V1-01"], (
        f"leg 5 (info-string fence unclosed at end of document): an unterminated fenced impostor "
        f"row was admitted as real: {leg5_ids}"
    )

    # Leg 6 (no over-suppression). A real row appearing after a closed info-string-fenced block is
    # still returned.
    row_c = _synthetic_row_line("V1-03", "Item C", "discharged", "closes via `tests/x.py::test_c`.")
    leg6_doc = f"{row_a}\n\n```markdown\nno row-shaped line in here, just prose\n```\n\n{row_c}\n"
    leg6_ids = [row[0] for row in _closure_rows(leg6_doc)]
    assert leg6_ids == ["V1-01", "V1-03"], (
        f"leg 6 (no over-suppression, info-string fence): a real row after a closed "
        f"info-string-fenced block went missing: {leg6_ids}"
    )


def test_a_row_shaped_line_missing_its_terminator_raises_rather_than_vanishing() -> None:
    """GC-09 (`14-REVIEW-GAPCLOSURE.md`): a row-shaped line missing its trailing pipe terminator
    (`| V1-05 | item | accept | rationale`, no closing `|`) used to fail `_ROW_LINE_PATTERN`
    outright and be silently dropped, contradicting `_closure_rows`' own "raises rather than being
    silently dropped" docstring promise, which held only for the wrong-cell-count shape. Two legs:
    the unfenced line raises; the same line inside a fence neither raises nor is counted.
    """
    row_a = _synthetic_row_line("V1-01", "Item A", "discharged", "closes via `tests/x.py::test_a`.")
    terminator_less_line = "| V1-05 | item | accept | rationale"

    # Leg 1: unfenced, raises naming the missing terminator.
    unfenced_doc = f"{row_a}\n{terminator_less_line}\n"
    with pytest.raises(AssertionError, match="missing its trailing pipe terminator"):
        _closure_rows(unfenced_doc)

    # Leg 2 (converse, WR-01 preserved): the same shape inside a fence does not raise and is not
    # counted.
    fenced_doc = f"{row_a}\n\n```\n{terminator_less_line}\n```\n"
    fenced_ids = [row[0] for row in _closure_rows(fenced_doc)]
    assert fenced_ids == ["V1-01"], (
        f"leg 2 (fenced terminator-less line): must not raise and must not be counted: "
        f"{fenced_ids}"
    )


def test_a_row_shaped_line_names_which_defect_it_has() -> None:
    """GD-08. `_ROW_CANDIDATE_PATTERN`'s widening from the exact-spacing shape to the ID shape
    means a row candidate can now reach the raise for two genuinely different reasons, and each
    must be pinned by its own `match=` pattern -- GC-03's discipline applied to this parser's own
    diagnostics.

    Before this widening: a spacing-variant row (`|V1-05| ... |`, `|  V1-05  | ... |`) was
    misdiagnosed with the terminator reason it did not have (it has a trailing pipe), and a
    mistyped-ID row (`| V1-5 | ... |`, `| V1-020 | ... |`) matched neither pattern and vanished
    before any check saw it -- measured in `14-REVIEW-WAVE12.md` GD-08 and reproduced here as the
    four legs below.
    """
    row_a = _synthetic_row_line("V1-01", "Item A", "discharged", "closes via `tests/x.py::test_a`.")

    spacing_id_match = r"does not use the canonical `\| V1-NN \| \.\.\. \|` cell spacing"

    # Legs 1-2: non-canonical cell spacing, no trailing-pipe problem -- must name the spacing/ID
    # reason, not the terminator reason.
    spacing_variants = (
        "|V1-05| item | accept | rationale |",
        "|  V1-05  | item | accept | rationale |",
    )
    for spacing_variant in spacing_variants:
        with pytest.raises(AssertionError, match=spacing_id_match):
            _closure_rows(f"{row_a}\n{spacing_variant}\n")

    # Legs 3-4: a mistyped ID (one digit, three digits) -- previously vanished entirely; now a
    # genuine candidate that raises naming the spacing/ID reason.
    malformed_id_variants = (
        "| V1-5 | item | accept | rationale |",
        "| V1-020 | item | accept | rationale |",
    )
    for malformed_id_variant in malformed_id_variants:
        with pytest.raises(AssertionError, match=spacing_id_match):
            _closure_rows(f"{row_a}\n{malformed_id_variant}\n")

    # Non-vacuity: the terminator reason is still reachable and distinct from the spacing/ID
    # reason, for the shape that genuinely has no trailing pipe.
    with pytest.raises(AssertionError, match="missing its trailing pipe terminator"):
        _closure_rows(f"{row_a}\n| V1-06 | item | accept | rationale\n")


def test_the_closure_record_carries_its_own_fenced_row_regression_pin() -> None:
    """The live corpus half of WR-01, added by this plan (GD-05): without it, fence-blindness in
    this parser was caught only by synthetic fixtures, and the fence-blind mutant left
    `test_the_closure_record_covers_all_nineteen_items` green (measured, `14-REVIEW-WAVE12.md`
    GD-05: 19 raw row-shaped lines, 19 parsed rows, 0 masked row candidates -- the pin this
    module's docstring used to claim was simply absent from the committed record).
    """
    lines = _closure_document_text().splitlines()
    fenced = _fenced_line_mask(lines)
    pinned = [
        ln for ln, is_fenced in zip(lines, fenced) if is_fenced and _ROW_CANDIDATE_PATTERN.match(ln)
    ]
    assert pinned, (
        "14-DEBT-CLOSURE.md carries no fenced row-shaped line -- this module's own docstring "
        "claims a live regression pin exists in the record, and it must not merely be asserted"
    )


def test_the_cr04_defect_reproduction_switch_still_reproduces_cr04() -> None:
    """GC-07 (`14-REVIEW-GAPCLOSURE.md`): `discard_backtick_span_citations` and its two helpers
    (`_backtick_spans`, `_inside_any_span`) were dead in the shipped suite -- no test drove the
    `True` branch, so the claim that it reproduces CR-04 on demand was prose, not a control. This
    test makes the branch executable.
    """
    cell = "closes via `tests/test_aa4_run_orchestration.py::test_anything`."
    assert _cell_citations(cell) != frozenset(), (
        "setup: the default (False) branch must still extract the backticked citation"
    )
    assert _cell_citations(cell, discard_backtick_span_citations=True) == frozenset(), (
        "the discard_backtick_span_citations=True branch no longer reproduces CR-04's original "
        "defect (every citation discarded because it is backtick-quoted)"
    )
