"""EVALUATE-01's collector half: the twenty-one profiled controls' narrow evidence bundles.

**Import allowlist, and why it is narrower than D25-04's ruling text alone would allow.** This
module's only first-party import is `hayes_verify.demo1a_evidence_acquisition`, called exactly
once per run through its public entry point, `acquire_repository_evidence`. Orchestrator decision
OQ1 (2026-09-22, taken under the developer's standing ruling of 2026-09-17 -- not a developer
ruling) keeps this module out of `hayes_verify.demo1a_contracts` as well: that module's own
transitive closure reaches a filesystem-capable call site (`aa4_run_record_sink.open`), which is
transitively reachable capability this layer's whole purpose -- capability-free evidence
consumption -- exists to not carry. This module therefore spells the vocabulary tokens it needs
(the governed-stop codes below) as pinned local constants rather than importing them, and the test
module -- which imports `demo1a_contracts` freely -- proves by membership that nothing here needs
what it does not import. The three enforcing tests are
`test_the_collector_direct_first_party_imports_are_the_declared_seam`,
`test_the_collector_import_closure_is_allowlisted` and
`test_the_collector_does_not_import_its_providers`, all in
`tests/test_demo1a_control_collectors.py`. As with every zero-argument-seam module in this phase,
an import-closure check alone does not prove zero capability -- the four seams
`acquire_repository_evidence` declares are injected, zero-argument callables whose own contract is
proven in `tests/test_demo1a_evidence_acquisition.py`; this module's own claim rests on that proof
together with the import-set check, not on the import-set check alone.

**One seam call per run (D25-04).** `assemble_control_evidence` calls
`acquisition.acquire_repository_evidence` exactly once, looked up as a module attribute at call
time so a test can count the calls, and reads only its public return value: `records`,
`missing_paths`, `acquired_controls` and `unacquired_controls`. It never re-derives what that seam
already computed.

**Stated limit, carried from Phase 24 and not widened here.**
Records associate with a control by evidence-source class, not per control.
Two sibling controls of the same class receive identical record tuples. Deciding which record
answers which control is an evaluator concern for a later phase; nothing here claims per-control
coverage.

**The binding table, and how an unknown control id is handled (D25-02).** `CONTROL_BINDINGS` is
the approved profile's 21 `(control_id, collector_id, evaluator_id)` triples, transcribed and
sorted by `control_id`; `test_the_binding_table_equals_the_approved_profile` proves the two agree.
Each bound control has exactly one top-level `collector_ems_ctrl_NNN` function, each delegating in
one line to `_class_evidence_bundle`. `control_binding` is a plain dict lookup guarded by an
`isinstance` check, so an unhashable or unknown `control_id` is a governed stop --
`COLLECTOR_BINDING_ABSENT` -- never a `KeyError` or a `TypeError`.

**One profile-seam call, wrapped rather than called twice.** `assemble_control_evidence` calls
`profile_provider` exactly once, through the total wrapper `_answer_of`, because the profile's own
per-control entries (their declared `collector_id`/`evaluator_id`, checked against the binding
table) are needed here as well as inside `acquire_repository_evidence`. The captured answer is
handed to the acquisition seam as a zero-argument closure that simply returns it, so the real
profile seam is invoked exactly once overall even though two call sites read the answer.

**This module assigns no outcome and consumes no profile around the Phase 23 gate.** No name in
this module names `CONTROL_OUTCOMES` or any outcome literal, and none names the approved or
candidate profile document, its schema, or a Phase 21/23 consumption entry point --
`test_the_collectors_module_assigns_no_outcome_and_consumes_no_profile` (Task 3) makes this a
standing test rather than a claim.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_control_collectors.py
"""

from __future__ import annotations

from typing import Final

from hayes_verify import demo1a_evidence_acquisition as acquisition

MODULE_NAME: Final[str] = "demo1a_control_collectors"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "FIXTURES_ONLY"

# The approved profile's 21 (control_id, collector_id, evaluator_id) triples, sorted by
# control_id and transcribed from
# docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json.
# `test_the_binding_table_equals_the_approved_profile` proves this equals the profile read through
# the Phase 23 gate.
# The approved profile's control count, pinned so the check below names a number rather than
# repeating a literal at the call site.
_APPROVED_PROFILE_CONTROL_COUNT: Final[int] = 21

CONTROL_BINDINGS: Final[tuple[tuple[str, str, str], ...]] = (
    ("EMS-CTRL-009", "hayes.collector.ems_ctrl_009", "hayes.evaluator.ems_ctrl_009"),
    ("EMS-CTRL-010", "hayes.collector.ems_ctrl_010", "hayes.evaluator.ems_ctrl_010"),
    ("EMS-CTRL-011", "hayes.collector.ems_ctrl_011", "hayes.evaluator.ems_ctrl_011"),
    ("EMS-CTRL-012", "hayes.collector.ems_ctrl_012", "hayes.evaluator.ems_ctrl_012"),
    ("EMS-CTRL-013", "hayes.collector.ems_ctrl_013", "hayes.evaluator.ems_ctrl_013"),
    ("EMS-CTRL-014", "hayes.collector.ems_ctrl_014", "hayes.evaluator.ems_ctrl_014"),
    ("EMS-CTRL-015", "hayes.collector.ems_ctrl_015", "hayes.evaluator.ems_ctrl_015"),
    ("EMS-CTRL-017", "hayes.collector.ems_ctrl_017", "hayes.evaluator.ems_ctrl_017"),
    ("EMS-CTRL-018", "hayes.collector.ems_ctrl_018", "hayes.evaluator.ems_ctrl_018"),
    ("EMS-CTRL-019", "hayes.collector.ems_ctrl_019", "hayes.evaluator.ems_ctrl_019"),
    ("EMS-CTRL-020", "hayes.collector.ems_ctrl_020", "hayes.evaluator.ems_ctrl_020"),
    ("EMS-CTRL-021", "hayes.collector.ems_ctrl_021", "hayes.evaluator.ems_ctrl_021"),
    ("EMS-CTRL-022", "hayes.collector.ems_ctrl_022", "hayes.evaluator.ems_ctrl_022"),
    ("EMS-CTRL-030", "hayes.collector.ems_ctrl_030", "hayes.evaluator.ems_ctrl_030"),
    ("EMS-CTRL-033", "hayes.collector.ems_ctrl_033", "hayes.evaluator.ems_ctrl_033"),
    ("EMS-CTRL-039", "hayes.collector.ems_ctrl_039", "hayes.evaluator.ems_ctrl_039"),
    ("EMS-CTRL-042", "hayes.collector.ems_ctrl_042", "hayes.evaluator.ems_ctrl_042"),
    ("EMS-CTRL-052", "hayes.collector.ems_ctrl_052", "hayes.evaluator.ems_ctrl_052"),
    ("EMS-CTRL-062", "hayes.collector.ems_ctrl_062", "hayes.evaluator.ems_ctrl_062"),
    ("EMS-CTRL-075", "hayes.collector.ems_ctrl_075", "hayes.evaluator.ems_ctrl_075"),
    ("EMS-CTRL-079", "hayes.collector.ems_ctrl_079", "hayes.evaluator.ems_ctrl_079"),
)


class ControlBindingCardinalityError(ValueError):
    """The binding table's size does not match its pin: an import-time invariant that does not
    hold, never a caller error."""


def _require_binding_cardinality(
    name: str, table: tuple[tuple[str, str, str], ...], expected: int
) -> None:
    """Raise `ControlBindingCardinalityError` unless `table` holds exactly `expected` entries.

    WR-01: a raise rather than an `assert`, because an assert statement is stripped under an
    optimised interpreter and this pin is load-bearing -- a short table would silently drop
    controls from every run. Follows the IN-06 doctrine
    `demo1a_profile_ancestry._require_cardinality` already sets, and is a function rather than an
    inline `if` so the negative control can call it directly with a short and a long table.
    Held against regression by `test_no_phase_twenty_five_module_carries_a_bare_assert`.
    """
    if len(table) != expected:
        raise ControlBindingCardinalityError(
            f"{name} holds {len(table)} controls, expected {expected}"
        )


_require_binding_cardinality(
    "CONTROL_BINDINGS", CONTROL_BINDINGS, _APPROVED_PROFILE_CONTROL_COUNT
)

# Derived from CONTROL_BINDINGS by dict comprehension, never a second literal.
_BINDING_BY_CONTROL: Final[dict[str, tuple[str, str, str]]] = {
    entry[0]: entry for entry in CONTROL_BINDINGS
}

# Governed-stop codes, each a constant whose value equals its own name.
COLLECTOR_BINDING_ABSENT: Final[str] = "COLLECTOR_BINDING_ABSENT"
COLLECTOR_PROFILE_ENTRY_ABSENT: Final[str] = "COLLECTOR_PROFILE_ENTRY_ABSENT"
COLLECTOR_BINDING_DISAGREES_WITH_PROFILE: Final[str] = "COLLECTOR_BINDING_DISAGREES_WITH_PROFILE"

_COLLECTOR_ID_PREFIX: Final[str] = "hayes.collector."

# CR-01. The evidence-source class the acquisition seam's `missing_paths` describes. Pinned as a
# local constant rather than imported, per OQ1; `test_the_repository_evidence_class_token_agrees`
# asserts it is a member of `acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES`, so it cannot drift.
_REPOSITORY_EVIDENCE_CLASS: Final[str] = "EMS_REPOSITORY_EVIDENCE"


def _collector_function_name(collector_id: object) -> str | None:
    """Map `hayes.collector.ems_ctrl_NNN` to `collector_ems_ctrl_NNN`, and anything else to
    `None`. Total: never raises for any input shape."""
    if not isinstance(collector_id, str) or not collector_id.startswith(_COLLECTOR_ID_PREFIX):
        return None
    suffix = collector_id[len(_COLLECTOR_ID_PREFIX) :]
    if not suffix:
        return None
    return f"collector_{suffix}"


def _answer_of(seam: object) -> object:
    """Exception-containing call wrapper, in `_call_seam`'s shape (D24-07's precedent, reproduced
    rather than imported per D25-04's import boundary): call `seam` once and never let anything it
    raises, or any non-dict shape it returns, escape as anything other than `None`.

    This module assigns no outcome, so there is no code to return alongside the failure -- a
    `None` answer is handled by every reader below as "the profile did not usefully answer",
    consistent with how `acquire_repository_evidence`'s own `_call_seam` treats the same shape.
    """
    try:
        result = seam()  # type: ignore[operator]
    except Exception:  # noqa: BLE001 -- a provider exception must never propagate
        return None
    return result if isinstance(result, dict) else None


def _profile_entries_by_control(profile_answer: object) -> dict[str, dict]:
    """Every profiled control's own dict, keyed by its `control_id`, read from the profile
    seam's answer. Total: any other shape yields an empty mapping."""
    if not isinstance(profile_answer, dict):
        return {}
    controls = profile_answer.get("controls")
    if not isinstance(controls, (tuple, list)):
        return {}
    entries: dict[str, dict] = {}
    for control in controls:
        if isinstance(control, dict) and isinstance(control.get("control_id"), str):
            entries[control["control_id"]] = control
    return entries


def _matching_partition_entry(
    partition: object, control_id: str
) -> dict | None:
    """The entry of an `acquired_controls`/`unacquired_controls` partition sequence whose
    `control_id` matches, or `None` if the sequence is not iterable in that shape or holds no
    such entry."""
    if not isinstance(partition, (tuple, list)):
        return None
    for entry in partition:
        if isinstance(entry, dict) and entry.get("control_id") == control_id:
            return entry
    return None


def _class_evidence_bundle(
    control_id: str, acquisition_result: dict, profile_entry: object
) -> dict:
    """The one narrow evidence bundle a collector hands its evaluator (D25-04). Total: no input
    shape makes this raise.

    Reads only `acquisition_result`'s public keys (`acquired_controls`, `unacquired_controls`,
    `records`, `missing_paths`, `state`, `primary_reason`) -- never `_control_partition` or any
    other underscored helper of `demo1a_evidence_acquisition`.
    """
    binding = _BINDING_BY_CONTROL.get(control_id) if isinstance(control_id, str) else None
    if binding is None:
        collector_id: str | None = None
        evaluator_id: str | None = None
        binding_problem: str | None = COLLECTOR_BINDING_ABSENT
    else:
        _, collector_id, evaluator_id = binding
        if not isinstance(profile_entry, dict):
            binding_problem = COLLECTOR_PROFILE_ENTRY_ABSENT
        elif (
            profile_entry.get("collector_id") != collector_id
            or profile_entry.get("evaluator_id") != evaluator_id
        ):
            binding_problem = COLLECTOR_BINDING_DISAGREES_WITH_PROFILE
        else:
            binding_problem = None

    result = acquisition_result if isinstance(acquisition_result, dict) else {}

    acquired_entry = _matching_partition_entry(result.get("acquired_controls"), control_id)
    unacquired_entry = _matching_partition_entry(result.get("unacquired_controls"), control_id)

    acquisition_attempted: bool | None = None
    evidence_source_class: str | None = None
    record_ids: tuple[str, ...] = ()
    if acquired_entry is not None:
        acquisition_attempted = True
        evidence_source_class = acquired_entry.get("evidence_source_class")
        ids = acquired_entry.get("evidence_record_ids")
        record_ids = tuple(entry for entry in ids if isinstance(entry, str)) if isinstance(
            ids, (tuple, list)
        ) else ()
    elif unacquired_entry is not None:
        acquisition_attempted = False
        evidence_source_class = unacquired_entry.get("evidence_source_class")

    all_records = result.get("records")
    records = (
        tuple(
            record
            for record in all_records
            if isinstance(record, dict) and record.get("evidence_record_id") in record_ids
        )
        if record_ids and isinstance(all_records, (tuple, list))
        else ()
    )

    # CR-01. The seam returns ONE repository-provider-scoped `missing_paths`. Narrow it to the
    # class it actually describes, exactly as `records` above is narrowed to this control's own
    # record ids. Without this, `demo1a_control_evaluators._missing_evidence` -- which fires on any
    # non-empty `missing_paths` -- judges the two EMS_PLATFORM_EVIDENCE controls EVIDENCE_MISSING
    # for the repository's absent paths, and the rationale quotes paths irrelevant to them.
    # Proven by `test_repository_missing_paths_do_not_reach_other_class_bundles`.
    missing_paths: tuple[object, ...] = ()
    if evidence_source_class == _REPOSITORY_EVIDENCE_CLASS:
        raw_missing_paths = result.get("missing_paths")
        missing_paths = (
            tuple(raw_missing_paths) if isinstance(raw_missing_paths, (tuple, list)) else ()
        )

    return {
        "control_id": control_id,
        "collector_id": collector_id,
        "evaluator_id": evaluator_id,
        "profile_entry": profile_entry if isinstance(profile_entry, dict) else None,
        "evidence_source_class": evidence_source_class,
        "acquisition_attempted": acquisition_attempted,
        "records": records,
        "missing_paths": missing_paths,
        "acquisition_state": result.get("state"),
        "acquisition_primary_reason": result.get("primary_reason"),
        "binding_problem": binding_problem,
    }


def control_binding(control_id: object) -> dict:
    """The binding for `control_id`, a plain `.get` lookup guarded by an `isinstance` check first
    so an unhashable argument (a list, a dict) can never raise `TypeError`. An unknown or
    non-string id returns a dict carrying `COLLECTOR_BINDING_ABSENT`, never a `KeyError`."""
    binding = _BINDING_BY_CONTROL.get(control_id) if isinstance(control_id, str) else None
    if binding is None:
        return {
            "control_id": control_id,
            "collector_id": None,
            "evaluator_id": None,
            "binding_problem": COLLECTOR_BINDING_ABSENT,
        }
    found_control_id, collector_id, evaluator_id = binding
    return {
        "control_id": found_control_id,
        "collector_id": collector_id,
        "evaluator_id": evaluator_id,
        "binding_problem": None,
    }


# ---------------------------------------------------------------------------------------------
# The 21 collector functions (D25-02: one small function per control), each delegating in one
# line to `_class_evidence_bundle` with its own literal control id.
# ---------------------------------------------------------------------------------------------


def collector_ems_ctrl_009(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-009", acquisition_result, profile_entry)


def collector_ems_ctrl_010(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-010", acquisition_result, profile_entry)


def collector_ems_ctrl_011(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-011", acquisition_result, profile_entry)


def collector_ems_ctrl_012(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-012", acquisition_result, profile_entry)


def collector_ems_ctrl_013(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-013", acquisition_result, profile_entry)


def collector_ems_ctrl_014(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-014", acquisition_result, profile_entry)


def collector_ems_ctrl_015(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-015", acquisition_result, profile_entry)


def collector_ems_ctrl_017(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-017", acquisition_result, profile_entry)


def collector_ems_ctrl_018(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-018", acquisition_result, profile_entry)


def collector_ems_ctrl_019(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-019", acquisition_result, profile_entry)


def collector_ems_ctrl_020(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-020", acquisition_result, profile_entry)


def collector_ems_ctrl_021(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-021", acquisition_result, profile_entry)


def collector_ems_ctrl_022(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-022", acquisition_result, profile_entry)


def collector_ems_ctrl_030(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-030", acquisition_result, profile_entry)


def collector_ems_ctrl_033(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-033", acquisition_result, profile_entry)


def collector_ems_ctrl_039(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-039", acquisition_result, profile_entry)


def collector_ems_ctrl_042(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-042", acquisition_result, profile_entry)


def collector_ems_ctrl_052(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-052", acquisition_result, profile_entry)


def collector_ems_ctrl_062(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-062", acquisition_result, profile_entry)


def collector_ems_ctrl_075(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-075", acquisition_result, profile_entry)


def collector_ems_ctrl_079(acquisition_result: dict, profile_entry: object) -> dict:
    return _class_evidence_bundle("EMS-CTRL-079", acquisition_result, profile_entry)


def assemble_control_evidence(
    *,
    profile_provider: acquisition.ProfileProvider,
    target_provider: acquisition.TargetProvider,
    repository_evidence_provider: acquisition.RepositoryEvidenceProvider,
    platform_evidence_provider: acquisition.PlatformEvidenceProvider,
) -> dict:
    """Assemble all 21 controls' evidence bundles from exactly one acquisition run (D25-04).

    `profile_provider` is called exactly once, through `_answer_of`, because its answer is needed
    twice: once here, to look up each control's own profile entry, and once inside
    `acquire_repository_evidence`, which needs it to build `acquired_controls`/
    `unacquired_controls`. The captured answer is wrapped in a zero-argument closure that simply
    returns it, so the real seam is invoked exactly once overall even though both call sites read
    it. `acquisition.acquire_repository_evidence` is looked up as a module attribute at call time,
    so a test can count the calls; it is called exactly once, and its four seams -- one of them
    the wrapping closure -- are therefore each invoked exactly once as well
    (`test_the_collectors_call_the_acquisition_seam_once_per_run`).

    Every collector function is resolved by name through `globals()`, from `CONTROL_BINDINGS`
    (D25-02), and called with the same acquisition result and that control's own profile entry
    (or `None`). No collector call, and no seam call, can make this function raise: `_answer_of`
    and `_class_evidence_bundle` are both total, and `acquire_repository_evidence` itself never
    raises for a governance-relevant condition.
    """
    profile_answer = _answer_of(profile_provider)
    entries_by_control = _profile_entries_by_control(profile_answer)

    def _profile_closure() -> object:
        return profile_answer

    acquisition_result = acquisition.acquire_repository_evidence(
        profile_provider=_profile_closure,
        target_provider=target_provider,
        repository_evidence_provider=repository_evidence_provider,
        platform_evidence_provider=platform_evidence_provider,
    )

    namespace = globals()
    control_evidence: list[dict] = []
    for control_id, collector_id, _evaluator_id in CONTROL_BINDINGS:
        function_name = _collector_function_name(collector_id)
        collector_function = namespace.get(function_name) if function_name else None
        profile_entry = entries_by_control.get(control_id)
        if callable(collector_function):
            bundle = collector_function(acquisition_result, profile_entry)
        else:
            bundle = _class_evidence_bundle(control_id, acquisition_result, profile_entry)
        control_evidence.append(bundle)

    return {
        "schema_version": SCHEMA_VERSION,
        "module": MODULE_NAME,
        "mode": MODE,
        "acquisition_state": acquisition_result.get("state"),
        "acquisition_primary_reason": acquisition_result.get("primary_reason"),
        "missing_paths": acquisition_result.get("missing_paths"),
        "control_evidence": tuple(control_evidence),
    }
