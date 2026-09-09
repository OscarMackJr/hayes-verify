"""GATE-01/GATE-02/GATE-05 gate over the two D8 governance records this phase produced.

This file gates `docs/aa4-d8-implementation-review.md` (the GATE-01/GATE-02 implementation
review, plan 06-03) and `docs/aa4-d8-corrected-readiness-declaration.md` (the GATE-03/GATE-04/
GATE-05 corrected readiness declaration, plan 06-04). `CLAUDE.md`'s standing rule exists because
Phase 1 shipped three threats whose mitigation text asserted an enforcing check that had never
been written -- a grep gate, an AST gate, and a human checkpoint an agent auto-approved. Prose
asserting a control reads exactly like a control until someone checks. This file is that check
for the two records plans 06-03 and 06-04 wrote.

A records phase needs a non-emptiness guard, not merely a presence check, because presence alone
is exactly the vacuous shape this repository's own D6-01 finding names: a required heading with a
single sentence beneath it satisfies "the section exists" while saying nothing. Every gate below
therefore asserts on content, not on a heading's mere existence, and every gate ships the negative
control that proves it can actually go red -- a presence check that passes on an empty section,
and a loop over an empty collection that passes trivially, are this phase's own characteristic
sampling risk.

Three families of gate live in this file. First, structural: both records exist, carry every
required level-two heading, no required section is a stub, and the readiness record transcribes
every pinned gap disposition from `schemas/aa4_d8_closure_record.json` verbatim. Second, citation
integrity: every `tests/<file>.py::test_<name>` citation either record makes is resolved by
AST-parsing the cited file and confirming the named function is actually defined there -- never by
importing the cited module, which would risk an unrelated import-time side effect. Third, GATE-05's
absence claims: no one-run request artifact was produced, no `granted_to`/`granted_by` field is
populated anywhere in this phase's own artifact or records, and each of the four prerequisite
statuses the readiness record states is a fact this file re-derives from the live tree on every
run, not a value trusted from prose.

Naming note (F1): this file is `tests/test_d8_closure_records.py`, deliberately not
`tests/test_aa4_*.py`. A `test_aa4_` prefix would be swept into Phase 5's already-committed golden
artifact by `tests/aa4_suite_coverage_analyser.py::derive_test_surface` and
`tests/test_aa4_suite_lint.py::_derive_aa4_lint_surface`, turning a closed prior phase red.

This file reads only `docs/`, `schemas/` and `.planning/` paths as plain text or JSON, and imports
no first-party (`hayes_verify.*`) module -- it is a governance-record gate, not a code gate.
"""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
REVIEW_RECORD = REPO_ROOT / "docs" / "aa4-d8-implementation-review.md"
READINESS_RECORD = REPO_ROOT / "docs" / "aa4-d8-corrected-readiness-declaration.md"
CLOSURE_RECORD = REPO_ROOT / "schemas" / "aa4_d8_closure_record.json"
SUMMARY_RECORD = REPO_ROOT / ".planning" / "phases" / "06-d8-gate-closure" / "06-07-SUMMARY.md"
SCHEMAS_DIR = REPO_ROOT / "schemas"

REQUIRED_REVIEW_SECTIONS: tuple[str, ...] = (
    "## What This Record Is, And What It Is Not",
    "## Approved Static-Only Scope, Quoted From Source",
    "## The Four Modules Reviewed",
    "## Per-Module Scope Confirmation",
    "## The Three Scope Claims And Their Enforcing Gates",
    "## Claims Entailed But Not Directly Tested",
    "## Modules Beyond The Four Named In The Approved Scope",
    "## Per-Phase Verification History, Untidied",
    "## The Eight-Conditions Determination (D6-07)",
    "## Known Defects In Prior Phase Records, Flagged Not Fixed",
    "## Outstanding Human Rulings",
    "## Limitations Of This Review",
)

REQUIRED_READINESS_SECTIONS: tuple[str, ...] = (
    "## What This Record Is, And What It Is Not",
    "## The Prior D8 Gap List, Three Versus Four",
    "## Gap Dispositions",
    "## Authorization Ledger, Restated Unchanged",
    "## Source Conflicts Recorded, Not Resolved",
    "## What A Subsequent One-Run Request Would Require",
    "## Non-Goals",
    "## Limitations Of This Declaration",
)


def _sections(path: Path) -> dict[str, list[str]]:
    """Split `path`'s text into level-two markdown sections by scanning for a `## ` prefix at
    column zero. Returns a mapping from each full heading line (trailing whitespace stripped) to
    the list of lines beneath it, up to the next `## ` heading. No markdown parser is used or
    imported -- none is in this repository's dependency set, and adding one would break the D-01
    pin. A `### ` (level-three) heading does not match this prefix, since its third character is
    `#`, not a space; this file's own `test_the_section_non_emptiness_check_can_fail` proves the
    splitter's behavior directly rather than merely asserting it.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    sections: dict[str, list[str]] = {}
    current_heading: str | None = None
    for line in lines:
        if line.startswith("## "):
            current_heading = line.rstrip()
            sections[current_heading] = []
        elif current_heading is not None:
            sections[current_heading].append(line)
    return sections


# ---- Section presence, non-emptiness, and the mandatory vacuity control ------------------------


def test_both_records_exist_and_are_non_empty() -> None:
    assert REVIEW_RECORD.is_file(), f"{REVIEW_RECORD} does not exist"
    assert READINESS_RECORD.is_file(), f"{READINESS_RECORD} does not exist"

    review_lines = [
        line for line in REVIEW_RECORD.read_text(encoding="utf-8").splitlines() if line.strip()
    ]
    readiness_lines = [
        line for line in READINESS_RECORD.read_text(encoding="utf-8").splitlines() if line.strip()
    ]
    assert len(review_lines) >= 100, (
        f"{REVIEW_RECORD.name} has only {len(review_lines)} non-blank lines"
    )
    assert len(readiness_lines) >= 100, (
        f"{READINESS_RECORD.name} has only {len(readiness_lines)} non-blank lines"
    )


def test_every_required_section_is_present_in_both_records() -> None:
    assert len(REQUIRED_REVIEW_SECTIONS) == 12, (
        "REQUIRED_REVIEW_SECTIONS no longer carries exactly twelve entries -- an entry was "
        "silently added or removed"
    )
    assert len(REQUIRED_READINESS_SECTIONS) == 8, (
        "REQUIRED_READINESS_SECTIONS no longer carries exactly eight entries -- an entry was "
        "silently added or removed"
    )

    review_found = set(_sections(REVIEW_RECORD))
    assert review_found, (
        f"{REVIEW_RECORD.name} yielded no level-two sections -- the section splitter matched "
        "nothing"
    )
    missing_review = set(REQUIRED_REVIEW_SECTIONS) - review_found
    assert set(REQUIRED_REVIEW_SECTIONS) <= review_found, (
        f"{REVIEW_RECORD.name} is missing required section(s): {sorted(missing_review)}"
    )

    readiness_found = set(_sections(READINESS_RECORD))
    assert readiness_found, (
        f"{READINESS_RECORD.name} yielded no level-two sections -- the section splitter matched "
        "nothing"
    )
    missing_readiness = set(REQUIRED_READINESS_SECTIONS) - readiness_found
    assert set(REQUIRED_READINESS_SECTIONS) <= readiness_found, (
        f"{READINESS_RECORD.name} is missing required section(s): {sorted(missing_readiness)}"
    )


def test_no_required_section_is_a_stub() -> None:
    for record_path, required in (
        (REVIEW_RECORD, REQUIRED_REVIEW_SECTIONS),
        (READINESS_RECORD, REQUIRED_READINESS_SECTIONS),
    ):
        sections = _sections(record_path)
        for heading in required:
            body = sections.get(heading, [])
            non_blank = [line for line in body if line.strip()]
            assert len(non_blank) >= 3, (
                f"{record_path.name} section {heading!r} has only {len(non_blank)} non-blank "
                "line(s) beneath it -- a heading with fewer than three lines beneath it is a stub"
            )


def test_the_section_non_emptiness_check_can_fail(tmp_path: Path) -> None:
    """The mandatory control for the two tests above. Without this, a `_sections` that silently
    returned an empty mapping would make both prior tests pass by iterating nothing."""
    synthetic = tmp_path / "synthetic.md"
    synthetic.write_text(
        "## Populated Heading\n"
        "line one\n"
        "line two\n"
        "line three\n"
        "\n"
        "## Empty Heading\n"
        "\n"
        "\n",
        encoding="utf-8",
    )
    sections = _sections(synthetic)
    assert sections, "synthetic fixture yielded no sections -- the control itself is broken"

    populated_non_blank = [line for line in sections["## Populated Heading"] if line.strip()]
    empty_non_blank = [line for line in sections["## Empty Heading"] if line.strip()]
    assert len(populated_non_blank) == 3, (
        f"populated synthetic heading reported {len(populated_non_blank)} non-blank lines, not 3"
    )
    assert len(empty_non_blank) == 0, (
        f"empty synthetic heading reported {len(empty_non_blank)} non-blank line(s), not 0"
    )


# ---- Transcription drift between the pinned artifact and the readiness prose --------------------


# The readiness record states each gap's disposition on a line of its own, inside that gap's own
# `### ` block: `- **Disposition:** closed`. Captured with a trailing-backtick strip so the record
# may write the value bare or fenced without changing the gate's verdict.
_DISPOSITION_LINE_PATTERN = re.compile(
    r"^\s*-\s*\*\*Disposition:\*\*\s*(.+?)\s*$", re.MULTILINE
)


def _gap_block(text: str, identifier: str) -> str | None:
    """The body of `identifier`'s own `### \\`identifier\\`` block in `text`, bounded at the next
    level-three or level-two heading, or `None` if the block is absent."""
    anchor = f"### `{identifier}`"
    if anchor not in text:
        return None
    block = text[text.index(anchor) + len(anchor) :]
    return block.split("\n### ", 1)[0].split("\n## ", 1)[0]


def _untranscribed(record: dict, text: str) -> list[str]:
    """Gap fields from `record["gap_dispositions"]` that `text` fails to transcribe, each reported
    as `identifier` or `identifier.field`. Returns `[]` when every gap transcribes.

    CR-03: this asked only whether each gap identifier and each disposition *string* appeared
    somewhere in the whole document. Both vocabulary words already appear in the record's own
    vocabulary sentence (`docs/aa4-d8-corrected-readiness-declaration.md:67-69`: "constrained to
    exactly `closed` or `explicitly still open`"), and `closed` appears in ordinary prose
    throughout, so the check was satisfied unconditionally. The *association* between a gap and its
    disposition -- the only thing that matters -- was never checked. Measured: inverting
    `get_only_evidence` from `closed` to `explicitly still open` in the prose, and deleting all
    four `**Disposition:**` lines outright, both reported a clean transcription.

    Now anchored per gap. Each gap's own `### ` block is located, and:

    - `roadmap_wording` must appear inside that block, not merely somewhere in the document;
    - the block must carry exactly one `**Disposition:**` line, and its value must *equal* the
      artifact's pinned disposition -- equality, not containment, so an inversion in either
      direction is caught. Containment alone would still pass on a flipped value, because each
      gap's explanatory paragraph restates its own disposition word in prose.

    `enforcing_evidence` and `residuals` are deliberately not checked here: the record renders both
    with markdown backticks the artifact does not carry, so they are transcribed field-for-field
    but not byte-verbatim. That divergence is WR-04's finding and is reported there rather than
    papered over by a weaker comparison here.
    """
    missing: list[str] = []
    for identifier, entry in record["gap_dispositions"].items():
        block = _gap_block(text, identifier)
        if block is None:
            missing.append(identifier)
            continue
        if entry["roadmap_wording"] not in block:
            missing.append(f"{identifier}.roadmap_wording")
        stated = [
            value.strip().strip("`")
            for value in _DISPOSITION_LINE_PATTERN.findall(block)
        ]
        if not stated:
            missing.append(
                f"{identifier}.disposition (no '**Disposition:**' line in the gap's own block)"
            )
        elif stated != [entry["disposition"]]:
            missing.append(
                f"{identifier}.disposition (artifact pins {entry['disposition']!r}, the record's "
                f"own block states {stated!r})"
            )
    return missing


def test_the_readiness_record_transcribes_every_pinned_disposition() -> None:
    record = json.loads(CLOSURE_RECORD.read_bytes().decode("utf-8-sig"))
    assert set(record["gap_dispositions"]) == {
        "dedicated_launcher",
        "ctrl039_dual_source_binding",
        "get_only_evidence",
        "sealed_blocked_record_persistence",
    }, (
        "the committed artifact's gap_dispositions key set has drifted from the fixed four "
        f"identifiers: {sorted(record['gap_dispositions'])}"
    )

    text = READINESS_RECORD.read_text(encoding="utf-8")
    missing = _untranscribed(record, text)
    assert missing == [], (
        f"{READINESS_RECORD.name} fails to transcribe: {missing}"
    )
    assert "explicitly still open" in text, (
        "the readiness record does not contain the literal phrase 'explicitly still open' -- "
        "exactly one gap disposition carries it, and losing it would be the permissive-outcome "
        "regression this gate exists to catch"
    )


def test_a_missing_transcription_is_detected() -> None:
    """The control for the test above, driven against known-offending input before the real
    file is trusted."""
    record = json.loads(CLOSURE_RECORD.read_bytes().decode("utf-8-sig"))

    empty_result = _untranscribed(record, "")
    assert empty_result, "non-vacuity control failed: an empty string reported as fully transcribed"
    for identifier in record["gap_dispositions"]:
        assert identifier in empty_result, f"{identifier} was not reported missing against ''"

    real_text = READINESS_RECORD.read_text(encoding="utf-8")
    assert _untranscribed(record, real_text) == []


def test_a_disposition_that_contradicts_the_pinned_artifact_is_detected() -> None:
    """CR-03. The control the original gate never had: a *tampered copy of the real record*, not
    the empty string.

    Pre-fix, `_untranscribed` asked only whether each gap identifier and each disposition *string*
    appeared somewhere in the whole document. Both vocabulary words already appear in the record's
    own vocabulary sentence ("constrained to exactly `closed` or `explicitly still open`"), and
    `closed` appears throughout ordinary prose, so the check was satisfied unconditionally and the
    *association* between a gap and its disposition -- the only thing that matters -- was never
    checked. Measured pre-fix: inverting `get_only_evidence` from `closed` to `explicitly still
    open` in the prose, and deleting all four `**Disposition:**` lines outright, both returned
    `[]`.

    Three offenders, each driven against a copy of the live readiness text:

    1. One gap's disposition inverted in its own block.
    2. Every `**Disposition:**` line deleted.
    3. A gap's whole `### ` block removed.
    """
    record = json.loads(CLOSURE_RECORD.read_bytes().decode("utf-8-sig"))
    real_text = READINESS_RECORD.read_text(encoding="utf-8")
    assert _untranscribed(record, real_text) == [], (
        "the control's own baseline is broken: the untampered record does not transcribe cleanly"
    )

    # 1. Invert one gap's disposition inside its own block. `get_only_evidence` is pinned `closed`.
    anchor = "### `get_only_evidence`"
    assert anchor in real_text
    head, tail = real_text.split(anchor, 1)
    tampered = head + anchor + tail.replace(
        "- **Disposition:** closed", "- **Disposition:** explicitly still open", 1
    )
    assert tampered != real_text, "the disposition-inversion tamper did not apply"
    inverted = _untranscribed(record, tampered)
    assert any("get_only_evidence.disposition" in entry for entry in inverted), (
        "a gap reported `explicitly still open` in the prose while the committed artifact pins it "
        f"`closed` was not detected: {inverted}"
    )

    # 2. Delete every `**Disposition:**` line. The vocabulary sentence still carries both words, so
    #    the pre-fix presence check stayed green on this input.
    stripped_lines = [
        line for line in real_text.splitlines()
        if not line.strip().startswith("- **Disposition:**")
    ]
    removed = len(real_text.splitlines()) - len(stripped_lines)
    assert removed == 4, f"expected to strip four disposition lines, stripped {removed}"
    stripped = "\n".join(stripped_lines)
    assert "explicitly still open" in stripped, (
        "the tamper removed the vocabulary sentence too -- this control must prove the gate fires "
        "even while both disposition words remain present somewhere in the document"
    )
    missing_all = _untranscribed(record, stripped)
    for identifier in record["gap_dispositions"]:
        assert any(f"{identifier}.disposition" in entry for entry in missing_all), (
            f"{identifier}'s deleted disposition line was not reported: {missing_all}"
        )

    # 3. Remove a gap's whole block: the identifier anchor itself must be reported.
    without_block = real_text.replace("### `dedicated_launcher`", "### `renamed_away`", 1)
    assert "dedicated_launcher" in _untranscribed(record, without_block), (
        "a gap whose own `### ` heading block is absent was not reported by identifier"
    )


# ---- Personal-identifier absence -----------------------------------------------------------------

# The two forbidden needles -- the CTRL-039 reviewer's account handle and personal name, both
# named at `handoff.md:20` -- are assembled from fragments at call time so neither literal appears
# contiguously anywhere in this module's own source, following the fragment-assembly precedent
# `tests/test_aa4_suite_lint.py::_assemble_directive` already establishes for self-matching
# controls in this repository.
_PERSONAL_HANDLE_FRAGMENTS: tuple[str, str] = ("jo", "2082")
_PERSONAL_NAME_FRAGMENTS: tuple[str, str, str] = ("James", " O'", "Meara")


def _assembled_personal_identifiers() -> tuple[str, str]:
    return (
        "".join(_PERSONAL_HANDLE_FRAGMENTS),
        "".join(_PERSONAL_NAME_FRAGMENTS),
    )


def test_the_records_name_no_personal_identifier() -> None:
    handle, name = _assembled_personal_identifiers()
    for record_path in (REVIEW_RECORD, READINESS_RECORD):
        text = record_path.read_text(encoding="utf-8").lower()
        assert handle.lower() not in text, (
            f"{record_path.name} contains the forbidden account handle"
        )
        assert name.lower() not in text, f"{record_path.name} contains the forbidden personal name"

    # Non-vacuity, mandatory: a mis-assembled needle would make the assertions above vacuously
    # pass. Assert the assembled needle IS found in a synthetic string that contains it.
    synthetic_offender = f"Requested by {name} ({handle})"
    assert handle.lower() in synthetic_offender.lower(), (
        "non-vacuity control failed: assembled handle needle not found in synthetic offender"
    )
    assert name.lower() in synthetic_offender.lower(), (
        "non-vacuity control failed: assembled name needle not found in synthetic offender"
    )


# ---- Citation integrity: every cited test resolves to a defined function -----------------------

# Adapted from the Phase 4 analog,
# tests/test_aa4_run_orchestration_purity.py::
# test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist:
# the citation source there is a <threat_model> block inside a plan file; here it is the prose of
# the two docs/*.md records themselves.
_CITATION_PATTERN = re.compile(r"(tests/[A-Za-z0-9_./]+\.py)::(test_[A-Za-z0-9_]+)")


# WR-08. A reference to a test *file* with no `::test_<name>` suffix is never resolved by
# `_CITATION_PATTERN`, yet such references carry enforcing weight. Measured against the two records
# plus the committed artifact, exactly two exist: `tests/d8_closure_structural_map.py` and
# `tests/test_aa4_suite_offline.py`. The second is not incidental -- it is the fifth item of
# `no_live_network_calls`'s `enforcing_evidence` in the artifact and is named as an enforcing gate
# in the review record's own "No live network calls" verdict. If it were renamed or deleted,
# nothing in Phase 6 would notice. Both files exist today; this closes a gap in the gate, not a
# broken citation.
#
# The `(?!::test_)` lookahead hands anything with a function name to `_CITATION_PATTERN`, which
# resolves it more strictly (file exists *and* function is defined).
_BARE_TEST_FILE_PATTERN = re.compile(r"(?<![\w:])(tests/[A-Za-z0-9_./]+\.py)(?!::test_)")


def _normalised_for_citations(text: str) -> str:
    """Collapse whitespace runs, then close up any whitespace around `::` (WR-08).

    `_CITATION_PATTERN` requires `path::test_name` contiguously, so a citation a markdown line-wrap
    has split across two lines was silently skipped -- an unresolvable citation could hide simply by
    being long. Both records wrap at whitespace, so closing up the `::` join is what makes a wrapped
    citation resolvable again.
    """
    return re.sub(r"\s*::\s*", "::", re.sub(r"\s+", " ", text))


# T-6-84. The input set below is the whole of what this gate protects: a document absent from it is
# unread, and its citations are asserted by nothing. `06-07-SUMMARY.md` carries Step 10's
# requirement attestation -- the artifact whose honesty about an *absent* human ruling is the point
# of the Repudiation threat -- and was in neither pass. Its six citations were resolved by hand
# during the security audit; the property held and nothing in the tree said so.
#
# Scope is deliberately narrow: this phase's summary, not every phase's. Sweeping in all six
# `*-SUMMARY.md` files is more durable but widens a closed phase's gate across records this lane
# does not own. The general case is left unclosed, and is written up as the residual on the T-6-84
# row of `06-SECURITY.md` rather than being silently dropped.
CITATION_SOURCES: tuple[Path, ...] = (REVIEW_RECORD, READINESS_RECORD, SUMMARY_RECORD)
BARE_REFERENCE_SOURCES: tuple[Path, ...] = (
    REVIEW_RECORD,
    READINESS_RECORD,
    CLOSURE_RECORD,
    SUMMARY_RECORD,
)


def _citation_source_text(path: Path) -> str:
    """Read `path` for citation extraction, failing loudly if it is not there.

    T-6-84's second half. A citation gate whose input silently disappears -- a record renamed, a
    phase directory restructured -- would extract zero references from it and report nothing, which
    is the same defect the gate exists to catch, one level up. An absent input is a gate failure,
    never a skip. `test_a_missing_citation_source_fails_the_gate_rather_than_skipping_it` drives
    this branch directly.
    """
    assert path.is_file(), (
        f"citation source does not exist: {path} -- the gate cannot resolve citations in a "
        "document it cannot read, and must not pass by reading none"
    )
    return _normalised_for_citations(path.read_text(encoding="utf-8"))


def _citations(paths: tuple[Path, ...]) -> list[tuple[str, str, str]]:
    """Every `path::name` citation found in `paths`, in order, with duplicates preserved."""
    references: list[tuple[str, str, str]] = []
    for path in paths:
        text = _citation_source_text(path)
        for test_file, test_name in _CITATION_PATTERN.findall(text):
            references.append((path.name, test_file, test_name))
    return references


def _bare_test_file_references(paths: tuple[Path, ...]) -> list[tuple[str, str]]:
    """Every `tests/<file>.py` reference in `paths` that carries no `::test_<name>` suffix."""
    references: list[tuple[str, str]] = []
    for path in paths:
        text = _citation_source_text(path)
        for test_file in _BARE_TEST_FILE_PATTERN.findall(text):
            references.append((path.name, test_file))
    return references


def _unresolvable_files(references: list[tuple[str, str]]) -> list[str]:
    """Bare test-file references naming a file that does not exist."""
    return [
        f"{record_name}: {test_file} (file does not exist)"
        for record_name, test_file in references
        if not (REPO_ROOT / test_file).is_file()
    ]


def _unresolvable(references: list[tuple[str, str, str]]) -> list[str]:
    """Citations that do not resolve, each message naming the record, the file, the test, and
    which of the two distinct failure classes fired. Never imports the cited module -- AST parsing
    proves the function is defined without executing anything."""
    missing: list[str] = []
    for record_name, test_file, test_name in references:
        test_path = REPO_ROOT / test_file
        if not test_path.is_file():
            missing.append(f"{record_name}: {test_file}::{test_name} (file does not exist)")
            continue
        tree = ast.parse(test_path.read_text(encoding="utf-8"))
        defined = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
        if test_name not in defined:
            missing.append(f"{record_name}: {test_file}::{test_name} (function not defined)")
    return missing


def test_every_test_citation_in_the_records_resolves_to_a_defined_function() -> None:
    references = _citations(CITATION_SOURCES)
    assert len(references) >= 12, (
        f"the records cite only {len(references)} test(s) -- either the citation notation "
        "drifted or the gate is scanning the wrong files"
    )

    # T-6-84's non-vacuity pin. The aggregate floor above is left at its original calibration
    # against the two `docs/` records (which contribute 48), so raising it would prove nothing
    # about the summary -- the two records alone would satisfy any plausible larger number. This
    # per-source floor is the assertion that fails, and fails alone, if `SUMMARY_RECORD` is ever
    # dropped back out of `CITATION_SOURCES`.
    from_summary = [ref for ref in references if ref[0] == SUMMARY_RECORD.name]
    assert len(from_summary) >= 6, (
        f"{SUMMARY_RECORD.name} contributed only {len(from_summary)} citation(s) to this gate; the "
        "security audit resolved 6 there by hand -- either the summary is no longer in "
        "CITATION_SOURCES, or its citation notation drifted"
    )

    unresolved = _unresolvable(references)
    assert unresolved == [], f"citation(s) do not resolve: {unresolved}"

    # WR-08: the second pass. Bare `tests/<file>.py` references carry enforcing weight but have no
    # function name to resolve, so they are checked for file existence instead. The committed
    # artifact is scanned too: `tests/test_aa4_suite_offline.py` is the fifth item of
    # `no_live_network_calls`'s enforcing_evidence there, and nothing else in the phase would
    # notice if it were renamed away.
    bare_references = _bare_test_file_references(BARE_REFERENCE_SOURCES)
    assert len(bare_references) >= 2, (
        f"expected at least two bare tests/*.py references across the two records and the "
        f"artifact, found {len(bare_references)}: {bare_references} -- either the notation drifted "
        "or the second pass is scanning the wrong files"
    )

    # T-6-84, second pass. The summary names 14 distinct test files with no `::test_` suffix --
    # more bare references than the rest of the input set combined -- and none of them was checked
    # for existence before this extension. Same reasoning as the citation floor above: this is the
    # assertion that fails if the summary leaves `BARE_REFERENCE_SOURCES`.
    bare_from_summary = [ref for ref in bare_references if ref[0] == SUMMARY_RECORD.name]
    assert len(bare_from_summary) >= 5, (
        f"{SUMMARY_RECORD.name} contributed only {len(bare_from_summary)} bare tests/*.py "
        "reference(s) to this gate -- either it is no longer in BARE_REFERENCE_SOURCES, or its "
        "notation drifted"
    )

    unresolvable_files = _unresolvable_files(bare_references)
    assert unresolvable_files == [], (
        f"bare test-file reference(s) name a file that does not exist: {unresolvable_files}"
    )


def test_the_citation_resolver_reports_a_missing_function_and_a_missing_file() -> None:
    """The mandatory control: two synthetic references driven directly through `_unresolvable`,
    proving it distinguishes the two failure classes rather than reporting one undifferentiated
    failure."""
    missing_function_ref = [
        ("synthetic", "tests/test_d8_closure_records.py", "test_this_function_does_not_exist_x")
    ]
    missing_file_ref = [("synthetic", "tests/test_this_file_does_not_exist_x.py", "test_whatever")]

    function_result = _unresolvable(missing_function_ref)
    file_result = _unresolvable(missing_file_ref)

    assert len(function_result) == 1
    assert "function not defined" in function_result[0]
    assert len(file_result) == 1
    assert "file does not exist" in file_result[0]


def test_the_citation_gate_reads_a_document_and_reports_only_its_unresolvable_citations(
    tmp_path: Path,
) -> None:
    """T-6-84's control, driven end-to-end through the real reader.

    The extension that put `06-07-SUMMARY.md` into `CITATION_SOURCES` passed on its first run --
    all six of that document's citations already resolved -- so a green gate proved nothing about
    whether the document is read at all. This drives `_citations` over a document on disk, the same
    entry point the gate uses, and asserts both arms:

    * an unresolvable citation in a read document **is** reported, and the message names it;
    * a resolvable citation in the same document is **not** reported.

    Without the second arm the predicate could report every citation as an offender and the first
    assertion would still hold -- the unfalsifiable shape at
    `tests/test_aa4_run_orchestration.py:620-632`.
    """
    resolvable = "tests/test_d8_closure_records.py::test_both_records_exist_and_are_non_empty"
    unresolvable = (
        "tests/test_d8_closure_records.py::test_this_citation_does_not_resolve_lane_c"
    )
    synthetic = tmp_path / "synthetic-summary.md"
    synthetic.write_text(
        f"A citation that resolves: {resolvable}\nAnd one that does not: {unresolvable}\n",
        encoding="utf-8",
    )

    references = _citations((synthetic,))
    assert len(references) == 2, (
        f"the reader found {len(references)} citation(s) in the synthetic document, expected 2 -- "
        "the control is misconstructed and proves nothing about the resolver"
    )

    reported = _unresolvable(references)
    assert len(reported) == 1, f"expected exactly one offender, got: {reported}"
    assert "test_this_citation_does_not_resolve_lane_c" in reported[0], (
        f"the failure message does not name the unresolvable citation: {reported[0]}"
    )
    assert "function not defined" in reported[0], (
        f"the offender was reported under the wrong failure class: {reported[0]}"
    )
    assert "test_both_records_exist_and_are_non_empty" not in " ".join(reported), (
        "a citation that resolves was reported as an offender -- the resolver reports "
        "indiscriminately and its green result on the real records means nothing"
    )


def test_a_missing_citation_source_fails_the_gate_rather_than_skipping_it() -> None:
    """T-6-84's second half: an input path that does not exist must fail, not silently no-op.

    Both extractors are driven, because both take the input set and either could be the one left
    reading nothing. The path used is inside the phase directory the gate actually reads, so this
    exercises the realistic failure -- a record renamed or a phase directory restructured -- rather
    than an arbitrary absent path.
    """
    absent = SUMMARY_RECORD.with_name("06-07-SUMMARY-this-file-does-not-exist.md")
    assert not absent.exists(), (
        f"the control is misconstructed: {absent} exists, so the missing-input branch is never "
        "reached"
    )

    with pytest.raises(AssertionError, match="citation source does not exist"):
        _citations((absent,))

    with pytest.raises(AssertionError, match="citation source does not exist"):
        _bare_test_file_references((absent,))

    # The counter-arm: a source that does exist passes the same guard rather than being reported
    # missing, so the guard is not simply rejecting everything handed to it.
    assert _citation_source_text(SUMMARY_RECORD), (
        f"{SUMMARY_RECORD.name} exists but the guard would not read it"
    )


def test_the_citation_regex_matches_the_notation_the_records_actually_use() -> None:
    """Guards against the regex silently matching nothing, which would make the gate above pass on
    an empty reference list -- kept alongside the `len(references) >= 12` vacuity assertion."""
    positive = (
        "confirmed by tests/test_aa4_launcher_purity.py::"
        "test_launcher_import_closure_is_allowlisted."
    )
    assert _CITATION_PATTERN.search(positive) is not None

    prose_only = "confirmed by test_launcher_import_closure_is_allowlisted, with no path given."
    assert _CITATION_PATTERN.search(prose_only) is None


def test_a_bare_test_file_reference_and_a_wrapped_citation_are_both_resolved() -> None:
    """WR-08's control, in both halves.

    Pre-fix, `_CITATION_PATTERN` required `::test_<name>`, so a reference to a test *file* with no
    function name was never resolved at all -- if the file were renamed or deleted, nothing in
    Phase 6 would notice. The same regex also silently skipped any citation a markdown line-wrap
    had split across two lines, so an unresolvable citation could hide simply by being long.
    """
    # Half one: a bare file reference is discovered, and a non-existent one is reported.
    assert _BARE_TEST_FILE_PATTERN.findall("see tests/test_aa4_suite_offline.py for the sweep"), (
        "a bare tests/*.py reference was not discovered at all"
    )
    missing = _unresolvable_files([("synthetic", "tests/test_this_file_does_not_exist_x.py")])
    assert len(missing) == 1 and "file does not exist" in missing[0], (
        f"a bare reference to a non-existent test file was not reported: {missing}"
    )
    assert _unresolvable_files([("synthetic", "tests/test_d8_closure_records.py")]) == [], (
        "a bare reference to a file that does exist was wrongly reported"
    )

    # A reference that *does* carry a function name must be left to `_CITATION_PATTERN`, which
    # resolves it more strictly -- it must not be double-counted as a bare file reference.
    assert _BARE_TEST_FILE_PATTERN.findall(
        "tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted"
    ) == [], "a fully-qualified citation was misread as a bare file reference"

    # Half two: a citation split across a line wrap resolves after normalisation, and did not
    # before it.
    wrapped = (
        "confirmed by `tests/test_aa4_launcher_purity.py::\n"
        "test_launcher_import_closure_is_allowlisted`."
    )
    assert _CITATION_PATTERN.search(wrapped) is None, (
        "the control is misconstructed: the wrapped citation is already matched without "
        "normalisation and so proves nothing"
    )
    assert _CITATION_PATTERN.search(_normalised_for_citations(wrapped)) is not None, (
        "a citation split across a markdown line wrap is still unresolvable after normalisation"
    )


# ---- GATE-05: no one-run request artifact was produced, no grantee field populated --------------


def _all_keys(value: object) -> set[str]:
    """Every dict key at any depth of `value`, recursing through dicts and lists."""
    keys: set[str] = set()
    if isinstance(value, dict):
        for key, nested in value.items():
            keys.add(key)
            keys |= _all_keys(nested)
    elif isinstance(value, list):
        for item in value:
            keys |= _all_keys(item)
    return keys


# Matches a JSON object literal carrying a *populated* grantee value; deliberately does not match
# the null form (`"granted_to": null`), so the records may legitimately discuss the null grantee
# without tripping this gate.
_POPULATED_GRANTEE_PATTERN = re.compile(r'"(granted_to|granted_by)"\s*:\s*"[^"]+"')

# WR-07. The JSON-literal pattern above sees only one of the forms these records could carry.
# Measured: `_POPULATED_GRANTEE_PATTERN.search('| granted_to | Jane Doe |')` returns None. Both
# records are markdown with several tables, so a grantee named in a table cell, a definition list,
# or plain prose passed the gate untouched. The complementary control,
# `test_the_records_name_no_personal_identifier`, is hard-coded to exactly two needles -- it
# protects against re-naming *that specific* individual, not against naming a grantee at all.
# Together they did not enforce `docs/aa4-d8-corrected-readiness-declaration.md:176-180`'s "they
# must not be filled in".
#
# Matches the markdown/prose form: the field name, optional markdown emphasis or code fencing, then
# a `:` or `|` separator, then the value up to the end of the cell or line.
_MARKDOWN_GRANTEE_PATTERN = re.compile(
    r"granted_(?:to|by)[`*_\s]*[:|]\s*([^|\n]+)", re.IGNORECASE
)

# Values that state the grantee is *absent*, which is exactly what these records are required to
# say. Compared after stripping markdown emphasis, code fencing and trailing punctuation.
_ABSENT_GRANTEE_VALUES: frozenset[str] = frozenset(
    {"", "null", "none", "n/a", "na", "absent", "unset", "empty", "not filled in", "nowhere"}
)


def _grantee_offenders(text: str) -> list[str]:
    """Every populated-grantee form in `text`, JSON-literal and markdown/prose alike (WR-07).

    Returns `[]` when the only grantee references are the explicit-absence forms these records are
    required to carry.
    """
    offenders = [match.group(0) for match in _POPULATED_GRANTEE_PATTERN.finditer(text)]
    for raw in _MARKDOWN_GRANTEE_PATTERN.findall(text):
        value = raw.strip().strip("`*_ ").strip().rstrip(".,;").strip().lower()
        if value not in _ABSENT_GRANTEE_VALUES:
            offenders.append(raw.strip())
    return offenders


def test_no_one_run_request_artifact_was_produced() -> None:
    schema_names = {p.name for p in SCHEMAS_DIR.glob("aa4_one_run_authorization*")}
    assert schema_names == {
        "aa4_one_run_authorization.json",
        "aa4_one_run_authorization.schema.json",
    }, f"unexpected aa4_one_run_authorization* file set: {sorted(schema_names)}"

    # WR-03: the glob above is confined to SCHEMAS_DIR, so a request artifact under `docs/`, at the
    # repository root, or named `aa4_one_run_request*.json` escaped it. Swept repository-wide here
    # against an explicit allowlist.
    unexpected = _unexpected_one_run_paths()
    assert unexpected == [], (
        f"one-run-named path(s) exist outside the allowlist: {unexpected} -- if one of these is "
        "legitimate it must be added to _ONE_RUN_PATH_ALLOWLIST by a deliberate edit"
    )

    # WR-03: this gate also covers the Non-Goals bullet forbidding a request template, so that the
    # bullet's own claim is enforced here rather than only by an uncited neighbour.
    for record_path in (REVIEW_RECORD, READINESS_RECORD):
        assert not _contains_request_template(record_path.read_text(encoding="utf-8")), (
            f"{record_path.name} contains a fenced block shaped like an authorization request"
        )

    closure = json.loads(CLOSURE_RECORD.read_bytes().decode("utf-8-sig"))
    keys = _all_keys(closure)
    assert "granted_to" not in keys, "granted_to key found somewhere in the D8 closure record"
    assert "granted_by" not in keys, "granted_by key found somewhere in the D8 closure record"

    for record_path in (REVIEW_RECORD, READINESS_RECORD):
        text = record_path.read_text(encoding="utf-8")
        offenders = _grantee_offenders(text)
        assert offenders == [], (
            f"{record_path.name} names a populated grantee: {offenders}"
        )


def test_the_absence_sweep_catches_a_synthetic_offender() -> None:
    """The mandatory control, three parts mirroring the three assertions above."""
    synthetic_nested = {"outer": {"inner": {"granted_to": "someone"}}}
    assert "granted_to" in _all_keys(synthetic_nested), (
        "non-vacuity control failed: _all_keys did not find a nested granted_to key"
    )

    populated = '"granted_to": "someone"'
    null_form = '"granted_to": null'
    assert _POPULATED_GRANTEE_PATTERN.search(populated) is not None, (
        "non-vacuity control failed: the populated-grantee regex did not match a populated form"
    )
    assert _POPULATED_GRANTEE_PATTERN.search(null_form) is None, (
        "the populated-grantee regex must not match the null form"
    )

    real_names = {"aa4_one_run_authorization.json", "aa4_one_run_authorization.schema.json"}
    synthetic_names = real_names | {"aa4_one_run_authorization_002_request.json"}
    assert synthetic_names != real_names, (
        "non-vacuity control failed: a widened synthetic set compared equal to the real set"
    )

    # T-6-52: the arm above controls only the *first* assertion's set comparison. The
    # repository-wide sweep needs its own control, and it must call `_unexpected_one_run_paths`
    # rather than restate its logic -- previously this arm did the latter, so nothing in the tree
    # ever drove the glob and `assert unexpected == []` could not fail.
    #
    # Driving it with an empty allowlist must surface the very paths the real allowlist permits.
    # A broken glob, an over-broad `_SWEEP_SKIP_DIRS`, or a containment bug all show up here as an
    # empty result, which is exactly what the real assertion cannot distinguish from success.
    swept_with_no_allowlist = _unexpected_one_run_paths(allowlist=frozenset())
    assert swept_with_no_allowlist, (
        "non-vacuity control failed: sweeping with an empty allowlist found no one-run-named path "
        "at all, so the real assertion's empty result proves nothing about the sweep"
    )
    assert "schemas/aa4_one_run_authorization.json" in swept_with_no_allowlist, (
        "the sweep did not reach the committed authorization of record; its reach is narrower than "
        f"the gate claims (found: {swept_with_no_allowlist})"
    )
    # And every path it surfaces under the empty allowlist must be one the real allowlist permits --
    # otherwise the real assertion above would already be failing, and this control would be
    # masking it rather than proving it.
    assert set(swept_with_no_allowlist) <= set(_ONE_RUN_PATH_ALLOWLIST), (
        "the empty-allowlist sweep found paths the real allowlist does not permit: "
        f"{sorted(set(swept_with_no_allowlist) - set(_ONE_RUN_PATH_ALLOWLIST))}"
    )


def test_the_grantee_sweep_catches_the_markdown_and_prose_forms() -> None:
    """WR-07's control. The JSON-literal pattern alone returned None on every one of these.

    Measured pre-fix: `_POPULATED_GRANTEE_PATTERN.search('| granted_to | Jane Doe |')` is None.
    Both records are markdown carrying several tables, so a grantee named in a table cell, a
    definition list, or plain prose escaped the gate entirely.
    """
    offending_forms = (
        "| granted_to | Jane Doe |",
        "| granted_by | ops-team |",
        "granted_to: Jane Doe",
        "**granted_to:** Jane Doe",
        "`granted_to`: Jane Doe",
        "GRANTED_BY | Jane Doe",
    )
    for form in offending_forms:
        assert _POPULATED_GRANTEE_PATTERN.search(form) is None, (
            f"the control is misconstructed: {form!r} is already caught by the JSON-literal "
            "pattern and so proves nothing about the widening"
        )
        assert _grantee_offenders(form), f"a populated grantee escaped the sweep: {form!r}"

    # The absence forms these records are required to carry must never be reported.
    permitted_forms = (
        "| granted_to | null |",
        "| granted_to | `null` |",
        "| granted_by | none |",
        "granted_to: null",
        "`granted_to` and `granted_by` are an explicit `null` under the developer's D3-07 ruling.",
        "It creates no new file and populates `granted_to` or\n`granted_by` nowhere.",
        '"granted_to": null',
    )
    for form in permitted_forms:
        assert _grantee_offenders(form) == [], (
            f"an explicit-absence grantee form was wrongly reported as populated: {form!r}"
        )

    # The JSON-literal form must still be caught by the combined sweep.
    assert _grantee_offenders('"granted_to": "someone"'), (
        "the combined sweep lost the JSON-literal detection the narrower pattern provided"
    )


# The four literal phrases the readiness record must state for GATE-05's re-checkable prerequisite
# statuses: the two conflicting target-revision strings (§ Source Conflicts Recorded, Not
# Resolved), and the honest not-verifiable status for the secure-edit helper.
_REQUIRED_STATUS_PHRASES: tuple[str, ...] = (
    "7d3e12a2f7804041efd2840268f4d3d46f4266f9",
    "50cfb7b3f553dd6f22e79e23152ba1a4d3ae72e6",
    "not verifiable from this repository",
)


def _missing_status_phrases(text: str) -> list[str]:
    return [phrase for phrase in _REQUIRED_STATUS_PHRASES if phrase not in text]


def test_the_one_run_prerequisite_statuses_match_the_repository() -> None:
    text = READINESS_RECORD.read_text(encoding="utf-8")
    sections = _sections(READINESS_RECORD)
    heading = "## What A Subsequent One-Run Request Would Require"
    assert heading in sections, f"{READINESS_RECORD.name} is missing {heading!r}"
    pipe_lines = [line for line in sections[heading] if line.strip().startswith("|")]
    # The first pipe line is the table header, the second the `---` separator; everything after
    # that is a data row.
    data_rows = pipe_lines[2:]
    assert len(data_rows) >= 4, (
        f"{heading!r} carries only {len(data_rows)} data row(s) -- expected at least four"
    )

    # 1. A fresh attributable one-run authorization: none exists.
    auth = json.loads(
        (SCHEMAS_DIR / "aa4_one_run_authorization.json").read_bytes().decode("utf-8-sig")
    )
    assert auth["status"] == "expired"
    assert auth["consumed"] is False
    assert auth["granted_to"] is None
    assert auth["granted_by"] is None

    # 2. A distinct eligible release-reviewer identity: schema exists, no instance does.
    assert (SCHEMAS_DIR / "aa4_release_approver_authority.schema.json").is_file()
    assert not (SCHEMAS_DIR / "aa4_release_approver_authority.json").exists()

    # 3. The reconstructed exact AA4 target tuple: the committed binding exists, and both sides
    #    of the unresolved conflict are recorded in the readiness record's own text.
    assert (SCHEMAS_DIR / "aa4_ctrl039_target_binding.json").is_file()

    # 4 (plus the two revision strings from item 3): the honest, re-derivable status phrases.
    missing = _missing_status_phrases(text)
    assert missing == [], (
        f"{READINESS_RECORD.name} is missing required status phrase(s): {missing}"
    )


def test_the_prerequisite_check_fails_when_a_status_sentence_is_absent() -> None:
    """The control for the test above, driven against known-offending input first."""
    assert _missing_status_phrases("") == list(_REQUIRED_STATUS_PHRASES), (
        "non-vacuity control failed: an empty string did not report every required phrase missing"
    )
    real_text = READINESS_RECORD.read_text(encoding="utf-8")
    assert _missing_status_phrases(real_text) == []


# WR-03: any fence language, not just an absent or `json` info string. Measured pre-fix, a `jsonc`
# fence and a `yaml` fence were both invisible to the extractor.
_FENCED_BLOCK_PATTERN = re.compile(r"```[A-Za-z0-9_+.-]*\n(.*?)```", re.DOTALL)

# WR-03: the shape of a request payload, keyed on a *set* of request-shaped keys rather than
# `authorization_id` alone. The Non-Goals bullet this gates explicitly names "no blank
# authorization form", and the blank form
# `{"request_kind": "ONE_RUN_REQUEST", "granted_to": null, "window_start_utc": ""}` carries no
# `authorization_id` at all -- measured pre-fix as not flagged, though it is exactly the artifact
# the bullet forbids.
_REQUEST_SHAPED_KEYS: frozenset[str] = frozenset(
    {
        "authorization_id",
        "granted_to",
        "granted_by",
        "window_start_utc",
        "window_end_utc",
        "request_kind",
        "record_kind",
    }
)


def _contains_request_template(text: str) -> bool:
    """Whether any fenced code block in `text` parses as a JSON object carrying at least one
    request-shaped key -- the shape of an actual request payload, not a discussion of one.

    Neither record carries a JSON fence today, so this widening flags nothing currently committed;
    it closes the forms a future edit could add.
    """
    for block in _FENCED_BLOCK_PATTERN.findall(text):
        try:
            parsed = json.loads(block)
        except json.JSONDecodeError:
            continue
        if isinstance(parsed, dict) and (set(parsed) & _REQUEST_SHAPED_KEYS):
            return True
    return False


# WR-03: the `aa4_one_run_authorization*` glob was confined to `SCHEMAS_DIR`, so a request artifact
# under `docs/`, at the repository root, or named `aa4_one_run_request*.json` escaped it entirely.
# The sweep is now repository-wide against an explicit allowlist.
_ONE_RUN_PATH_ALLOWLIST: frozenset[str] = frozenset(
    {
        "schemas/aa4_one_run_authorization.json",
        "schemas/aa4_one_run_authorization.schema.json",
        "tests/test_aa4_one_run_authorization_artifact.py",
    }
)

# Directories with no governance content, skipped so the sweep stays fast and does not report a
# dependency's own files. Measured at 0.66s across this working tree.
_SWEEP_SKIP_DIRS: frozenset[str] = frozenset(
    {".git", ".venv", "node_modules", "__pycache__", ".vs", ".pytest_cache", ".mypy_cache"}
)

# Pytest basetemp trees, matched by PREFIX rather than by exact name. `pyproject.toml` pins
# `--basetemp=.pytest-temp`, but sessions in this tree have also left suffixed variants behind
# (`.pytest-temp-verify4`), so an exact-name entry would close only half the hole.
#
# Why this matters here specifically: other gates build synthetic *decoy* fixtures named exactly
# like the artifacts this sweep hunts -- `.pytest-temp/<test>/decoy/schemas/
# aa4_one_run_authorization.json` -- and a leftover tree makes them look like real, unallowlisted
# governance content sitting in the repository. Measured twice on 2026-09-09, under both directory
# names: each time this file went red over paths that exist only inside a temp directory and are
# not repository content at all. Enforced by
# `test_the_one_run_sweep_ignores_pytest_basetemp_trees`.
_SWEEP_SKIP_DIR_PREFIXES: tuple[str, ...] = (".pytest-temp",)


def _is_repository_content(path: Path) -> bool:
    """`True` when `path` is repository content this sweep should report on.

    One predicate, two call sites. Both previously restated the `_SWEEP_SKIP_DIRS` membership test
    inline -- the real assertion in `_unexpected_one_run_paths` and its own non-vacuity control in
    `test_the_repository_wide_one_run_sweep_is_non_vacuous`. Two hand-maintained copies of one rule
    is the drift shape this repository has been bitten by before, and a divergence *here* would be
    particularly quiet: the assertion and the control that proves it non-vacuous would disagree
    about what "the repository" means, while both stayed green.
    """
    parts = path.parts
    for index, part in enumerate(parts):
        if part in _SWEEP_SKIP_DIRS:
            return False
        # Prefix matching is applied to DIRECTORY components only -- never to the final
        # component. A file whose own name merely begins with ".pytest-temp" is ordinary
        # repository content, and skipping it would be an over-broad exclusion of exactly the
        # kind `_unexpected_one_run_paths` warns about. Caught by
        # `test_the_one_run_sweep_ignores_pytest_basetemp_trees`, which failed on this line
        # when the rule was first written against every part.
        if index < len(parts) - 1 and part.startswith(_SWEEP_SKIP_DIR_PREFIXES):
            return False
    return True


def _unexpected_one_run_paths(allowlist: frozenset[str] | None = None) -> list[str]:
    """Every `*one_run*` path in the repository that is not on `allowlist`.

    T-6-52: the allowlist is a parameter defaulting to `_ONE_RUN_PATH_ALLOWLIST` rather than a
    hard-wired global read, so the non-vacuity control can drive **this function** with a narrowed
    allowlist instead of restating its set arithmetic elsewhere. Before that change the only caller
    was the real assertion itself, and the control compared two literal sets it built inline -- so
    `assert unexpected == []` was a negative nothing in the tree could fire: an exclusion bug, a
    broken glob, or a `_SWEEP_SKIP_DIRS` entry that swallowed the repository would all have left it
    green. The default preserves every existing call site's behaviour exactly.
    """
    permitted = _ONE_RUN_PATH_ALLOWLIST if allowlist is None else allowlist
    found: list[str] = []
    for path in REPO_ROOT.rglob("*one_run*"):
        if not _is_repository_content(path):
            continue
        relative = path.relative_to(REPO_ROOT).as_posix()
        if relative not in permitted:
            found.append(relative)
    return sorted(found)


def test_neither_record_contains_a_request_template() -> None:
    for record_path in (REVIEW_RECORD, READINESS_RECORD):
        text = record_path.read_text(encoding="utf-8")
        assert not _contains_request_template(text), (
            f"{record_path.name} contains a fenced JSON block shaped like an authorization request"
        )

    # Non-vacuity, mandatory: a broken extractor that finds nothing must not make the assertions
    # above pass by default.
    synthetic = '```json\n{"authorization_id": "AA4-BLUTO-ONE-RUN-003"}\n```'
    assert _contains_request_template(synthetic) is True, (
        "non-vacuity control failed: the extractor did not flag a synthetic request-shaped block"
    )


def test_the_request_template_extractor_catches_the_non_json_fenced_forms() -> None:
    """WR-03's control. Every form below was measured escaping the pre-fix extractor, which
    accepted only an absent or `json` info string and keyed on `authorization_id` alone.

    The blank-form case is the one the Non-Goals bullet explicitly names ("no blank authorization
    form"): it carries no `authorization_id` at all, so keying on that single field could not see
    the very artifact the bullet forbids.
    """
    blank_form = (
        '```json\n{"request_kind": "ONE_RUN_REQUEST", "granted_to": null, '
        '"window_start_utc": ""}\n```'
    )
    jsonc_fence = '```jsonc\n{"authorization_id": "AA4-BLUTO-ONE-RUN-003"}\n```'
    json5_fence = '```json5\n{"granted_by": "someone"}\n```'
    uppercase_fence = '```JSON\n{"authorization_id": "AA4-BLUTO-ONE-RUN-003"}\n```'

    for form in (blank_form, jsonc_fence, json5_fence, uppercase_fence):
        assert _contains_request_template(form) is True, (
            f"a request-shaped fenced block escaped the extractor: {form!r}"
        )

    # Fences that are not request payloads must stay unflagged, or the gate would fire on every
    # record that quotes a command or a fragment of unrelated JSON.
    benign = (
        "```\n./.venv/Scripts/python.exe -m pytest -q\n```",
        '```json\n{"record_kind_unrelated": "something"}\n```',
        '```json\n["not", "an", "object"]\n```',
        "```text\nnot json at all\n```",
    )
    for form in benign:
        assert _contains_request_template(form) is False, (
            f"a benign fenced block was wrongly flagged as a request template: {form!r}"
        )


def test_the_one_run_sweep_ignores_pytest_basetemp_trees() -> None:
    """The sweep must not report decoy fixtures left inside a pytest basetemp tree.

    Other gates in this suite build synthetic `aa4_one_run_authorization.json` decoys under
    `tmp_path`. `pyproject.toml` pins `--basetemp=.pytest-temp` *inside the repository*, so once a
    run leaves residue behind, `REPO_ROOT.rglob("*one_run*")` walks straight into it and reports
    another test's fixtures as unallowlisted governance artifacts. That happened twice on
    2026-09-09 -- under `.pytest-temp-verify4/` and then under `.pytest-temp/` itself -- and both
    times the failure was pure noise: nothing was wrong with the repository.

    Every assertion below drives `_is_repository_content` on synthetic *paths*. Nothing is written
    into the working tree, which is protected (T-1-11) and carries unrelated Wave 2D work.
    """
    # The exact two shapes observed in this tree, including the nested decoy that caused the
    # second failure.
    for leftover in (
        REPO_ROOT / ".pytest-temp" / "test_ambient_git_dir_cannot_re1" / "decoy" / "schemas"
        / "aa4_one_run_authorization.json",
        REPO_ROOT / ".pytest-temp-verify4" / "test_x0" / "aa4_one_run_authorization.json",
    ):
        assert not _is_repository_content(leftover), (
            f"{leftover} sits inside a pytest basetemp tree and must not be swept -- it is another "
            "test's fixture, not repository content"
        )

    # Non-vacuity, and the direction that matters most: the prefix rule must not swallow real
    # content. A skip broad enough to hide the allowlist would make the sweep pass by finding
    # nothing -- the exact fail-open `_unexpected_one_run_paths`'s own docstring warns about.
    for allowed in _ONE_RUN_PATH_ALLOWLIST:
        assert _is_repository_content(REPO_ROOT / allowed), (
            f"the skip rule excluded {allowed!r}, which is real repository content -- the sweep is "
            "now blind to the paths it exists to police"
        )

    # The prefix is deliberately broad, so pin that it is anchored at a path *component*: a file
    # whose own name merely starts with the prefix is still repository content.
    assert _is_repository_content(REPO_ROOT / "docs" / ".pytest-temp-notes.md"), (
        "the prefix rule matched a file name rather than a directory component"
    )

    # And the predicate must still be capable of returning False for a genuinely unexpected path,
    # or the two assertions above prove nothing about the live sweep.
    assert _is_repository_content(REPO_ROOT / "docs" / "aa4_one_run_request.json"), (
        "an ordinary unallowlisted path must remain swept so the real assertion can report it"
    )
    assert not _is_repository_content(REPO_ROOT / ".git" / "aa4_one_run_authorization.json"), (
        "non-vacuity control failed: _SWEEP_SKIP_DIRS membership no longer excludes anything"
    )


def test_the_repository_wide_one_run_sweep_is_non_vacuous() -> None:
    """WR-03's control for the widened absence sweep. The allowlist must name real files, or the
    sweep would be comparing against a set of paths that no longer exist and reporting nothing.
    """
    for allowed in _ONE_RUN_PATH_ALLOWLIST:
        assert (REPO_ROOT / allowed).is_file(), (
            f"_ONE_RUN_PATH_ALLOWLIST names {allowed!r}, which does not exist -- the sweep is "
            "allowlisting a path that is gone"
        )

    # The sweep must actually find the allowlisted files, or it is scanning nothing.
    found = {
        path.relative_to(REPO_ROOT).as_posix()
        for path in REPO_ROOT.rglob("*one_run*")
        if _is_repository_content(path)
    }
    assert _ONE_RUN_PATH_ALLOWLIST <= found, (
        f"the repository-wide sweep did not find every allowlisted path -- found {sorted(found)}"
    )

    # And a path outside the allowlist would be reported: proved against a synthetic name rather
    # than by writing a file into this protected working tree.
    assert "docs/aa4_one_run_request.json" not in _ONE_RUN_PATH_ALLOWLIST, (
        "non-vacuity control failed: a request-shaped path is on the allowlist"
    )
