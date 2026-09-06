"""Phase 9's own governance surface: interpreter binding, prior-gate non-widening, name-marker
clearance, and the CPP3 approver-identifier sweep.

**Why this file exists.** No shipped gate's glob reaches a `portfolio_*` or `test_portfolio_*`
stem: `tests/test_aa4_suite_offline.py` and its Phase-5 siblings scope to `aa4_`/`test_aa4_`;
`tests/test_stream_phase_governance.py` scopes to `stream_`/`test_stream_`
(`tests/test_stream_phase_governance.py:1-10` states this convention explicitly for Phase 7). Phase
9's own file names are fixed to the `portfolio_` stem (09-PATTERNS.md), so none of those sweeps
confines this phase at all -- no existing gate reaches it. Copying the sweep *mechanism* and
scoping it to Phase 9's own surface, rather than widening a closed prior phase's gate, is this
repository's standing convention (06-CONTEXT.md); this file is that copy, written first rather
than last -- Phase 8 had to write its own interpreter-binding gate late, after a security audit
found seven threat rows across seven plans naming a gate that had never been scoped to that phase.
The invariant held anyway, which is exactly why it was worth writing (`CLAUDE.md`'s rule that a
`mitigate` row must name the check that enforces it).

**Interpreter scanner: imported, never copied.** `Invocation`, `_python_invocations` and
`_bare_python_invocations` are imported from `test_d8_closure_interpreter_binding` by a single
`from ... import ...` statement. A copied scanner forks the gate the moment either file's regex or
binding logic changes independently of the other -- the same discipline
`tests/test_stream_phase_governance.py` already follows for its own Phase 7 and Phase 8
interpreter-binding blocks. `PHASE_DIR`, `PLAN_GLOB` and `EXPECTED_PLAN_COUNT` inside that module
are scoped to Phase 6's own seven plans and are not touched; this file declares its own scoping
constants below, following `_phase_eight_plan_files`'s exact shape.

**The corrected D9-12 analog.** `09-CONTEXT.md` Section Canonical References names
`tests/aa4_suite_coverage_analyser.py` as "the `PORT_`-scoped reason-code coverage gate". That is a
factual error, corrected by `09-RESEARCH.md` Section Common Pitfalls Pitfall 1 and independently
re-verified by `09-PATTERNS.md`: `aa4_suite_coverage_analyser.py`'s `MODULE_REASON_PREFIXES` has
exactly four entries (`LAUNCH_`, `RUNTIME_`, `EVIDENCE_`, `ORCH_`) and no `PORT_` entry at all --
it is architecturally the wrong file, purpose-built for the four v1.0 AA4 modules, and this file
must never widen it. The real `PORT_`-scoped gate is
`tests/test_stream_phase_governance.py`'s `_declared_port_codes` / `_phase_test_surface` pair,
re-imported read-only below to re-confirm it is unwidened by this phase (T-9-h). Both facts are
pinned here by measured equality rather than left as prose, so a future widening of either file
turns this gate red instead of resting on a citation nobody re-checks.

**T-9-i / T-9-n (added by Task 2 of this plan).** Name-marker clearance against the D5-16 collision
surface, and the CPP3 approver-identifier sweep scoped to Phase 9's own derived file surface -- see
the second half of this file for both.

**D9-05 / D9-03 / D9-02 (added by plan 09-03).** The absence and positive legs of the no-portfolio-
verdict prohibition, the structural no-portfolio-level-row-or-column gate, and the derivational
anti-fusion AST gate -- ROADMAP criterion 1 made executable. See the third section of this file,
below Task 2. The verdict-token detector there follows the identical assembled-fragment shape this
file already uses for the CPP3 approver-identifier token above, per D9-08.
"""

from __future__ import annotations

import ast
import copy
import json
from pathlib import Path

import pytest
from aa4_suite_coverage_analyser import MODULE_REASON_PREFIXES
from test_aa4_suite_lint import _PRIOR_PHASE_NAME_MARKERS
from test_d8_closure_interpreter_binding import (
    Invocation,
    _bare_python_invocations,
    _python_invocations,
)
from test_stream_phase_governance import _declared_port_codes, _phase_test_surface

from hayes_verify import stream_adapter_aa4, stream_adapter_cpp3, stream_adapter_ruby
from hayes_verify.portfolio_coverage_matrix import (
    CELL_KEYS,
    IDENTITY_LABELS,
    MATRIX_KIND,
    MATRIX_SCHEMA_VERSION,
    MODULE_NAME_BY_STREAM,
    PRESENCE_STATES,
    READ_STATES,
    STREAM_IDS,
    build_coverage_matrix,
)
from hayes_verify.stream_portfolio_reader import read_all_streams

REPO_ROOT = Path(__file__).resolve().parents[1]

_PHASE_NINE_DIR = (
    REPO_ROOT / ".planning" / "phases" / "09-coverage-matrix-portfolio-certification-gate"
)
_PHASE_NINE_PLAN_GLOB = "09-*-PLAN.md"
_PHASE_NINE_EXPECTED_PLAN_COUNT = 7


def _phase_nine_plan_files(phase_dir: Path = _PHASE_NINE_DIR) -> tuple[Path, ...]:
    """The phase's own seven plan documents, or fail loudly rather than scan a short or empty set.

    Mirrors `_phase_eight_plan_files`'s exact discipline
    (`tests/test_stream_phase_governance.py:565-585`): a scan over zero or a shrunken input set is
    indistinguishable, at the final assertion, from a scan over a genuinely clean set, so the input
    set is checked here, before anything is scanned. `phase_dir` defaults to Phase 9's own real
    directory but is overridable -- what
    `test_the_phase_nine_plan_set_derivation_is_not_vacuous` below drives against a `tmp_path`.
    """
    plans = tuple(sorted(phase_dir.glob(_PHASE_NINE_PLAN_GLOB)))
    if len(plans) != _PHASE_NINE_EXPECTED_PLAN_COUNT:
        raise AssertionError(
            f"expected exactly {_PHASE_NINE_EXPECTED_PLAN_COUNT} {_PHASE_NINE_PLAN_GLOB} "
            f"documents under {phase_dir}, found {len(plans)}: "
            f"{[plan.name for plan in plans]} -- a scan over a missing or shrunken input set "
            "passes vacuously and proves nothing"
        )
    empty = [plan.name for plan in plans if not plan.read_text(encoding="utf-8").strip()]
    if empty:
        raise AssertionError(
            f"these plan documents are empty and would contribute nothing to the scan: {empty}"
        )
    return plans


def _phase_nine_python_invocations() -> list[Invocation]:
    """Every `python`-as-a-command occurrence across the phase's own seven plan documents."""
    return _python_invocations(_phase_nine_plan_files())


# ---- Task 1: interpreter binding and prior-gate non-widening -----------------------------------


def test_no_phase_nine_plan_invokes_a_bare_python() -> None:
    """T-9-l's enforcing check. No `09-*-PLAN.md` instructs a reader to run an unbound
    interpreter -- the T-1-28 sibling-worktree shadowing hazard
    `test_d8_closure_interpreter_binding.py`'s own module docstring documents in full."""
    invocations = _phase_nine_python_invocations()

    bound = [invocation for invocation in invocations if invocation.bound]
    assert bound, (
        "the scan found no bound `./.venv/Scripts/python` invocation in any of the seven "
        "Phase 9 plans -- the scanner reached nothing, so the offender assertion below would "
        "pass vacuously"
    )

    offenders = _bare_python_invocations(_phase_nine_plan_files())
    assert not offenders, "bare `python` invocation(s) found:\n" + "\n".join(
        f"  {offender.located()}" for offender in offenders
    )


def test_every_phase_nine_plan_is_reached_by_the_interpreter_scanner() -> None:
    """Per-file coverage: every one of the seven plans yields at least one bound invocation. A
    global count floor is satisfied by a scanner that reads one plan deeply and the other six not
    at all; per-file coverage is what makes the gate's silence meaningful."""
    plans = _phase_nine_plan_files()
    invocations = _phase_nine_python_invocations()

    per_plan = {
        plan.name: sum(1 for i in invocations if i.path == plan and i.bound) for plan in plans
    }
    unreached = sorted(name for name, count in per_plan.items() if count == 0)
    assert not unreached, (
        f"no bound interpreter invocation was found in {unreached} -- either the plan carries no "
        f"command at all or the scanner is not reading it. Per-plan counts: {per_plan}"
    )


def test_the_phase_nine_plan_set_derivation_is_not_vacuous(tmp_path: Path) -> None:
    """The mandatory non-vacuity control for `_phase_nine_plan_files`'s own input-set guard.

    Drives the real function against a `tmp_path` directory holding zero plans, then two, and
    asserts it raises `AssertionError` in both cases -- a scan over a missing or shrunken input
    set must never pass silently (CLAUDE.md's threat-model rule). This is the only test in this
    phase's own governance surface that uses `tmp_path`; `pyproject.toml` pins a fixed
    `--basetemp`, so there is no intra-session contention with any other test in this file.
    """
    with pytest.raises(AssertionError) as empty_case:
        _phase_nine_plan_files(tmp_path)
    assert "found 0" in str(empty_case.value)

    for name in ("09-01-PLAN.md", "09-02-PLAN.md"):
        tmp_path.joinpath(name).write_text(
            "Run `./.venv/Scripts/python.exe -m pytest -q`.\n", encoding="utf-8"
        )
    with pytest.raises(AssertionError) as short_case:
        _phase_nine_plan_files(tmp_path)
    assert "found 2" in str(short_case.value)


def test_the_shipped_port_gate_is_not_widened_by_phase_nine() -> None:
    """T-9-h's enforcing check, first leg. Re-confirms, from Phase 9's own file, that
    `tests/test_stream_phase_governance.py`'s `PORT_` gate still declares exactly 28 codes, and
    that its own phase-test-surface glob (`tests/test_stream_*.py`) reaches no `test_portfolio_*`
    file -- so Phase 9's own governance surface is proven to lie outside that glob rather than
    merely assumed to."""
    declared = _declared_port_codes()
    assert len(declared) == 28, (
        f"the shipped PORT_ gate's declared code count drifted from 28: {sorted(declared)}"
    )

    surface = _phase_test_surface()
    assert surface, "the shipped PORT_ gate's own phase test surface derivation is vacuous"
    portfolio_named = [path.name for path in surface if path.name.startswith("test_portfolio_")]
    assert portfolio_named == [], (
        f"the shipped PORT_ gate's glob unexpectedly reached Phase 9 file(s): {portfolio_named} "
        "-- Phase 9's own governance surface must lie outside tests/test_stream_*.py"
    )


def test_the_suite_coverage_analyser_carries_no_port_prefix() -> None:
    """T-9-h's enforcing check, second leg -- the executable form of 09-CONTEXT.md's corrected
    reference. Pins `aa4_suite_coverage_analyser.MODULE_REASON_PREFIXES` to its exact four-entry
    mapping by measured equality. If a future agent widens that analyser to reach a `PORT_` or
    other Phase 9 code, this turns red."""
    assert MODULE_REASON_PREFIXES == {
        "aa4_github_app_launcher": "LAUNCH_",
        "aa4_live_runtime": "RUNTIME_",
        "aa4_real_evidence": "EVIDENCE_",
        "aa4_run_orchestration": "ORCH_",
    }, sorted(MODULE_REASON_PREFIXES.items())


# ---- Task 2: name-marker clearance (T-9-i) and the CPP3 approver-identifier sweep (T-9-n) -------
#
# `_PRIOR_PHASE_NAME_MARKERS` is imported from `test_aa4_suite_lint`, never retyped -- a retyped
# list forks from the source of truth the moment either file's own marker set changes. The two
# fixture-directory prefixes below are literal strings, matching how every prior sweep in this
# repository names them (`tests/aa4_suite_structural_map.py`, `tests/test_aa4_run_orchestration_
# purity.py`); no shared constant for them exists anywhere in the tree to import instead.
#
# Both gates below share `_phase_nine_file_surface()`, derived from the tree by four globs rather
# than a hand-written enumeration, so a file added by a later wave of this phase is covered
# automatically and a file can never be covered by one gate and missed by the other.

_FIXTURE_DIR_PREFIXES: tuple[str, ...] = (
    "tests/fixtures/aa4_run_orchestration/",
    "tests/fixtures/aa4_runs/",
)

# T-9-n's fragments. Copied from T-7-18's assembled-fragment technique
# (`tests/test_stream_phase_governance.py::_assemble_approver_domain_token`), with an
# independently-chosen fragment split -- not the same three-way split Phase 7's own file uses --
# so neither file's source carries a contiguous match for the identifier's domain, and this file's
# own copy is not a byte-for-byte restatement of Phase 7's fragment boundaries either.
_PHASE_NINE_APPROVER_DOMAIN_FRAGMENTS: tuple[str, ...] = ("t", "wgglob", "al.com")


def _phase_nine_file_surface() -> tuple[str, ...]:
    """Phase 9's own file surface, as repo-relative POSIX path strings, derived from the tree by
    four globs: the two `portfolio_`-stem source-tree globs this phase's file names are fixed to
    (09-PATTERNS.md), the phase's own `test_portfolio_*.py` glob, and every file under the phase's
    own planning directory. Waves 2-7 of this phase are covered automatically without this
    function being edited again."""
    discovered: set[str] = set()

    def _add(paths: object) -> None:
        for path in paths:  # type: ignore[attr-defined]
            if path.is_file():
                discovered.add(path.resolve().relative_to(REPO_ROOT).as_posix())

    _add(REPO_ROOT.joinpath("src", "hayes_verify").glob("portfolio_*.py"))
    _add(REPO_ROOT.joinpath("schemas").glob("portfolio_*.json"))
    _add(REPO_ROOT.joinpath("tests").glob("test_portfolio_*.py"))
    if _PHASE_NINE_DIR.is_dir():
        _add(_PHASE_NINE_DIR.rglob("*"))

    assert discovered, "phase nine file surface derivation found nothing -- vacuous derivation"
    return tuple(sorted(discovered))


def _assemble_phase_nine_domain_token() -> str:
    """Join the domain fragments at call time -- the identifier's domain never appears as a
    contiguous literal anywhere in this module's own source."""
    return "".join(_PHASE_NINE_APPROVER_DOMAIN_FRAGMENTS)


def test_no_phase_nine_file_name_collides_with_a_prior_phase_marker() -> None:
    """T-9-i's enforcing check. No Phase 9 file name contains any of the eleven D5-16 prior-phase
    name markers, and no Phase 9 file falls under either D5-16 fixture-directory prefix."""
    assert len(_PRIOR_PHASE_NAME_MARKERS) == 11, (
        f"the imported marker set drifted from 11: {sorted(_PRIOR_PHASE_NAME_MARKERS)}"
    )

    surface = _phase_nine_file_surface()

    marker_offenders = {
        entry: [marker for marker in _PRIOR_PHASE_NAME_MARKERS if marker in Path(entry).name]
        for entry in surface
        if any(marker in Path(entry).name for marker in _PRIOR_PHASE_NAME_MARKERS)
    }
    assert marker_offenders == {}, (
        f"Phase 9 file name(s) collide with a D5-16 prior-phase name marker: {marker_offenders}"
    )

    fixture_offenders = [
        entry
        for entry in surface
        if any(entry.startswith(prefix) for prefix in _FIXTURE_DIR_PREFIXES)
    ]
    assert fixture_offenders == [], (
        f"Phase 9 file(s) fall under a D5-16 fixture-directory prefix: {fixture_offenders}"
    )


def test_the_name_marker_detector_fires_on_a_synthetic_colliding_name() -> None:
    """Mandatory non-vacuity control (CLAUDE.md's threat-model rule): drives the same
    substring-collision predicate against a synthetic path name built here, in the test body, from
    one of the eleven real markers -- proving the detector can actually fire -- before it is
    trusted to assert an absence over Phase 9's real file surface."""
    marker = _PRIOR_PHASE_NAME_MARKERS[0]
    synthetic_name = f"portfolio_{marker}_synthetic.py"

    firing_markers = [m for m in _PRIOR_PHASE_NAME_MARKERS if m in synthetic_name]
    assert firing_markers == [marker], (
        f"the synthetic colliding name did not fire the detector as expected: {firing_markers}"
    )


def test_the_phase_nine_domain_token_detector_can_actually_fire() -> None:
    """Mandatory non-vacuity control (CLAUDE.md's threat-model rule): drives the assembled-token
    detector against a synthetic string built here, in the test body -- never against a real
    document -- proving the detector can fire before it is trusted to assert an absence."""
    token = _assemble_phase_nine_domain_token()
    synthetic_offender_text = f"the reviewer's contact address ends with {token}, synthetically"
    assert token in synthetic_offender_text


def test_no_phase_nine_file_carries_the_cpp3_approver_identifier() -> None:
    """T-9-n's enforcing check. Copied, not added to, Phase 7/8's `_STREAM_PHASE_DOC_DIRS`
    (`tests/test_stream_phase_governance.py`) -- that gate is closed and verified, and
    06-CONTEXT.md's convention is to copy and scope, never widen. Sweeps
    `_phase_nine_file_surface()` case-insensitively for the assembled domain token; without this,
    Phase 9's own directory is unswept, since Phase 7/8's own sweep never reaches it."""
    token = _assemble_phase_nine_domain_token().lower()
    surface = _phase_nine_file_surface()
    assert surface, "sweep surface must not be empty"

    offenders: dict[str, int] = {}
    for entry in surface:
        source_text = (REPO_ROOT / entry).read_text(encoding="utf-8", errors="replace")
        occurrences = source_text.lower().count(token)
        if occurrences:
            offenders[entry] = occurrences

    assert offenders == {}, (
        f"Phase 9 file(s) carrying the CPP3 approver's personal-identifier domain: {offenders}"
    )


# ==================================================================================================
# Plan 09-03: D9-05's two legs, D9-03's no-portfolio-level gate, and D9-02's derivational
# anti-fusion gate -- ROADMAP criterion 1's no-portfolio-level-verdict clause made executable.
# ==================================================================================================


@pytest.fixture(scope="module")
def real_matrix() -> dict:
    """The real portfolio coverage matrix, built once per test session for this file from the three
    real envelopes `read_all_streams()` returns, and shared by every test below that needs to assert
    something about real (rather than synthetic) matrix data."""
    aa4_envelope, ruby_envelope, cpp3_envelope = read_all_streams()
    built = build_coverage_matrix(aa4_envelope, ruby_envelope, cpp3_envelope)
    assert built is not None, "the real three envelopes must build a matrix, never refuse"
    return built


def _walk_dict_keys(value: object) -> set[str]:
    """Recursively collect every string dict key found anywhere beneath `value`, descending through
    nested dicts and lists. Deliberately collects only keys, never values -- D9-07 exempts
    transcribed cell values from the verdict-token sweep by construction; see
    `test_no_matrix_structural_key_carries_a_verdict_token`'s own docstring for the three shipped
    mechanisms that already protect them."""
    keys: set[str] = set()
    if isinstance(value, dict):
        for key, sub_value in value.items():
            if isinstance(key, str):
                keys.add(key)
            keys |= _walk_dict_keys(sub_value)
    elif isinstance(value, list):
        for item in value:
            keys |= _walk_dict_keys(item)
    return keys


# ---- Task 1: D9-05's absence leg -- the portfolio-verdict vocabulary sweep ----------------------
#
# Four portfolio-verdict tokens, each split into fragments joined only at call time (D9-08, T-7-18's
# shipped answer to this file's own self-inclusion problem -- see the module docstring's own note
# and 09-03-PLAN.md's own self-inclusion note). The detector is deliberately case-sensitive: the
# lowercase forms of these four words occur legitimately throughout this repository as ordinary
# English prose (a stream "passed" its own certification, a reviewer "approved" a PR, a record is
# "certified" closed) and, in the case of the first word specifically, as a bare Python keyword
# (`except Exception: pass`) that appears throughout this very test suite. A case-insensitive sweep
# would fire on correct prose and correct code, never only on a verdict.
#
# The four constant names below are deliberately numbered rather than spelling the word each one
# assembles -- an identifier literally named after its own token would spell that token contiguously
# in this file's own source, defeating the self-inclusion discipline this whole section exists to
# uphold. In call order below, the four assemble to (lowercase, for readability only -- the
# assembled values are uppercase): pass / fail / approved / certified.

_VERDICT_TOKEN_ONE_FRAGMENTS: tuple[str, ...] = ("PA", "SS")
_VERDICT_TOKEN_TWO_FRAGMENTS: tuple[str, ...] = ("FA", "IL")
_VERDICT_TOKEN_THREE_FRAGMENTS: tuple[str, ...] = ("AP", "PROV", "ED")
_VERDICT_TOKEN_FOUR_FRAGMENTS: tuple[str, ...] = ("CER", "TIFI", "ED")


def _assembled_verdict_tokens() -> tuple[str, str, str, str]:
    """Join each fragment tuple above at call time, returning the four uppercase portfolio-verdict
    tokens this sweep scans for. None of the four appears contiguously anywhere else in this
    module's own source."""
    return (
        "".join(_VERDICT_TOKEN_ONE_FRAGMENTS),
        "".join(_VERDICT_TOKEN_TWO_FRAGMENTS),
        "".join(_VERDICT_TOKEN_THREE_FRAGMENTS),
        "".join(_VERDICT_TOKEN_FOUR_FRAGMENTS),
    )


def _contains_a_verdict_token(text: str) -> bool:
    """`True` if `text` contains any of the four assembled verdict tokens as a case-sensitive
    contiguous substring."""
    return any(token in text for token in _assembled_verdict_tokens())


def test_the_verdict_token_detector_can_actually_fire() -> None:
    """Mandatory non-vacuity control (CLAUDE.md's threat-model rule), run before any real surface is
    scanned. Builds a synthetic offender string in this test body containing all four assembled
    tokens, proving the detector fires against it, and a control string containing none, proving it
    does not fire vacuously."""
    tokens = _assembled_verdict_tokens()
    assert len(tokens) == 4, f"expected exactly four assembled verdict tokens, found {len(tokens)}"

    synthetic_offender = (
        f"synthetic control sentence: the first check reported {tokens[0]}, the second reported "
        f"{tokens[1]}, a reviewer marked it {tokens[2]}, and the record now reads {tokens[3]}."
    )
    for token in tokens:
        assert token in synthetic_offender, (
            f"non-vacuity control is broken: assembled token {token!r} does not even appear in "
            "the synthetic offender string constructed to contain it"
        )
    assert _contains_a_verdict_token(synthetic_offender), (
        "non-vacuity control failed: the detector did not fire against a synthetic string built "
        "to contain every one of the four assembled verdict tokens"
    )

    synthetic_control = "this synthetic control sentence contains none of the scanned tokens."
    assert not _contains_a_verdict_token(synthetic_control), (
        "non-vacuity control failed: the detector fired against a synthetic string built to "
        "contain none of the four assembled verdict tokens"
    )


def _portfolio_module_files() -> tuple[Path, ...]:
    """Every `src/hayes_verify/portfolio_*.py` module, derived from the tree rather than a
    hand-written enumeration."""
    files = tuple(sorted(REPO_ROOT.joinpath("src", "hayes_verify").glob("portfolio_*.py")))
    assert files, "portfolio module surface derivation found nothing -- vacuous derivation"
    return files


def _portfolio_schema_files() -> tuple[Path, ...]:
    """Every `schemas/portfolio_*.json` schema, derived from the tree rather than a hand-written
    enumeration."""
    files = tuple(sorted(REPO_ROOT.joinpath("schemas").glob("portfolio_*.json")))
    assert files, "portfolio schema surface derivation found nothing -- vacuous derivation"
    return files


def test_no_portfolio_module_source_carries_a_verdict_token() -> None:
    """D9-05's absence leg, first sweep. Every `portfolio_*.py` module, scanned as raw text
    including docstrings and comments -- deliberately with no docstring exclusion, since an
    exclusion would need its own control and writing the module's own prose around the four tokens
    is the cheaper discipline (09-02-PLAN.md's `<vocabulary_constraint>` block states this
    requirement to the module author, and plan 09-04 repeats it for the certification gate)."""
    offenders: dict[str, list[str]] = {}
    for path in _portfolio_module_files():
        text = path.read_text(encoding="utf-8")
        hits = [token for token in _assembled_verdict_tokens() if token in text]
        if hits:
            offenders[path.resolve().relative_to(REPO_ROOT).as_posix()] = hits
    assert offenders == {}, f"portfolio module source carrying a verdict token: {offenders}"


def test_no_portfolio_schema_carries_a_verdict_token() -> None:
    """D9-05's absence leg, second sweep. Every `portfolio_*.json` schema, scanned as raw text, so
    every `description` string and every `enum`/`const` member are covered together."""
    offenders: dict[str, list[str]] = {}
    for path in _portfolio_schema_files():
        text = path.read_text(encoding="utf-8")
        hits = [token for token in _assembled_verdict_tokens() if token in text]
        if hits:
            offenders[path.resolve().relative_to(REPO_ROOT).as_posix()] = hits
    assert offenders == {}, f"portfolio schema carrying a verdict token: {offenders}"


def test_no_matrix_structural_key_carries_a_verdict_token(real_matrix: dict) -> None:
    """D9-05's absence leg, third sweep. Walks the real matrix (built from the three real envelopes
    via `read_all_streams()`) collecting only dict **keys**, never values, and asserts none carries
    a verdict token.

    Transcribed cell **values** are out of scope by construction (D9-07): a stream's own record can
    legitimately carry this sweep's own scanned vocabulary verbatim, transcribed under D7-11, and a
    sweep that fired on it would penalize correct behaviour rather than catch a defect. A
    transcribed value reaching a matrix cell is already protected by three shipped mechanisms
    without this sweep's help: it is stream-indexed with its own `declared_by` provenance,
    provenance-bound at the matrix layer by D9-02's schema `column_is_*` `$def`s, and
    byte-comparable against its source by IDENT-01's independent re-read.
    """
    keys = _walk_dict_keys(real_matrix)
    offenders = {
        key: [token for token in _assembled_verdict_tokens() if token in key]
        for key in keys
        if any(token in key for token in _assembled_verdict_tokens())
    }
    assert offenders == {}, f"matrix structural key(s) carrying a verdict token: {offenders}"


def test_the_matrix_key_walker_finds_a_planted_key() -> None:
    """Sweep 3's own mandatory non-vacuity control. Runs `_walk_dict_keys` over a synthetic nested
    dict built here, in the test body, whose deep key is an assembled verdict token, and asserts the
    walker surfaces it. A key walker that silently fails to recurse would make sweep 3 pass over
    anything."""
    token = _assembled_verdict_tokens()[0]
    planted = {"streams": {"aa4": {"cells": {f"synthetic_{token}_key": {"value": 1}}}}}
    keys = _walk_dict_keys(planted)
    planted_keys = [key for key in keys if token in key]
    assert planted_keys, "the key walker failed to surface a deeply nested planted key"


# ---- Task 2: D9-05's positive leg and D9-03's no-portfolio-level gate ---------------------------


def _load_matrix_schema() -> dict:
    schema_path = REPO_ROOT / "schemas" / "portfolio_coverage_matrix.schema.json"
    assert schema_path.is_file(), f"matrix schema not found at {schema_path}"
    return json.loads(schema_path.read_text(encoding="utf-8"))


def test_every_matrix_cell_value_vocabulary_is_pinned_by_measured_equality() -> None:
    """D9-05's positive leg. Every closed set the matrix schema declares is asserted with `==`
    against a literal set written here -- never membership, never a subset relation, never any
    other containment check -- and then asserted `==` against the module's own constants, so
    schema and module cannot drift apart in silence."""
    schema = _load_matrix_schema()
    defs = schema["$defs"]

    root_keys = set(schema["required"])
    assert root_keys == {"schema_version", "matrix_kind", "streams"}

    assert schema["properties"]["schema_version"]["const"] == MATRIX_SCHEMA_VERSION == "1.0.0"
    assert (
        schema["properties"]["matrix_kind"]["const"]
        == MATRIX_KIND
        == "portfolio_coverage_matrix"
    )

    stream_ids = set(schema["properties"]["streams"]["required"])
    assert stream_ids == {"aa4", "ruby", "cpp3"} == set(STREAM_IDS)

    cell_keys = set(defs["stream_column"]["properties"]["cells"]["required"])
    assert (
        cell_keys
        == {"read_state", "identity_presence", "citations", "recorded_state", "anchor_durability"}
        == set(CELL_KEYS)
    )

    read_states = set(defs["cell_read_state"]["properties"]["value"]["enum"])
    assert read_states == {"RESOLVED", "BLOCKED"} == set(READ_STATES)

    identity_value = defs["cell_identity_presence"]["properties"]["value"]
    identity_labels = set(identity_value["required"])
    assert (
        identity_labels
        == {"target", "authorization", "reviewer", "evidence", "certification"}
        == set(IDENTITY_LABELS)
    )

    presence_states = set(identity_value["properties"]["target"]["enum"])
    assert presence_states == {"DECLARED", "DECLARED_NULL", "NOT_DECLARED"} == set(PRESENCE_STATES)
    for label in identity_labels:
        assert set(identity_value["properties"][label]["enum"]) == presence_states

    declared_by_modules = {
        defs["column_is_aa4"]["properties"]["cells"]["properties"]["read_state"]["properties"][
            "declared_by"
        ]["const"],
        defs["column_is_ruby"]["properties"]["cells"]["properties"]["read_state"]["properties"][
            "declared_by"
        ]["const"],
        defs["column_is_cpp3"]["properties"]["cells"]["properties"]["read_state"]["properties"][
            "declared_by"
        ]["const"],
    }
    assert (
        declared_by_modules
        == {"stream_adapter_aa4", "stream_adapter_ruby", "stream_adapter_cpp3"}
        == set(MODULE_NAME_BY_STREAM.values())
    )


_CELL_DEF_NAMES: tuple[str, ...] = (
    "cell_read_state",
    "cell_identity_presence",
    "cell_citations",
    "cell_recorded_state",
    "cell_anchor_durability",
)


def test_no_matrix_cell_value_is_a_bare_open_string() -> None:
    """D9-05's positive leg, second half. Walks every cell `$def` and asserts each `value`
    sub-schema is constrained by `enum`, `const`, or a closed (`additionalProperties: false`)
    object/array -- never a permissive `{"type": "string"}`. A verdict cannot validate into a cell
    that admits only a closed set."""
    schema = _load_matrix_schema()
    defs = schema["$defs"]

    offenders: list[str] = []
    for cell_def_name in _CELL_DEF_NAMES:
        value_schema = defs[cell_def_name]["properties"]["value"]
        has_enum = value_schema.get("enum") is not None
        has_const = value_schema.get("const") is not None
        is_closed_object = (
            value_schema.get("type") == "object"
            and value_schema.get("additionalProperties") is False
        )
        is_closed_array = (
            value_schema.get("type") == "array" and value_schema.get("items") is not None
        )
        is_constrained = has_enum or has_const or is_closed_object or is_closed_array
        is_bare_open_string = value_schema == {"type": "string"}
        if not is_constrained or is_bare_open_string:
            offenders.append(cell_def_name)

    assert offenders == [], f"cell value(s) not constrained to a closed set: {offenders}"


_SET_LEVEL_WORDS: frozenset[str] = frozenset(
    {"summary", "total", "aggregate", "overall", "portfolio", "score", "ratio", "count"}
)


def _stream_ids_present_in(node: object) -> set[str]:
    """Recursively collect every value found under a `stream_id` dict key beneath `node`."""
    found: set[str] = set()
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "stream_id" and isinstance(value, str):
                found.add(value)
            found |= _stream_ids_present_in(value)
    elif isinstance(node, list):
        for item in node:
            found |= _stream_ids_present_in(item)
    return found


def _set_level_word_keys_in(node: object) -> set[str]:
    """Recursively collect every dict key beneath `node` whose lowercased form equals one of the
    pinned set-level words."""
    found: set[str] = set()
    if isinstance(node, dict):
        for key, value in node.items():
            if isinstance(key, str) and key.lower() in _SET_LEVEL_WORDS:
                found.add(key)
            found |= _set_level_word_keys_in(value)
    elif isinstance(node, list):
        for item in node:
            found |= _set_level_word_keys_in(item)
    return found


def test_the_matrix_carries_no_row_or_column_that_spans_the_streams(real_matrix: dict) -> None:
    """D9-03's enforcing check. Builds the matrix from the three real envelopes (via the module
    `real_matrix` fixture) and asserts, by `==` throughout: the root key set is exactly the three
    fixed keys; `matrix["streams"]`'s key set is exactly the three stream ids; every dict beneath a
    given stream column carries, wherever it carries a `stream_id` at all, only that column's own
    id; and no key anywhere in the matrix is one of a pinned set-level word (a summary, a total, an
    aggregate, an overall, a portfolio, a score, a ratio, or a count spanning streams)."""
    assert _SET_LEVEL_WORDS == frozenset(
        {"summary", "total", "aggregate", "overall", "portfolio", "score", "ratio", "count"}
    )

    root_keys = set(real_matrix.keys())
    assert root_keys == {"schema_version", "matrix_kind", "streams"}

    stream_keys = set(real_matrix["streams"].keys())
    assert stream_keys == set(STREAM_IDS)

    for stream_id in STREAM_IDS:
        column = real_matrix["streams"][stream_id]
        span_ids = _stream_ids_present_in(column)
        assert span_ids == {stream_id}, (
            f"stream column {stream_id!r} names a stream_id beyond its own: "
            f"{span_ids - {stream_id}}"
        )

    word_keys = _set_level_word_keys_in(real_matrix)
    assert word_keys == set(), (
        f"the matrix carries a set-level key that reads like a portfolio-level judgement: "
        f"{word_keys}"
    )


def test_the_span_detector_fires_on_a_synthetic_portfolio_row() -> None:
    """D9-03's mandatory non-vacuity control. Builds a synthetic matrix dict in this test body
    carrying one extra root key from the pinned set-level word list, and one cell under `aa4` whose
    `stream_id` names `ruby`, and asserts both predicates report both. Without this the structural
    gate would pass exactly as loudly over a clean matrix as over a broken detector."""
    synthetic_matrix = {
        "schema_version": MATRIX_SCHEMA_VERSION,
        "matrix_kind": MATRIX_KIND,
        "streams": {
            "aa4": {
                "stream_id": "aa4",
                "cells": {
                    "read_state": {
                        "stream_id": "ruby",
                        "declared_by": "stream_adapter_aa4",
                        "value": "RESOLVED",
                    }
                },
            }
        },
        "summary": 3,
    }

    span_ids = _stream_ids_present_in(synthetic_matrix["streams"]["aa4"])
    assert span_ids == {"aa4", "ruby"}, (
        f"non-vacuity control failed: the span detector did not report the planted cross-stream "
        f"id, found only {span_ids}"
    )

    word_keys = _set_level_word_keys_in(synthetic_matrix)
    assert word_keys == {"summary"}, (
        f"non-vacuity control failed: the set-level word detector did not report the planted key, "
        f"found only {word_keys}"
    )


# ---- Task 3: D9-02's derivational anti-fusion gate -----------------------------------------------
#
# `_PortfolioArithmeticVisitor` copies `_ArithmeticVisitor`'s structure from
# `tests/test_stream_phase_governance.py` (T-8-34/T-8-35) rather than importing it -- widening that
# gate's scope to Phase 9's own modules is exactly what 06-CONTEXT.md's copy-and-scope convention
# forbids (T-9-h). `git diff --quiet -- tests/test_stream_phase_governance.py` staying clean is this
# task's own acceptance criterion, re-confirming the original is never touched or widened.

_PORTFOLIO_ARITHMETIC_OPS: tuple[type[ast.operator], ...] = (
    ast.Add,
    ast.Sub,
    ast.Mult,
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
)

# The built-in sum, min, max, round, abs and divmod, plus any attribute call on `statistics` --
# pinned by `==` in the non-vacuity control below. `len` is deliberately **not** forbidden: it is
# the cardinality of one stream's own list, never a combination of two streams' values, and the
# single-stream property is separately enforced by plan 09-02 Task 2's provenance assertions and by
# `test_the_matrix_carries_no_row_or_column_that_spans_the_streams` above.
_FORBIDDEN_PORTFOLIO_CALLEES: frozenset[str] = frozenset(
    {"sum", "min", "max", "round", "abs", "divmod"}
)

_PORTFOLIO_ARITHMETIC_MODULE_SCOPE: str = "<module>"


class _PortfolioArithmeticVisitor(ast.NodeVisitor):
    """Walks a module's AST collecting every arithmetic `BinOp`, every arithmetic `AugAssign`, and
    every call whose callee is one of `_FORBIDDEN_PORTFOLIO_CALLEES` (a bare `ast.Name` callee) or
    an attribute call on a name literally spelled `statistics` (any attribute -- `statistics.mean`,
    `statistics.fmean`, or any other, all forbidden alike, per this plan's own action text). Each
    finding is recorded as `(enclosing_function_name, kind, operator_or_callee_name)`, tracked with
    the same name-stack-pushed-in-`visit_FunctionDef` shape `_ArithmeticVisitor` uses."""

    def __init__(self) -> None:
        self.found: list[tuple[str, str, str]] = []
        self._function_stack: list[str] = [_PORTFOLIO_ARITHMETIC_MODULE_SCOPE]

    def _enclosing(self) -> str:
        return self._function_stack[-1]

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_BinOp(self, node: ast.BinOp) -> None:
        if isinstance(node.op, _PORTFOLIO_ARITHMETIC_OPS):
            self.found.append((self._enclosing(), "BinOp", type(node.op).__name__))
        self.generic_visit(node)

    def visit_AugAssign(self, node: ast.AugAssign) -> None:
        if isinstance(node.op, _PORTFOLIO_ARITHMETIC_OPS):
            self.found.append((self._enclosing(), "AugAssign", type(node.op).__name__))
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        callee_name: str | None = None
        if isinstance(node.func, ast.Name) and node.func.id in _FORBIDDEN_PORTFOLIO_CALLEES:
            callee_name = node.func.id
        elif (
            isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "statistics"
        ):
            callee_name = f"statistics.{node.func.attr}"
        if callee_name is not None:
            self.found.append((self._enclosing(), "Call", callee_name))
        self.generic_visit(node)


def _scan_portfolio_arithmetic(source_text: str) -> dict[tuple[str, str], int]:
    """Parse `source_text` and return every finding as a `(enclosing_function_name,
    operator_or_callee_name)` -> occurrence-count mapping for this one source string. The real-
    surface gate below prefixes each key with the file's own repo-relative path to build the full
    `_ARITHMETIC_EXEMPTIONS`-shaped mapping."""
    visitor = _PortfolioArithmeticVisitor()
    visitor.visit(ast.parse(source_text))
    findings: dict[tuple[str, str], int] = {}
    for enclosing, _kind, name in visitor.found:
        key = (enclosing, name)
        findings[key] = findings.get(key, 0) + 1
    return findings


def test_the_arithmetic_visitor_fires_on_synthetic_offenders() -> None:
    """T-9-b's mandatory non-vacuity control. Every offender below is a source string built in this
    test body; none is read from any file under `src/`. This is the entire point of this task's own
    boundary: the visitor must be proven capable of firing before the real-surface gate below ever
    trusts it to assert an absence against real Phase 9 source."""
    assert _FORBIDDEN_PORTFOLIO_CALLEES == frozenset(
        {"sum", "min", "max", "round", "abs", "divmod"}
    )

    def _findings(source: str) -> dict[tuple[str, str], int]:
        return _scan_portfolio_arithmetic(source)

    # Offender 1: a plain BinOp addition of two stream values.
    addition_findings = _findings(
        "def build_column():\n"
        "    computed = aa4_cell_value + ruby_cell_value\n"
        "    return computed\n"
    )
    assert addition_findings.get(("build_column", "Add"), 0) == 1

    # Offender 2: an augmented subtraction.
    aug_assign_findings = _findings(
        "def build_column():\n"
        "    computed = aa4_cell_value\n"
        "    computed -= ruby_cell_value\n"
        "    return computed\n"
    )
    assert aug_assign_findings.get(("build_column", "Sub"), 0) == 1

    # Offender 3: the forbidden built-in sum over a list.
    sum_findings = _findings("def build_column():\n    return sum(stream_cell_values)\n")
    assert sum_findings.get(("build_column", "sum"), 0) == 1

    # Offender 4: any attribute call on `statistics`, proving the callee leg is not limited to a
    # fixed attribute name.
    statistics_findings = _findings(
        "def build_column():\n    return statistics.mean(stream_cell_values)\n"
    )
    assert statistics_findings.get(("build_column", "statistics.mean"), 0) == 1

    # Control: a clean synthetic source containing only a len() call must report nothing.
    clean_findings = _findings("def build_column():\n    return len(stream_cell_values)\n")
    assert clean_findings == {}, f"len() must never be reported as an offender: {clean_findings}"


def _portfolio_arithmetic_surface() -> tuple[Path, ...]:
    """Every `src/hayes_verify/portfolio_*.py` module -- the same derived surface Task 1's absence
    sweep uses."""
    return _portfolio_module_files()


# Keyed by (repo_relative_path, enclosing_function_name, operator_or_callee_name), mapping to an
# occurrence count. Asserted by EQUALITY below (never containment), so a first arithmetic node
# anywhere in Phase 9's own modules fails rather than being silently absorbed.
#
# Measured against the real tree, not assumed: `_PortfolioArithmeticVisitor` finds no arithmetic
# anywhere in Phase 9's own modules today -- `build_coverage_matrix` (plan 09-02) counts with
# `len()` alone, forbidden by neither the operator set nor the callee set above -- so this map is
# genuinely empty. If a future plan's module introduces a real, justified derivation, the new entry
# must carry its own in-line comment here, per this map's own discipline (the shape
# `tests/test_stream_phase_governance.py::_ARITHMETIC_EXEMPTIONS` already carries).
_ARITHMETIC_EXEMPTIONS: dict[tuple[str, str, str], int] = {}


def test_no_portfolio_module_derives_a_value_by_arithmetic() -> None:
    """T-9-b's enforcing check. Equality, never containment, against `_ARITHMETIC_EXEMPTIONS` -- a
    containment check would let a first arithmetic node quietly appear."""
    surface = _portfolio_arithmetic_surface()
    assert surface, "portfolio arithmetic surface must not be empty"

    findings: dict[tuple[str, str, str], int] = {}
    for path in surface:
        relative = path.resolve().relative_to(REPO_ROOT).as_posix()
        per_file = _scan_portfolio_arithmetic(path.read_text(encoding="utf-8"))
        for (enclosing, name), count in per_file.items():
            key = (relative, enclosing, name)
            findings[key] = findings.get(key, 0) + count

    assert findings == _ARITHMETIC_EXEMPTIONS, (
        f"arithmetic findings drifted from the pinned exemption map. "
        f"Newly found or widened: "
        f"{ {k: v for k, v in findings.items() if _ARITHMETIC_EXEMPTIONS.get(k) != v} }; "
        f"missing (pinned but not found): "
        f"{ {k: v for k, v in _ARITHMETIC_EXEMPTIONS.items() if findings.get(k) != v} }"
    )


def _strings_in(node: object) -> list[str]:
    """Recursively collect every string value found anywhere beneath `node`."""
    strings: list[str] = []
    if isinstance(node, dict):
        for value in node.values():
            strings.extend(_strings_in(value))
    elif isinstance(node, list):
        for item in node:
            strings.extend(_strings_in(item))
    elif isinstance(node, str):
        strings.append(node)
    return strings


def _derive_reason_prefix(codes: tuple[str, ...]) -> str:
    """The longest common leading substring shared by every code in `codes`, computed structurally
    (never typed as a literal) so a future rename cannot silently drift from this gate's own
    assumption."""
    assert codes, "cannot derive a prefix from an empty code tuple"
    prefix = codes[0]
    for code in codes[1:]:
        while not code.startswith(prefix):
            prefix = prefix[:-1]
    return prefix


def _column_vocabulary_offenders(
    matrix: dict, prefixes_by_stream: dict[str, str], modules_by_stream: dict[str, str]
) -> dict[str, list[str]]:
    """D8-08's COLLAPSED vocabulary-disjointness assertion re-applied one layer up (D9-02). For
    each stream's own column, collects every string that begins with another stream's own derived
    reason-code prefix, or that equals another stream's own adapter module name."""
    offenders: dict[str, list[str]] = {}
    for stream_id in STREAM_IDS:
        column = matrix["streams"][stream_id]
        other_streams = [candidate for candidate in STREAM_IDS if candidate != stream_id]
        found: list[str] = []
        for text in _strings_in(column):
            for other in other_streams:
                if text.startswith(prefixes_by_stream[other]) or text == modules_by_stream[other]:
                    found.append(text)
        if found:
            offenders[stream_id] = found
    return offenders


def _portfolio_prefixes_and_modules_by_stream() -> tuple[dict[str, str], dict[str, str]]:
    prefixes_by_stream = {
        "aa4": _derive_reason_prefix(stream_adapter_aa4.PRIMARY_REASON_PRECEDENCE),
        "ruby": _derive_reason_prefix(stream_adapter_ruby.PRIMARY_REASON_PRECEDENCE),
        "cpp3": _derive_reason_prefix(stream_adapter_cpp3.PRIMARY_REASON_PRECEDENCE),
    }
    modules_by_stream = {
        "aa4": stream_adapter_aa4.MODULE_NAME,
        "ruby": stream_adapter_ruby.MODULE_NAME,
        "cpp3": stream_adapter_cpp3.MODULE_NAME,
    }
    return prefixes_by_stream, modules_by_stream


def test_no_matrix_column_carries_another_streams_vocabulary(real_matrix: dict) -> None:
    """T-9-b's second leg -- D8-08's COLLAPSED check re-applied one layer up. Builds the matrix from
    the three real envelopes and asserts, for each stream column, that no string anywhere in it
    begins with another stream's reason prefix or names another stream's adapter module. Both are
    derived from the adapters themselves (`_derive_reason_prefix`, `.MODULE_NAME`), never typed, so
    the assertion cannot drift from the source of truth."""
    prefixes_by_stream, modules_by_stream = _portfolio_prefixes_and_modules_by_stream()
    offenders = _column_vocabulary_offenders(real_matrix, prefixes_by_stream, modules_by_stream)
    assert offenders == {}, f"stream column(s) carry another stream's vocabulary: {offenders}"


def test_the_column_vocabulary_detector_fires_on_a_contaminated_column(real_matrix: dict) -> None:
    """Mandatory non-vacuity control. Plants another stream's reason prefix into a copied column in
    this test body and asserts the same predicate reports it."""
    prefixes_by_stream, modules_by_stream = _portfolio_prefixes_and_modules_by_stream()

    contaminated = copy.deepcopy(real_matrix)
    contaminated["streams"]["aa4"]["cells"]["read_state"]["value"] = (
        prefixes_by_stream["ruby"] + "SYNTHETIC_CONTAMINATION"
    )

    offenders = _column_vocabulary_offenders(contaminated, prefixes_by_stream, modules_by_stream)
    assert offenders != {}, "non-vacuity control failed: the contaminated column was not detected"
    assert offenders.get("aa4"), (
        f"non-vacuity control failed: expected the contamination under column 'aa4', got "
        f"{offenders}"
    )


# ==================================================================================================
# Plan 09-05 Task 3: D9-12's copy-and-scoped coverage and polarity gate over the CERTIFICATION_
# namespace. Copied in structure from tests/test_stream_phase_governance.py:297-427 (the real
# PORT_-scoped gate -- see this file's own module docstring's corrected-D9-12-analog paragraph),
# and scoped to Phase 9's own test_portfolio_*.py surface. Never imported from that file for this
# gate, and that file is never edited by this task -- 06-CONTEXT.md's copy-and-scope convention,
# restated here for a fourth time in this repository.
# ==================================================================================================

import hayes_verify.portfolio_certification_gate as certification_gate_module


def _declared_certification_codes() -> frozenset[str]:
    """Every module-level name beginning `CERTIFICATION_` on `portfolio_certification_gate` whose
    value equals its own name -- the same rule the shipped gate module uses to build its own
    `CERTIFICATION_REASON_CODES` tuple, applied here independently rather than trusting that tuple
    directly, so a code added to the module without being added to that tuple would still be
    found."""
    return frozenset(
        name
        for name, value in vars(certification_gate_module).items()
        if name.startswith("CERTIFICATION_") and value == name
    )


def _iter_certification_code_references(node: ast.AST):
    """Every `CERTIFICATION_`-prefixed name referenced anywhere inside `node`, in any of the three
    forms a reference can take: an `ast.Constant` string, a bare `ast.Name`, or a qualified
    `ast.Attribute` (`module.CODE`) -- the Phase-9-scoped copy of
    `tests/test_stream_phase_governance.py::_iter_port_code_references`."""
    for child in ast.walk(node):
        if (
            isinstance(child, ast.Constant)
            and isinstance(child.value, str)
            and child.value.startswith("CERTIFICATION_")
        ):
            yield child.value
        elif isinstance(child, ast.Name) and child.id.startswith("CERTIFICATION_"):
            yield child.id
        elif isinstance(child, ast.Attribute) and child.attr.startswith("CERTIFICATION_"):
            yield child.attr


class _CertificationCodePolarityVisitor(ast.NodeVisitor):
    """Phase-9-scoped copy, verbatim in structure, of
    `tests/test_stream_phase_governance.py::_PortCodePolarityVisitor` -- walks a module's AST
    recording, for every `CERTIFICATION_`-prefixed name referenced inside an `ast.Compare` node,
    whether that occurrence's comparison is positive (`ast.Eq`/`ast.In`, outside any enclosing
    `ast.UnaryOp(ast.Not)`) or negative (`ast.NotEq`/`ast.NotIn`, or any occurrence found inside an
    enclosing `Not`, regardless of that compare's own operator)."""

    def __init__(self) -> None:
        self.positive: set[str] = set()
        self.negative: set[str] = set()
        self._not_depth = 0

    def visit_UnaryOp(self, node: ast.UnaryOp) -> None:
        if isinstance(node.op, ast.Not):
            self._not_depth += 1
            self.generic_visit(node)
            self._not_depth -= 1
        else:
            self.generic_visit(node)

    def visit_Compare(self, node: ast.Compare) -> None:
        codes = set(_iter_certification_code_references(node))
        if codes:
            has_negative_op = any(isinstance(op, (ast.NotEq, ast.NotIn)) for op in node.ops)
            has_positive_op = any(isinstance(op, (ast.Eq, ast.In)) for op in node.ops)
            inside_not = self._not_depth > 0
            is_negative = has_negative_op or inside_not
            is_positive = has_positive_op and not inside_not
            for code in codes:
                if is_negative:
                    self.negative.add(code)
                elif is_positive:
                    self.positive.add(code)
        self.generic_visit(node)


def _scan_certification_code_polarity(source_text: str) -> tuple[frozenset[str], frozenset[str]]:
    """Parse `source_text` and return `(positive_codes, negative_codes)` -- the Phase-9-scoped copy
    of `tests/test_stream_phase_governance.py::_scan_port_code_polarity`."""
    tree = ast.parse(source_text)
    visitor = _CertificationCodePolarityVisitor()
    visitor.visit(tree)
    return frozenset(visitor.positive), frozenset(visitor.negative)


def _portfolio_test_surface() -> tuple[Path, ...]:
    """Every `tests/test_portfolio_*.py` file, sorted, derived from the tree rather than a
    hand-written enumeration -- the Phase-9-scoped copy of
    `tests/test_stream_phase_governance.py::_phase_test_surface`."""
    tests_dir = REPO_ROOT / "tests"
    discovered = [path for path in sorted(tests_dir.glob("test_portfolio_*.py")) if path.is_file()]
    assert discovered, "phase nine test surface derivation found nothing -- vacuous derivation"
    return tuple(discovered)


def test_every_declared_certification_code_is_driven_by_a_positive_assertion() -> None:
    """D9-12's enforcing check. A code named only under a negated assertion has been mentioned, not
    driven -- the shipped `PORT_` gate's own framing, restated here for this module's namespace."""
    declared = _declared_certification_codes()
    assert declared, "declared CERTIFICATION_ code set must not be empty -- vacuous gate"
    assert len(declared) == 5, (
        f"expected exactly 5 declared CERTIFICATION_ codes, found {len(declared)}: "
        f"{sorted(declared)} -- a sixth code added without a driving test must be a visible "
        "change, not a silent widening"
    )

    # Mandatory non-vacuity control, run before the real surface is scanned: the scanner must be
    # shown to distinguish a positive occurrence from a negated one, against synthetic sources
    # built here -- exactly as the shipped PORT_ gate's own control does.
    positive_source = "assert result == CERTIFICATION_SYNTHETIC_CONTROL\n"
    negative_source = "assert result != CERTIFICATION_SYNTHETIC_CONTROL\n"
    positive_positive, positive_negative = _scan_certification_code_polarity(positive_source)
    negative_positive, negative_negative = _scan_certification_code_polarity(negative_source)
    assert "CERTIFICATION_SYNTHETIC_CONTROL" in positive_positive
    assert "CERTIFICATION_SYNTHETIC_CONTROL" not in positive_negative
    assert "CERTIFICATION_SYNTHETIC_CONTROL" in negative_negative
    assert "CERTIFICATION_SYNTHETIC_CONTROL" not in negative_positive

    all_positive: set[str] = set()
    all_negative: set[str] = set()
    for path in _portfolio_test_surface():
        source_text = path.read_text(encoding="utf-8")
        positive, negative = _scan_certification_code_polarity(source_text)
        all_positive |= positive
        all_negative |= negative

    undriven = sorted(declared - all_positive)
    assert not undriven, (
        f"declared CERTIFICATION_ codes with no positive driving assertion: {undriven}"
    )

    negative_only = sorted((all_negative - all_positive) & declared)
    assert negative_only == [], (
        f"declared CERTIFICATION_ codes named only under a negated assertion -- a code named only "
        f"under a negated assertion has been mentioned, not driven: {negative_only}"
    )


def test_the_certification_namespace_does_not_reach_into_a_streams_namespace() -> None:
    """D9-12's namespace gate, the Phase-9-scoped analog of
    `tests/test_stream_phase_governance.py::test_no_adapter_declares_another_streams_reason_code`.
    Every declared certification code begins with `CERTIFICATION_`, none begins with `PORT_`, and
    each code constant carries its own name as its value (the D-16 discipline, checked with
    `getattr(module, code) == code`)."""
    declared = _declared_certification_codes()
    assert declared, "declared CERTIFICATION_ code set must not be empty -- vacuous gate"

    for code in declared:
        assert code.startswith("CERTIFICATION_"), (
            f"{code!r} does not carry the CERTIFICATION_ prefix"
        )
        assert not code.startswith("PORT_"), f"{code!r} unexpectedly carries a PORT_ prefix"
        assert getattr(certification_gate_module, code) == code, (
            f"{code!r}: constant does not carry its own value -- renamed away from the string it "
            "carries"
        )


def test_the_portfolio_test_surface_and_the_stream_test_surface_do_not_overlap() -> None:
    """D9-12's proof that Phase 9's own coverage gate and the shipped `PORT_` gate are two gates
    scanned over two disjoint surfaces, never one gate scanned twice -- the executable form of
    "copy and scope, never widen"."""
    portfolio_surface = set(_portfolio_test_surface())
    stream_surface = set(_phase_test_surface())
    assert portfolio_surface, "portfolio test surface must not be empty"
    assert stream_surface, "stream test surface must not be empty"

    overlap = portfolio_surface & stream_surface
    assert overlap == set(), (
        f"the Phase 9 test surface and the shipped PORT_ gate's own test surface overlap: "
        f"{sorted(path.name for path in overlap)} -- these must be two distinct gates"
    )
