"""Phase 6's D8 closure record generator -- the derived half (Task 2), extended with the pinned
half and the assembly entry points (Task 3).

**What this module produces.** `build_d8_closure_record()` returns a plain dict holding six
top-level sections, split along the line D6-02 draws: three sections are derived fresh from the
live tree every time this module runs (`authorization_ledger.derived`, `module_scope`,
`prior_checkpoint_states`), and three sections are human judgements no generator can produce, so
they are pinned as Python literals in this module's own source
(`authorization_ledger.pinned_counters`, `gap_dispositions`, `scope_confirmation`). Changing a
pinned value therefore requires a deliberate edit to this file, and plan 06-02's golden comparison
turns any undeliberate change into a visible, named failure -- exactly CLAUDE.md's own rule that
prose asserting a control reads exactly like a control until a gate actually checks it.

**What must never enter the derived sections.** No suite pass count, no wall-clock timestamp beyond
the two frozen, committed window bounds that are exempted below, no `git status` count, no ruff or
tool version string. `contains_volatile_measurement` (imported from `aa4_suite_structural_map`,
never reimplemented here) is the executable form of that rule, applied by plan 06-02's own gate.

**Determinism is a hard constraint on every derivation function in this module.** `_module_scope`,
`_authorization_derived`, `counters_from_note`, and `_prior_checkpoint_states` are all pure static
reads of the tree: no clock, no environment variable, no prior run's output, no network. Two
consecutive calls to any one of them in the same process return byte-equal results.
`serialize_d8_closure_record` fixes the exact output bytes with one serializer, matching every other
golden comparison in this repository.

**F1 naming rationale -- why this file is `d8_closure_structural_map.py`, not `aa4_d8_closure_
structural_map.py`.** `tests/test_aa4_suite_lint.py::_derive_aa4_lint_surface` and
`tests/aa4_suite_coverage_analyser.py::derive_test_surface` both glob on the bare `aa4_` /
`test_aa4_` filename prefix under `tests/` with no phase-scoping. A file matching either prefix
would be silently swept into Phase 5's own already-committed, already-closed golden artifact
(`tests/fixtures/aa4_suite/aa4_suite_governance_map.json`) and turn a *closed* phase's own gate red
for a reason that has nothing to do with it. `schemas/` carries no such sweep, which is why
`schemas/aa4_d8_closure_record.schema.json` correctly keeps the `aa4_` prefix for consistency with
every other file in that directory, while every new `tests/*.py` file this phase adds carries the
`d8_closure` prefix instead.

**D5-16 collision clearance, confirmed rather than assumed.** This filename and
`aa4_d8_closure_record.schema.json` were checked against the eleven prior-phase name markers
(`aa4_ctrl039`, `aa4_live_runtime`, `aa4_git_object_provider`, `aa4_governed_result`,
`aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`, `aa4_one_run_authorization`,
`aa4_run_orchestration`, `aa4_run_record_sink`, `aa4_sealed_run_record`) and the two fixture-
directory prefixes (`tests/fixtures/aa4_run_orchestration/`, `tests/fixtures/aa4_runs/`); neither
this file's own name nor `schemas/aa4_d8_closure_record.json` (the future golden artifact, plan
06-02) contains any of them.

**The generation command (named, per `CLAUDE.md`):**

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); \
import d8_closure_structural_map as m; \
m.GOLDEN_PATH.write_text(m.serialize_d8_closure_record(m.build_d8_closure_record()), \
encoding='utf-8')"
```

This is a `tests/`-owned support module, not a test module: it defines no `test_`-prefixed function
and imports no `pytest`. No artifact instance is written by this plan (06-01); plan 06-02 runs the
command above and commits its output.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from aa4_suite_structural_map import contains_volatile_measurement
from test_aa4_launcher_purity import ALLOWED_IMPORTS, FIRST_PARTY, import_closure
from test_aa4_run_orchestration_checkpoint_record import (
    _summary_state as _phase_four_summary_state,
)
from test_aa4_suite_checkpoint_record import _summary_state as _phase_five_summary_state

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "aa4_d8_closure_record.schema.json"
GOLDEN_PATH = REPO_ROOT / "schemas" / "aa4_d8_closure_record.json"
AUTHORIZATION_RECORD = REPO_ROOT / "schemas" / "aa4_one_run_authorization.json"

# Five (filename, enforcing_gate) pairs, in this fixed order. The fifth entry is deliberate:
# `aa4_run_record_sink.py` is NOT among the four modules `handoff.md:25` names as the approved
# static-only implementation scope (`aa4_github_app_launcher.py`, `aa4_live_runtime.py`,
# `aa4_real_evidence.py`, `aa4_run_orchestration.py`) -- and that fact is exactly what D4-15 asks
# the developer to rule on. It is included here, not hidden, because its own purity gate
# (`test_sink_module_is_the_only_writer_in_phase_four`) is itself part of GATE-02's evidence and a
# reviewer needs to see the fifth module's scope alongside the four approved ones to judge D4-15.
REVIEWED_MODULES: tuple[tuple[str, str], ...] = (
    (
        "aa4_github_app_launcher.py",
        "tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted",
    ),
    (
        "aa4_live_runtime.py",
        "tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted",
    ),
    (
        "aa4_real_evidence.py",
        "tests/test_aa4_real_evidence_purity.py::test_real_evidence_import_closure_is_allowlisted",
    ),
    (
        "aa4_run_orchestration.py",
        "tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted",
    ),
    (
        "aa4_run_record_sink.py",
        "tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four",
    ),
)

# Both `window_start_utc` and `window_end_utc` are ISO-8601-shaped and therefore full-match
# `aa4_suite_structural_map._ISO_TIMESTAMP_VALUE_PATTERN` -- but they are frozen transcriptions
# read from the committed `AUTHORIZATION_OF_RECORD` (`schemas/aa4_one_run_authorization.json`),
# never measurements taken by this generator. This is the one honest exemption from the volatility
# guard plan 06-02 builds; that plan's Task 3 proves this exemption is load-bearing rather than a
# loophole, by constructing a control that shows a genuinely volatile value under either of these
# two keys is still caught once the exemption is removed.
VOLATILE_GUARD_EXEMPT_KEYS: tuple[str, ...] = ("window_start_utc", "window_end_utc")

# The four counter labels the frozen `note` field states, each mapped to the artifact key it
# populates. Used by `counters_from_note` to parse the labels out of free text -- these counters
# exist nowhere else as structured fields (D6-09).
_COUNTER_LABELS: tuple[tuple[str, str], ...] = (
    ("issued tokens", "issued_tokens"),
    ("evidence", "evidence"),
    ("results", "results"),
    ("executions", "executions"),
)

# Identity/consistency guards, mirroring the convention every sibling purity test file uses
# (`assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})` in
# `tests/test_aa4_live_runtime_purity.py`, `tests/test_aa4_real_evidence_purity.py`,
# `tests/test_aa4_run_orchestration_purity.py`): if either constant this module cites by name ever
# drifts, fail loudly at import time rather than silently deriving a record against a stale
# assumption.
assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})
assert contains_volatile_measurement({"window_start_utc": "2026-08-27T16:29:37Z"}), (
    "VOLATILE_GUARD_EXEMPT_KEYS assumes window_start_utc's value is volatile-shaped -- if this "
    "assertion ever fails, contains_volatile_measurement's ISO-timestamp pattern has changed and "
    "the exemption's own justification (a real measurement-shaped value that is not, in fact, a "
    "measurement) no longer holds"
)


# The four modules held to the shared `{"__future__", "typing"}` import-closure allowlist by their
# own dedicated `*_import_closure_is_allowlisted` gate -- every sibling purity test file pins this
# identical set via `non_first_party_tops <= ALLOWED_IMPORTS` (see
# `tests/test_aa4_live_runtime_purity.py`, `tests/test_aa4_real_evidence_purity.py`,
# `tests/test_aa4_run_orchestration_purity.py`). `aa4_run_record_sink.py` is deliberately excluded:
# its own enforcing gate, `test_sink_module_is_the_only_writer_in_phase_four`, asserts a different
# property (sole-writer status), not import purity -- consistent with it not being one of the four
# modules `handoff.md:25` names as the approved static-only scope (see the `REVIEWED_MODULES`
# comment above).
_IMPORT_CLOSURE_ALLOWLISTED_MODULES = frozenset(
    filename for filename, gate in REVIEWED_MODULES if "import_closure_is_allowlisted" in gate
)


def _module_scope() -> dict[str, dict[str, object]]:
    """Derive each reviewed module's import closure fresh from the tree via `import_closure`
    (never `assert_pure`): `test_orchestration_import_closure_is_allowlisted` demonstrates
    empirically that `assert_pure` raises on the orchestration module for its one sanctioned
    first-party import, so calling it here would fail on a non-violation. `ALLOWED_IMPORTS` and
    `FIRST_PARTY` are imported so this module's own claim about what the derived `import_closure_
    tops` are judged against cites the real constants, not a restated copy: for the four modules
    `_IMPORT_CLOSURE_ALLOWLISTED_MODULES` names, every non-first-party top must lie within
    `ALLOWED_IMPORTS`, mirroring the check every sibling purity gate already applies to them."""
    scope: dict[str, dict[str, object]] = {}
    for filename, gate in REVIEWED_MODULES:
        source = REPO_ROOT / "src" / "hayes_verify" / filename
        module_name = f"{FIRST_PARTY}.{Path(filename).stem}"
        tops, dynamic = import_closure(source, module_name)
        if filename in _IMPORT_CLOSURE_ALLOWLISTED_MODULES:
            non_first_party_tops = tops - {FIRST_PARTY}
            assert non_first_party_tops <= ALLOWED_IMPORTS, (
                f"{filename}: derived import closure exceeds the allowlist this generator's own "
                f"citation depends on: {sorted(non_first_party_tops - ALLOWED_IMPORTS)}"
            )
        scope[filename] = {
            "import_closure_tops": sorted(tops),
            "dynamic_call_sites": sorted(f"{owner}:{fn}" for owner, fn in dynamic),
            "enforcing_gate": gate,
        }
    return scope


def _authorization_derived() -> dict[str, object]:
    """Read-only derivation of the five structured fields carried by the committed authorization
    of record. Never writes to `AUTHORIZATION_RECORD`; the BOM-tolerant `utf-8-sig` decoding
    matches `tests/test_aa4_one_run_authorization_artifact.py`'s own idiom for reading this file."""
    record = json.loads(AUTHORIZATION_RECORD.read_text(encoding="utf-8-sig"))
    return {
        "authorization_id": record["authorization_id"],
        "status": record["status"],
        "window_start_utc": record["window_start_utc"],
        "window_end_utc": record["window_end_utc"],
        "consumed": record["consumed"],
    }


def counters_from_note(note: str) -> dict[str, int]:
    """Parse the four counter labels out of the frozen `note` free text, one compiled pattern per
    label built from `_COUNTER_LABELS`. Returns only the labels actually found -- a missing label
    yields a dict missing that key, never a defaulted zero, so plan 06-02's divergence gate can
    catch a note that stopped saying something rather than silently treating absence as zero.

    CR-04: each label used to be applied with `pattern.search(note)` -- unanchored, first match
    wins -- so any earlier sentence containing the same label followed by digits shadowed the real
    counter sentence and the real counter was never seen. Measured: the note "No results 0 and no
    executions 0 were carried over from run 001. This authorization expired unused: issued tokens
    0, evidence 0, results 3, executions 1." parsed to exactly `PINNED_LEDGER_COUNTERS`, so the
    gate passed green against a note stating results 3 and executions 1. That is the false-green
    direction, and it matters more here than anywhere else in the phase: this is the only field
    cross-checked against an independent, externally frozen oracle, and the claim it underwrites is
    GATE-04's headline, "AA4 executions = 0".

    Now every occurrence of each label is collected and they must agree. Disagreement raises rather
    than silently preferring one occurrence, so both shadowing directions fail loudly. A left word
    boundary stops a label matching inside a longer word (`subresults 7` is not `results`).
    """
    found: dict[str, int] = {}
    for label, key in _COUNTER_LABELS:
        pattern = re.compile(r"(?<![A-Za-z])" + re.escape(label) + r"\s+(\d+)")
        values = {int(match.group(1)) for match in pattern.finditer(note)}
        if len(values) > 1:
            raise ValueError(
                f"the note states more than one value for {label!r}: {sorted(values)} -- a "
                "counter cross-checked against this note cannot be resolved while the note "
                "disagrees with itself"
            )
        if values:
            found[key] = values.pop()
    return found


def _prior_checkpoint_states() -> dict[str, dict[str, str]]:
    """The **prior recorded** checkpoint states in two closed, frozen phases -- D4-15 (Phase 4) and
    D5-13 (Phase 5) -- read from each phase's own owning SUMMARY via that phase's own checkpoint
    classifier, never re-derived by this module. This function deliberately does not attempt to
    derive Phase 6's own re-presentation outcome: that outcome does not exist until plan 06-07's
    SUMMARY is written, and deriving it here would make the golden comparison drift mid-phase as
    plan 06-07 executes. Both files are read with plain `encoding="utf-8"` (markdown, no BOM
    tolerance used anywhere in this repository for `.md` files)."""
    d4_15_path = REPO_ROOT / ".planning" / "phases" / "04-run-orchestration" / "04-09-SUMMARY.md"
    d5_13_path = (
        REPO_ROOT
        / ".planning"
        / "phases"
        / "05-fixture-test-suite-static-verification"
        / "05-06-SUMMARY.md"
    )
    return {
        "D4-15": {
            "summary_path": ".planning/phases/04-run-orchestration/04-09-SUMMARY.md",
            "state": _phase_four_summary_state(d4_15_path.read_text(encoding="utf-8")),
        },
        "D5-13": {
            "summary_path": (
                ".planning/phases/05-fixture-test-suite-static-verification/05-06-SUMMARY.md"
            ),
            "state": _phase_five_summary_state(d5_13_path.read_text(encoding="utf-8")),
        },
    }


def strip_exempt_keys(value: object) -> object:
    """Recursive copy of `value` with every dict key in `VOLATILE_GUARD_EXEMPT_KEYS` removed at any
    depth; recurses through dicts and lists. Used only by plan 06-02's volatility gate --
    `contains_volatile_measurement` is imported into this module so the exemption and the predicate
    it exempts values from live next to each other, and this docstring can cite the predicate by
    its real name rather than restating its behaviour."""
    if isinstance(value, dict):
        return {
            key: strip_exempt_keys(sub_value)
            for key, sub_value in value.items()
            if key not in VOLATILE_GUARD_EXEMPT_KEYS
        }
    if isinstance(value, list):
        return [strip_exempt_keys(item) for item in value]
    return value


# ---------------------------------------------------------------------------------------------
# The pinned half (Task 3): human judgements no generator can produce. Each is a Python literal
# in this module's own source, so changing one requires a deliberate source edit, and plan
# 06-02's golden comparison turns any undeliberate change into a visible, named failure (D6-02).
# ---------------------------------------------------------------------------------------------

# The four counters GATE-04 headlines, pinned here because they exist ONLY as free text inside
# `schemas/aa4_one_run_authorization.json`'s frozen `note` field -- no structured field carries
# them (D6-09). Plan 06-02's divergence gate cross-checks these against `counters_from_note`
# applied to the real note text, so a drift between the two surfaces fails rather than passes
# quietly.
#
# `handoff.md:23` and `state_update_new.md:7` both list a FIFTH counter ("Bluto content access:
# 0") that the frozen authorization-of-record note omits entirely. The four-counter form below is
# pinned because it is the form GATE-04 headlines and the form the authorization of record
# actually carries; the five-versus-four discrepancy across sources is stated as a limitation in
# `docs/aa4-d8-corrected-readiness-declaration.md` (plan 06-04) rather than resolved here.
PINNED_LEDGER_COUNTERS: dict[str, int] = {
    "issued_tokens": 0,
    "evidence": 0,
    "results": 0,
    "executions": 0,
}

# Exactly four entries, one per prior D8 gap ROADMAP.md's Phase 6 criterion 3 names. D6-05: no
# verdict stands bare -- every entry carries named `enforcing_evidence` and a `residuals` field,
# even when `disposition` is `"closed"`. Keys deliberately avoid the substring `blocked_run`: it
# is a member of `aa4_suite_structural_map.VOLATILE_KEY_MARKERS` and would trip plan 06-02's
# volatility guard on a key that is not in fact volatile.
PINNED_GAP_DISPOSITIONS: dict[str, dict[str, str]] = {
    "dedicated_launcher": {
        "roadmap_wording": "dedicated launcher",
        "handoff_source_gap": (
            "handoff.md:24, item 1 of 3: 'no dedicated GitHub App launcher'"
        ),
        "disposition": "closed",
        "enforcing_evidence": (
            "tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted; "
            ".planning/phases/01-github-app-launcher/01-VERIFICATION.md at 5/5"
        ),
        "residuals": (
            "Phase 1's checkpoint was fabricated by an executing agent and retracted in commit "
            "055f37e936, then later genuinely ruled on by the developer on 2026-08-28. "
            "01-06-SUMMARY.md and 01-VERIFICATION.md still carry self-contradictory 'NOT "
            "DELIVERED' / 'Human half: ABSENT' text in other sections alongside the genuine "
            "ruling -- flagged here, deliberately not edited as a side effect of this phase."
        ),
    },
    "ctrl039_dual_source_binding": {
        "roadmap_wording": "CTRL-039 dual-source binding",
        "handoff_source_gap": (
            "handoff.md:24, item 2 of 3 (first half): 'CTRL-039 needs both a live environment "
            "source and a frozen local binding object'"
        ),
        "disposition": "closed",
        "enforcing_evidence": (
            "tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted; "
            "tests/test_aa4_live_runtime.py::test_operator_reviewer_collision_blocks; "
            ".planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-VERIFICATION.md at 5/5, "
            "round two after remediation"
        ),
        "residuals": (
            "Still-open review findings WR-01, WR-03, WR-06, WR-07, WR-08 and IN-01 through "
            "IN-05; an unresolved conflict between the two recorded target revisions; and the "
            "GitObjectSnapshotProvider dead export, with no authorized live composition root to "
            "wire it into."
        ),
    },
    "get_only_evidence": {
        "roadmap_wording": "GET-only evidence",
        "handoff_source_gap": (
            "handoff.md:24, item 2 of 3 (second half): 'while the collector supports GET only'"
        ),
        "disposition": "closed",
        "enforcing_evidence": (
            "tests/test_aa4_live_runtime.py::test_non_get_request_rejected; "
            "tests/test_aa4_real_evidence_purity.py::"
            "test_real_evidence_import_closure_is_allowlisted; "
            ".planning/phases/03-real-evidence-acquisition/03-VERIFICATION.md at 4/4"
        ),
        "residuals": (
            "WR-02: a whitespace-only repository_path_or_url passes both the provenance-stamp "
            "check and contract conformance. Left open by explicit developer scope decision "
            "(03-REMEDIATION.md)."
        ),
    },
    "sealed_blocked_record_persistence": {
        "roadmap_wording": "blocked-run sealing",
        "handoff_source_gap": (
            "handoff.md:24, item 3 of 3: 'persistence cannot seal a complete blocked run'"
        ),
        # This value is `explicitly still open` because D6-06's completion semantics say so when
        # the ruling has not been given. It must not be changed to `closed` by any task in plans
        # 06-01 through 06-06. Plan 06-07 changes it only if, and only after, a developer's
        # verbatim ruling is recorded under the D4-15 ruling heading.
        "disposition": "explicitly still open",
        "enforcing_evidence": (
            "capability: tests/test_aa4_run_orchestration_purity.py::"
            "test_sink_module_is_the_only_writer_in_phase_four. The scope judgement's own record "
            "is .planning/phases/04-run-orchestration/04-09-SUMMARY.md, at RULING NOT PERFORMED."
        ),
        "residuals": (
            "D4-15's scope judgement on the write capability and the PASS-capable aggregation is "
            "unperformed and re-presented at Phase 6 GATE-02. WR-06 is escalated: its cited reach "
            "control never actually fires against the path-containment guard it names."
        ),
    },
}

# Exactly three entries, transcribing ROADMAP Phase 6 criterion 2's three parenthetical clauses.
PINNED_SCOPE_CONFIRMATION: dict[str, dict[str, object]] = {
    "no_live_network_calls": {
        "confirmed": True,
        "enforcing_evidence": (
            "tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted; "
            "tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted; "
            "tests/test_aa4_real_evidence_purity.py::"
            "test_real_evidence_import_closure_is_allowlisted; "
            "tests/test_aa4_run_orchestration_purity.py::"
            "test_orchestration_import_closure_is_allowlisted; tests/test_aa4_suite_offline.py"
        ),
        "entailment_only_modules": [],
        "residuals": "",
    },
    "no_persistence_beyond_sealed_blocked_records": {
        "confirmed": True,
        "enforcing_evidence": (
            "tests/test_aa4_run_orchestration_purity.py::"
            "test_sink_module_is_the_only_writer_in_phase_four"
        ),
        "entailment_only_modules": [],
        "residuals": (
            "Whether this one write capability lies inside the approved static-only scope is "
            "D4-15's own unperformed judgement, not a fact this gate settles."
        ),
    },
    "no_evidence_promotion_into_the_ems_authoritative_set": {
        "confirmed": True,
        "enforcing_evidence": (
            "tests/test_aa4_real_evidence_purity.py::"
            "test_no_phase_three_file_reaches_a_promotion_surface; "
            "tests/test_aa4_real_evidence_purity.py::test_phase_three_emits_no_evaluation_result; "
            "tests/test_aa4_run_orchestration_purity.py::"
            "test_no_phase_four_file_reaches_a_promotion_surface; "
            "tests/test_aa4_run_orchestration_purity.py::test_phase_four_emits_no_evaluation_result"
        ),
        # Exactly these two: no promotion-surface or evaluation-result gate exists by name for
        # Phase 1 or Phase 2. The property holds for them only as an entailment of their own
        # import-closure purity gate (ALLOWED_IMPORTS == {"__future__", "typing"} structurally
        # forecloses any capability to reach a promotion API).
        "entailment_only_modules": ["aa4_github_app_launcher.py", "aa4_live_runtime.py"],
        "residuals": (
            "For aa4_github_app_launcher.py and aa4_live_runtime.py, no-promotion-surface and "
            "no-evaluation-result hold only as an entailment of each module's own import-closure "
            "purity gate, never as a directly-named check. This repository's convention is "
            "copy-and-scope, never widen a prior phase's gate, so no new gate is written for "
            "either closed phase; the entailment is recorded here in words instead."
        ),
    },
}


def build_d8_closure_record() -> dict[str, object]:
    """Assemble the six top-level sections. Every derived key is populated by calling one of this
    module's own derivation functions; every pinned key references one of the three pinned
    literals above. Returns copies of the pinned literals, not the literals themselves, so a
    caller mutating the result cannot corrupt this module's own state."""
    return {
        "record_kind": "D8_CLOSURE_RECORD",
        "authorization_ledger": {
            "derived": _authorization_derived(),
            "pinned_counters": dict(PINNED_LEDGER_COUNTERS),
            "counter_source": (
                "The four counters are pinned by equality against the free-text note field of "
                "schemas/aa4_one_run_authorization.json; no structured field on that record "
                "carries them."
            ),
        },
        "module_scope": _module_scope(),
        "gap_dispositions": {
            key: dict(value) for key, value in PINNED_GAP_DISPOSITIONS.items()
        },
        "scope_confirmation": {
            key: {
                field: (list(field_value) if isinstance(field_value, list) else field_value)
                for field, field_value in value.items()
            }
            for key, value in PINNED_SCOPE_CONFIRMATION.items()
        },
        "prior_checkpoint_states": _prior_checkpoint_states(),
    }


def serialize_d8_closure_record(mapping: dict[str, object]) -> str:
    """The one fixed serializer every golden comparison in this phase uses, copied verbatim from
    `aa4_suite_structural_map.serialize_structural_map`. `sort_keys=True` makes byte ordering
    independent of any dict's insertion order; the trailing newline matches this repository's own
    golden-fixture convention."""
    return json.dumps(mapping, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
