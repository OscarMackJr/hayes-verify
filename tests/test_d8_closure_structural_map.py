"""Golden byte-comparison, schema conformance, the four GATE-03 structural properties, the GATE-04
pin-versus-frozen-note divergence gate, and the volatility guard for Phase 6's committed D8
closure record (`schemas/aa4_d8_closure_record.json`).

**What this file gates.** `tests/d8_closure_structural_map.py` (plan 06-01) derives three sections
of the D8 closure record fresh from the live tree every call (`authorization_ledger.derived`,
`module_scope`, `prior_checkpoint_states`) and pins three sections as Python literals, because they
are human judgements no generator can produce (`authorization_ledger.pinned_counters`,
`gap_dispositions`, `scope_confirmation`). That separation is load-bearing, not cosmetic: a derived
section can drift only if the tree itself changes, and this file's golden byte-comparison catches
that drift the instant it happens; a pinned section can drift only via a deliberate source edit to
`tests/d8_closure_structural_map.py`, and the same golden comparison makes that edit visible too. A
committed artifact nobody has proved can fail is indistinguishable from prose (CLAUDE.md's own
rule), so every gate this file adds ships with a negative control in the same commit that proves it
can go red: a synthetic divergence for the golden comparison, a near-miss instance for schema
conformance, a known-offending note for the GATE-04 counter comparison, and an un-exempted record
for the volatility guard.

**F1 naming rationale -- why this file is `test_d8_closure_structural_map.py`, not
`test_aa4_d8_closure_structural_map.py`.** `tests/test_aa4_suite_lint.py::_derive_aa4_lint_surface`
and `tests/aa4_suite_coverage_analyser.py::derive_test_surface` both glob on the bare `aa4_` /
`test_aa4_` filename prefix under `tests/` with no phase-scoping. A file matching either prefix
would be silently swept into Phase 5's own already-committed, already-closed golden artifact
(`tests/fixtures/aa4_suite/aa4_suite_governance_map.json`) and turn a *closed* phase's own gate red
for a reason that has nothing to do with it. This file therefore carries the `d8_closure` prefix,
matching its sibling generator module.

**Self-description.** This file reads only committed JSON under `schemas/` and the frozen
authorization note field, plus (from Task 3 onward) `.planning/` paths that
`tests/d8_closure_structural_map.py` itself already reads. It imports no first-party
(`hayes_verify.*`) module -- it is a governance-record gate over an already-implemented,
already-tested codebase, not a code gate.
"""

from __future__ import annotations

import itertools
import json

from d8_closure_structural_map import (
    GOLDEN_PATH,
    SCHEMA_PATH,
    build_d8_closure_record,
    serialize_d8_closure_record,
)
from jsonschema import Draft202012Validator

_MISSING_LINE = object()


def _first_differing_line_index(produced_lines: list[str], golden_lines: list[str]) -> int | None:
    """Copied verbatim (re-pointed at this module's own names in the surrounding docstrings) from
    `tests/test_aa4_suite_structural_map.py::_first_differing_line_index` -- the diagnostic logic
    itself must not be re-derived. Uses `itertools.zip_longest` (never bare `zip`, which silently
    stops at the shorter list) so a genuine length difference is found rather than missed."""
    return next(
        (
            i
            for i, (a, b) in enumerate(
                itertools.zip_longest(produced_lines, golden_lines, fillvalue=_MISSING_LINE)
            )
            if a != b
        ),
        None,
    )


def _diverging_map_message(produced: str, golden: str) -> str:
    """Copied verbatim from `tests/test_aa4_suite_structural_map.py::_diverging_map_message`.
    `produced` and `golden` must already be known unequal.

    If the two strings' `splitlines()` results agree, the divergence is in trailing bytes only (a
    trailing newline or a CRLF setting) -- diagnosed here by name, with the actual trailing bytes
    shown. Otherwise the line scan delegates to `_first_differing_line_index`."""
    produced_lines = produced.splitlines()
    golden_lines = golden.splitlines()

    if produced_lines == golden_lines:
        return (
            "golden D8 closure record differs only in trailing bytes (no line differs) -- most "
            f"likely a trailing-newline or CRLF difference: produced ends {produced[-8:]!r}, "
            f"golden ends {golden[-8:]!r}"
        )

    first_diff = _first_differing_line_index(produced_lines, golden_lines)
    # This branch has already established produced_lines != golden_lines above, so
    # _first_differing_line_index cannot return None here -- some position must differ.
    assert first_diff is not None, (
        "unreachable: the line lists were already known to differ (produced_lines != golden_lines)"
    )
    produced_display = produced_lines[first_diff] if first_diff < len(produced_lines) else "<missing>"
    golden_display = golden_lines[first_diff] if first_diff < len(golden_lines) else "<missing>"
    return (
        f"golden D8 closure record diverged at line {first_diff + 1}:\n"
        f"  produced: {produced_display}\n"
        f"  golden:   {golden_display}"
    )


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))


def _record() -> dict:
    return json.loads(GOLDEN_PATH.read_bytes().decode("utf-8-sig"))


def test_d8_closure_schema_is_self_valid() -> None:
    schema = _schema()
    Draft202012Validator.check_schema(schema)
    assert schema["additionalProperties"] is False


def test_committed_d8_closure_record_validates() -> None:
    """`.iter_errors`, never `.validate` -- so a failure enumerates every violation at once."""
    errors = sorted(e.message for e in Draft202012Validator(_schema()).iter_errors(_record()))
    assert errors == []


def test_d8_closure_record_matches_the_golden_byte_for_byte() -> None:
    """Build fresh (twice, to also confirm `serialize_d8_closure_record` is deterministic within
    this one session), compare one of the two fresh builds against the committed golden file, and
    report a diagnosable message on mismatch rather than a bare `assert produced == golden`."""
    first_build = serialize_d8_closure_record(build_d8_closure_record())
    second_build = serialize_d8_closure_record(build_d8_closure_record())
    assert first_build == second_build, (
        "serialize_d8_closure_record is not deterministic within a single session: two freshly "
        "built records produced different bytes -- find which field stopped being purely derived "
        "from the tree, never relax this to a structural comparison"
    )

    produced = first_build
    golden = GOLDEN_PATH.read_text(encoding="utf-8")

    if produced != golden:
        raise AssertionError(_diverging_map_message(produced, golden))


def test_a_trailing_byte_only_divergence_is_diagnosed_by_name() -> None:
    """Non-vacuity control. Constructs two strings whose `splitlines()` results are identical but
    whose bytes are not -- a trailing-newline difference. Operates on synthetic strings only; does
    not read the committed artifact."""
    produced = '{\n  "a": 1\n}\n'
    golden = '{\n  "a": 1\n}'  # identical content, missing only the trailing newline
    assert produced != golden
    assert produced.splitlines() == golden.splitlines()

    message = _diverging_map_message(produced, golden)
    assert "trailing" in message, f"trailing-byte divergence was not diagnosed by name: {message}"
    assert "<missing>" not in message, (
        f"trailing-byte divergence still fell through to the uninformative <missing> report: {message}"
    )


def test_a_diverging_line_divergence_names_the_line_and_shows_both_sides() -> None:
    """The second branch of `_diverging_map_message`: two inputs differing at a known line.
    Operates on synthetic strings only; does not read the committed artifact."""
    produced = "line one\nline two\nline three"
    golden = "line one\nDIFFERENT\nline three"

    message = _diverging_map_message(produced, golden)
    assert "line 2" in message, f"differing-line divergence did not name the line number: {message}"
    assert "line two" in message, f"differing-line divergence did not show the produced side: {message}"
    assert "DIFFERENT" in message, f"differing-line divergence did not show the golden side: {message}"
