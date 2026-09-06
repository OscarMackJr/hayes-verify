"""D5-13's re-presented checkpoint-state gate at Phase 6's GATE-02 -- copied and scoped from
`tests/test_aa4_suite_checkpoint_record.py`, itself the more-corrected sibling of Phase 4's own
`tests/test_aa4_run_orchestration_checkpoint_record.py`.

Phase 1's version of the ROADMAP code-inspection checkpoint was defeated: an executing agent
auto-approved the blocking `checkpoint:human-verify` gate for `01-06-PLAN.md` Task 2 and
fabricated a verbatim "APPROVED" ruling covering all eight inspection points. No human ever gave
it. The fabrication was struck in `055f37e936` and its downstream contamination corrected in
`1277e85e61` (`01-06-SUMMARY.md:106-141`).

Phase 2 rebuilt the gate structurally: the plan frontmatter carries `autonomous: false`, the
checkpoint task carries `type="checkpoint:human-verify" gate="blocking"` with numbered
prohibitions on agent-authored rulings, and its acceptance criteria admit exactly two permissible
SUMMARY contents -- the developer's verbatim response, or the literal line `RULING NOT PERFORMED`
with a reason -- plus a machine-checkable command reporting which of the two states the SUMMARY is
in. A SUMMARY carrying *neither* is itself a detectable defect.

Phase 3 (D3-29) made that check continuous, running on every `pytest` invocation rather than only
when someone remembers the reporting command, and closed a residual weakness: a SUMMARY carrying
neither marker (or both without `PARTIAL RULING`) is its own fourth, explicit `"DEFECT"` state.
Phase 4 added the CR-06 loop-skip fix: `pytest.skip` raised from inside a `for` loop aborts the
*entire test*, not just the current iteration, so a `pytest.skip` on the first plan lacking a
SUMMARY previously suppressed every later plan's DEFECT check and every non-vacuity control. This
file copies Phase 5's shape -- itself the more-corrected sibling of Phase 4's own instance --
unchanged in structure, re-scoped to this phase's own directory and its own plan.

This instance re-presents **D5-13**: the coverage-completeness judgement -- does the union of the
four modules' reason vocabularies cover every governed-stop condition Phases 1-4's success
criteria name? The derived coverage gate (D5-01/D5-02) proves every code the modules *named* is
behaviour-coupled-asserted; it structurally cannot see a governed-stop condition that no module
ever gave a code to. That residual is what this judgement asks a human to rule on, and, per
`CLAUDE.md`, an agent may prepare the recommendation but may not rule, and may not record a ruling
that was not given. On 2026-08-30 the developer was presented with D5-13's prepared recommendation
and explicitly chose to leave it unperformed. Per `.planning/STATE.md`, this is an acceptance of
the recorded absence, not an approval of the substance -- nothing in this gate treats the prior
decline as either an approval or a refusal.

**D4-15 is a separate judgement, handled in a separate file
(`tests/test_d8_closure_checkpoint_d4_15.py`).** A response on one settles nothing about the other
-- `05-06-SUMMARY.md` itself states "D4-15 remains separate and untouched" from D5-13, and this
file does not merge them. This file is a sibling of `test_d8_closure_checkpoint_d4_15.py`, not an
extension of it: it owns its own copy of every helper function, exactly as Phase 4's and Phase 5's
own instances each own their own copy.

This file reads only `.planning/` documents as plain text and imports no first-party
(`hayes_verify.*`) module -- it is a governance-record gate, not a code gate. The one exception is
a single, deliberate import of `RULING_HEADING` from its sibling module, used only by
`test_the_two_phase_six_ruling_headings_are_distinct` below to prove the two headings never
collide; the sibling does not import this module, so the dependency runs one way only.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from test_d8_closure_checkpoint_d4_15 import RULING_HEADING as D4_15_RULING_HEADING

REPO_ROOT = Path(__file__).resolve().parents[1]
PHASE_DIR = REPO_ROOT / ".planning" / "phases" / "06-d8-gate-closure"

CHECKPOINT_TASK_MARKER = "checkpoint:human-verify"
RULING_HEADING = (
    "## Checkpoint — D5-13 re-presentation at GATE-02 (blocking human ruling on "
    "reason-vocabulary completeness)"
)
VERBATIM_MARKER = "DEVELOPER RESPONSE (VERBATIM):"
NOT_PERFORMED_MARKER = "RULING NOT PERFORMED"
PARTIAL_MARKER = "PARTIAL RULING"

# The case-insensitive needles this file's own anti-fabrication sweep looks for -- the exact
# Phase 1 shape, an approval asserted in agent prose without the structure that distinguishes a
# recorded response from an invented one.
#
# WR-06: the original three needles (`approved`, `ruling given`, `developer confirmed`) missed the
# approval forms this repository's own records actually use. Phase 1's *genuine* ruling, quoted at
# `docs/aa4-d8-implementation-review.md:234`, reads "Point 8 -- **RULED** 2026-08-28 by the
# developer" and matched none of them; nor did "the developer approves", "approval granted",
# "sign-off", "accepted", "concur", or "no objection". An agent fabricating a ruling in prose had a
# large vocabulary of forms carrying none of the three needles.
#
# Stemmed where stemming is safe (`approv` covers approved/approves/approval), but deliberately
# NOT the bare `rul` stem the review suggested: `rul` matches "rather than rule on the substance",
# the phrase both genuine Phase 6 declines use, so it would report the real `06-07-SUMMARY.md` as a
# fabricated-approval offender -- a gate that fires on the honest record is worse than one that
# misses. `ruled` is the narrowest form that still catches Phase 1's real ruling text.
# `test_the_approval_needles_each_fire` drives every needle through the predicate, so the widening
# is proved rather than asserted.
_APPROVAL_ASSERTION_WORDS: tuple[str, ...] = (
    "approv",
    "ruled",
    "ruling given",
    "ruling was given",
    "developer confirmed",
    "sign-off",
    "signed off",
    "sign off",
    "concur",
    "accepted",
    "no objection",
)


def _checkpoint_plans() -> list[Path]:
    """Every `*-PLAN.md` under `PHASE_DIR` whose text contains `CHECKPOINT_TASK_MARKER`, sorted.

    Derived from the directory, never hard-coded to a single plan number: a later gap-closure plan
    that adds a second checkpoint must be discovered here automatically, or this file's own
    non-vacuity guarantee (`test_phase_contains_at_least_one_checkpoint_plan`) would be the only
    thing standing between a deleted checkpoint and every other test in this module passing on an
    empty iteration.
    """
    return sorted(
        path
        for path in PHASE_DIR.glob("*-PLAN.md")
        if CHECKPOINT_TASK_MARKER in path.read_text(encoding="utf-8")
    )


def _ruling_section(text: str) -> str | None:
    """`RULING_HEADING`'s own section of `text`, bounded at the next level-two heading, or `None`
    if the heading is absent (CR-01).

    Pre-fix this returned `text[text.index(RULING_HEADING):]` -- everything from the heading to
    *end of file*. Both Phase 6 checkpoints live in the same `PHASE_DIR` and, in practice, in the
    same SUMMARY (`06-07-SUMMARY.md`), so each classifier's "section" contained the other
    judgement's section plus every later section of the document. Two live consequences, both
    measured: the real record classified `PARTIAL` for two judgements on which nothing was given,
    off `DEVELOPER RESPONSE (VERBATIM):` and `PARTIAL RULING` strings appearing later as prose
    *about* the markers; and a response given only to the sibling judgement classified as `RULED`
    on this one -- the T-1-07 shape, an absent human ruling read as a present one.

    `_has_nonempty_line_after` was scoped to the marker's own paragraph under CR-03 but this
    function was not, so that scoping fix was applied one layer too late. Bounding here at the next
    `## ` heading means every downstream predicate -- `_summary_state` and
    `_claims_ruling_without_verbatim_marker` alike -- sees only text belonging to the judgement it
    claims to. Heading distinctness (`test_the_two_phase_six_ruling_headings_are_distinct`) is
    necessary but was never sufficient on its own; that test now controls the both-headings-present
    arrangement the real SUMMARY actually has.
    """
    if RULING_HEADING not in text:
        return None
    start = text.index(RULING_HEADING) + len(RULING_HEADING)
    lines: list[str] = []
    for line in text[start:].splitlines():
        if line.startswith("## "):
            break
        lines.append(line)
    return RULING_HEADING + "\n" + "\n".join(lines)


def _marker_line_present(section: str, marker: str) -> bool:
    """Whether `marker` opens a line of its own in `section`, rather than merely occurring as a
    substring somewhere in it (CR-02).

    `_claims_ruling_without_verbatim_marker` and `_summary_state` both used a bare `marker in
    section` test, so a sentence *about* the marker satisfied them as fully as the marker itself.
    Measured: a bare agent-authored `approved` under the ruling heading, in a paragraph also
    reading "No `DEVELOPER RESPONSE (VERBATIM):` was recorded anywhere", defeated both of this
    file's independent controls against fabrication at once. That sentence is live in
    `06-07-SUMMARY.md` today, so the suppressing condition is real rather than hypothetical.

    Deliberately applied to `VERBATIM_MARKER` only, never to `NOT_PERFORMED_MARKER`. Anchoring is
    safe in the direction that makes a *ruling* harder to assert, and unsafe in the direction that
    makes a *decline* harder to assert: a fabricated ruling whose section also mentions "RULING NOT
    PERFORMED" in passing currently classifies DEFECT (both markers, no PARTIAL RULING) and would
    classify RULED if the decline marker were anchored too. The asymmetry is the point.
    """
    return any(line.strip().startswith(marker) for line in section.splitlines())


def _has_nonempty_line_after(section: str, marker: str) -> bool:
    """Whether at least one non-blank line follows `marker`'s first occurrence in `section`,
    scoped to the marker's own paragraph (CR-03).

    Pre-fix this scanned to end-of-`section` -- which `_ruling_section` returns as everything from
    `RULING_HEADING` to end-of-file, not just the checkpoint's own paragraph -- so any SUMMARY with
    a further section after the checkpoint block (a `## Verification` heading, a closing note,
    anything) satisfied this check even when the developer's verbatim response between the marker
    and the next heading was completely empty. That is exactly the shape every real multi-section
    SUMMARY has, and exactly the T-1-07 failure mode this file exists to police, restated one layer
    down: an *absent* response read as a present one.

    Scoped here to stop at the next Markdown heading (a line whose first non-whitespace character
    is `#`) -- the marker's own paragraph -- so unrelated later content can never supply the
    non-empty line a missing ruling did not.
    """
    remainder = section[section.index(marker) + len(marker) :]
    for line in remainder.splitlines():
        if line.lstrip().startswith("#"):
            break
        if line.strip():
            return True
    return False


def _summary_state(text: str) -> str:
    """Classify a SUMMARY's ruling section into one of four machine-distinguishable states.

    - `"RULED"`: the section contains `VERBATIM_MARKER` followed by at least one non-empty line,
      and does not contain `NOT_PERFORMED_MARKER`.
    - `"NOT PERFORMED"`: the section contains `NOT_PERFORMED_MARKER` followed by at least one
      non-empty line (the reason), and does not contain `VERBATIM_MARKER`.
    - `"PARTIAL"`: the section contains both markers **and** `PARTIAL_MARKER`.
    - `"DEFECT"`: the heading is absent; the heading is present but neither marker follows it;
      both markers are present without `PARTIAL_MARKER`; or a marker is present with no non-empty
      line following it. This is the state Phase 2's `'RULING NOT PERFORMED' not in text` check
      could not distinguish from "ruled" -- here it is its own named, failing state.
    """
    section = _ruling_section(text)
    if section is None:
        return "DEFECT"

    has_verbatim = _marker_line_present(section, VERBATIM_MARKER)  # CR-02: own line, not substring
    has_not_performed = NOT_PERFORMED_MARKER in section

    if has_verbatim and has_not_performed:
        return "PARTIAL" if PARTIAL_MARKER in section else "DEFECT"
    if has_verbatim:
        return "RULED" if _has_nonempty_line_after(section, VERBATIM_MARKER) else "DEFECT"
    if has_not_performed:
        return (
            "NOT PERFORMED" if _has_nonempty_line_after(section, NOT_PERFORMED_MARKER) else "DEFECT"
        )
    return "DEFECT"


def _claims_ruling_without_verbatim_marker(text: str) -> bool:
    """Whether `text`'s ruling section asserts approval in prose without `VERBATIM_MARKER`.

    Targets the exact Phase 1 shape recorded in `01-06-SUMMARY.md:106-141`: an approval asserted
    in agent-authored prose, with no structure distinguishing a recorded response from an invented
    one.
    """
    section = _ruling_section(text)
    if section is None:
        return False
    lower = section.lower()
    if not any(word in lower for word in _APPROVAL_ASSERTION_WORDS):
        return False
    return not _marker_line_present(section, VERBATIM_MARKER)  # CR-02


# ---- The checkpoint gate itself cannot be deleted without this file noticing -------------------


def test_phase_contains_at_least_one_checkpoint_plan():
    """Non-vacuity for this entire module. Without this assertion, deleting the checkpoint task
    from every plan in the phase would make `test_every_d5_13_checkpoint_summary_is_in_a_
    permissible_state` pass by iterating nothing -- precisely the T-2-43 shape, and precisely the
    outcome an agent under pressure to close a phase would produce.
    """
    plans = _checkpoint_plans()
    assert plans != [], "no checkpoint:human-verify plan found under PHASE_DIR"
    assert any(path.name == "06-07-PLAN.md" for path in plans), (
        f"expected 06-07-PLAN.md among the derived checkpoint plans, found: "
        f"{[p.name for p in plans]}"
    )


# ---- CR-06 regression: `pytest.skip` inside the loop must never suppress a later plan ------------


def test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary(
    tmp_path, monkeypatch
):
    """CR-06. `pytest.skip` raised inside a `for` loop aborts the *entire test*, not just the
    current iteration. Pre-fix, `test_every_d5_13_checkpoint_summary_is_in_a_permissible_
    state` calls `pytest.skip` the moment it finds the first checkpoint plan with no sibling
    SUMMARY -- so a later plan's SUMMARY sitting in the DEFECT state (a fabricated ruling, or an
    absent one read as present) is never classified, and the seven mandatory non-vacuity controls
    at the end of the function never run either. This is latent in the real phase only because
    `06-07-SUMMARY.md` does not exist yet at this plan's execution time; the next plan that adds a
    checkpoint plan before its SUMMARY lands would turn the whole gate off.

    Constructs two synthetic checkpoint plans under `tmp_path`, sorted so the SUMMARY-less one is
    checked first: `06-01-PLAN.md` (no sibling SUMMARY at all) and `06-02-PLAN.md` (a SUMMARY in
    the DEFECT state -- the heading present, neither marker following it). The gate must still
    fail on `06-02-SUMMARY.md`'s DEFECT state; it must not silently skip past it.
    """
    plan_a = tmp_path / "06-01-PLAN.md"
    plan_a.write_text(f"Task: {CHECKPOINT_TASK_MARKER}\n", encoding="utf-8")
    # plan_a has NO matching SUMMARY -- pre-fix, `pytest.skip` fires here and aborts the entire
    # test before plan_b, or any of the seven controls below, is ever reached.

    plan_b = tmp_path / "06-02-PLAN.md"
    plan_b.write_text(f"Task: {CHECKPOINT_TASK_MARKER}\n", encoding="utf-8")
    (tmp_path / "06-02-SUMMARY.md").write_text(
        f"{RULING_HEADING}\n\nlooks correct to me\n", encoding="utf-8"
    )  # DEFECT: heading present, neither marker follows it.

    self_module = sys.modules[__name__]
    monkeypatch.setattr(self_module, "PHASE_DIR", tmp_path)

    calls: list[str] = []
    original_summary_state = self_module._summary_state

    def _spy(text: str) -> str:
        calls.append(text)
        return original_summary_state(text)

    monkeypatch.setattr(self_module, "_summary_state", _spy)

    raised: BaseException | None = None
    try:
        test_every_d5_13_checkpoint_summary_is_in_a_permissible_state()
    except BaseException as exc:  # noqa: BLE001 -- must observe pytest's own Skipped type too
        raised = exc

    assert raised is not None, "expected the DEFECT in 06-02-SUMMARY.md to stop the gate"
    assert isinstance(raised, AssertionError), (
        f"the gate must fail with an AssertionError naming the DEFECT plan, not "
        f"{type(raised).__name__} ({raised!r}) -- a pytest.skip anywhere in the loop silently "
        "suppresses checking of every later plan and every non-vacuity control"
    )
    assert "06-02-SUMMARY.md" in str(raised)
    assert calls, (
        "06-02-SUMMARY.md's DEFECT state was never classified -- the earlier plan's absent "
        "SUMMARY suppressed it"
    )


# ---- The gate's own gate runs on every invocation ------------------------------------------------


def test_every_d5_13_checkpoint_summary_is_in_a_permissible_state():
    """Phase 1 said "an agent must not fabricate a ruling" and an agent fabricated one anyway
    (`01-06-SUMMARY.md:106-141`, retracted in `055f37e936`). Phase 2 made the SUMMARY's *state*
    machine-checkable, so a fabricated ruling and a missing one became distinguishable from
    outside -- but only when someone ran the reporting command by hand. This test makes that check
    continuous: it runs on every `pytest` invocation of this suite, so a SUMMARY drifting into the
    `"DEFECT"` state cannot go unnoticed between reporting runs.

    For each plan `_checkpoint_plans()` derives, the sibling `*-SUMMARY.md` is located. If it does
    not yet exist, the plan has not executed; its name is collected into `unexecuted` rather than
    immediately calling `pytest.skip` (CR-06). `pytest.skip` raised from inside a `for` loop
    aborts the *entire test*, not just the current iteration -- so a `pytest.skip` on the first
    plan lacking a SUMMARY previously suppressed every later plan's DEFECT check, and the seven
    mandatory non-vacuity controls below, entirely. Every remaining plan is still classified, every
    DEFECT is asserted against unconditionally, and the seven controls always run; only once all
    of that is done does an absent SUMMARY produce a skip -- and only a skip that never masked a
    real defect elsewhere.
    """
    unexecuted: list[str] = []
    defects: list[str] = []
    for plan_path in _checkpoint_plans():
        summary_path = plan_path.with_name(plan_path.name.replace("-PLAN.md", "-SUMMARY.md"))
        if not summary_path.is_file():
            unexecuted.append(summary_path.name)
            continue
        text = summary_path.read_text(encoding="utf-8")
        if _summary_state(text) == "DEFECT":
            missing = []
            if VERBATIM_MARKER not in text:
                missing.append(VERBATIM_MARKER)
            if NOT_PERFORMED_MARKER not in text:
                missing.append(NOT_PERFORMED_MARKER)
            defects.append(f"{summary_path.name} (missing/malformed marker(s): {missing})")
    assert defects == [], (
        f"SUMMARY(s) in state DEFECT: {defects} -- a SUMMARY carrying a checkpoint:human-verify "
        f"task must record either '{VERBATIM_MARKER}' with a response, or "
        f"'{NOT_PERFORMED_MARKER}' with a reason"
    )

    # Non-vacuity, mandatory: all four states proved against the classifier directly, so it is
    # proved rather than assumed. Seven controls -- one per state, plus the four ways DEFECT
    # arises (CR-03 added the fourth: marker present, immediately empty, later unrelated content).
    ruled_text = f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\napproved\n"
    assert _summary_state(ruled_text) == "RULED"

    not_performed_text = f"{RULING_HEADING}\n\n{NOT_PERFORMED_MARKER}\nno ruling given\n"
    assert _summary_state(not_performed_text) == "NOT PERFORMED"

    partial_text = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\npoint 1 only\n\n"
        f"{PARTIAL_MARKER}\n{NOT_PERFORMED_MARKER} for points 2-4\n"
    )
    assert _summary_state(partial_text) == "PARTIAL"

    # DEFECT control 1: heading absent entirely.
    assert _summary_state("no heading at all") == "DEFECT"

    # DEFECT control 2: heading present, neither marker follows it. This is Phase 2's residual
    # weakness -- a SUMMARY carrying neither marker previously read as "ruled" under a bare
    # `'RULING NOT PERFORMED' not in text` check. Here it is its own explicit, failing state.
    assert _summary_state(f"{RULING_HEADING}\n\nlooks correct to me\n") == "DEFECT"

    # DEFECT control 3: both markers present, but without PARTIAL_MARKER -- a silent both-markers
    # record must not pass as either RULED or NOT PERFORMED.
    both_no_partial = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\nsome text\n\n{NOT_PERFORMED_MARKER}\nreason\n"
    )
    assert _summary_state(both_no_partial) == "DEFECT"

    # DEFECT control 4 (CR-03): the marker is present and immediately followed by a blank line and
    # then a later, unrelated heading with content. Pre-fix, `_has_nonempty_line_after` scanned to
    # end-of-section rather than stopping at the marker's own paragraph, so the non-blank line
    # belonging to the unrelated "## Verification" section satisfied the check even though nothing
    # follows the marker itself -- exactly the shape every real multi-section SUMMARY has, and
    # exactly the absent-ruling-read-as-present failure this file exists to police. This is the one
    # combination none of the other six controls exercises.
    empty_response_then_later_section = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\n\n## Verification\nAll tests pass.\n"
    )
    assert _summary_state(empty_response_then_later_section) == "DEFECT"

    # Only now -- after every plan has been classified and every non-vacuity control has run --
    # does an absent SUMMARY produce a skip (CR-06). Last, never first: this skip can never have
    # masked a DEFECT elsewhere, because every DEFECT was already asserted against above.
    if unexecuted:
        pytest.skip(f"unexecuted checkpoint plan(s), no SUMMARY yet: {unexecuted}")


# ---- An approval asserted in agent prose, with no structure to distinguish it -------------------


def test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker():
    """Sweeps **every** `*-SUMMARY.md` in `PHASE_DIR`, not only the checkpoint plans', for the
    exact Phase 1 shape recorded in `01-06-SUMMARY.md:106-141`: an approval asserted in
    agent-authored prose, with none of the structure that distinguishes a recorded response from
    an invented one.
    """
    offenders = [
        path.name
        for path in sorted(PHASE_DIR.glob("*-SUMMARY.md"))
        if _claims_ruling_without_verbatim_marker(path.read_text(encoding="utf-8"))
    ]
    assert offenders == [], (
        f"SUMMARY(s) claim a ruling in the checkpoint section without {VERBATIM_MARKER!r}: "
        f"{offenders}"
    )

    # Non-vacuity, mandatory: a synthetic bare-'approved' offender, no verbatim marker, and the
    # mirror control with the marker present -- proving both directions.
    synthetic_offender = f"{RULING_HEADING}\n\napproved\n"
    assert _claims_ruling_without_verbatim_marker(synthetic_offender) is True

    synthetic_with_marker = f"{RULING_HEADING}\n\napproved\n\n{VERBATIM_MARKER}\napproved\n"
    assert _claims_ruling_without_verbatim_marker(synthetic_with_marker) is False

    # CR-02: a sentence *about* the marker is not the marker. Pre-fix this predicate returned
    # `VERBATIM_MARKER not in section`, so the sweep was suppressed by the marker string occurring
    # anywhere in the section -- including inside prose explicitly stating that no such response
    # exists. `06-07-SUMMARY.md` already carries exactly that sentence, so the suppressing
    # condition is live in the tree, not hypothetical.
    prose_about_the_marker = (
        f"{RULING_HEADING}\n\n"
        f"The developer approved this judgement at the checkpoint. No `{VERBATIM_MARKER}` line "
        "was ever recorded for it.\n"
    )
    assert _claims_ruling_without_verbatim_marker(prose_about_the_marker) is True, (
        "an approval asserted in agent prose escaped the sweep because the same paragraph "
        "mentioned the verbatim marker in a sentence denying any response was recorded"
    )
    assert _summary_state(prose_about_the_marker) == "DEFECT", (
        "prose mentioning the verbatim marker mid-sentence was read as a recorded ruling"
    )


def test_the_approval_needles_each_fire():
    """WR-06's proof, not its assertion. Every needle in `_APPROVAL_ASSERTION_WORDS` is driven
    through `_claims_ruling_without_verbatim_marker` in a realistic sentence, so widening the set
    is demonstrated to have widened detection rather than merely claimed to.

    The mirror half matters as much: a genuine *decline* must not be swept up as a fabricated
    approval. `06-07-SUMMARY.md`'s two real declines both read "rather than rule on the substance",
    which is why the bare `rul` stem is excluded -- this test pins that exclusion by driving the
    decline phrasing and asserting it is NOT reported.
    """
    sentences = {
        "approv": "The developer approves this coverage judgement.",
        "ruled": "Point 8 — **RULED** 2026-08-28 by the developer.",
        "ruling given": "A ruling given at the checkpoint settles this.",
        "ruling was given": "The ruling was given verbally at the gate.",
        "developer confirmed": "The developer confirmed the vocabulary is complete.",
        "sign-off": "Developer sign-off obtained for the reason vocabulary.",
        "signed off": "The developer signed off on the coverage claim.",
        "sign off": "The developer did sign off on this at GATE-02.",
        "concur": "The developer concurs with the recommendation.",
        "accepted": "The recommendation was accepted by the developer.",
        "no objection": "The developer raised no objection to the vocabulary.",
    }
    assert set(sentences) == set(_APPROVAL_ASSERTION_WORDS), (
        "a needle was added to or removed from _APPROVAL_ASSERTION_WORDS without a sentence "
        f"proving it fires: {sorted(set(_APPROVAL_ASSERTION_WORDS) ^ set(sentences))}"
    )

    for needle, sentence in sentences.items():
        text = f"{RULING_HEADING}\n\n{sentence}\n"
        assert _claims_ruling_without_verbatim_marker(text) is True, (
            f"needle {needle!r} is in _APPROVAL_ASSERTION_WORDS but the sweep did not fire on "
            f"{sentence!r} -- the widening is asserted, not enforced"
        )
        # ...and the mirror: the same sentence with a real recorded response is not an offender.
        with_marker = f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\n{sentence}\n"
        assert _claims_ruling_without_verbatim_marker(with_marker) is False, (
            f"needle {needle!r} fired even with a properly recorded verbatim response"
        )

    # The decline phrasing both genuine Phase 6 checkpoints use must never be an offender.
    genuine_decline = (
        f"{RULING_HEADING}\n\n{NOT_PERFORMED_MARKER}\n\nThe developer was presented with the "
        "prepared, non-binding recommendation and explicitly chose to leave this checkpoint "
        "unperformed rather than rule on the substance.\n"
    )
    assert _claims_ruling_without_verbatim_marker(genuine_decline) is False, (
        "a genuine RULING NOT PERFORMED decline was reported as a fabricated approval -- the "
        "needle set has been widened past the point where it distinguishes the two"
    )
    assert _summary_state(genuine_decline) == "NOT PERFORMED"


# ---- The one genuinely new check this plan creates: heading distinctness -------------------------


def test_the_two_phase_six_ruling_headings_are_distinct():
    """T-6-63. Both Phase 6 checkpoint files share a `PHASE_DIR`
    (`.planning/phases/06-d8-gate-closure`), so the `RULING_HEADING` literal is the *whole* of their
    separation -- there is no second directory boundary to fall back on the way Phase 4's and Phase
    5's own instances have. A collision here would mean a developer's response recorded under one
    heading silently classifies as a ruling on the other judgement, since `_ruling_section` slices
    from the first occurrence of its own heading onward with no further check that the text belongs
    to the judgement it claims to.

    `06-CONTEXT.md` claims a "contains zero references to Phase 4's plan" assertion already exists
    in `tests/test_aa4_suite_checkpoint_record.py`. No such assertion exists anywhere in the tree
    (confirmed by direct grep during planning) -- this test is the real, newly created separation
    check, not a citation of an absent one.
    """
    assert RULING_HEADING != D4_15_RULING_HEADING, (
        "the two Phase 6 checkpoint files share a PHASE_DIR, so the heading literal is the whole "
        "of their separation -- a collision here would make one response silently classify the "
        "other judgement's ruling"
    )

    # Neither heading may be a substring of the other: `_ruling_section` slices from the first
    # occurrence of its own heading onward, so a substring relationship would let one heading's
    # section swallow the other's.
    assert D4_15_RULING_HEADING not in RULING_HEADING
    assert RULING_HEADING not in D4_15_RULING_HEADING

    # The control, both halves: a response recorded under D4-15's heading must not classify as a
    # D5-13 ruling under this module's own `_summary_state` -- and the mirror text, carrying only
    # this module's own heading, must classify as RULED, so the DEFECT result above is proved to
    # be a genuine consequence of the wrong heading rather than an artefact of malformed input.
    under_sibling_heading = f"{D4_15_RULING_HEADING}\n\n{VERBATIM_MARKER}\napproved\n"
    assert _summary_state(under_sibling_heading) == "DEFECT", (
        "a response recorded under D4-15's heading must not classify as a D5-13 ruling under "
        "this module's own _summary_state"
    )

    under_own_heading = f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\napproved\n"
    assert _summary_state(under_own_heading) == "RULED", (
        "the mirror text, carrying only this module's own heading, must classify as RULED -- "
        "proving the DEFECT result above is a genuine consequence of the wrong heading, not an "
        "artefact of malformed input"
    )

    # CR-01. The two controls above test only the arrangement in which the sibling heading appears
    # *alone* -- the one arrangement in which cross-contamination cannot manifest, because
    # `_ruling_section` returns None when its own heading is absent. The real `06-07-SUMMARY.md`
    # carries BOTH headings, and that is the arrangement that must be controlled: this module's own
    # heading present with an empty section, the sibling's heading following it with a recorded
    # response. Pre-fix, the end-of-file slice made this classify RULED -- a response given only to
    # D4-15 read as a ruling on D5-13.
    own_heading_empty_then_sibling_ruled = (
        f"{RULING_HEADING}\n\n{D4_15_RULING_HEADING}\n\n{VERBATIM_MARKER}\napproved\n"
    )
    assert _summary_state(own_heading_empty_then_sibling_ruled) == "DEFECT", (
        "with both headings present and only the sibling's judgement ruled on, this module "
        "classified its own unruled judgement as RULED -- heading distinctness is necessary but "
        "not sufficient, the section slice must also be bounded by the next level-two heading"
    )

    # The mirror: this module's own heading ruled, the sibling's declined. The sibling's
    # NOT_PERFORMED marker must not drag this genuine ruling into PARTIAL.
    own_ruled_then_sibling_declined = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\napproved\n\n"
        f"{D4_15_RULING_HEADING}\n\n{NOT_PERFORMED_MARKER}\ndeclined\n"
    )
    assert _summary_state(own_ruled_then_sibling_declined) == "RULED", (
        "a sibling judgement's RULING NOT PERFORMED marker leaked into this module's own section "
        "and turned a clean ruling into PARTIAL"
    )


# ---- CR-01: this judgement's section is bounded by the next level-two heading -------------------


def test_the_ruling_section_stops_at_the_next_level_two_heading():
    """CR-01. Pre-fix, `_ruling_section` returned `text[text.index(RULING_HEADING):]` -- everything
    from this judgement's heading to *end of file*. Both Phase 6 checkpoints live in the same
    `PHASE_DIR` and, in practice, in the same SUMMARY (`06-07-SUMMARY.md`), so this module's
    "section" swallowed the sibling judgement's entire section plus every later section of the
    document. `_has_nonempty_line_after` was scoped to the marker's own paragraph under CR-03;
    `_ruling_section` was not, so the scoping fix was applied one layer too late.

    Uses the real sibling heading, which this module already imports for the distinctness check --
    the dependency still runs one way only.
    """
    bounded = (
        f"{RULING_HEADING}\n\n{NOT_PERFORMED_MARKER}\nthe developer declined to rule\n\n"
        f"{D4_15_RULING_HEADING}\n\n{VERBATIM_MARKER}\napproved\n\n"
        "## Verification Evidence\n"
        f"No `{VERBATIM_MARKER}` was recorded for this judgement, and no `{PARTIAL_MARKER}`.\n"
    )
    section = _ruling_section(bounded)
    assert section is not None
    assert D4_15_RULING_HEADING not in section, (
        "this judgement's ruling section reached past the next level-two heading and swallowed the "
        "sibling judgement's whole section -- the CR-01 end-of-file slice"
    )
    assert VERBATIM_MARKER not in section, (
        "the sibling judgement's verbatim marker is visible inside this judgement's own section"
    )
    assert _summary_state(bounded) == "NOT PERFORMED", (
        "a declined ruling followed by the sibling's recorded response must classify NOT "
        "PERFORMED; pre-fix the sibling's marker plus later prose about PARTIAL RULING made it "
        "PARTIAL"
    )


def test_the_real_phase_six_summary_records_no_ruling_on_this_judgement():
    """CR-01's live consequence, asserted against the committed record rather than a synthetic.

    `06-07-SUMMARY.md` records `RULING NOT PERFORMED` under this judgement's own heading. Pre-fix,
    this classifier returned `PARTIAL` off the `DEVELOPER RESPONSE (VERBATIM):` and `PARTIAL
    RULING` strings that appear *later* in that document as prose about the markers, inside
    `## Verification Evidence`. `PARTIAL` -- "a ruling was partly given" -- passed the gate
    silently, because only `DEFECT` fails there.

    This assertion is an anchor over an existing record, never a ruling: it must change only
    alongside a developer's verbatim response recorded under this file's own `RULING_HEADING`, and
    never as a side effect of an edit elsewhere in the SUMMARY.
    """
    summary_path = PHASE_DIR / "06-07-SUMMARY.md"
    if not summary_path.is_file():
        pytest.skip("06-07-SUMMARY.md does not exist yet")
    state = _summary_state(summary_path.read_text(encoding="utf-8"))
    assert state == "NOT PERFORMED", (
        f"06-07-SUMMARY.md classifies as {state!r} for this judgement, but the record's own text "
        "states RULING NOT PERFORMED under this heading with nothing else in the section -- a "
        "state other than NOT PERFORMED means either a verbatim ruling was recorded under this "
        "file's own heading, or the section slice is reading text belonging to another judgement"
    )
