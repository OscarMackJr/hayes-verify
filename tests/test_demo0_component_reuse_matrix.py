"""Pin the fourteen declarations, the uncited-row refusal, the candidate-cannot-supersede
refusal, the predicate-agrees-with-its-own-inputs leg, the discovery non-perturbation guard and
the no-network guard for `hayes_verify.demo0_component_reuse_matrix` (Phase 18 plan 18-01,
D18-01, D18-02, D18-04, D18-06, D18-07, D18-08, D18-14).

Imports `test_demo0_execution_path_reconciliation` by basename (`tests/` is on `sys.path`) and
reuses its `assert_no_network_reach` / `NETWORK_MODULES` -- never a copy, per this repository's
"helpers are imported, not copied" convention.

No test in this file names, publishes, or activates anything. No test drives a network call or a
live git fetch/clone/pull/push/ls-remote -- every run of this file loads
`-p tests.aa4_suite_netblock`, so any socket attempt fails regardless. Every synthetic fixture used
below is built under `tmp_path`; no file is written under `generated/`, `schemas/`, `contracts/`
or `src/hayes_verify/`.

See `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RED-OBSERVATIONS.md` for the RED
capture backing `observe_candidate_supersession_red`.
"""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path

import pytest
import test_aa4_launcher_purity as purity
import test_demo0_execution_path_reconciliation as recon
from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)

from hayes_verify import demo0_component_discovery
from hayes_verify import demo0_component_reuse_matrix as m
from hayes_verify.demo0_git_reader import path_git_state
from hayes_verify.demo0_source_classifier import (
    classify_from_git_state,
    eligibility_authority_admission,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
GENERATED_MATRIX_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_component_reuse_matrix.json"

_TOPLEVEL_NETWORK_FIXTURE = purity.FIXTURES / "violator_toplevel_network.py"
_TRANSITIVE_FIRST_PARTY_FIXTURE = purity.FIXTURES / "violator_transitive_first_party.py"

# Typed out by hand, independently of the module's own table (D18-01/D18-04), so the pin below
# compares two hand-typed lists rather than a table with itself. Spec section 9's own order.
SECTION_NINE_PHRASES: tuple[str, ...] = (
    "target binding",
    "reviewer authority",
    "evidence acquisition contract",
    "GitHub read-only client",
    "GitHub App launcher",
    "typed evidence sources",
    "frozen local Git-object evidence",
    "runtime binding",
    "governed result contract",
    "one-run authorization",
    "run-consumption semantics",
    "blocked-run persistence",
    "live evaluator",
    "evidence/result persistence",
)

# The Phase 15 pin (interfaces block, measured this session): all 17 components' status vector,
# in spec_item order. Component 9 (index 8) is the genuinely absent "AA4 live evaluator".
_PHASE_15_STATUS_VECTOR: tuple[str, ...] = (
    "found",
    "found",
    "folded-into-sibling",
    "found",
    "found",
    "found",
    "found",
    "found",
    "absent",
    "found",
    "found",
    "found",
    "found",
    "found",
    "found",
    "found",
    "found",
)


def _committed_matrix() -> dict:
    return json.loads(GENERATED_MATRIX_PATH.read_text(encoding="utf-8"))


def observe_candidate_supersession_red(path: str) -> None:
    """Not a `test_*` function -- run directly (never under pytest) to observe
    `derive_component_reuse_state`'s candidate-cannot-supersede refusal fire on a real path,
    without catching the resulting exception (18-RED-OBSERVATIONS.md)."""
    git_state = path_git_state(path, repository_root=REPO_ROOT)
    classification = classify_from_git_state(path, git_state)
    admission = eligibility_authority_admission(classification["classification"], source_path=path)
    inputs = {
        "superseded_by": path,
        "superseded_by_admitted": bool(admission["admitted"]),
    }
    m.derive_component_reuse_state(inputs)


# ---------------------------------------------------------------------------------------------
# D18-01/D18-02/D18-04: the fourteen declarations, hand-pinned against an independent list.
# ---------------------------------------------------------------------------------------------


def test_the_declared_fourteen_are_section_nine_s_fourteen_names() -> None:
    phrases = tuple(declaration.spec_phrase for declaration in m.DECLARED_REUSE_COMPONENTS)
    assert phrases == SECTION_NINE_PHRASES
    assert len(m.DECLARED_REUSE_COMPONENTS) == 14
    spec_items = tuple(declaration.spec_item for declaration in m.DECLARED_REUSE_COMPONENTS)
    assert spec_items == tuple(range(1, 15))

    row_thirteen = next(
        declaration for declaration in m.DECLARED_REUSE_COMPONENTS if declaration.spec_item == 13
    )
    assert " " in row_thirteen.spec_phrase
    assert "_" not in row_thirteen.spec_phrase


def test_no_two_declarations_share_a_signature() -> None:
    signatures = [
        repr(declaration.discovery.signature) for declaration in m.DECLARED_REUSE_COMPONENTS
    ]
    assert len(signatures) == len(set(signatures))

    live_runtime_rows = [
        declaration
        for declaration in m.DECLARED_REUSE_COMPONENTS
        if declaration.discovery.declared_paths == ("src/hayes_verify/aa4_live_runtime.py",)
    ]
    assert len(live_runtime_rows) == 2
    live_runtime_symbols = {row.discovery.signature.defines_symbol for row in live_runtime_rows}
    assert len(live_runtime_symbols) == 2

    sink_rows = [
        declaration
        for declaration in m.DECLARED_REUSE_COMPONENTS
        if declaration.discovery.declared_paths == ("src/hayes_verify/aa4_run_record_sink.py",)
    ]
    assert len(sink_rows) == 2
    sink_symbols = {row.discovery.signature.defines_symbol for row in sink_rows}
    assert len(sink_symbols) == 2


# ---------------------------------------------------------------------------------------------
# REUSE-01's own uncited-row refusal.
# ---------------------------------------------------------------------------------------------


def test_a_row_with_no_citation_is_refused(tmp_path: Path) -> None:
    record = m.build_component_reuse_matrix(repository_root=REPO_ROOT)

    good_path = tmp_path / "good.json"
    m.write_component_reuse_matrix(record, output_path=good_path)
    assert good_path.is_file()

    mutated = copy.deepcopy(record)
    mutated["components"][0] = dict(mutated["components"][0])
    stripped_spec_item = mutated["components"][0]["spec_item"]
    mutated["components"][0]["citations"] = []

    bad_path = tmp_path / "bad.json"
    refusal_types = (m.ComponentReuseMatrixRefusedError, m.ComponentReuseMatrixInvalidError)
    with pytest.raises(refusal_types) as excinfo:
        m.write_component_reuse_matrix(mutated, output_path=bad_path)
    message = str(excinfo.value)
    assert "citations" in message or str(stripped_spec_item) in message
    assert not bad_path.is_file()


# ---------------------------------------------------------------------------------------------
# D18-08: a candidate can never supersede.
# ---------------------------------------------------------------------------------------------

_BASE_PREDICATE_INPUTS: dict = {
    "discovery_status": "found",
    "carrier_path": "src/hayes_verify/aa4_live_runtime.py",
    "carrier_authority_admitted": True,
    "governing_authority_admitted": True,
    "superseded_by": None,
    "superseded_by_admitted": None,
    "reuse_context_relevant": True,
    "design_value_only": False,
    "hard_bound_to_frozen_target": False,
}


def test_a_candidate_can_never_supersede() -> None:
    non_admitted = dict(
        _BASE_PREDICATE_INPUTS, superseded_by="candidate.json", superseded_by_admitted=False
    )
    with pytest.raises(m.ComponentReuseMatrixRefusedError):
        m.derive_component_reuse_state(non_admitted)

    admitted = dict(
        _BASE_PREDICATE_INPUTS, superseded_by="published.json", superseded_by_admitted=True
    )
    result = m.derive_component_reuse_state(admitted)
    assert result["classification"] == m.SUPERSEDED
    assert result["arm"] == m.SUPERSEDED_BY_PUBLISHED

    real_candidate_paths = (
        "schemas/aa4_release_approver_authority.schema.json",
        (
            "generated/aa4/d2-reviewer-authority-preparation/"
            "ems_aa4_release_approver_authority_1.0.0.candidate.json"
        ),
    )
    saw_a_non_admitted_path = False
    for path in real_candidate_paths:
        git_state = path_git_state(path, repository_root=REPO_ROOT)
        classification = classify_from_git_state(path, git_state)
        admission = eligibility_authority_admission(
            classification["classification"], source_path=path
        )
        if admission["admitted"]:
            continue
        saw_a_non_admitted_path = True
        real_inputs = dict(_BASE_PREDICATE_INPUTS, superseded_by=path, superseded_by_admitted=False)
        with pytest.raises(m.ComponentReuseMatrixRefusedError):
            m.derive_component_reuse_state(real_inputs)
    assert saw_a_non_admitted_path, "no real candidate path was available to drive this leg"


# ---------------------------------------------------------------------------------------------
# D18-07: every classification is the predicate's output over the row's own recorded inputs.
# ---------------------------------------------------------------------------------------------


def test_every_row_classification_equals_the_predicate_applied_to_its_own_inputs() -> None:
    record = _committed_matrix()
    for component in record["components"]:
        discovered_paths = component["discovered_paths"]
        carrier_path = discovered_paths[0] if discovered_paths else None
        carrier_facts = component["carrier_facts"]
        carrier_authority_admitted = (
            all(fact["authority_admitted"] for fact in carrier_facts) if carrier_facts else True
        )
        inputs = {
            "discovery_status": component["discovery_status"],
            "carrier_path": carrier_path,
            "carrier_authority_admitted": carrier_authority_admitted,
            "governing_authority_admitted": component["governing_authority_admitted"],
            "superseded_by": component["superseded_by"],
            "superseded_by_admitted": component["superseded_by_admitted"],
            "reuse_context_relevant": component["reuse_context_relevant"],
            "design_value_only": component["design_value_only"],
            "hard_bound_to_frozen_target": bool(component["frozen_binding_facts"]),
        }
        recomputed = m.derive_component_reuse_state(inputs)
        assert recomputed["classification"] == component["classification"], component["spec_item"]
        assert recomputed["arm"] == component["precedence_arm"], component["spec_item"]


# ---------------------------------------------------------------------------------------------
# CR-02: every declared carrier of a `cardinality="set"` row is derived, never only the first.
# ---------------------------------------------------------------------------------------------


def test_a_set_cardinality_row_derives_every_declared_carrier() -> None:
    record = _committed_matrix()
    item_four = next(c for c in record["components"] if c["spec_item"] == 4)
    discovered_paths = item_four["discovered_paths"]
    assert len(discovered_paths) == 3

    carrier_facts = item_four["carrier_facts"]
    assert [fact["path"] for fact in carrier_facts] == sorted(discovered_paths)
    assert len(carrier_facts) == len(discovered_paths)

    expected_conjunction = all(fact["authority_admitted"] for fact in carrier_facts)
    assert item_four["carrier_authority_admitted"] == expected_conjunction
    assert [fact["authority_admitted"] for fact in carrier_facts] == [False, False, True]


def test_a_non_first_carrier_alone_changes_the_row_inputs() -> None:
    """CR-02's own missing test: under the pre-fix `discovered_paths[0]` reduction, every one of
    the four aggregates would stay pinned to the first member's value no matter what a later
    member reported. `aggregate_carrier_inputs` is fed a three-carrier set in which only the
    last-sorting member diverges (non-admitted, inside the AA4 surface, hard-bound), and all four
    aggregates must move -- no scratch repository and no git invocation needed."""
    baseline_facts = (
        {
            "path": "a.py",
            "classification": "PUBLISHED",
            "authority_admitted": True,
            "aa4_governed_surface": False,
        },
        {
            "path": "b.py",
            "classification": "PUBLISHED",
            "authority_admitted": True,
            "aa4_governed_surface": False,
        },
        {
            "path": "z.py",
            "classification": "PUBLISHED",
            "authority_admitted": True,
            "aa4_governed_surface": False,
        },
    )
    baseline = m.aggregate_carrier_inputs(baseline_facts, ())
    assert baseline == {
        "carrier_classification": "PUBLISHED",
        "carrier_authority_admitted": True,
        "aa4_governed_surface": False,
        "hard_bound_to_frozen_target": False,
    }

    diverging_facts = (
        baseline_facts[0],
        baseline_facts[1],
        {
            "path": "z.py",
            "classification": "CANDIDATE",
            "authority_admitted": False,
            "aa4_governed_surface": True,
        },
    )
    frozen_facts = ({"path": "z.py", "token": "CTRL-039", "line": 1},)
    diverging = m.aggregate_carrier_inputs(diverging_facts, frozen_facts)
    assert diverging["carrier_authority_admitted"] is False
    assert diverging["aa4_governed_surface"] is True
    assert diverging["hard_bound_to_frozen_target"] is True
    assert diverging["carrier_classification"] == "CANDIDATE"
    assert diverging != baseline


def test_a_row_whose_aggregate_disagrees_with_its_carriers_is_refused(tmp_path: Path) -> None:
    """The negative control proving Task 1's new `_semantic_contradictions` checks fire rather
    than merely existing: flip spec item 4's stored `carrier_authority_admitted` away from what
    its own recorded `carrier_facts` conjunction implies, and the writer must refuse."""
    record = m.build_component_reuse_matrix(repository_root=REPO_ROOT)
    good_path = tmp_path / "good.json"
    m.write_component_reuse_matrix(record, output_path=good_path)
    assert good_path.is_file()

    mutated = copy.deepcopy(record)
    target = mutated["components"][3]
    assert target["spec_item"] == 4
    target["carrier_authority_admitted"] = not target["carrier_authority_admitted"]

    bad_path = tmp_path / "bad.json"
    with pytest.raises(m.ComponentReuseMatrixInvalidError) as excinfo:
        m.write_component_reuse_matrix(mutated, output_path=bad_path)
    assert "carrier_authority_admitted" in str(excinfo.value)
    assert not bad_path.is_file()


def test_a_row_whose_carrier_classification_disagrees_with_its_carriers_is_refused(
    tmp_path: Path,
) -> None:
    """Closes GC-WR-01. `_semantic_contradictions` previously re-derived and checked
    `carrier_authority_admitted` and `aa4_governed_surface` against a row's own recorded
    `carrier_facts`, but never `carrier_classification` -- one of the same four aggregates
    `aggregate_carrier_inputs` computes. This is the negative control proving the new
    recomputation fires: the unmutated record is accepted first (so the refusal below is caused
    by the mutation alone, not by some pre-existing defect), then spec item 4's stored
    `carrier_classification` is flipped to a different value from the same enum while every other
    field -- including `carrier_authority_admitted` -- is left untouched, and the writer must
    refuse."""
    record = m.build_component_reuse_matrix(repository_root=REPO_ROOT)
    good_path = tmp_path / "good.json"
    m.write_component_reuse_matrix(record, output_path=good_path)
    assert good_path.is_file()

    mutated = copy.deepcopy(record)
    target = mutated["components"][3]
    assert target["spec_item"] == 4
    original_classification = target["carrier_classification"]
    replacement = next(
        value
        for value in ("PUBLISHED", "CANDIDATE", "ACTIVATED", "UNRESOLVED")
        if value != original_classification
    )
    target["carrier_classification"] = replacement
    assert target["carrier_authority_admitted"] == record["components"][3][
        "carrier_authority_admitted"
    ]

    bad_path = tmp_path / "bad.json"
    with pytest.raises(m.ComponentReuseMatrixInvalidError) as excinfo:
        m.write_component_reuse_matrix(mutated, output_path=bad_path)
    assert "carrier_classification" in str(excinfo.value)
    assert not bad_path.is_file()


# ---------------------------------------------------------------------------------------------
# Edge REUSE-01 empty: no carrier and no authority blocker refuses rather than choosing a state.
# ---------------------------------------------------------------------------------------------


def test_the_no_carrier_arm_refuses_rather_than_choosing_a_state(tmp_path: Path) -> None:
    base = dict(_BASE_PREDICATE_INPUTS)
    del base["discovery_status"]
    del base["carrier_path"]

    for status in (
        demo0_component_discovery.ABSENT,
        demo0_component_discovery.UNRESOLVED,
        demo0_component_discovery.SIGNATURE_AMBIGUOUS,
    ):
        inputs = dict(base, discovery_status=status, carrier_path=None)
        with pytest.raises(m.ComponentReuseMatrixRefusedError) as excinfo:
            m.derive_component_reuse_state(inputs)
        assert str(status) in str(excinfo.value) or "carrier_path" in str(excinfo.value)

    # carrier_path None with an otherwise-FOUND status also refuses -- both disjuncts of arm 4.
    inputs = dict(base, discovery_status=demo0_component_discovery.FOUND, carrier_path=None)
    with pytest.raises(m.ComponentReuseMatrixRefusedError):
        m.derive_component_reuse_state(inputs)

    # A SEARCH_SPACE_EMPTY-prefixed search_error is carried through by discover_component itself
    # -- the layer this module reuses unchanged -- rather than swallowed.
    empty_root = tmp_path / "empty_repo"
    (empty_root / "src" / "hayes_verify").mkdir(parents=True)
    declaration = m.DECLARED_REUSE_COMPONENTS[0].discovery
    discovery_row = demo0_component_discovery.discover_component(
        declaration, repository_root=empty_root
    )
    assert discovery_row["status"] == demo0_component_discovery.UNRESOLVED
    assert discovery_row["search_error"] is not None
    assert discovery_row["search_error"].startswith(demo0_component_discovery.SEARCH_SPACE_EMPTY)


# ---------------------------------------------------------------------------------------------
# D18-07: the authority arm outranks every technical arm.
# ---------------------------------------------------------------------------------------------


def test_the_authority_arm_outranks_every_technical_arm() -> None:
    baseline = m.derive_component_reuse_state(_BASE_PREDICATE_INPUTS)
    assert baseline["classification"] == m.REUSE_AS_IS

    carrier_blocked = dict(_BASE_PREDICATE_INPUTS, carrier_authority_admitted=False)
    result = m.derive_component_reuse_state(carrier_blocked)
    assert result["classification"] == m.BLOCKED_PENDING_AUTHORITY
    assert result["arm"] == m.AUTHORITY_BLOCKED

    governing_blocked = dict(_BASE_PREDICATE_INPUTS, governing_authority_admitted=False)
    result = m.derive_component_reuse_state(governing_blocked)
    assert result["classification"] == m.BLOCKED_PENDING_AUTHORITY
    assert result["arm"] == m.AUTHORITY_BLOCKED

    # AA4-BLUTO-ONE-RUN-002's status and null granted_to are read from the schema file, never
    # typed into this test.
    record_path = REPO_ROOT / "schemas" / "aa4_one_run_authorization.json"
    parsed = json.loads(record_path.read_text(encoding="utf-8"))
    assert parsed["status"] != "active"
    assert parsed["granted_to"] is None

    real_governing_admitted = m._governing_authority_admitted(
        "schemas/aa4_one_run_authorization.json", repository_root=REPO_ROOT
    )
    assert real_governing_admitted is False


# ---------------------------------------------------------------------------------------------
# Edge REUSE-01 encoding: paths are compared as repository-relative POSIX strings.
# ---------------------------------------------------------------------------------------------


def test_paths_are_compared_as_repository_relative_posix_strings() -> None:
    record = _committed_matrix()
    for component in record["components"]:
        for path in tuple(component["declared_paths"]) + tuple(component["discovered_paths"]):
            assert isinstance(path, str)
            assert "\\" not in path
            assert re.match(r"^[A-Za-z]:", path) is None
            assert not path.startswith("/")

    real_path = "src/hayes_verify/aa4_live_runtime.py"
    case_flipped = real_path.upper()
    assert real_path != case_flipped
    assert real_path.casefold() == case_flipped.casefold()


# ---------------------------------------------------------------------------------------------
# Edge REUSE-01 ordering: reproducible and deterministically ordered.
# ---------------------------------------------------------------------------------------------


def test_the_matrix_is_reproducible_and_deterministically_ordered() -> None:
    first = m.build_component_reuse_matrix(repository_root=REPO_ROOT)
    second = m.build_component_reuse_matrix(repository_root=REPO_ROOT)
    assert first == second
    assert json.dumps(first, sort_keys=False) == json.dumps(second, sort_keys=False)

    spec_items = [component["spec_item"] for component in first["components"]]
    assert spec_items == sorted(spec_items)

    for component in first["components"]:
        citation_keys = [
            (citation["role"], citation["kind"], citation["ref"])
            for citation in component["citations"]
        ]
        assert citation_keys == sorted(citation_keys)
        assert component["discovered_paths"] == sorted(component["discovered_paths"])


# ---------------------------------------------------------------------------------------------
# Discovery-token non-perturbation guard (this phase's own single most likely regression).
# ---------------------------------------------------------------------------------------------


def test_the_reuse_matrix_module_does_not_perturb_phase_fifteen_component_discovery() -> None:
    live = demo0_component_discovery.discover_all_components(repository_root=REPO_ROOT)
    statuses = tuple(component["status"] for component in live["components"])
    assert statuses == _PHASE_15_STATUS_VECTOR

    component_9 = live["components"][8]
    assert component_9["status"] == demo0_component_discovery.ABSENT
    assert component_9["discovered_paths"] == ()


# ---------------------------------------------------------------------------------------------
# D17-16-style no-contact proof.
# ---------------------------------------------------------------------------------------------


def test_no_network_import_in_the_component_reuse_matrix_module(monkeypatch) -> None:
    module_path = REPO_ROOT / "src" / "hayes_verify" / "demo0_component_reuse_matrix.py"
    module_name = "hayes_verify.demo0_component_reuse_matrix"

    recon.assert_no_network_reach(module_path, module_name, monkeypatch)

    with pytest.raises(AssertionError):
        recon.assert_no_network_reach(
            _TOPLEVEL_NETWORK_FIXTURE, "fixtures.violator_toplevel_network", monkeypatch
        )
    with pytest.raises(AssertionError):
        recon.assert_no_network_reach(
            _TRANSITIVE_FIRST_PARTY_FIXTURE,
            "fixtures.violator_transitive_first_party",
            monkeypatch,
        )


# ---------------------------------------------------------------------------------------------
# D18-08/D15-09: the SUPERSEDED partition's measured outcome, backed by a named test.
# ---------------------------------------------------------------------------------------------


def test_the_superseded_partition_is_empty_and_stays_empty() -> None:
    """Measured this session: no row in the committed artifact carries `SUPERSEDED`. The
    copy-and-scope descendants (`aa4_git_object_provider.py` -> `stream_git_object_provider.py`
    -> `demo0_git_reader.py`) and the Phase 7 stream adapters over parts of the AA4 surface do
    NOT supersede their ancestors -- supersession (D18-08) requires a published artifact that
    genuinely retires the ancestor, and none does. This test fails the moment any row claims
    `SUPERSEDED` without this docstring having been rewritten to record why."""
    record = _committed_matrix()
    superseded = [
        component
        for component in record["components"]
        if component["classification"] == m.SUPERSEDED
    ]
    assert superseded == [], superseded


# ---------------------------------------------------------------------------------------------
# T-1-28/T-18-73: no Phase 18 document or test file instructs a reader to run an unbound
# interpreter or the bare test-runner console script (plan 18-07 Task 2). Copies the Phase 16/17
# placement convention -- the gate lives in this file, not a new one -- and reuses
# `test_demo0_phase_governance`'s two detector functions by basename, never a second regex.
# ---------------------------------------------------------------------------------------------

_PHASE_EIGHTEEN_DIR = REPO_ROOT / ".planning" / "phases" / "18-aa4-reuse-runtime-gap-classification"
_PHASE_EIGHTEEN_DOCUMENT_GLOB = "18-*.md"
_PHASE_EIGHTEEN_TEST_FILES = (
    "tests/test_demo0_component_reuse_matrix.py",
    "tests/test_demo0_component_reuse_matrix_mutation_kills.py",
    "tests/test_demo0_component_reuse_matrix_schema.py",
    "tests/test_demo0_runtime_gap_matrix.py",
    "tests/test_demo0_runtime_gap_matrix_mutation_kills.py",
    "tests/test_demo0_runtime_gap_matrix_schema.py",
)


def _phase_eighteen_scanned_paths() -> list[Path]:
    paths = sorted(_PHASE_EIGHTEEN_DIR.glob(_PHASE_EIGHTEEN_DOCUMENT_GLOB))
    paths.extend(REPO_ROOT / relative for relative in _PHASE_EIGHTEEN_TEST_FILES)
    return paths


def _phase_eighteen_bare_interpreter_offenders(text: str) -> list[tuple[int, str]]:
    """Reuses `test_demo0_phase_governance`'s own two detector functions by basename -- never a
    second regex (T-1-28)."""
    offenders: list[tuple[int, str]] = []
    previous_line = ""
    for lineno, line in enumerate(text.splitlines(), start=1):
        if _line_has_offending_interpreter(line) or _line_has_offending_runner(
            line, previous_line
        ):
            offenders.append((lineno, line))
        previous_line = line
    return offenders


def test_no_phase_eighteen_plan_invokes_a_bare_python() -> None:
    """T-1-28/T-18-73: no Phase 18 `18-*.md` document (plan, summary, checkpoint, ledger,
    reconciliation, RED-observations, research, context, validation, patterns, discussion log, or
    close-measurements record) or Phase 18 test file instructs a reader to run an unbound
    interpreter or the bare test-runner console script -- the sibling-worktree shadowing hazard
    CLAUDE.md's own Environment invariants section names. Non-vacuous against a synthetic unbound
    invocation, built from fragments so this file's own source never carries the offending shape
    contiguously (the same self-scanning discipline `test_demo0_phase_governance.py` follows)."""
    paths = _phase_eighteen_scanned_paths()
    assert paths != []

    offenders: list[str] = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        for lineno, line in _phase_eighteen_bare_interpreter_offenders(text):
            offenders.append(f"{path.name}:{lineno}: {line}")
    assert offenders == [], offenders

    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"
    synthetic_line = f"{interpreter_word} {module_flag} {runner_word} -q"
    assert _phase_eighteen_bare_interpreter_offenders(synthetic_line) != []


def test_every_phase_eighteen_document_is_reached_by_the_scanner() -> None:
    """T-18-74: the scan surface and the enrolled test-file list cannot drift apart from what is
    actually on disk without failing -- every `18-*.md` document present is covered by the
    scanner, and every file named in `_PHASE_EIGHTEEN_TEST_FILES` genuinely exists."""
    on_disk = set(_PHASE_EIGHTEEN_DIR.glob(_PHASE_EIGHTEEN_DOCUMENT_GLOB))
    assert on_disk != set()
    scanned_docs = {path for path in _phase_eighteen_scanned_paths() if path.suffix == ".md"}
    assert on_disk == scanned_docs

    for relative in _PHASE_EIGHTEEN_TEST_FILES:
        assert (REPO_ROOT / relative).is_file(), relative
