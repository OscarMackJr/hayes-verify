"""Plan `14-02` Task 1's four-state checkpoint-record gate, scoped to
`.planning/phases/14-v1-0-debt-triage/`.

**This is a governance-record gate.** It imports no `hayes_verify` module and reads only
`.planning/` documents as plain text. It is a **self-contained** sibling of
`tests/test_governance_coverage_certification_recommendation.py` (Phase 13's own copy of this
shape) and `tests/test_d8_closure_checkpoint_d4_15.py` /
`tests/test_portfolio_certification_record.py` (the two earlier copies that file's own docstring
names). Nothing is imported from any of them -- every constant and helper below is declared fresh,
in this module's own namespace, so a later change to Phase 13's file cannot silently alter this
phase's guarantee (CLAUDE.md § "Threat models: a mitigation must name what enforces it").

**Why this file exists rather than extending Phase 13's.** That file's own `_checkpoint_plans` and
`_phase_thirteen_governance_record_documents` are hard-scoped to `PHASE_THIRTEEN_DIR` and do not
scan this phase's SUMMARYs at all. Plan `14-02` puts a *new* blocking checkpoint (Task 3, the
disposition on V1-01/V1-12/V1-15) whose record needs its own scoped, fabrication-resistant
classifier -- copying Phase 13's **repaired semantics**, not its code.

**What "repaired semantics" means, concretely (copied in behaviour from
`tests/test_governance_coverage_certification_recommendation.py`, re-derived independently here):**

- **CR-01's repair, applied to both the RULED and PARTIAL branches.** A ruling marker (or the
  partial marker) with an *empty* recorded response is `"DEFECT"`, never the state the marker names.
  A governance record asserting a ruling with zero recorded developer words is not a ruling.
- **CR-02's repair.** Every marker is matched **line-anchored** -- a line whose stripped text starts
  with the marker -- never as a bare substring. A narrative sentence that merely *mentions* a marker
  in passing must not satisfy a presence check the way the marker's own recorded line does.
- **CR-03's repair, generalised to section-splitting itself.** A checkpoint-headed section that
  carries *no* recognisable field marker at all -- not even an attempt at one -- is malformed, and
  `_checkpoint_sections` **raises** rather than silently dropping it. A dropped malformed section
  vanishes from the count; a raised one fails loudly and is impossible to miss.
- **WR-10's accepted residual, carried forward unchanged, not silently re-scoped.**
  `has_not_performed` is deliberately an *unanchored* substring test for `NOT_PERFORMED_MARKER`
  (never line-anchored the way `VERBATIM_MARKER` and `RULED_MARKER` are). This is the same
  asymmetry Phase 13's analog states explicitly: anchoring is safe in the direction that makes a
  *ruling* harder to assert, unsafe in the direction that makes a *decline* harder to assert. The
  accepted false-positive this buys: a genuine verbatim developer response that happens to *quote*
  the decline phrase (e.g. "don't record this as RULING NOT PERFORMED, I'm ruling now") sets both
  `has_ruled`-or-`has_partial` and `has_not_performed`, and without `PARTIAL_MARKER` present the
  record classifies `DEFECT` rather than the state the developer actually gave. This is
  fail-closed, not fail-open -- a genuinely-ruled checkpoint is reported as a malformed record for
  a human to look at, never silently misread as a decline or silently accepted as ruled. No regex
  can distinguish a quoted phrase inside a developer's own words from a genuinely recorded marker,
  so the unanchored scan is kept and this residual is accepted rather than chased away, exactly as
  `13-REVIEW-DISPOSITIONS.md`'s WR-10 row disposes it.

**WR-02's accepted residual (`14-REVIEW.md`), documented and tested by plan `14-09`.**
`_has_nonempty_response_after` consults only the first line-anchored occurrence of its marker in a
section -- once that occurrence's own paragraph search concludes, the function returns, and any
later occurrence of the same marker is never examined. Concretely: a genuinely non-empty *second*
occurrence of `DEVELOPER RESPONSE (VERBATIM):`, following an empty *first* occurrence that is
itself terminated by a line opening a different field marker, classifies `"DEFECT"`, never
`"RULED"` -- a real ruling reported as a malformed record for a human to look at, never silently
accepted. This is fail-closed: WR-02's own review text offers scanning every occurrence as an
alternative fix, and this plan deliberately declines it, because widening the scan would let an
empty first block followed by any later non-empty text classify `"RULED"` -- the same fail-open
shape `14-REVIEW.md`'s CR-01 (above) just cost this phase a critical finding over. The behaviour is
not claimed to be correct in general; it is accepted, for the reason just given, and pinned in both
directions -- plus a positive anchor and the absence case -- by
`test_the_verbatim_response_scan_is_first_occurrence_only_and_fails_closed`.

**`14-REVIEW.md`'s own CR-01, repaired by plan `14-09` (distinct from the "CR-01's repair" bullet
above, which is Phase 13's finding, copied in behaviour), and re-repaired by plan `14-12` for the
info-string fence form.** `_checkpoint_sections` used to treat any line matching `_HEADING_RE` as a
heading candidate regardless of whether it sat inside a fenced code block. A fenced block quoting a
checkpoint heading, `RULED`, and `DEVELOPER RESPONSE (VERBATIM):` -- exactly the shape a SUMMARY
naturally uses to document *this* gate, or to illustrate what a ruling record looks like -- was
therefore split out as a second, fabricated checkpoint section and could classify `"RULED"` with no
ruling ever given. The defect fired twice during this phase's own execution (`14-02-SUMMARY.md` §
"Deviations from Plan", deviations 1 and 2), and both times the fix applied was to reword the
affected prose so it no longer matched the shape -- never to fix the parser. Plan `14-09`'s own
repair covered only a **bare** fence delimiter (` ``` `, `~~~`); an info-string opener
(` ```python `, ` ```markdown `, `~~~text`) was not recognised as opening a fence at all, so the
same fabrication reproduced verbatim through that form, and the fence's own bare closing delimiter
was read as a fresh opener, inverting the mask and hiding real headings for the rest of the
document -- measured live against the real, committed `14-06-SUMMARY.md` (413 lines, 189 masked, 12
real headings hidden, before this plan's repair). `_checkpoint_sections` is now fence-aware over
five delimiter forms (see `_fenced_line_mask`): a line inside an open backtick- or tilde-delimited
fence, whether the opener carries an info string or not, including nested fences of mismatched
lengths, an indented fence, and a fence left unterminated at end of document, is never a heading
candidate. `test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block` and
`test_the_checkpoint_scanner_handles_every_fence_delimiter_form` are the checks that prove this, in
both directions -- they also prove the fix does not over-suppress a real, unfenced heading that
follows a closed fence, and that CR-03's raise still fires for a genuinely unfenced malformed
section while no longer firing for the same shape inside a fence.

**Marker literals.** Four states, matched via three state markers plus one response marker (a
`RULED`/`PARTIAL RULING`/`RULING NOT PERFORMED` line naming what happened, and a
`DEVELOPER RESPONSE (VERBATIM):` line introducing the developer's own quoted words) -- see the
module constants below. `"DEFECT"` itself carries no dedicated marker; it is always derived from
the absence or malformation of the other three.

**Wave 13 (`14-13-PLAN.md`), closing `14-REVIEW-WAVE12.md`'s GD-01, GD-02, GD-03, GD-06, GD-07,
GD-09, GD-12, GD-14 and GD-17.** Wave 12's fence repair covered only CommonMark's *fenced*
code-block form; its *indented* form (4+ leading spaces) was completely unguarded, so an
illustrative ruling written as an indented block still fabricated `RULED` with zero ruling ever
given (GD-01). Both `_marker_line_present` and `_HEADING_RE` are now bound to CommonMark's 0-3
leading-space limit via a shared `_marker_line_re` helper (also closing GD-09's divergence between
the two marker scans), matched against `line.rstrip()` rather than `line.strip()` -- stripping is
what discarded the indentation that distinguishes CommonMark code from a record line in the first
place. `_FENCE_OPEN_RE` is likewise bound to CommonMark's leading-space limit for an opener
(GD-06): an indented lone fence delimiter can no longer open a phantom fence that swallows the
rest of a document -- the precise bound and its enforcing spec cases are named in
`_fenced_line_mask`'s own docstring, not repeated here.
`test_the_checkpoint_scanner_handles_every_fence_delimiter_form`'s leg 4 (GD-02) now indents only
the fence delimiters, not the quoted heading, so it fails when fence-awareness is removed --
previously it indented the impostor heading itself, which made it invisible to `_HEADING_RE`
whether or not the mask worked at all. `_FENCE_SPEC_CASES` (GD-03, GD-07) now carries five negative
cases, each the sole named killer of one mutant; the two "independently declared" copies of this
table (this module's and `tests/test_governance_coverage_phase_fourteen_debt_closure.py`'s) are
identical in case name and mask, and that duplication is stated plainly as self-containment, not
corroboration -- the corroboration is `tests/test_governance_gate_mutation_kills.py`'s harness.
A 1-3-space-indented ATX heading is now found (GD-14); a setext heading is deliberately declined,
and the decline is named by a test rather than merely happening -- see `_checkpoint_sections`'s
docstring.
"""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
PHASE_FOURTEEN_DIR = REPO_ROOT / ".planning" / "phases" / "14-v1-0-debt-triage"

# The three state markers, plus the one response marker. Matched line-anchored (a line whose
# stripped text starts with the marker) everywhere except NOT_PERFORMED_MARKER -- see WR-10 above.
RULED_MARKER = "RULED"
PARTIAL_MARKER = "PARTIAL RULING"
NOT_PERFORMED_MARKER = "RULING NOT PERFORMED"
VERBATIM_MARKER = "DEVELOPER RESPONSE (VERBATIM):"

# Every marker this file recognises, used both to bound a response's own paragraph (stop at the
# next field marker's line, never at the first blank line, so a multi-line response is not
# truncated) and to decide whether a checkpoint-headed section is a genuine attempt at a record at
# all, rather than nothing.
_FIELD_MARKERS: tuple[str, ...] = (
    RULED_MARKER,
    PARTIAL_MARKER,
    NOT_PERFORMED_MARKER,
    VERBATIM_MARKER,
)

# GE-10's widening: the text after the hashes is now optional, recognising CommonMark's EMPTY ATX
# heading (a bare `##` on its own line) while still declining `#foo` (no separating whitespace).
# Measured before adoption (`14-14-PLAN.md` Task 5): 0 newly recognised headings across every
# `*-SUMMARY.md` in the phase directory, and the corpus-wide ruling census unchanged.
_HEADING_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*))?$")

# GE-09's repair: a line indented 4+ spaces, or by a tab, is CommonMark CODE, not paragraph prose
# -- distinct from (and in addition to) a heading match. Used by `_has_nonempty_response_after`
# to terminate a response paragraph on an indented line, the same fail-closed outcome the old
# unanchored `startswith("#")` reached by accident for an indented "#" line specifically.
_INDENTED_CODE_LINE_RE = re.compile(r"^(?: {4,}|\t)\S")


def _marker_line_re(marker: str) -> re.Pattern[str]:
    """Compile a line-anchored marker pattern bound to CommonMark's 0-3 leading-space limit
    (GD-01/GD-06/GD-09/GD-14): a marker preceded by four or more spaces opens an indented code
    block, not a record line, and this pattern must never match it -- the same guarantee
    `_fenced_line_mask` gives the *fenced* form, extended here to the *indented* form GD-01 found
    unguarded. `marker` must be followed by end-of-line, whitespace, or punctuation -- GC-13's
    negative lookahead over `[A-Za-z0-9_]` -- so `RULED OUT: option A was discarded` does not set
    `has_ruled` merely because the line's text happens to start with the `RULED` prefix.

    Shared by `_marker_line_present` and `_has_nonempty_response_after` (GD-09): the two scans used
    to apply different boundary rules -- one line-anchored and 0-3-bound, the other a bare
    unanchored `startswith` -- and could disagree about the same line. Routing both through this
    one helper makes that impossible by construction, and pins the residual `_marker_line_present`
    and `_has_nonempty_response_after` still deliberately disagree about (a genuine verbatim
    response opening with a marker-shaped word) as a single, named, accepted direction rather than
    two independently-drifting behaviours.
    """
    return re.compile(rf"^ {{0,3}}{re.escape(marker)}(?![A-Za-z0-9_])")


def _marker_line_present(text: str, marker: str) -> bool:
    """Whether `marker` opens a line of its own in `text`, rather than merely occurring as a
    substring somewhere in it (CR-02), and is not itself inside an indented (4+ space) code block
    (GD-01). Applied to `RULED_MARKER`, `PARTIAL_MARKER`, and `VERBATIM_MARKER` -- never to
    `NOT_PERFORMED_MARKER`, which stays an unanchored substring test per WR-10's accepted residual.

    Matches against `line.rstrip()`, not `line.strip()` -- stripping discards the leading
    indentation `_marker_line_re`'s own 0-3-space bound depends on to tell CommonMark code from a
    record line.
    """
    pattern = _marker_line_re(marker)
    return any(pattern.match(line.rstrip()) for line in text.splitlines())


def _has_nonempty_response_after(section: str, marker: str) -> bool:
    """Whether at least one non-blank line follows `marker`'s own line-anchored occurrence in
    `section`, scoped to that marker's own paragraph. The scan stops at the next Markdown heading
    or at the next line opening a *different* member of `_FIELD_MARKERS` -- whichever comes first
    -- so a response is never accidentally absorbed from a sibling marker's own paragraph (the same
    boundary discipline CR-01's fix requires). Whitespace-only lines are treated as empty (a lone
    space or tab does not count as a recorded response). Returns `False` if `marker` has no
    line-anchored occurrence at all.

    GD-09's repair: both the marker's own occurrence and the "does this line open a *different*
    field marker" termination check now route through `_marker_line_re`, the same 0-3-space-bound,
    GC-13-lookahead pattern `_marker_line_present` uses, rather than a bare unanchored `startswith`.

    GE-09's repair: the heading half of this same boundary was left, until this plan, as a bare
    unanchored `stripped_following.startswith("#")` -- unbounded (a 4+-space-indented `#`,
    CommonMark code, still terminated the paragraph) and matching `#foo`, which is not an ATX
    heading in CommonMark at all. It diverged from `_HEADING_RE`, which GD-14 bound to 0-3 spaces
    and (until GE-10's widening) required a separating space. The boundary now matches
    `_HEADING_RE` against `following.rstrip()` -- the same module heading pattern, routed through
    the same helper, so a genuine developer response whose first line opens with a hash (e.g.
    `"#1 and #2 approved, ship it"`) is retained rather than discarded and reported malformed.

    The accepted residual this keeps, deliberately and unchanged: a genuine verbatim response that
    itself opens with a marker-shaped word (e.g. "RULED OUT the third option; approved the rest.")
    still terminates its own paragraph at that line and classifies `"DEFECT"`, fail-closed -- pinned
    by `test_the_two_marker_scans_apply_the_same_boundary_rule` in the same shape WR-02 and WR-10's
    residuals are documented and pinned, not silently altered.
    """
    lines = section.splitlines()
    own_pattern = _marker_line_re(marker)
    for index, line in enumerate(lines):
        own_match = own_pattern.match(line.rstrip())
        if not own_match:
            continue
        trailing = line.rstrip()[own_match.end() :].strip()
        if trailing:
            return True
        for following in lines[index + 1 :]:
            stripped_following = following.strip()
            if _HEADING_RE.match(following.rstrip()):
                break
            if _INDENTED_CODE_LINE_RE.match(following):
                # GE-09: a line indented 4+ spaces (or a tab) is CommonMark CODE, not paragraph
                # prose, and terminates the response paragraph the same way a heading does --
                # preserved from the pre-repair behaviour, which happened to reach this same
                # fail-closed outcome by accident (an unanchored startswith("#") also matched an
                # indented "#" line's stripped text). Declared as its own check so the boundary is
                # correct for a non-hash indented line too, not merely for one that happens to
                # start with "#".
                break
            if any(
                _marker_line_re(other_marker).match(following.rstrip())
                for other_marker in _FIELD_MARKERS
                if other_marker != marker
            ):
                break
            if stripped_following:
                return True
        return False
    return False


def classify_checkpoint_section(section: str) -> str:
    """Classify one checkpoint-headed section's text into one of four machine-distinguishable
    states.

    GC-02's repair (`14-REVIEW-GAPCLOSURE.md`): `section` is unfenced first, via `_unfenced_text`,
    before any marker is looked for. A fenced illustration of a ruling -- a bare-fenced block
    quoting `RULED` and `DEVELOPER RESPONSE (VERBATIM):` inside an otherwise genuine, unruled
    section -- is not a ruling, and used to classify `"RULED"` regardless of the section-splitting
    fix, because `classify_checkpoint_section` operated on raw, unmasked lines. This is independent
    of GC-01/CR-01: the fence here can be bare, and the fabrication still fires one level below
    section-splitting.

    - `"RULED"`: `RULED_MARKER` opens a line of its own, and `VERBATIM_MARKER` is followed by a
      non-empty response. `RULED_MARKER` present with an empty response is `"DEFECT"`, not
      `"RULED"` -- CR-01's repair, applied here exactly as it is applied to the `PARTIAL` branch.
    - `"PARTIAL"`: `PARTIAL_MARKER` opens a line of its own, and `VERBATIM_MARKER` is followed by
      a non-empty response. `PARTIAL_MARKER` present with an empty response is `"DEFECT"`.
    - `"NOT PERFORMED"`: `NOT_PERFORMED_MARKER` occurs (unanchored, WR-10) and neither
      `RULED_MARKER` nor `PARTIAL_MARKER` opens a line of its own.
    - `"DEFECT"`: everything else -- in particular, both a ruling claim (`RULED_MARKER` or
      `PARTIAL_MARKER` present) and `NOT_PERFORMED_MARKER` present, with no `PARTIAL_MARKER` to
      reconcile them, is deliberately fail-closed `"DEFECT"` rather than an inferred `"RULED"` or
      `"NOT PERFORMED"` -- this is WR-10's accepted residual: a genuine verbatim response that
      *quotes* the decline phrase trips this branch. That is a known, accepted false positive, not
      an oversight -- see the module docstring.
    """
    section = _unfenced_text(section)
    has_ruled = _marker_line_present(section, RULED_MARKER)
    has_partial = _marker_line_present(section, PARTIAL_MARKER)
    has_not_performed = NOT_PERFORMED_MARKER in section  # WR-10: deliberately unanchored

    if has_partial:
        return "PARTIAL" if _has_nonempty_response_after(section, VERBATIM_MARKER) else "DEFECT"

    if has_ruled and has_not_performed:
        return "DEFECT"

    if has_ruled:
        return "RULED" if _has_nonempty_response_after(section, VERBATIM_MARKER) else "DEFECT"

    if has_not_performed:
        return "NOT PERFORMED"

    return "DEFECT"


def _looks_like_a_ruling_attempt(section_text: str) -> bool:
    """`True` when `section_text` contains at least one of `_FIELD_MARKERS` anywhere -- the
    deliberately loose check that separates a genuine (if malformed) attempt at a record from a
    checkpoint-headed section with nothing recognisable in it at all.
    """
    return any(marker in section_text for marker in _FIELD_MARKERS)


_FENCE_OPEN_RE = re.compile(r"^ {0,3}(`{3,})[^`]*$|^ {0,3}(~{3,}).*$")
# GE-01's fix: bound the CLOSER to CommonMark's 0-3-space indentation limit too, matched on
# `line.rstrip()` -- declared fresh in this module's own namespace, imported from nowhere, per
# this module's self-containment design. Kills mutant M-09 (unbounded_closer_indent) together with
# the two new negative spec cases below and the symmetry test.
_FENCE_CLOSE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})[ \t]*$")


def _fenced_line_mask(lines: list[str]) -> list[bool]:
    """`True` at index `i` when `lines[i]` is either fence content or a fence delimiter line
    itself -- i.e. a line that must never be treated as a heading candidate.

    **Opener, GC-01's repair, bounded by GD-06.** A line whose text, after only trailing
    whitespace is removed (`line.rstrip()`, never `line.strip()` -- GD-06), is a run of three or
    more backtick characters preceded by 0-3 spaces and followed by an info string containing no
    backtick (` ```python `, ` ```markdown `), or a run of three or more tilde characters preceded
    by 0-3 spaces and followed by any info string (`~~~text`), OPENS a fence when none is open --
    `_FENCE_OPEN_RE`'s two alternatives, both now bounded to CommonMark's 0-3-space indentation
    limit for an opener; `three_space_indented_fence` and `four_space_indent_is_code_not_a_fence`
    in `_FENCE_SPEC_CASES` are the inclusive-edge and exclusive-edge cases that fail if this bound
    is removed, and mutant M-06 in `tests/test_governance_gate_mutation_kills.py` is what proves
    they are load-bearing. Before this bound, a lone indented delimiter line -- itself CommonMark
    code, not a fence opener -- was read as opening a fence, which then stayed open until the next
    bare delimiter or end of document -- a phantom fence that could swallow a real heading (GD-06).
    Measured against the live corpus (`<measured_facts>` item 3 of `14-13-PLAN.md`): the bound
    changes the computed mask on zero lines across every `.md` file in the phase directory, so it
    closes the inversion without moving anything real. The fence character and the opening run's
    length come from the captured delimiter run itself, never from the whole matched line, so an
    info string never leaks into `fence_char`/`fence_len`.

    **Closer, bounded by GE-01 the same way the opener is bounded by GD-06.** A line CLOSES an
    open fence only if it matches `_FENCE_CLOSE_RE` on `line.rstrip()` -- 0-3 leading spaces, then
    a bare run of the *same* fence character of length greater than or equal to the opening run's
    length, then only trailing spaces or tabs to end of line; `indented_closer_still_closes` and
    `four_space_indented_closer_does_not_close` in `_FENCE_SPEC_CASES` are the inclusive-edge and
    exclusive-edge cases that fail if this bound is removed, and mutant M-09 in
    `tests/test_governance_gate_mutation_kills.py` is what proves they are load-bearing. This is
    the CommonMark rule and it is load-bearing: widening the closer to accept an info string would
    let a line that never opened a fence close one, which is exactly the inversion direction
    GC-01 exists to remove (an unrecognised opener's own closer misread as a fresh opener, masking
    everything after it until the next bare delimiter or end of document). A shorter or
    differently-charactered run than the opener is ordinary fenced content, which is what makes
    nested fences of mismatched lengths (a three-backtick run inside a four-backtick fence)
    resolve correctly rather than closing the outer fence early. A fence left open at end of
    document stays open for the rest of the document. Opener and closer are each independently
    bounded to CommonMark's leading-space limit, both matched on `line.rstrip()`, so a delimiter
    run past that limit is CommonMark code when no fence is open and CommonMark content when one
    is (GE-01, GE-12) -- see `test_the_opener_and_closer_indentation_bounds_are_symmetric` for the
    behavioural proof that needs no spec table at all.

    This is CR-01's repair (`14-REVIEW.md`), re-repaired by plan `14-12` for the info-string,
    tilde-with-info, nested, indented and unclosed-at-EOF forms `14-09`'s bare-only version missed
    (`14-REVIEW-GAPCLOSURE.md` GC-01): a fenced block that quotes checkpoint marker text --
    including a checkpoint heading, `RULED`, and `DEVELOPER RESPONSE (VERBATIM):` -- can no longer
    be parsed as a genuine second checkpoint section, because none of its lines are ever heading
    candidates in the first place, regardless of whether its opener carries an info string. Pinned
    by `test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block` (the original
    bare-fence legs) and `test_the_checkpoint_scanner_handles_every_fence_delimiter_form` (the five
    delimiter forms the original legs never exercised), plus
    `test_the_fence_mask_conforms_to_the_declared_specification` against `_FENCE_SPEC_CASES`, a
    specification declared in this module's own namespace rather than compared against the
    debt-closure module's byte-identical (and, until this plan, byte-identically wrong) sibling
    copy.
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


def _unfenced_text(section: str) -> str:
    """`section`'s own lines with every fenced line removed -- GC-02's repair
    (`14-REVIEW-GAPCLOSURE.md`), applying CR-01's fence-awareness to *classification*, not only to
    *section-splitting*. `_marker_line_present` and `_has_nonempty_response_after` need no change
    once their input is unfenced: both already scan line-by-line for a line-anchored marker, so
    feeding them a document with fenced lines dropped is sufficient -- there is no marker-spanning
    logic that a removed line could break apart.
    """
    lines = section.splitlines()
    mask = _fenced_line_mask(lines)
    return "\n".join(line for line, fenced in zip(lines, mask) if not fenced)


def _checkpoint_sections(text: str) -> tuple[str, ...]:
    """Split `text` into checkpoint-headed sections: every Markdown heading whose own text contains
    `checkpoint`, case-insensitively, taken from its heading line to the next heading of the *same
    or higher* level (fewer or equal `#` characters), or to the end of the document.

    Headings inside a fenced code block (backtick- or tilde-delimited, opener bare or carrying an
    info string, including nested fences of mismatched lengths, an indented fence, and a fence left
    unterminated at end of document) are never heading candidates at all -- see
    `_fenced_line_mask`. This closes CR-01 from `14-REVIEW.md`: a fenced block quoting `RULED` and
    `DEVELOPER RESPONSE (VERBATIM):` under a heading-shaped line used to be split out as a genuine
    second checkpoint section and could classify `RULED` with no ruling given. It fired twice
    during this phase's own execution (`14-02-SUMMARY.md` § "Deviations from Plan", deviations 1
    and 2), and both times the workaround was to reword the affected prose rather than fix the
    parser. `test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block` is the
    check that proves the fence guarantee over bare delimiters: legs 1, 3 and 4 pin the fabrication
    direction across backtick, tilde, and nested fences; leg 5 proves a real unfenced heading after
    a closed fence is still found (no over-suppression); leg 6 covers an unterminated fence.
    `test_the_checkpoint_scanner_handles_every_fence_delimiter_form` extends the same proof to the
    info-string, tilde-with-info, nested-with-info-string, indented and unclosed-at-EOF forms
    `14-09`'s original repair missed (`14-REVIEW-GAPCLOSURE.md` GC-01).

    The text handed to `_looks_like_a_ruling_attempt` below is itself unfenced via
    `_unfenced_text` before the malformed-section check runs -- GC-02's repair, so a
    checkpoint-headed section whose only field-marker-shaped text sits inside a fence is treated as
    carrying no recognisable marker at all, and raises, rather than being read as an attempt.
    `test_the_checkpoint_classifier_is_fence_aware_on_the_section_body` leg 2 pins the raise this
    produces.

    A malformed section -- a checkpoint heading with no recognisable field marker anywhere beneath
    it, once unfenced (`_looks_like_a_ruling_attempt` is `False`) -- **raises** `AssertionError`
    rather than being silently dropped (CR-03, generalised here to section-splitting itself: a
    dropped malformed row vanishes from a count; a raised one fails loudly and cannot be missed).
    This raise is preserved for a genuinely unfenced malformed section and no longer fires for the
    same shape inside a fence -- leg 7 of
    `test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block` pins both halves.

    **Heading recognition (GD-14): CommonMark's 0-3-space ATX indentation bound is accepted; setext
    headings are deliberately declined, not overlooked.** `_HEADING_RE` matches an ATX heading
    (`#` through `######`) indented 0-3 spaces. A setext heading (a title line followed by a line
    of `=` or `-` characters, with no leading `#`) is valid CommonMark and is used elsewhere in this
    repository's planning documents, but is not recognised here: supporting it would require
    two-line lookahead through the same fence mask this function already applies line-by-line, and
    every governance record this gate scans (`*-SUMMARY.md`) uses ATX headings throughout, measured
    at plan `14-13` time. `test_the_heading_scan_accepts_commonmark_indentation_and_declines_setext`
    is the test that fails if this decline is silently reversed.
    """
    lines = text.splitlines()
    fenced = _fenced_line_mask(lines)
    headings = [
        (index, len(match.group(1)))
        for index, line in enumerate(lines)
        if not fenced[index] and (match := _HEADING_RE.match(line))
    ]

    sections: list[str] = []
    for position, (line_no, level) in enumerate(headings):
        heading_line = lines[line_no]
        if "checkpoint" not in heading_line.lower():
            continue
        end = len(lines)
        for later_no, later_level in headings[position + 1 :]:
            if later_level <= level:
                end = later_no
                break
        section_text = "\n".join(lines[line_no:end])
        if not _looks_like_a_ruling_attempt(_unfenced_text(section_text)):
            raise AssertionError(
                f"malformed checkpoint section, no recognisable field marker: {heading_line!r}"
            )
        sections.append(section_text)
    return tuple(sections)


def _summary_paths(directory: Path) -> tuple[Path, ...]:
    return tuple(sorted(directory.glob("*-SUMMARY.md")))


# `(name, lines, expected_mask)` triples, declared fresh in this module's own namespace and
# imported by nothing -- `<measured_facts>` item 3: two byte-identical `_fenced_line_mask` copies
# agreeing with each other was never corroboration for either, so each module pins its mask
# against its own written specification rather than against its sibling's copy.
#
# Fourteen cases (GD-03, GD-06, GD-07): nine positive, five negative. Wave 12's table carried only
# the eight positive cases below `three_space_indented_fence` and its 4-space sibling, with ZERO
# negative cases at all -- so a lenient closer, a cross-character closer, a two-character run and a
# backtick-in-info-string opener each walked straight through it (`14-REVIEW-WAVE12.md` GD-03,
# GD-07, independently reproduced by `14-13-PLAN.md`'s `<measured_facts>` item 1). Wave 13 added
# five negative cases each the sole named killer of exactly one mutant; wave 14 (GE-01) adds two
# more, `four_space_indented_closer_does_not_close` and `tab_indented_closer_does_not_close`, both
# of which are killed by the SAME mutant, M-09 (`unbounded_closer_indent`) -- a measured fact, not
# a tidy one (`14-14-PLAN.md` `<measured_facts>` item 5). So the exclusivity claim is now: five
# cases each break for exactly one mutant, and the two closer cases both break for M-09.
# `tests/test_governance_gate_mutation_kills.py`'s `_MUTANTS` registry names each case's mutant in
# a comment beside the row so a future reader deleting a case can see what they are deleting.
#
# This table's duplication with `tests/test_governance_coverage_phase_fourteen_debt_closure.py`'s
# own, independently-declared copy is for SELF-CONTAINMENT, not corroboration (GD-07): two
# identical tables written by one author are the same evidence counted twice. The corroborating
# evidence is `tests/test_governance_gate_mutation_kills.py`'s mutation harness, which drives both
# modules' real controls against a shared mutant registry -- not this table's sibling.
#
# `indented_info_string_fence` (a bare 4-space fence, expected all-`True`) is RETIRED here: once
# the opener is bounded to CommonMark's 0-3 spaces (GD-06), a 4-space-indented delimiter is code,
# not a fence, so the old expectation was wrong under the repaired rule. It is replaced by
# `three_space_indented_fence` (still a fence) and `four_space_indent_is_code_not_a_fence` (not
# one) -- both measured against the live corpus before being written here
# (`<measured_facts>` item 4 of `14-13-PLAN.md`).
_FENCE_SPEC_CASES: tuple[tuple[str, tuple[str, ...], tuple[bool, ...]], ...] = (
    (
        "bare_backtick",
        ("```", "content", "```", "heading"),
        (True, True, True, False),
    ),
    (
        "info_string_backtick",
        ("```python", "content", "```", "heading"),
        (True, True, True, False),
    ),
    (
        "tilde_bare",
        ("~~~", "content", "~~~", "heading"),
        (True, True, True, False),
    ),
    (
        "tilde_with_info",
        ("~~~text", "content", "~~~", "heading"),
        (True, True, True, False),
    ),
    (
        "nested_with_info_string_on_outer_opener",
        ("````markdown", "outer", "```", "inner", "```", "more outer", "````", "heading"),
        (True, True, True, True, True, True, True, False),
    ),
    (
        # A fence indented 3 spaces is still a fence -- the CommonMark bound is 0-3, inclusive.
        "three_space_indented_fence",
        ("   ```python", "   content", "   ```", "heading"),
        (True, True, True, False),
    ),
    (
        # Kills mutant M-06 (unbounded_opener_indent): a 4-space-indented delimiter is CommonMark
        # CODE, never a fence opener -- the exact inversion GD-06 exists to close.
        "four_space_indent_is_code_not_a_fence",
        ("    ```", "heading"),
        (False, False),
    ),
    (
        "unclosed_at_eof",
        ("```markdown", "content", "still open"),
        (True, True, True),
    ),
    (
        "no_fence_at_all",
        ("heading one", "content", "heading two"),
        (False, False, False),
    ),
    (
        # Kills mutant M-02 (lenient_closer): a closer carrying an info string never closes a fence
        # -- the "closer must stay bare" rule both this module's and the debt-closure module's
        # docstrings call load-bearing (GD-03), previously enforced by zero tests.
        "info_string_line_does_not_close_a_fence",
        ("```python", "content", "```ruby", "still inside", "```", "heading"),
        (True, True, True, True, True, False),
    ),
    (
        # Kills mutant M-03 (cross_character_closer): a run of the OTHER fence character never
        # closes a fence, even at sufficient length.
        "closer_of_the_other_character_does_not_close",
        ("```", "content", "~~~", "still inside", "```", "heading"),
        (True, True, True, True, True, False),
    ),
    (
        # Kills mutant M-04 (two_character_run): CommonMark requires three or more delimiter
        # characters; a two-character run never opens or closes a fence.
        "two_backticks_are_not_a_fence",
        ("``", "content", "``", "heading"),
        (False, False, False, False),
    ),
    (
        # Kills mutant M-05 (backtick_in_info_string): a backtick opener's own info string must
        # not itself contain a backtick, per CommonMark and per `_FENCE_OPEN_RE`'s `[^`]*` half.
        "backtick_in_a_backtick_info_string_is_not_an_opener",
        ("```a`b", "content", "heading"),
        (False, False, False),
    ),
    (
        # The closer's own indentation is independent of the opener's -- a closer indented 0-3
        # spaces still closes, unaffected by GD-06's bound on the OPENER alone.
        "indented_closer_still_closes",
        ("```", "content", "   ```", "heading"),
        (True, True, True, False),
    ),
    (
        # Kills mutant M-09 (unbounded_closer_indent), together with
        # tab_indented_closer_does_not_close below: a 4-space-indented delimiter run inside an
        # open fence is CommonMark CONTENT, never a closer -- GD-06's bound applied to the CLOSER
        # (GE-01). Measured (`14-14-PLAN.md` <measured_facts> item 5): both new cases break under
        # today's shipped (unbounded) closer.
        "four_space_indented_closer_does_not_close",
        ("```", "content", "    ```", "still inside", "```", "heading"),
        (True, True, True, True, True, False),
    ),
    (
        # Kills mutant M-09 as well -- the tab form of the same bound.
        "tab_indented_closer_does_not_close",
        ("```", "content", "\t```", "still inside", "```", "heading"),
        (True, True, True, True, True, False),
    ),
)


# ---- The structural check (Task 3): every claimed bound registered, exercised on both sides,
# and no unregistered bound claim in either fence docstring -- see <the_structural_check> in
# 14-14-PLAN.md for the two narrowings (Family A/B) this implements and why they are narrowed.
# Declared fresh in this module's own namespace.


@dataclass(frozen=True)
class DeclaredBound:
    construct: str  # "opener" or "closer"
    claim: str
    inclusive_case: str
    exclusive_case: str
    # Offset, from the found delimiter line's own index, of the line whose mask value is the
    # "verdict" that discriminates recognised-as-bound from not. The opener's OWN line differs
    # (masked when recognised, unmasked when not); the closer's own line is masked True either
    # way (it is inside-fence content regardless), so the discriminating line is the one AFTER it
    # (still inside vs. genuinely closed).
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
    """Half 1 of the structural gate. For each registered bound: (a) both named cases resolve to
    a member of `_FENCE_SPEC_CASES`; (b) the inclusive case's own line data carries a delimiter at
    exactly the inclusive edge (3 spaces) and the exclusive case's carries one at the exclusive
    edge (4+ spaces or a tab); (c) the two cases' declared masks genuinely differ in the direction
    the bound predicts. Every problem is collected and reported together.

    **This half alone catches GE-01's docstring** (`<the_structural_check>`): before Task 1, the
    closer bound had only its inclusive-edge case registered (`indented_closer_still_closes`) and
    no exclusive-edge case existed at all -- registering that claim would have demanded the
    missing case, which is exactly the case Task 1 added.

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
    """A lexical sentence split on `.`/`!`/`?` followed by whitespace -- sufficient for a
    docstring-proximity proxy, not a claim of grammatical correctness."""
    return tuple(piece.strip() for piece in re.split(r"(?<=[.!?])\s+", text) if piece.strip())


def _family_a_sentences(text: str) -> tuple[str, ...]:
    """Family A -- a quantified bound: a sentence carrying a bound quantifier AND a construct
    word (`<the_structural_check>`)."""
    return tuple(
        s
        for s in _sentences_of(text)
        if _BOUND_QUANTIFIER_RE.search(s) and _CONSTRUCT_WORD_RE.search(s)
    )


def _family_b_sentences(text: str) -> tuple[str, ...]:
    """Family B -- an indentation-invariance claim: a sentence relating `indent*` to
    identical/the-same-way/no-different, plus a construct word."""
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
    """Half 2 of the structural gate -- the anti-drift half: every Family-A and Family-B sentence
    in the module docstring and in `_fenced_line_mask`'s own docstring must cite, by name in
    backticks, at least one spec case registered in `_DECLARED_BOUNDS`. This is what fails when a
    future author writes a new bound claim without a case, and it is what fails against GE-12's
    own sentence (`<the_structural_check>`, reproduced pre-Task-1 in this plan's SUMMARY).

    **The accepted residual, stated rather than concealed.** The two families do not exhaust every
    conceivable prose bound claim -- a sentence phrased outside both patterns escapes. That
    residual is accepted, and the rationale is that the *behavioural* symmetry gate
    (`test_the_opener_and_closer_indentation_bounds_are_symmetric`) needs no prose parsing at all
    and is the primary closure of the class this plan exists to close; this half is a second,
    independent net over the failure mode that actually occurred four times (a claim written and
    never exercised). Both must be recorded as independent, and neither may be cited as the
    other's justification -- the same shape WR-02's and WR-10's residuals are documented in.

    **Non-vacuity leg.** Two synthetic docstrings, one Family-A sentence and one Family-B
    sentence, neither citing a case -- both must be flagged, or the sentence splitter could have
    silently failed to split and the gate would pass on nothing.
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


def _classified_sections(path: Path) -> tuple[tuple[str, str], ...]:
    """`(heading_line, state)` for every checkpoint-headed section in `path`."""
    text = path.read_text(encoding="utf-8")
    results = []
    for section in _checkpoint_sections(text):
        heading = section.splitlines()[0]
        results.append((heading, classify_checkpoint_section(section)))
    return tuple(results)


def test_the_phase_fourteen_checkpoint_classifier_distinguishes_all_four_states() -> None:
    """Drives `classify_checkpoint_section` directly against synthetic sections, one per state,
    plus four fabrication controls (each must classify `"DEFECT"`) and confirms
    `_checkpoint_sections` raises on a malformed section (CR-03) rather than dropping it. Every
    one of the ten legs below is asserted individually so a single regression names exactly which
    shape broke.
    """
    heading = "## Task 3 -- Checkpoint Status"

    # Positive control 1: a genuine RULED section with a non-empty response.
    ruled_text = f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved, ship it\n"
    assert classify_checkpoint_section(ruled_text) == "RULED", "genuine RULED control misclassified"

    # Positive control 2: a genuine NOT PERFORMED section.
    not_performed_text = (
        f"{heading}\n\n{NOT_PERFORMED_MARKER}\n\nno response was given this session.\n"
    )
    assert classify_checkpoint_section(not_performed_text) == "NOT PERFORMED", (
        "genuine NOT PERFORMED control misclassified"
    )

    # Positive control 3: a genuine PARTIAL section with a non-empty response.
    partial_text = f"{heading}\n\n{PARTIAL_MARKER}\n\n{VERBATIM_MARKER}\nV1-01 only: accept\n"
    assert classify_checkpoint_section(partial_text) == "PARTIAL", (
        "genuine PARTIAL control misclassified"
    )

    # Fabrication control 1 (CR-01 shape): ruling marker present, verbatim block empty.
    empty_verbatim = (
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\n\n## Next section\nunrelated text\n"
    )
    assert classify_checkpoint_section(empty_verbatim) == "DEFECT", (
        "CR-01 empty-verbatim control did not classify DEFECT"
    )

    # Fabrication control 2: the ruling marker's only "verbatim" content is whitespace.
    whitespace_only_verbatim = f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\n   \n\t\n"
    assert classify_checkpoint_section(whitespace_only_verbatim) == "DEFECT", (
        "whitespace-only verbatim control did not classify DEFECT"
    )

    # Fabrication control 3 (CR-02 shape): the verbatim marker appears only inside a prose
    # sentence mid-line, never line-anchored.
    narrative_only = (
        f"{heading}\n\n{RULED_MARKER}\n\n"
        f"The convention records a response under {VERBATIM_MARKER} on its own line.\n"
    )
    assert classify_checkpoint_section(narrative_only) == "DEFECT", (
        "CR-02 narrative-mention control did not classify DEFECT"
    )

    # Fabrication control 4: both a ruling claim and the not-performed marker present, no partial
    # marker -- fail-closed, WR-10's accepted residual.
    both_claims = (
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved\n\n"
        f"{NOT_PERFORMED_MARKER}\nunused\n"
    )
    assert classify_checkpoint_section(both_claims) == "DEFECT", (
        "both-claims-no-partial control did not classify DEFECT"
    )

    # Partial marker present, empty response -> DEFECT (CR-01 applied to the PARTIAL branch too).
    partial_empty = f"{heading}\n\n{PARTIAL_MARKER}\n\n{VERBATIM_MARKER}\n\n"
    assert classify_checkpoint_section(partial_empty) == "DEFECT", (
        "PARTIAL-marker-empty-response control did not classify DEFECT"
    )

    # CR-03: a malformed checkpoint section (no recognisable field marker anywhere) must raise,
    # not be silently dropped.
    malformed_doc = (
        "# Doc\n\n## Checkpoint -- nothing recorded\n\n"
        "No field marker anywhere in this section.\n"
    )
    with pytest.raises(AssertionError, match="malformed checkpoint section"):
        _checkpoint_sections(malformed_doc)


def test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block() -> None:
    """CR-01's negative control (`14-REVIEW.md`), the one the ten-leg synthetic suite above never
    had. Six legs -- numbered 1, 3, 4, 5, 6, 7 -- each asserted individually so a regression names
    exactly which shape broke.

    GD-17's repair: the docstring previously said "Legs 1-2 pin the fabrication direction" while the
    assertion actually labelled "leg 2" was leg 1's own non-vacuity SETUP check, not a second
    fabrication leg -- a regression message would have named a leg number this docstring mapped to a
    different shape. The setup assertion below is now labelled `leg 1 setup`, the same shape
    `test_the_checkpoint_scanner_handles_every_fence_delimiter_form` already uses, and the numbering
    is corrected here rather than renumbered, so this test's own leg labels stay stable.

    Leg 1 pins the fabrication direction CR-01 describes: a fenced block quoting a checkpoint
    heading plus `RULED_MARKER` plus a verbatim response must not be counted as a genuine second
    section. Legs 3-4 extend that to tilde fences and to nested fences of mismatched lengths, where
    a naive toggle-on-any-fence-line tracker fails. Leg 5 is the converse control -- the fix must
    not over-suppress a real, unfenced heading that follows a closed fence. Leg 6 covers a fence
    left open at end of document. Leg 7 confirms CR-03's raise survives for a genuinely unfenced
    malformed section while no longer firing for the same shape inside a fence.
    """
    heading = "## Task 3 -- Checkpoint Status"
    heading_b = "## Task 5 -- Checkpoint Status"
    malformed_heading = "## Checkpoint -- nothing recorded here at all"

    genuine_section = (
        f"{heading}\n\n{NOT_PERFORMED_MARKER}\n\nno response was given this session.\n"
    )

    # Legs 1-2 (CR-01, the fabrication direction; and the setup is real, not vacuous).
    fenced_quote = (
        f"```\n{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved, ship it\n```\n"
    )
    leg1_doc = (
        f"{genuine_section}\n## Appendix\n\n"
        f"Quoting the marker text for illustration:\n\n{fenced_quote}"
    )
    assert leg1_doc.count(heading) == 2, (
        "leg 1 setup: fixture must contain the checkpoint heading string exactly twice, or leg 1 "
        "could pass vacuously"
    )
    leg1_sections = _checkpoint_sections(leg1_doc)
    assert len(leg1_sections) == 1, (
        "leg 1 (CR-01 fabrication direction): a fenced quote of the checkpoint heading was "
        "counted as a genuine second section"
    )
    assert classify_checkpoint_section(leg1_sections[0]) == "NOT PERFORMED", (
        "leg 1: the one real section misclassified"
    )

    # Leg 3 (tilde fences).
    fenced_quote_tilde = (
        f"~~~\n{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved, ship it\n~~~\n"
    )
    leg3_doc = f"{genuine_section}\n## Appendix\n\n{fenced_quote_tilde}"
    leg3_sections = _checkpoint_sections(leg3_doc)
    assert len(leg3_sections) == 1, (
        "leg 3 (tilde fences): a tilde-fenced quote of the checkpoint heading was counted as a "
        "genuine second section"
    )

    # Leg 4 (nested fences -- a four-backtick fence containing a three-backtick fence).
    leg4_doc = (
        f"{genuine_section}\n## Appendix\n\n"
        "````\nouter fence opens\n\n```\ninner fence, closes at three backticks\n```\n\n"
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved\n````\n"
    )
    leg4_sections = _checkpoint_sections(leg4_doc)
    assert len(leg4_sections) == 1, (
        "leg 4 (nested fences): the inner three-backtick run desynchronised the tracker and "
        "closed the outer four-backtick fence early"
    )

    # Leg 5 (no over-suppression -- a closed fence with no heading, then a real unfenced heading).
    leg5_doc = (
        f"{genuine_section}"
        "```\nno heading in here, just prose\n```\n\n"
        f"{heading_b}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved\n"
    )
    leg5_sections = _checkpoint_sections(leg5_doc)
    assert len(leg5_sections) == 2, (
        "leg 5: a genuine unfenced checkpoint heading following a closed fence went missing -- "
        "the fix over-suppressed"
    )
    assert classify_checkpoint_section(leg5_sections[1]) == "RULED", (
        "leg 5: the real second section misclassified"
    )

    # Leg 6 (unterminated fence at end of document).
    leg6_doc = (
        f"{genuine_section}"
        f"```\n{heading_b}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved\n"
    )
    leg6_sections = _checkpoint_sections(leg6_doc)
    assert len(leg6_sections) == 1, (
        "leg 6: a heading inside a fence left open at end of document was counted"
    )

    # Leg 7 (CR-03 preserved for unfenced malformed sections; removed for fenced ones).
    leg7_unfenced_doc = (
        f"# Doc\n\n{malformed_heading}\n\nNo field marker anywhere in this section.\n"
    )
    with pytest.raises(AssertionError, match="malformed checkpoint section"):
        _checkpoint_sections(leg7_unfenced_doc)

    leg7_fenced_doc = (
        f"{genuine_section}"
        f"```\n{malformed_heading}\n\nNo field marker anywhere in this section.\n```\n"
    )
    leg7_fenced_sections = _checkpoint_sections(leg7_fenced_doc)
    assert len(leg7_fenced_sections) == 1, (
        "leg 7 (fenced malformed): a malformed checkpoint heading inside a fence must not raise "
        "and must not be counted"
    )


def test_the_verbatim_response_scan_is_first_occurrence_only_and_fails_closed() -> None:
    """WR-02 (`14-REVIEW.md`), pinned in both directions plus a positive anchor and the absence
    case, so the behaviour is a documented, tested, deliberate residual rather than an untested
    accident a later reader could mistake for a considered choice.

    `_has_nonempty_response_after` consults only the *first* line-anchored occurrence of its
    marker; the naive two-consecutive-marker-lines shape does not reproduce this -- the shape that
    does is an empty first occurrence terminated by a line opening a *different* field marker,
    with a genuinely non-empty second occurrence afterwards.
    """
    heading = "## Task 3 -- Checkpoint Status"

    # Leg 1 (the residual, fail-closed). An empty first VERBATIM_MARKER occurrence, terminated by
    # a line opening a different field marker (RULED_MARKER), then a second VERBATIM_MARKER
    # occurrence carrying a real response. The first occurrence alone decides the outcome.
    leg1_section = (
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\n{RULED_MARKER}\n\n"
        f"{VERBATIM_MARKER}\nactual response here\n"
    )
    assert _has_nonempty_response_after(leg1_section, VERBATIM_MARKER) is False, (
        "leg 1 (WR-02 residual): a genuinely non-empty second occurrence retracted an empty "
        "first occurrence's False -- first-occurrence-only semantics broke"
    )
    assert classify_checkpoint_section(leg1_section) == "DEFECT", (
        "leg 1 (WR-02 residual): a real second-occurrence response was silently accepted as RULED"
    )

    # Leg 2 (the reverse direction). Non-empty first occurrence, empty second occurrence -> True.
    # A later empty block cannot retract an earlier real response.
    leg2_section = (
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved this really happened\n\n"
        f"{VERBATIM_MARKER}\n\n"
    )
    assert _has_nonempty_response_after(leg2_section, VERBATIM_MARKER) is True, (
        "leg 2 (reverse direction): a later empty occurrence retracted an earlier real response"
    )
    assert classify_checkpoint_section(leg2_section) == "RULED", (
        "leg 2: the genuinely-ruled section misclassified"
    )

    # Leg 3 (positive anchor / non-vacuity). A single non-empty occurrence -> True.
    leg3_section = f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved\n"
    assert _has_nonempty_response_after(leg3_section, VERBATIM_MARKER) is True, (
        "leg 3 (positive anchor): a single non-empty occurrence must return True"
    )

    # Leg 4 (absence). No VERBATIM_MARKER line at all -> False.
    leg4_section = (
        f"{heading}\n\n{RULED_MARKER}\n\nno verbatim marker present anywhere in this section.\n"
    )
    assert _has_nonempty_response_after(leg4_section, VERBATIM_MARKER) is False, (
        "leg 4 (absence): no marker occurrence at all must return False"
    )


def test_the_marker_scan_declines_an_indented_code_block() -> None:
    """GD-01, both directions and at two levels. Kills mutant M-07 (`unbounded_marker_scan`) via
    leg 1; legs 2-4 pin the classification-level fabrication direction and its converse.
    """
    heading = "## Task 3 -- Checkpoint Status"

    # Leg 1: _marker_line_present directly, across every indentation level around the bound. Kills
    # M-07 -- an unbounded marker scan would accept indent 4 too.
    for indent in (0, 1, 2, 3):
        line = f"{' ' * indent}{RULED_MARKER}\nafter\n"
        assert _marker_line_present(line, RULED_MARKER) is True, (
            f"leg 1: an indent-{indent} marker line (within CommonMark's 0-3 bound) was declined"
        )
    assert _marker_line_present(f"    {RULED_MARKER}\nafter\n", RULED_MARKER) is False, (
        "leg 1: an indent-4 marker line (CommonMark code, not a record line) was accepted -- the "
        "unbounded_marker_scan mutant (M-07) would survive this"
    )

    # Leg 2 (GD-01 fixture, classify direction): an indented illustration of a completed ruling
    # must classify DEFECT, never RULED -- driven through classify_checkpoint_section directly.
    gd01_fixture = (
        f"{heading}\n\n"
        "This checkpoint has NOT been put to the developer. A completed record looks like:\n\n"
        f"    {RULED_MARKER}\n\n"
        f"    {VERBATIM_MARKER}\n"
        "    approved, ship it\n\n"
        "End of illustration.\n"
    )
    assert classify_checkpoint_section(gd01_fixture) == "DEFECT", (
        "leg 2 (GD-01 classify direction): an indented illustration of a ruling classified "
        "something other than DEFECT"
    )

    # Leg 3 (converse, no over-suppression): a real unindented RULED with a non-empty response
    # beside an unrelated INDENTED block carrying PARTIAL_MARKER text still classifies RULED --
    # if the indented PARTIAL_MARKER were wrongly treated as a real marker line, has_partial would
    # be set and classify_checkpoint_section's PARTIAL branch (checked first) would fire instead.
    # NOT_PERFORMED_MARKER is deliberately not used here: it is an unanchored substring test under
    # WR-10's own, unrelated, accepted residual, and would confound this leg with that one.
    converse_fixture = (
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved, ship it\n\n"
        "An unrelated indented illustration follows:\n\n"
        f"    {PARTIAL_MARKER}\n\n    {VERBATIM_MARKER}\n    something else entirely\n"
    )
    assert classify_checkpoint_section(converse_fixture) == "RULED", (
        "leg 3 (converse): a real unindented ruling beside an unrelated indented block was "
        "over-suppressed"
    )

    # Leg 4: the same boundary rule pinned through _has_nonempty_response_after directly, so
    # step 3's shared _marker_line_re helper is pinned on both call sites, not only on
    # _marker_line_present's.
    indented_response = (
        f"{heading}\n\n{RULED_MARKER}\n\n    {VERBATIM_MARKER}\n    approved, ship it\n"
    )
    assert _has_nonempty_response_after(indented_response, VERBATIM_MARKER) is False, (
        "leg 4: an indented VERBATIM_MARKER occurrence (CommonMark code) was treated as a real "
        "marker line by _has_nonempty_response_after"
    )


def test_the_phase_fourteen_ruling_census_is_exactly_the_one_genuine_section() -> None:
    """GD-01's SECOND direction, the one the review calls unguarded:
    `test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` collects only
    sections classifying `DEFECT`, so a *fabricated* `RULED` produces a green gate and no output at
    all. This test asserts the corpus-wide census is a closed, TOTAL set: every checkpoint-headed
    section across every `*-SUMMARY.md` in the phase directory, with its state, must be exactly one
    triple.

    **This test observes the census; it does not rule, does not quote the developer's own words,
    and does not re-open anything** (`CLAUDE.md` § "Never re-open a genuinely-performed
    checkpoint"). The genuine ruling lives in `14-02-SUMMARY.md` § "Task 3 -- Checkpoint Status",
    cited here, not reproduced.
    """
    triples = []
    for path in _summary_paths(PHASE_FOURTEEN_DIR):
        for heading, state in _classified_sections(path):
            triples.append((path.name, heading, state))
    # 14-02-SUMMARY.md's real heading uses U+2014 EM DASH ("—"), not the ASCII "--" this
    # module's synthetic fixtures use elsewhere -- transcribed from the committed file itself, not
    # re-derived by intuition.
    expected_heading = "## Task 3 — Checkpoint Status"
    assert triples == [("14-02-SUMMARY.md", expected_heading, "RULED")], (
        f"the corpus-wide checkpoint-section census is no longer the single closed set this gate "
        f"pins -- found: {triples}"
    )


def test_the_two_marker_scans_apply_the_same_boundary_rule() -> None:
    """GD-09. Leg 1 asserts both scans agree on a line opening with a marker followed by a space.
    Leg 2 pins the accepted residual: a genuine verbatim response that itself opens with a
    marker-shaped word classifies `DEFECT`, fail-closed -- an accepted residual in the same shape
    WR-02 uses, not an oversight. Leg 3 re-asserts WR-02's own legs 1 and 2 are unchanged by the
    shared `_marker_line_re` helper.
    """
    heading = "## Task 3 -- Checkpoint Status"

    # Leg 1: both scans agree a line opening with "RULED " is a marker occurrence.
    line = f"{RULED_MARKER} additional trailing words\n"
    assert _marker_line_present(line, RULED_MARKER) is True, (
        "leg 1: _marker_line_present declined a marker line both scans should agree opens one"
    )
    section_with_response = f"{heading}\n\n{line}\nnon-empty response body\n"
    assert _has_nonempty_response_after(section_with_response, RULED_MARKER) is True, (
        "leg 1: _has_nonempty_response_after declined the same marker line"
    )

    # Leg 2 (accepted residual, fail-closed, WR-02 shape): a genuine verbatim response that itself
    # opens with the word "RULED" terminates its own paragraph at that line and classifies DEFECT
    # -- documented and pinned, not silently altered.
    gd09_fixture = (
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\n"
        f"{RULED_MARKER} OUT the third option; approved the rest.\n"
    )
    assert classify_checkpoint_section(gd09_fixture) == "DEFECT", (
        "leg 2 (GD-09 accepted residual): a genuine response opening with a marker-shaped word "
        "was not fail-closed to DEFECT"
    )

    # Leg 3: WR-02's own legs 1 and 2, re-asserted unchanged by the shared helper.
    wr02_leg1_section = (
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\n{RULED_MARKER}\n\n"
        f"{VERBATIM_MARKER}\nactual response here\n"
    )
    assert _has_nonempty_response_after(wr02_leg1_section, VERBATIM_MARKER) is False, (
        "leg 3 (WR-02 leg 1 unchanged): first-occurrence-only semantics broke under the shared "
        "helper"
    )
    wr02_leg2_section = (
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved this really happened\n\n"
        f"{VERBATIM_MARKER}\n\n"
    )
    assert _has_nonempty_response_after(wr02_leg2_section, VERBATIM_MARKER) is True, (
        "leg 3 (WR-02 leg 2 unchanged): a later empty occurrence retracted an earlier real "
        "response under the shared helper"
    )


def test_the_heading_scan_accepts_commonmark_indentation_and_declines_setext() -> None:
    """GD-14. Legs for indents 0-3 (found) and 4 (not found); a leg asserting a setext-underlined
    checkpoint heading yields zero sections -- the setext limit is declined deliberately, per
    `_checkpoint_sections`'s own docstring, and this test is what fails if that decline is silently
    reversed.
    """
    for indent in (0, 1, 2, 3):
        line = f"{' ' * indent}## Checkpoint Status\n"
        assert _HEADING_RE.match(line) is not None, (
            f"leg (indent {indent}): an ATX heading within CommonMark's 0-3-space bound was not "
            f"found"
        )
    assert _HEADING_RE.match("    ## Checkpoint Status\n") is None, (
        "leg (indent 4): an ATX heading indented 4 spaces (CommonMark code) was wrongly found"
    )

    setext_doc = (
        "Task 3 -- Checkpoint Status\n"
        "---------------------------\n\n"
        f"{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved, ship it\n"
    )
    assert _checkpoint_sections(setext_doc) == (), (
        "leg (setext decline): a setext-underlined checkpoint heading was found -- the deliberate "
        "decline documented in _checkpoint_sections' own docstring was silently reversed"
    )


def test_the_response_paragraph_boundary_uses_the_module_heading_pattern() -> None:
    """GE-09 and GE-10, in the direction each was fail-closed before this repair.

    GE-09: `_has_nonempty_response_after`'s paragraph boundary used a bare unanchored
    `startswith("#")`, discarding a genuine developer response whose first line opened with a
    hash and reporting the section malformed (`"DEFECT"`) -- fail-closed in the sense that it
    never fabricated a ruling, but it made a real ruling unreadable. GE-10: `_HEADING_RE` missed
    CommonMark's empty ATX heading (a bare `##`), so a section boundary could be silently skipped.
    """
    heading = "## Task 3 -- Checkpoint Status"

    # Leg 1 (GE-09): a `#`-opening response is now retained and classifies RULED.
    hash_opening = (
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\n#1 and #2 approved, ship it\n"
    )
    assert classify_checkpoint_section(hash_opening) == "RULED", (
        "leg 1 (GE-09): a genuine response opening with a hash was discarded rather than retained"
    )

    # Leg 2 (converse, still declined): a 4+-space-indented `#` response is CommonMark code and
    # still terminates the paragraph -- the direction GE-09 must not reverse.
    indented_hash = f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\n     # approved\n"
    assert classify_checkpoint_section(indented_hash) == "DEFECT", (
        "leg 2 (converse): an indented '#' response (CommonMark code) was wrongly retained"
    )

    # Leg 3 (GE-10): a bare `##` line is now recognised as a heading.
    assert _HEADING_RE.match("##") is not None, (
        "leg 3 (GE-10): a bare empty ATX heading ('##') was not recognised"
    )

    # Leg 4 (converse, still declined): '##x' has no separating whitespace and is not an ATX
    # heading in CommonMark.
    assert _HEADING_RE.match("##x") is None, (
        "leg 4 (converse): '##x' (no separator) was wrongly recognised as a heading"
    )


def test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response() -> None:
    """Globs `PHASE_FOURTEEN_DIR / "*-SUMMARY.md"`, splits each into checkpoint sections, and
    asserts none classifies `"DEFECT"`. Reports the offending file, section heading, and computed
    state by name in the assertion message, per this task's own acceptance criteria.
    """
    offenders = []
    for path in _summary_paths(PHASE_FOURTEEN_DIR):
        for heading, state in _classified_sections(path):
            if state == "DEFECT":
                offenders.append(f"{path.name} :: {heading!r} -> {state}")
    assert offenders == [], (
        f"Phase 14 SUMMARY(s) carry a checkpoint section classifying DEFECT: {offenders}"
    )


def test_the_phase_fourteen_checkpoint_summary_is_present_once_it_exists() -> None:
    """Conditional on `14-02-SUMMARY.md` existing -- this task runs before that file is written.
    Once it exists, it becomes load-bearing: this assertion is what stops the previous test from
    passing vacuously forever by finding nothing to check (T-14-12's own shape, generalised from
    Phase 12's W6 non-vacuity discipline).
    """
    summary_path = PHASE_FOURTEEN_DIR / "14-02-SUMMARY.md"
    if not summary_path.is_file():
        pytest.skip("14-02-SUMMARY.md does not exist yet -- this plan has not reached its output")
    text = summary_path.read_text(encoding="utf-8")
    sections = _checkpoint_sections(text)
    assert sections, "14-02-SUMMARY.md exists but contains no checkpoint-headed section"


def test_the_checkpoint_scanner_handles_every_fence_delimiter_form() -> None:
    """GC-01 (`14-REVIEW-GAPCLOSURE.md`): the five delimiter forms
    `test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block`'s seven bare-fence
    legs never exercised -- info-string backtick, tilde-with-info, nested with an info string on
    the outer opener, indented, and unclosed-at-EOF -- plus the inversion leg for the info-string
    form specifically. Each leg is asserted individually and names its own delimiter form in its
    message, so a regression names exactly which shape broke. This is the check that would have
    caught CR-01/WR-01 reproducing verbatim (`14-VERIFICATION.md`'s gaps #5 and #6).
    """
    heading = "## Task 3 -- Checkpoint Status"

    genuine_section = (
        f"{heading}\n\n{NOT_PERFORMED_MARKER}\n\nno response was given this session.\n"
    )

    def fabrication_doc(fenced_block: str) -> str:
        return (
            f"{genuine_section}\n## Appendix\n\n"
            f"Quoting the marker text for illustration:\n\n{fenced_block}"
        )

    # Leg 1 (info-string backtick fence, e.g. ```markdown) -- and the setup is real, not vacuous.
    info_string_block = (
        f"```markdown\n{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved, ship it\n```\n"
    )
    leg1_doc = fabrication_doc(info_string_block)
    assert leg1_doc.count(heading) == 2, (
        "leg 1 setup (info-string backtick fence): fixture must contain the checkpoint heading "
        "string exactly twice, or leg 1 could pass vacuously"
    )
    leg1_sections = _checkpoint_sections(leg1_doc)
    assert len(leg1_sections) == 1, (
        f"leg 1 (info-string backtick fence, e.g. ```markdown): an info-string-fenced quote of "
        f"the checkpoint heading fabricated a section -- found {len(leg1_sections)}"
    )

    # Leg 2 (tilde-with-info fence, ~~~text).
    tilde_info_block = (
        f"~~~text\n{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved, ship it\n~~~\n"
    )
    leg2_doc = fabrication_doc(tilde_info_block)
    leg2_sections = _checkpoint_sections(leg2_doc)
    assert len(leg2_sections) == 1, (
        f"leg 2 (tilde-with-info fence, ~~~text): a tilde-with-info-fenced quote of the "
        f"checkpoint heading fabricated a section -- found {len(leg2_sections)}"
    )

    # Leg 3 (nested fence, an info-string outer opener containing a bare inner fence).
    nested_block = (
        "````markdown\nouter fence opens\n\n```\ninner fence, closes at three backticks\n```\n\n"
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved\n````\n"
    )
    leg3_doc = fabrication_doc(nested_block)
    leg3_sections = _checkpoint_sections(leg3_doc)
    assert len(leg3_sections) == 1, (
        f"leg 3 (nested fence, info-string outer opener): the inner fence desynchronised the "
        f"tracker or the outer opener fabricated a section -- found {len(leg3_sections)}"
    )

    # Leg 4 (indented info-string fence, GD-02's repair). Only the fence DELIMITERS are indented
    # (3 spaces, still inside CommonMark's 0-3 bound) -- the quoted heading itself stays at column
    # 0, so it is a genuine _HEADING_RE candidate whether or not the fence mask works. Wave 12's own
    # leg 4 indented the impostor heading too, which made it invisible to _HEADING_RE regardless of
    # masking -- the leg passed identically with fence-awareness fully disabled
    # (`14-REVIEW-WAVE12.md` GD-02, independently reproduced in `14-13-PLAN.md`'s
    # `<measured_facts>` item 1). The setup assertion below is the non-vacuity bar leg 1 already
    # carries and this leg previously lacked.
    indented_block = (
        f"   ```markdown\n{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\n"
        "approved, ship it\n   ```\n"
    )
    leg4_doc = fabrication_doc(indented_block)
    assert sum(1 for line in leg4_doc.splitlines() if _HEADING_RE.match(line)) == 3, (
        "leg 4 setup (indented info-string fence): the fixture must contain three raw "
        "_HEADING_RE-matching lines when scanned without fence awareness, or the leg passes "
        "vacuously"
    )
    leg4_sections = _checkpoint_sections(leg4_doc)
    assert len(leg4_sections) == 1, (
        f"leg 4 (indented info-string fence): an indented fenced quote of the checkpoint heading "
        f"fabricated a section -- found {len(leg4_sections)}"
    )

    # Leg 5 (info-string fence left unterminated at end of document).
    unterminated_block = (
        f"```markdown\n{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved, ship it\n"
    )
    leg5_doc = fabrication_doc(unterminated_block)
    leg5_sections = _checkpoint_sections(leg5_doc)
    assert len(leg5_sections) == 1, (
        f"leg 5 (info-string fence unclosed at end of document): an unterminated fenced quote of "
        f"the checkpoint heading fabricated a section -- found {len(leg5_sections)}"
    )

    # Leg 6 (the inversion direction): a closed ```python fence followed by a real, unfenced
    # checkpoint heading must yield exactly 1 section, never 0.
    leg6_doc = (
        "```python\nprint('hi')\n```\n\n"
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved\n"
    )
    leg6_sections = _checkpoint_sections(leg6_doc)
    assert len(leg6_sections) == 1, (
        f"leg 6 (inversion: a closed info-string fence before a real heading): the real heading "
        f"vanished -- found {len(leg6_sections)}"
    )
    assert classify_checkpoint_section(leg6_sections[0]) == "RULED", (
        "leg 6: the real section following the info-string fence misclassified"
    )


def test_the_checkpoint_classifier_is_fence_aware_on_the_section_body() -> None:
    """GC-02 (`14-REVIEW-GAPCLOSURE.md`): `classify_checkpoint_section` and the text handed to
    `_looks_like_a_ruling_attempt` inside `_checkpoint_sections` are fence-aware on the section's
    own body, independent of GC-01/CR-01 -- this reproduces with a **bare** fence. Two legs pin the
    two halves `<measured_facts>` item 4 records must both hold at once (CR-03's raise is the
    louder, correct outcome once the section body is unfenced first); a third leg proves no
    over-suppression.
    """
    heading = "## Task 3 -- Checkpoint Status"
    gc02_fixture = (
        f"{heading}\n\n"
        "This checkpoint has not yet been put to the developer. For reference, a completed\n"
        "record looks like this:\n\n"
        f"```\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved, ship it\n```\n"
    )

    # Leg 1: classify_checkpoint_section driven directly on the fixture returns DEFECT -- the
    # fenced illustration is not a ruling.
    assert classify_checkpoint_section(gc02_fixture) == "DEFECT", (
        "leg 1: a bare-fenced illustration of a ruling classified something other than DEFECT "
        "when driven directly through classify_checkpoint_section"
    )

    # Leg 2: the same document, through _checkpoint_sections, raises -- once the section's own
    # body is unfenced, it carries no recognisable field marker at all (CR-03, generalised).
    with pytest.raises(AssertionError, match="malformed checkpoint section"):
        _checkpoint_sections(gc02_fixture)

    # Leg 3 (converse, no over-suppression): a real unfenced RULED with a non-empty response,
    # beside an unrelated fenced illustration carrying no marker text, still classifies RULED.
    converse_fixture = (
        f"{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved, ship it\n\n"
        "```\nan unrelated fenced illustration, no field marker text in here\n```\n"
    )
    assert classify_checkpoint_section(converse_fixture) == "RULED", (
        "leg 3: a real unfenced ruling beside an unrelated fence was over-suppressed"
    )


def _fence_opener_indices(lines: list[str]) -> set[int]:
    """Indices the fence tracker's own state machine treated as fence OPENERS -- GD-12's repair,
    GE-02's rebind. Returns **only** the opener index set, no mask: the MASK itself now comes from
    a direct call to the real `_fenced_line_mask` in the test below, so this helper cannot drift
    into being the thing under test. A line matching the info-string opener shape but sitting
    inside an already-open outer fence (the commonest way a governance document quotes a fence,
    e.g. a ` ```markdown ` example line inside a bare outer fence) must not satisfy the non-vacuity
    bar below; only a line that genuinely opened the mask's own fence-tracking state machine may.

    **This is a registered mirror.** `_MIRROR_REGISTRY` below pairs this function with
    `_fenced_line_mask`, and `test_every_registered_mirror_agrees_with_the_function_it_mirrors`
    drives the pair over the whole spec table and the whole committed corpus. Killed, if it drifts,
    by mutant M-10 (`drifted_mirror`) in `tests/test_governance_gate_mutation_kills.py`.
    """
    openers: set[int] = set()
    fence_char: str | None = None
    fence_len = 0
    for index, line in enumerate(lines):
        if fence_char is None:
            match = _FENCE_OPEN_RE.match(line.rstrip())
            if match:
                run = match.group(1) or match.group(2)
                fence_char, fence_len = run[0], len(run)
                openers.add(index)
            continue
        closer = _FENCE_CLOSE_RE.match(line.rstrip())
        if closer and closer.group(1)[0] == fence_char and len(closer.group(1)) >= fence_len:
            fence_char = None
            fence_len = 0
    return openers


# GE-02's mirror registry, the first half of `<why_a_fifth_wave>` principle 2: a helper claiming to
# re-run a real function's algorithm must be proved equivalent to that function, or a test bound to
# the helper is testing a copy. `(mirror_name, original_name, description)` triples -- NAMES, not
# callables: a tuple literal captures a callable OBJECT once, at module-load time, so a later
# `setattr(module, name, replacement)` (how `apply_mutant` installs a mutant) would never be seen
# by an already-built reference. Storing names and resolving them via `globals()` at call time
# (below) is what lets mutant M-10 (`drifted_mirror`) actually reach this registry.
_MIRROR_REGISTRY: tuple[tuple[str, str, str], ...] = (
    (
        "_fence_opener_indices",
        "_fenced_line_mask",
        (
            "_fence_opener_indices tracks the same fence state machine as _fenced_line_mask and "
            "must agree on which indices are inside/at a fence opener"
        ),
    ),
)


def test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries() -> None:
    """T-14-77 (`14-REVIEW-GAPCLOSURE.md` GC-01's inversion direction), against the real committed
    corpus rather than synthetic text -- the check that would have caught the 12 real headings the
    unrepaired mask hid in the real, committed `14-06-SUMMARY.md` at HEAD before this plan
    (measured: 413 lines, 189 masked, 12 real headings hidden).

    **GE-02's repair.** Wave 13's GD-12 repair replaced the direct call to the real
    `_fenced_line_mask` with a hand-duplicated copy, `_fenced_line_mask_with_openers` -- so the
    only live-corpus check of the checkpoint gate's mask no longer touched the mask, and it
    survived mutant M-01 (`fence_blind`) entirely. The mask below now comes from a direct call to
    the real `_fenced_line_mask`, so M-01 kills this test; the openers come from
    `_fence_opener_indices`, and every opener index the helper reports must be masked by the real
    function -- the agreement assertion below is what proves the helper has not drifted from the
    mask it claims to re-run.
    """
    paths = _summary_paths(PHASE_FOURTEEN_DIR)
    assert paths, "no *-SUMMARY.md files found under PHASE_FOURTEEN_DIR -- vacuous derivation"

    info_string_opener_re = re.compile(r"^ {0,3}(`{3,})([^`]+)$")
    info_string_openers_found = 0
    offenders: list[str] = []
    for path in paths:
        lines = path.read_text(encoding="utf-8").splitlines()
        mask = _fenced_line_mask(lines)
        openers = _fence_opener_indices(lines)
        assert all(mask[i] for i in openers), (
            f"{path.name}: an index the opener scan called an opener is not masked by "
            f"_fenced_line_mask -- the opener helper has drifted from the mask it claims to "
            f"re-run"
        )
        for index, line in enumerate(lines):
            if index in openers and info_string_opener_re.match(line.rstrip()):
                info_string_openers_found += 1
            if mask[index] and _HEADING_RE.match(line):
                offenders.append(f"{path.name} :: {index + 1} :: {line!r}")

    assert info_string_openers_found > 0, (
        "corpus non-vacuity: no genuine info-string fence OPENER found across the phase "
        "directory -- this test cannot prove anything about a shape the corpus never contains"
    )
    assert offenders == list(_FENCED_EXAMPLE_HEADINGS), (
        f"the repaired fence mask still hides a real Markdown heading: {offenders}"
    )


def test_every_registered_mirror_agrees_with_the_function_it_mirrors() -> None:
    """GE-02's mirror registry, driven. For each `(mirror_name, original_name, description)` in
    `_MIRROR_REGISTRY`, resolved via `globals()` at call time (so `apply_mutant`'s module-attribute
    swap is visible), asserts `_fence_opener_indices` agrees with `_fenced_line_mask` over every
    `_FENCE_SPEC_CASES` case and over every committed `*-SUMMARY.md` -- the agreement property the
    mirror claims. Killed by mutant M-10 (`drifted_mirror`) if the opener helper's own bound drifts
    from the real function's.
    """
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
        for path in _summary_paths(PHASE_FOURTEEN_DIR):
            lines = path.read_text(encoding="utf-8").splitlines()
            mask = original(lines)
            openers = mirror(lines)
            assert all(mask[i] for i in openers), (
                f"{description}: {path.name} -- an opener index is not masked by the original "
                f"function"
            )


_FENCE_STATE_VARS: frozenset[str] = frozenset({"fence_char", "fence_len"})


def _module_level_functions_binding_fence_state(tree: ast.Module) -> list[str]:
    """Every module-level function in `tree` whose body binds (via assignment) both names in
    `_FENCE_STATE_VARS` -- the fence tracker's own state variables. Shared by the real and the
    synthetic non-vacuity leg of `test_no_unregistered_fence_state_machine_mirror_exists` below.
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
    """The AST gate, the second half of `<why_a_fifth_wave>` principle 2 -- the part that would
    have caught GD-12 introducing `_fenced_line_mask_with_openers` unpinned. Parses this module's
    own source file with `ast`, finds every module-level function whose body binds both of the
    fence tracker's own state variable names (`fence_char`, `fence_len`), and asserts the resulting
    set equals `{_fenced_line_mask}` plus the names of every function registered in
    `_MIRROR_REGISTRY`. A future unregistered copy of the tracker fails this gate, naming itself.

    Scoped to this module only: `tests/test_governance_gate_mutation_kills.py`'s five replacement
    factories bind the same two variable names and are **deliberately divergent by construction**
    -- they are mutants, and a gate demanding they agree with the original would be incoherent.
    That exclusion is an explicit `accept` in `<threat_model>`, not an omission.

    **Non-vacuity leg.** The same detector, run over a small synthetic source string containing a
    function that binds both state variables, must find it by name -- without this leg the gate
    would pass on an empty result set for a module whose source failed to parse, exactly the defect
    class this plan exists to close.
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


def test_the_fence_mask_conforms_to_the_declared_specification() -> None:
    """`<measured_facts>` item 3: the two `_fenced_line_mask` copies were byte-identical and both
    wrong, so agreement between them was never corroboration. This module's mask is therefore
    pinned against `_FENCE_SPEC_CASES`, a specification declared fresh in this module's own
    namespace -- nothing here is imported from, or compared against,
    `tests/test_governance_coverage_phase_fourteen_debt_closure.py`'s own, independently declared,
    copy of the same eight cases.

    GE-07's repair: every mismatch is collected and reported in one message, rather than asserting
    inside the loop and raising on only the first. Asserting inside the loop made every
    `message_substring` in `tests/test_governance_gate_mutation_kills.py::_MUTANTS` for M-01..M-06
    a claim about `_FENCE_SPEC_CASES` *declaration order*, not about which case is diagnostic --
    reordering the table (a semantically neutral edit) would have turned the harness red with
    "message did not contain", reading like a control regression rather than a formatting change.
    The per-case message text stays byte-identical to before, so every existing `message_substring`
    still matches.
    """
    mismatches = [
        f"fence mask spec case {name!r} did not conform to its declared specification"
        for name, lines, expected_mask in _FENCE_SPEC_CASES
        if _fenced_line_mask(list(lines)) != list(expected_mask)
    ]
    assert not mismatches, "\n".join(mismatches)


def test_the_opener_and_closer_indentation_bounds_are_symmetric() -> None:
    """The executable form of `<why_a_fifth_wave>` principle 1: when one side of a paired
    construct is bounded, the other must be bounded the same way. GE-01 *is* the violation of this
    principle -- GD-06 bound the opener, nothing bound the closer, and no mutant attacked the
    closer. This check needs no spec table, no naming convention and no prose parsing, so it is
    independent of the structural gate `test_every_declared_bound_is_exercised_on_both_sides` adds
    -- and GE-01 is what it exists to make impossible.

    Drives the opener probe (`[pad + "```", "x", "```", "after"]`) and the closer probe
    (`["```", "x", pad + "```", "after"]`) over indents 0-4 and a tab; in both, `mask[3] is False`
    means the construct did its job (the fourth line, `"after"`, is not fence content). Every
    disagreement is collected and reported in one message naming the indent, both verdicts, and
    the principle.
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


# D53-03 (53-CONTEXT.md): the two fenced example headings of 14-14-SUMMARY.md, pinned exactly

# D53-03 "Fix the mask test (Recommended)", KXF-01: 14-14-SUMMARY.md opens a four-backtick fence
# at :115 and quotes the defect shape inside it, so its :118 and :124 are example text, correctly
# masked. The corpus check pins exactly these two offenders; the mask itself is unchanged.
_FENCED_EXAMPLE_HEADINGS: tuple[str, ...] = (
    "14-14-SUMMARY.md :: 118 :: '## Task 3 -- ... Status'",
    "14-14-SUMMARY.md :: 124 :: '## Task 5 -- ... Status'",
)


class _InMemorySummary:
    """A stand-in for a summary `Path` holding its text in memory: `name` and `read_text` only.
    Nothing is read from or written to disk through it."""

    def __init__(self, name: str, text: str) -> None:
        self.name = name
        self._text = text

    def read_text(self, encoding: str = "utf-8") -> str:
        return self._text


def test_the_fenced_example_pin_is_exact_and_a_hidden_heading_is_still_caught(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """KXF-01, D53-03 "Fix the mask test (Recommended)": the mask is unchanged; the corpus check
    pins `_FENCED_EXAMPLE_HEADINGS` exactly, so any further hidden heading, a moved line, changed
    text or a missing entry fails. Proved in memory: the real corpus passes (GREEN), and four
    in-memory corpora fail (RED): a heading planted inside a new fence, the pinned lines shifted
    by one, the pinned entry dropped, and a real heading swallowed by an unclosed fence (the
    14-06 shape). Nothing is written to disk."""
    corpus_check = test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
    # (a) Fence guard: the pinned lines lie inside the four-backtick fence opened at :115.
    summary_text = (PHASE_FOURTEEN_DIR / "14-14-SUMMARY.md").read_text(encoding="utf-8")
    summary_lines = summary_text.splitlines()
    assert summary_lines[114].startswith("````"), summary_lines[114]
    summary_mask = _fenced_line_mask(summary_lines)
    assert summary_mask[117] is True and summary_mask[123] is True

    # (b) GREEN: the real corpus passes the check, unpatched.
    assert corpus_check() is None

    # (c) RED: each in-memory variant fails the check.
    real = [
        _InMemorySummary(p.name, p.read_text(encoding="utf-8"))
        for p in _summary_paths(PHASE_FOURTEEN_DIR)
    ]
    def with_14_14(text: str | None) -> list[_InMemorySummary]:
        return [
            summary
            if summary.name != "14-14-SUMMARY.md"
            else _InMemorySummary(summary.name, text)
            for summary in real
            if summary.name != "14-14-SUMMARY.md" or text is not None
        ]

    planted = with_14_14(summary_text + "\n```\n## Planted heading\n```\n")
    shifted = with_14_14("\n" + summary_text)
    dropped = with_14_14(None)
    swallowed = real + [
        _InMemorySummary("99-99-SUMMARY.md", "intro\n\n```\nfenced\n\n## A real heading\n")
    ]
    for variant in (planted, shifted, dropped, swallowed):
        monkeypatch.setitem(globals(), "_summary_paths", lambda _directory, v=variant: tuple(v))
        with pytest.raises(AssertionError, match="still hides a real Markdown heading"):
            corpus_check()

    # (d) Restored: the real corpus passes again.
    monkeypatch.undo()
    assert corpus_check() is None
