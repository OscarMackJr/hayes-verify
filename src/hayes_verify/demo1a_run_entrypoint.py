"""ENTRY-01: the one stable orchestration entry point -- a library function and a module-execution
(`-m`) surface over the same implementation (D26-02).

This module composes five already-shipped seams -- `demo1a_target_resolution.
require_resolved_target`, `demo1a_profile_approval_gate.require_approved_profile`,
`demo1a_control_collectors.assemble_control_evidence`, `demo1a_control_evaluators.
evaluate_every_control` and `demo1a_control_evaluators.run_status_of` -- plus plan 26-02's
`demo1a_assessment_package_writer.seal_package`. It adds no business logic of its own: every
governance decision (a refusal code, an outcome, a per-control result) is made by one of those six
functions; this module's own job is composing their outputs into one schema-valid assessment
package, sealing it, and reporting the outcome.

**The module-execution surface's two outputs (D26-02, CR-04, WR-05; plan 26-10).** When the run
sealed a package, stdout carries exactly the sealed `package.json` bytes, written in binary to
`sys.stdout.buffer`, so no platform newline translation applies:
`tests/test_demo1a_run_entrypoint.py::
test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file` compares a real
child process's stdout with the sealed file. When nothing was sealed -- a seal refusal, or a clock
refusal -- stdout carries nothing at all, and no unsealed package is ever printed. A one-line JSON
marker with `"sealed": false`, the exit code and every refusal code goes to stderr instead. That
contract is unchanged by plan 26-13; the marker may now carry `"seal_refusal":
"PATH_OUTSIDE_ROOT"`.

**Every package seals under the run-output root (R26-02, IN-05; plan 26-13).** R26-02 is the
developer's ruling in `26-CLOSE-RULINGS.md`. `RUN_OUTPUT_ROOT` is `evidence/demo1a_runs/` under
`REPOSITORY_ROOT` -- D4's gitignored run-output root, off the credential sweep. With no run root,
a run seals at `evidence/demo1a_runs/<run_id>/package.json`; the directory is not printed, and is
derivable from the `run_id` inside the sealed bytes. An explicit run root is accepted only when it
resolves lexically to the run-output root or below it; anything else is refused
`PATH_OUTSIDE_ROOT` with `EXIT_SEAL_REFUSED` (unless a stage refusal governs), before the writer is
called, so nothing is written outside. The writer's seal root is always the run-output root itself,
so a link under it that escapes it is refused `PATH_OUTSIDE_ROOT` by the writer's own confinement
walk. Two default runs in the same clock second over the same inputs share a `run_id` (D26-05), so
the second is refused `PACKAGE_ALREADY_SEALED` and the first package is untouched. Where the check
lives, the per-run directory and the reuse of the existing refusal vocabulary are planner decisions
1 to 3 of `26-13-PLAN.md`, not developer rulings. Under R26-05 (plan 26-14), a run-output root that
is, or has an existing ancestor that is, a link or a path not resolving to itself is refused
`PATH_OUTSIDE_ROOT` by `_require_unlinked_output_root` before anything is written.

**`src/hayes_verify/cli.py` and `src/hayes_verify/orchestration.py` are frozen (D26-02).** Neither
is opened for writing anywhere in this phase; this module is the new surface, proven byte-unchanged
by `tests/test_demo1a_run_entrypoint.py::
test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged` against a pinned
revision.

**The two evidence seams and the clock are injected; the profile seam, the target seam and the
applicability records are not (CR-01, plan 26-09).** `run_assessment` never constructs a
`RepositoryEvidenceSource`, a `PlatformEvidenceSource`, or a live clock read inside its own body --
those are built once, on the caller's side of the seam, by `build_fixture_providers` and `main`.
The profile seam and the target seam the collectors receive, and the applicability records the
evaluators receive, are built inside `_run_pipeline` from the documents the two gates returned, so
D23-18(a)/SEC-23-01 holds in fact and not only by name: the collectors and evaluators consume only
what the Phase 23 gate and target resolution approved. No caller can supply a disagreeing seam.
`run_assessment` itself only calls the six pure/injected functions above and `seal_package`, and
never opens a file for writing except through `seal_package`.

**Evidence `recorded_at_utc` is the contracted commit's committer instant (CR-05, plan 26-11).**
`main` never stamps an evidence record with the run clock. `fixture_evidence_recorded_at_utc`
derives the instant from the contracted commit object, which the commit SHA `target_binding`
records already commits to, so two real runs over unchanged fixtures produce identical evidence
records. `21-DECISION-RECORD.md` § D3 records, as a measured fact the D3 ruling was made against
and not as a ruling itself, that `evidence_records[*].recorded_at_utc` "is a fixture-authored
constant … not a build-time stamp, so it is not proposed as volatile"; this derivation keeps that
fact true without a fourth volatile pointer. The platform recorded-response records carry the same
committer instant: that is an **orchestrator decision (2026-09-24), not a developer ruling**,
recorded in `deferred-items.md` as DI-26-07 for disclosure to the developer at phase close. The run
clock (`default_clock`) is referenced exactly once, as `run_assessment`'s `clock` argument, and
drives only D3's three pointers.

**The authority anchor is this repository (WR-07, plan 26-09).** The Phase 23 gate authenticates
the profile's ruling record against `REPOSITORY_ROOT`, and `hayes_commit` is `REPOSITORY_ROOT`'s own
HEAD. Neither the library function nor the module-execution surface takes a repository root.

**A refusal at any pipeline stage still seals a schema-valid package that records the refusal,
rather than raising out of the transaction.** The one refusal that cannot be sealed is a malformed
clock instant (`EXIT_RUN_CLOCK_REFUSED`), because no schema-valid package can carry it; see
`_run_pipeline` for every exit code. `run_assessment` wraps target resolution and profile
consumption in one `try`, naming each concrete refusal type; a stage refusal short-circuits the
remaining stages (an empty `control_results`, all six `per_state_counts` at zero, `run_status`
derived from that empty tuple through `run_status_of` -- always `NO_CONTROL_RESOLVED`) and records
the refusal in `known_limitations` instead of letting the exception escape. `demo1a_control_
collectors`/`demo1a_control_evaluators` are never reached for a refused run.

**PACKAGE-03 (plan 26-04): determinism and non-vacuity.** `packages_agree_except_volatile` reuses
`demo0_summary.strip_volatile_fields` by import, called with `PACKAGE_VOLATILE_FIELD_POINTERS`
(D3's three RFC 6901 pointers) in place of its own `demo0`-shaped default -- the pointer walker
(`_delete_json_pointer`) is never restated (T-26-42). This is a disclosed import-closure widening
for this already-deliberately-impure module: `demo0_summary` transitively pulls in `argparse`,
`os`, `sys` and the subprocess-capable `stream_git_object_provider` git reader. The collectors and
evaluators are held away from this closure by the import denylists plan 26-05 widens (T-26-45);
neither pure module imports this module or `demo0_summary`.

**ENTRY-02 (plan 26-04): replay.** `replay_sealed_package` re-executes the same stage
composition `run_assessment` uses (`_run_pipeline`, never a second, parallel pipeline). Its two
content inputs come from the sealed package's own `target_binding.target_contract` and
`authority_binding.supported_control_profile`; the registry, the run root, the clock, the two
evidence seams and the EMS repository root come from the caller (a planner decision, not a
developer ruling; see `replay_sealed_package`). Replay **re-executes** the collectors and evaluators
from those inputs (D26-03); re-verifying the sealed package's own stored results was offered for
D26-03 and not selected, so a later phase wanting that leg needs its own ruling.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m hayes_verify.demo1a_run_entrypoint --help
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_run_entrypoint.py
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections.abc import Mapping
from datetime import UTC, datetime
from pathlib import Path
from typing import Final, Protocol

from hayes_verify import demo0_summary
from hayes_verify import demo1a_applicability_resolution as applicability_resolution
from hayes_verify import demo1a_assessment_package_writer as writer
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_control_collectors as collectors
from hayes_verify import demo1a_control_evaluators as evaluators
from hayes_verify import demo1a_evidence_acquisition as acquisition
from hayes_verify import demo1a_git_reader as git_reader
from hayes_verify import demo1a_platform_evidence_provider as platform_evidence_provider
from hayes_verify import demo1a_profile_approval_gate as profile_approval_gate
from hayes_verify import demo1a_repository_evidence_provider as repository_evidence_provider
from hayes_verify import demo1a_target_resolution as target_resolution

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

# R26-02 (developer ruling, `26-CLOSE-RULINGS.md`): every package this module seals lands under
# D4's gitignored run-output root. The precedent is `aa4_run_record_sink.EVIDENCE_RUNS_DIR`. Read
# at call time through `_run_output_root`, never bound as a default argument, so a test can
# redirect it (planner decision 1 of `26-13-PLAN.md`).
RUN_OUTPUT_ROOT: Final[Path] = REPOSITORY_ROOT / "evidence" / "demo1a_runs"


def _run_output_root() -> Path:
    """The module's `RUN_OUTPUT_ROOT`, read at call time."""
    return RUN_OUTPUT_ROOT


def _run_root_segments(run_root: Path, *, output_root: Path) -> tuple[str, ...]:
    """`run_root`'s path segments relative to `output_root`, or a `PATH_OUTSIDE_ROOT` refusal when
    it does not resolve there (R26-02; planner decision 3 of `26-13-PLAN.md`).

    Lexical only: `os.path.abspath` normalises `..` segments and never follows a link, and
    containment is `Path` equality or `.parents` membership, never a string prefix, so a Windows
    path compares case-insensitively. No filesystem call is made here. Following links is the
    writer's job: its confinement walk, rooted at `output_root`, refuses a link that escapes it."""
    candidate = Path(os.path.abspath(run_root))
    root = Path(os.path.abspath(output_root))
    if candidate != root and root not in candidate.parents:
        raise writer.PackageSealRefusedError(
            writer.PATH_OUTSIDE_ROOT,
            f"run root {run_root} does not resolve under the run-output root {output_root} "
            "(R26-02)",
        )
    return candidate.relative_to(root).parts


# The Windows directory-junction reparse tag (IO_REPARSE_TAG_MOUNT_POINT): the same value the
# package writer checks. `os.path.islink` is False for a junction, so it needs its own leg.
_WINDOWS_MOUNT_POINT_TAG: Final[int] = 0xA0000003


def _require_unlinked_output_root(output_root: Path) -> None:
    """Refuse `PATH_OUTSIDE_ROOT` unless the run-output root and every existing ancestor of it
    resolve to themselves, with no link (R26-05, the developer's ruling in
    `26-CLOSE-RULINGS.md`; planner decisions 1 to 4 of `26-14-PLAN.md`).

    The ancestors are read literally: every component from the root up to and including the drive
    root. On 2026-09-25 the planner measured the real chain (`C:\\temp\\standars\\hayes-verify`,
    `C:\\temp\\standars`, `C:\\temp`, `C:\\`), and each was neither a link nor a junction and
    resolved to itself, so the literal reading refuses no legitimate run. A component is refused
    when it is a symlink, when its reparse tag is a directory junction's, or when its realpath
    differs from its absolute path. An `os.lstat` failure is the same refusal.

    Components that do not exist yet are skipped: the writer's own `mkdir(parents=True)` creates
    them as real directories. The root is not re-checked after that `mkdir`. A component swapped
    for a link between this check and the writer's create is an accepted residual, in T-26-136's
    lineage (T-26-145), disclosed in every package as
    `PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED`."""
    absolute = Path(os.path.abspath(output_root))
    for path in (absolute, *absolute.parents):
        if not os.path.lexists(path):
            continue
        try:
            reparse_tag = getattr(os.lstat(path), "st_reparse_tag", 0)
        except OSError as exc:
            raise writer.PackageSealRefusedError(
                writer.PATH_OUTSIDE_ROOT,
                f"run-output component {path} could not be inspected: {exc!r} (R26-05)",
            ) from exc
        if (
            os.path.islink(path)
            or reparse_tag == _WINDOWS_MOUNT_POINT_TAG
            or os.path.normcase(os.path.realpath(path)) != os.path.normcase(os.path.abspath(path))
        ):
            raise writer.PackageSealRefusedError(
                writer.PATH_OUTSIDE_ROOT,
                f"run-output component {path} is a link or does not resolve to itself (R26-05)",
            )


# The named exit codes, keyed on which pipeline stage refused (a planner decision, not a developer
# ruling): NO_CONTROL_RESOLVED is the normal outcome of a healthy DEMO-1A fixture run at the
# current EMS pin (D22-07), so keying an exit code on run_status would report every good run as
# refused.
EXIT_OK: Final[int] = 0
EXIT_TARGET_REFUSED: Final[int] = 6
EXIT_PROFILE_REFUSED: Final[int] = 7
EXIT_SEAL_REFUSED: Final[int] = 8
EXIT_EVALUATION_INCOMPLETE: Final[int] = 9
EXIT_RUN_CLOCK_REFUSED: Final[int] = 10

# The two refusal codes this module names itself (plan 26-10). `RUN_CLOCK_INVALID` is a run
# refusal, never a writer seal code: it is reported under the result's own `run_refusal` field.
# `EVALUATION_INPUT_INCOMPLETE` is a stage refusal recorded in the sealed `known_limitations`.
RUN_CLOCK_INVALID: Final[str] = "RUN_CLOCK_INVALID"
EVALUATION_INPUT_INCOMPLETE: Final[str] = "EVALUATION_INPUT_INCOMPLETE"

# The frozen `utc_timestamp` shape (`schemas/demo1a_contract_defs.schema.json`): whole seconds,
# `Z` suffix. `run_manifest.started_at_utc` and `finished_at_utc` both require it, so an instant
# failing it can never produce a schema-valid package.
_UTC_TIMESTAMP_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$"
)

_RUN_ID_PATTERN: Final[re.Pattern[str]] = re.compile(r"^RUN-[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}$")

# PACKAGE-02's universal limitation: every evidence record this phase ever produces is a fixture
# read, never a live acquisition (CLAUDE.md's Scope section forbids one). Always present, so
# `known_limitations` (schema minItems: 1) is never populated only by a stage refusal.
_BASE_KNOWN_LIMITATIONS: Final[tuple[dict, ...]] = (
    {
        "limitation_code": "FIXTURE_EVIDENCE_ONLY",
        "statement": (
            "Every evidence record in this package is a fixture read of a pinned commit or a "
            "committed recorded response; nothing was acquired from a live target repository or "
            "a live platform, and no live run is authorized for this milestone."
        ),
    },
    # The seal's remaining residual, disclosed in every real package (WR-01, plan 26-12). This is
    # T-26-21's lineage, narrowed by plan 26-07's hard-link publish from "resolution to rename" to
    # "parent re-confirmation to exclusive create" (T-26-78).
    {
        "limitation_code": "PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED",
        "statement": (
            "The seal re-confirms the confined parent directory immediately before creating its "
            "temporary file exclusively, and publishes by hard link, which never overwrites. A "
            "directory junction swapped in between those two steps is accepted rather than "
            "closed; this milestone authorizes no live run and no concurrent writer."
        ),
    },
)


class PackageVolatilePointerCardinalityError(ValueError):
    """`PACKAGE_VOLATILE_FIELD_POINTERS` not holding exactly D3's pinned three members: an
    import-time invariant that does not hold, never a caller error (IN-06)."""


def _require_pointer_cardinality(name: str, pointers: frozenset[str], expected: int) -> None:
    """Raise `PackageVolatilePointerCardinalityError` unless `pointers` holds exactly `expected`
    members.

    A raise, never an `assert` (IN-06): an assert statement is stripped under an optimised
    interpreter, and D3's three-pointer pin is load-bearing for PACKAGE-03's non-vacuity claim --
    a silently short or long allowlist would either hide a volatile field behind the byte
    comparison or widen what the comparison is permitted to ignore.
    """
    if len(pointers) != expected:
        raise PackageVolatilePointerCardinalityError(
            f"{name} holds {len(pointers)} pointers, expected {expected}"
        )


# D3 (Phase 21, locked): the volatile allowlist is exactly these three RFC 6901 pointers, stripped
# with raise-on-unresolved via `demo0_summary.strip_volatile_fields` below. Under D26-05 option A
# ("Digest suffix, clock prefix"), `/run_manifest/run_id` carries a real clock-read prefix and DOES
# vary between two runs started in different clock seconds, so this allowlist entry stays
# genuinely non-vacuous rather than a decorative one that never differs in practice.
PACKAGE_VOLATILE_FIELD_POINTERS: Final[frozenset[str]] = frozenset(
    {
        "/run_manifest/run_id",
        "/run_manifest/started_at_utc",
        "/run_manifest/finished_at_utc",
    }
)
_require_pointer_cardinality(
    "PACKAGE_VOLATILE_FIELD_POINTERS", PACKAGE_VOLATILE_FIELD_POINTERS, 3
)


def packages_agree_except_volatile(left: dict, right: dict) -> bool:
    """PACKAGE-03's byte rule: `left` and `right` agree once D3's three volatile pointers are
    stripped from each, compared as canonical JSON bytes (D7).

    Reuses `demo0_summary.strip_volatile_fields` by import, called with
    `PACKAGE_VOLATILE_FIELD_POINTERS` in place of its own `demo0`-shaped default -- the pointer
    walker (`_delete_json_pointer`) is never restated here (T-26-42). `Demo0SummaryInvalidError`,
    raised when a pointer does not resolve, is never caught and never turned into `False`: an
    allowlist entry that stops resolving is a broken allowlist, not a disagreement between two
    packages (D3's raise-on-unresolved, T-26-38).
    """
    stripped_left = demo0_summary.strip_volatile_fields(
        left, pointers=PACKAGE_VOLATILE_FIELD_POINTERS
    )
    stripped_right = demo0_summary.strip_volatile_fields(
        right, pointers=PACKAGE_VOLATILE_FIELD_POINTERS
    )
    return contracts.canonical_json_bytes(stripped_left) == contracts.canonical_json_bytes(
        stripped_right
    )


class ClockProvider(Protocol):
    """Zero-argument callable returning one instant as a dict, mirroring
    `aa4_run_orchestration.ClockProvider`. Contract: `instant_utc: str`, read with `.get()`."""

    def __call__(self) -> dict: ...


def default_clock() -> dict:
    """The production `ClockProvider`: `datetime.now(timezone.utc)`, formatted to the frozen
    `utc_timestamp` shape (no fractional seconds).

    It drives only `run_manifest.started_at_utc` and `run_manifest.finished_at_utc`, and through
    `started_at_utc` the clock prefix of `run_id` (D26-05). Those are exactly D3's three volatile
    pointers. No evidence record is ever stamped from it (CR-05, plan 26-11):
    `test_no_evidence_timestamp_is_read_from_the_run_clock` pins that this module never calls it,
    and passes it only as `main`'s `clock=default_clock`."""
    return {"instant_utc": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")}


# The value `main` stamps on evidence records when the target resolves but its contracted commit
# cannot be read. It deliberately fails the frozen `utc_timestamp` pattern, so a package carrying
# it is schema-invalid and the seal refuses it (`PACKAGE_SCHEMA_INVALID`), never a plausible fake
# time (T-26-111).
UNRESOLVED_EVIDENCE_INSTANT: Final[str] = "EVIDENCE_INSTANT_UNRESOLVED"


def fixture_evidence_recorded_at_utc(*, repository_root: Path, commit_sha: str) -> str | None:
    """The contracted commit's committer instant, in the frozen `utc_timestamp` shape (CR-05,
    plan 26-11): the instant of the immutable target state this run's evidence is bound to.

    Read through `demo1a_git_reader.read_commit`, which parses it from the commit object it
    already reads, so no git verb is added. Returns `None` -- never a substitute time -- when the
    commit carries no parsable committer epoch, or when the reader raises `GitReadError` or
    `MalformedObjectNameError`.

    Every evidence record, repository and platform alike, carries this instant. For the platform
    recorded-response records that is an orchestrator decision (2026-09-24), not a developer
    ruling (DI-26-07 in `deferred-items.md`, disclosed to the developer at phase close)."""
    try:
        commit = git_reader.read_commit(commit_sha, repository_root=repository_root)
    except (git_reader.GitReadError, git_reader.MalformedObjectNameError):
        return None
    epoch = commit.get("committer_epoch")
    if not isinstance(epoch, int):
        return None
    try:
        instant = datetime.fromtimestamp(epoch, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    except (OverflowError, OSError, ValueError):
        # An out-of-range epoch in a crafted commit header: no instant, never a substitute one.
        return None
    return instant if _UTC_TIMESTAMP_PATTERN.fullmatch(instant) else None


def build_input_digest(*, target_contract: dict, profile: dict, evidence_records: object) -> str:
    """The sha256 hex digest `build_run_id`'s 8-hex suffix is taken from (D26-05): a canonical-JSON
    digest, via `demo1a_contracts.document_sha256`, of a dict carrying exactly the target contract,
    the supported-control profile and the evidence records this run produced. Never restates
    `json.dumps`: `document_sha256` is the one canonicalisation every digest in this phase
    shares."""
    digest_input = {
        "target_contract": target_contract,
        "profile": profile,
        "evidence_records": (
            list(evidence_records) if isinstance(evidence_records, (tuple, list)) else []
        ),
    }
    return contracts.document_sha256(digest_input)


def build_run_id(*, started_at_utc: str, input_digest: str) -> str:
    """D26-05 (ruled 2026-09-23, option "A -- Digest suffix, clock prefix", recorded verbatim in
    `26-DECISION-RUN-ID.md`): `run_id` is `RUN-` plus `started_at_utc` compacted to
    `YYYYMMDDTHHMMSSZ` plus `-` plus the first eight lowercase hex characters of `input_digest`.

    The timestamp component is `started_at_utc` itself -- a real clock read the caller supplies
    through `ClockProvider` -- never derived from `input_digest`. Deriving it from the digest was
    option B, and option B was not selected: the ruling is explicit that the timestamp means what a
    reader would take it to mean. Two runs starting in different clock seconds therefore produce
    different `run_id`s; D3's `/run_manifest/run_id` volatile-allowlist entry stays genuinely
    non-vacuous. Two runs starting in the *same* second over unchanged inputs produce the same
    `run_id` -- D26-04's determinism claim, narrowed by this ruling to same-second runs, exactly as
    `26-DECISION-RUN-ID.md`'s own "accepted cost" paragraph states.
    """
    compacted = started_at_utc.replace("-", "").replace(":", "")
    run_id = f"RUN-{compacted}-{input_digest[:8]}"
    if not _RUN_ID_PATTERN.fullmatch(run_id):
        raise ValueError(f"derived run_id {run_id!r} does not match {_RUN_ID_PATTERN.pattern!r}")
    return run_id


def _instant_of(reading: object) -> str | None:
    """The instant a `ClockProvider` reading carries, only when the reading is a dict whose
    `instant_utc` is a string fully matching the frozen `utc_timestamp` shape. Anything else --
    a non-dict, a missing key, a non-string, fractional seconds, an offset form -- is `None`, so
    the caller refuses the run by name instead of raising `AttributeError` or `ValueError` later
    (WR-04). Takes the reading rather than the clock, so a refusal can quote what was read without
    a second clock call."""
    if not isinstance(reading, dict):
        return None
    instant = reading.get("instant_utc")
    if isinstance(instant, str) and _UTC_TIMESTAMP_PATTERN.fullmatch(instant):
        return instant
    return None


def _run_clock_refusal(reading: object, *, stage_refusal: str | None) -> dict:
    """The result of a run refused `RUN_CLOCK_INVALID`: no package (none can be schema-valid), no
    seal attempted, nothing written under the run root."""
    return {
        "package": None,
        "seal": None,
        "sealed": False,
        "exit_code": EXIT_RUN_CLOCK_REFUSED,
        "stage_refusal": stage_refusal,
        "run_refusal": RUN_CLOCK_INVALID,
        "run_refusal_detail": f"the run clock returned {reading!r}"[:500],
    }


def _refusal_known_limitation(code: str, detail: str) -> dict:
    """The `known_limitations` entry a stage refusal contributes: `limitation_code` is the
    refusal's own code, `statement` names it and its detail in full sentences (so it clears the
    schema's `minLength: 20` for even the shortest refusal detail)."""
    return {
        "limitation_code": code,
        "statement": (
            f"The run was refused at {code}, before every control could be resolved: {detail}"
        )[:2000],
    }


def _target_binding_of(target_contract: dict) -> dict:
    return {
        "target_id": target_contract.get("target_id"),
        "target_contract": target_contract,
        "target_contract_sha256": contracts.document_sha256(target_contract),
    }


def _authority_binding_of(profile: dict) -> dict:
    ems_pin = profile.get("ems_pin") if isinstance(profile.get("ems_pin"), dict) else {}
    return {
        "ems_commit": ems_pin.get("ems_commit"),
        "supported_control_profile": profile,
        "supported_control_profile_sha256": contracts.document_sha256(profile),
    }


def _run_manifest_of(
    *, run_id: str, started_at_utc: str, finished_at_utc: str, hayes_commit: str
) -> dict:
    return {
        "run_id": run_id,
        "started_at_utc": started_at_utc,
        "finished_at_utc": finished_at_utc,
        "hayes_commit": hayes_commit,
        "canonical_json_form": "JSON_SORT_KEYS_INDENT_2_LF",
    }


def _evidence_records_of(control_evidence: object) -> tuple[dict, ...]:
    """The package's own flat, deduplicated `evidence_records` array: the union, by
    `evidence_record_id`, of every control-evidence bundle's own `records`, sorted by id for a
    deterministic array order (canonical JSON sorts object keys, never array elements)."""
    by_id: dict[str, dict] = {}
    if isinstance(control_evidence, (tuple, list)):
        for bundle in control_evidence:
            records = bundle.get("records") if isinstance(bundle, dict) else None
            if not isinstance(records, (tuple, list)):
                continue
            for record in records:
                if isinstance(record, dict) and isinstance(
                    record.get("evidence_record_id"), str
                ):
                    by_id[record["evidence_record_id"]] = record
    return tuple(by_id[key] for key in sorted(by_id))


def _per_state_counts_of(control_results: tuple[dict, ...]) -> dict[str, int]:
    counts = {outcome: 0 for outcome in contracts.CONTROL_OUTCOMES}
    for result in control_results:
        outcome = result.get("outcome") if isinstance(result, dict) else None
        if outcome in counts:
            counts[outcome] += 1
    return counts


def _split_conditions(
    control_results: tuple[dict, ...], raw_conditions: object
) -> tuple[tuple[dict, ...], tuple[dict, ...]]:
    """`evaluate_every_control`'s own `unresolved_conditions` carries one condition entry per
    control result regardless of which of the three unresolved-shaped outcomes it names (RESULT-04);
    the package schema instead wants two separate arrays -- `unresolved_conditions` for
    UNSUPPORTED/AUTHORITY_GAP, `human_review_conditions` for HUMAN_REVIEW_REQUIRED. This is exactly
    that split, keyed on each control result's own `outcome`, in `control_results`' own (already
    sorted) order -- never a re-sort of its own."""
    conditions_by_control_id: dict[str, dict] = {}
    if isinstance(raw_conditions, (tuple, list)):
        for condition in raw_conditions:
            if isinstance(condition, dict) and isinstance(condition.get("control_id"), str):
                conditions_by_control_id[condition["control_id"]] = condition

    unresolved: list[dict] = []
    human_review: list[dict] = []
    for result in control_results:
        control_id = result.get("control_id") if isinstance(result, dict) else None
        outcome = result.get("outcome") if isinstance(result, dict) else None
        condition = (
            conditions_by_control_id.get(control_id) if isinstance(control_id, str) else None
        )
        if condition is None:
            continue
        if outcome in ("UNSUPPORTED", "AUTHORITY_GAP"):
            unresolved.append(condition)
        elif outcome == "HUMAN_REVIEW_REQUIRED":
            human_review.append(condition)
    return tuple(unresolved), tuple(human_review)


def run_assessment(
    *,
    target_contract: dict,
    profile: dict,
    registry: Mapping[str, target_resolution.TargetRegistration],
    run_root: Path | None = None,
    clock: ClockProvider,
    repository_evidence_provider: acquisition.RepositoryEvidenceProvider,
    platform_evidence_provider: acquisition.PlatformEvidenceProvider,
    ems_repository_root: Path,
) -> dict:
    """Run the whole DEMO-1A transaction, target contract through sealed package (ENTRY-01).

    Thin wrapper over `_run_pipeline` -- the one stage composition shared, by extraction rather
    than duplication, with `replay_sealed_package` (T-26-41). `target_contract` and `profile` are
    supplied directly here; `replay_sealed_package` reads the same two arguments out of a sealed
    package instead. There is no profile seam, target seam, applicability or repository-root
    parameter (CR-01, WR-07): see `_run_pipeline`'s own docstring for the composition itself.
    """
    return _run_pipeline(
        target_contract=target_contract,
        profile=profile,
        registry=registry,
        run_root=run_root,
        clock=clock,
        repository_evidence_provider=repository_evidence_provider,
        platform_evidence_provider=platform_evidence_provider,
        ems_repository_root=ems_repository_root,
    )


def _run_pipeline(
    *,
    target_contract: dict,
    profile: dict,
    registry: Mapping[str, target_resolution.TargetRegistration],
    run_root: Path | None = None,
    clock: ClockProvider,
    repository_evidence_provider: acquisition.RepositoryEvidenceProvider,
    platform_evidence_provider: acquisition.PlatformEvidenceProvider,
    ems_repository_root: Path,
) -> dict:
    """The one stage composition `run_assessment` and `replay_sealed_package` both call --
    extracted so a divergent second pipeline can never exist (T-26-41): `test_replay_of_a_
    sealed_package_reproduces_it_under_the_byte_rule` would go red on any divergence, since a
    second pipeline would not reproduce the first's bytes.

    `target_contract` and `registry` resolve target identity (TARGET-01/02); `profile` is checked
    through the Phase 23 approval gate against `REPOSITORY_ROOT`'s own recorded history -- never
    through the Phase 21 gate directly, which the Phase 23 gate itself already runs first
    internally. The authority anchor is always `REPOSITORY_ROOT`, never a caller's choice (WR-07).

    The pipeline runs on exactly what the gates approved (CR-01). The profile seam and the target
    seam the collectors receive are closures over the documents `require_approved_profile` and
    `require_resolved_target` returned, and the applicability records the evaluators receive are
    derived here, by `_applicability_records_for`, from the gated profile's own EMS pin and control
    ids. So D23-18(a)/SEC-23-01 -- every real module consumes a profile only through the Phase 23
    gate -- holds in fact: no caller can supply a profile seam, a target seam or applicability
    records that disagree with the gated documents.

    The two evidence seams stay caller-injected capability holders (D25-04). Repository evidence is
    bound to the resolved commit by D24-10's envelope comparison, which refuses a repository seam
    reporting any other commit (`tests/test_demo1a_evidence_acquisition.py::
    test_a_repository_seam_bound_to_another_commit_refuses_the_acquisition`). The library cannot
    verify that a caller-built seam object reports honestly (T-26-94, accepted).

    A refusal at either of the first two stages skips collection and
    evaluation entirely -- `demo1a_control_collectors`/`demo1a_control_evaluators` are never called
    for a refused run -- and is recorded in `known_limitations` instead of raised. `run_status` is
    always derived from `control_results` through `run_status_of`, in both the refused and the
    resolved path, so the run-status/per-state-counts coupling RESULT-03 requires holds by
    construction rather than by two independent derivations agreeing.

    Returns `{"package", "seal", "sealed", "exit_code", "stage_refusal", "run_refusal",
    "run_refusal_detail"}`. `sealed` is true only when the writer wrote `package.json`.
    `stage_refusal` is the governing stage's refusal code, or `None`. `run_refusal` is
    `RUN_CLOCK_INVALID` or `None`; it is never a writer seal code and never sits under `seal`.

    Exit codes, one per trigger (plan 26-10):

    - `EXIT_OK` (0): every stage passed and the package was sealed.
    - `EXIT_TARGET_REFUSED` (6): `require_resolved_target` refused.
    - `EXIT_PROFILE_REFUSED` (7): `require_approved_profile` refused.
    - `EXIT_SEAL_REFUSED` (8): no stage refused, and the seal was refused: by `seal_package`
      (including `PACKAGE_WRITE_FAILED` for a filesystem failure), or, before the writer is called,
      as `PATH_OUTSIDE_ROOT` for a run root that does not resolve under `RUN_OUTPUT_ROOT`.

    Where the package seals (R26-02, the developer's ruling; planner decisions 1 to 3 of
    `26-13-PLAN.md`). The writer is always rooted at `RUN_OUTPUT_ROOT`, read at call time. With
    `run_root` `None`, the package seals at `<RUN_OUTPUT_ROOT>/<run_id>/package.json`, so two
    same-second runs over the same inputs share a directory and the second is refused
    `PACKAGE_ALREADY_SEALED`. An explicit `run_root` must resolve, lexically, to `RUN_OUTPUT_ROOT`
    or below it (`_run_root_segments`); a link under the root that escapes it is refused
    `PATH_OUTSIDE_ROOT` by the writer's own confinement walk. The root itself, and each existing
    ancestor of it, must not be a link and must resolve to itself, or the seal is refused
    `PATH_OUTSIDE_ROOT` first (`_require_unlinked_output_root`; R26-05, plan 26-14).
    - `EXIT_EVALUATION_INCOMPLETE` (9): `evaluate_every_control` reported an input problem, or
      returned a result count other than the number of bundles collected (WR-06). The run is
      refused, `EVALUATION_INPUT_INCOMPLETE` is recorded in `known_limitations`, and the governed
      record is still sealed, with empty results.
    - `EXIT_RUN_CLOCK_REFUSED` (10): the clock's start or finish reading carried no instant of the
      frozen `utc_timestamp` shape (WR-04). No schema-valid package can carry such an instant, so
      nothing is built or sealed and nothing is written under the run-output root.

    A stage refusal governs the exit code: a seal refusal after it is reported in `seal` beside
    it, never instead of it (WR-05). `package` is `None` only for `EXIT_RUN_CLOCK_REFUSED`.

    Two named pre-package failures propagate as exceptions, before anything is written:

    - `demo1a_git_reader.GitReadError`, from resolving `REPOSITORY_ROOT`'s HEAD as `hayes_commit`;
    - `demo1a_applicability_resolution.ApplicabilityPreconditionError`, raised when
      `ems_repository_root` cannot resolve the gated profile's pinned EMS commit (plan 26-09).

    Every `except` clause names a concrete type: `TargetResolutionRefusedError`,
    `ProfileApprovalRefusedError` and `PackageSealRefusedError` are the only three exceptions this
    function's own body ever catches.
    """
    hayes_commit = git_reader.resolve_head_commit(repository_root=REPOSITORY_ROOT)
    started_reading = clock()
    started_at_utc = _instant_of(started_reading)
    if started_at_utc is None:
        return _run_clock_refusal(started_reading, stage_refusal=None)

    control_results: tuple[dict, ...] = ()
    evidence_records: tuple[dict, ...] = ()
    unresolved_conditions: tuple[dict, ...] = ()
    human_review_conditions: tuple[dict, ...] = ()
    known_limitations: list[dict] = list(_BASE_KNOWN_LIMITATIONS)
    # The governing stage refusal, kept apart from the seal's own outcome (WR-05): a later seal
    # refusal is reported beside it and never replaces it.
    stage_exit_code = EXIT_OK
    stage_refusal: str | None = None

    try:
        resolved_contract = target_resolution.require_resolved_target(
            target_contract, registry=registry
        )
        approved_profile = profile_approval_gate.require_approved_profile(
            profile, repository_root=REPOSITORY_ROOT, reachable_from=hayes_commit
        )
    except target_resolution.TargetResolutionRefusedError as exc:
        stage_exit_code = EXIT_TARGET_REFUSED
        stage_refusal = exc.code
        known_limitations.append(_refusal_known_limitation(exc.code, exc.detail))
    except profile_approval_gate.ProfileApprovalRefusedError as exc:
        stage_exit_code = EXIT_PROFILE_REFUSED
        stage_refusal = exc.code
        known_limitations.append(_refusal_known_limitation(exc.code, exc.detail))
    else:

        def _profile_seam() -> dict:
            return approved_profile

        def _target_seam() -> dict:
            return {
                "refusal": target_resolution.target_resolution_refusal(
                    resolved_contract, registry=registry
                ),
                "repository_name": resolved_contract["repository"]["repository_name"],
                "commit_sha": resolved_contract["repository"]["commit_sha"],
            }

        collected = collectors.assemble_control_evidence(
            profile_provider=_profile_seam,
            target_provider=_target_seam,
            repository_evidence_provider=repository_evidence_provider,
            platform_evidence_provider=platform_evidence_provider,
        )
        applicability_records = _applicability_records_for(
            approved_profile, ems_repository_root=ems_repository_root
        )
        evaluated = evaluators.evaluate_every_control(
            collected=collected["control_evidence"],
            applicability_records=applicability_records,
        )
        # WR-06: an evaluation that reports an input problem, or returns a result count other
        # than the number of bundles collected, refuses the run. A short result set is never
        # sealed as if complete, because `per_state_counts` and `run_status` would then be
        # computed over missing controls.
        problems = tuple(evaluated.get("input_problems") or ())
        expected = len(collected["control_evidence"])
        evaluated_results = tuple(evaluated["control_results"])
        if problems or len(evaluated_results) != expected:
            stage_exit_code = EXIT_EVALUATION_INCOMPLETE
            stage_refusal = EVALUATION_INPUT_INCOMPLETE
            problem_text = "; ".join(problems) if problems else "none reported"
            known_limitations.append(
                _refusal_known_limitation(
                    EVALUATION_INPUT_INCOMPLETE,
                    f"evaluated {len(evaluated_results)} of {expected} collected control-evidence "
                    f"bundles; input problems: {problem_text}",
                )
            )
        else:
            evidence_records = _evidence_records_of(collected["control_evidence"])
            control_results = evaluated_results
            unresolved_conditions, human_review_conditions = _split_conditions(
                control_results, evaluated["unresolved_conditions"]
            )

    per_state_counts = _per_state_counts_of(control_results)
    run_status = evaluators.run_status_of(control_results)
    finished_reading = clock()
    finished_at_utc = _instant_of(finished_reading)
    if finished_at_utc is None:
        return _run_clock_refusal(finished_reading, stage_refusal=stage_refusal)

    input_digest = build_input_digest(
        target_contract=target_contract, profile=profile, evidence_records=evidence_records
    )
    run_id = build_run_id(started_at_utc=started_at_utc, input_digest=input_digest)

    package = {
        "schema_version": "1.0.0",
        "package_kind": "DEMO1A_ASSESSMENT_PACKAGE",
        "run_manifest": _run_manifest_of(
            run_id=run_id,
            started_at_utc=started_at_utc,
            finished_at_utc=finished_at_utc,
            hayes_commit=hayes_commit,
        ),
        "target_binding": _target_binding_of(target_contract),
        "authority_binding": _authority_binding_of(profile),
        "evidence_records": list(evidence_records),
        "control_results": list(control_results),
        "per_state_counts": per_state_counts,
        "run_status": run_status,
        "unresolved_conditions": list(unresolved_conditions),
        "human_review_conditions": list(human_review_conditions),
        "known_limitations": known_limitations,
    }

    # R26-02: the writer is always rooted at the run-output root, so its own confinement walk
    # covers every link under it. An explicit run root outside it is refused here, lexically,
    # before the writer is called; the `except` below maps both refusal sources alike.
    seal_exit_code = EXIT_OK
    try:
        _require_unlinked_output_root(_run_output_root())
        segments = (
            (run_id,)
            if run_root is None
            else _run_root_segments(run_root, output_root=_run_output_root())
        )
        seal = writer.seal_package(
            package, segments=(*segments, "package.json"), root=_run_output_root()
        )
    except writer.PackageSealRefusedError as exc:
        seal_exit_code = EXIT_SEAL_REFUSED
        seal = {
            "written": False,
            "relative_path": None,
            "package_sha256": None,
            "byte_count": None,
            "refusal": exc.code,
            "refusal_detail": exc.detail,
        }

    return {
        "package": package,
        "seal": seal,
        "sealed": bool(seal.get("written")),
        "exit_code": stage_exit_code if stage_exit_code != EXIT_OK else seal_exit_code,
        "stage_refusal": stage_refusal,
        "run_refusal": None,
        "run_refusal_detail": None,
    }


def replay_sealed_package(
    sealed: dict,
    *,
    registry: Mapping[str, target_resolution.TargetRegistration],
    run_root: Path | None = None,
    clock: ClockProvider,
    repository_evidence_provider: acquisition.RepositoryEvidenceProvider,
    platform_evidence_provider: acquisition.PlatformEvidenceProvider,
    ems_repository_root: Path,
) -> dict:
    """Replay a sealed package: re-run `_run_pipeline` -- the same stage composition
    `run_assessment` uses, never a second, parallel pipeline (T-26-41) -- from the sealed package's
    own recorded inputs, and seal the result under the run-output root (ENTRY-02): at
    `evidence/demo1a_runs/<run_id>/` when `run_root` is `None`, or at `run_root` when it resolves
    under `RUN_OUTPUT_ROOT`; otherwise the seal is refused `PATH_OUTSIDE_ROOT` (R26-02, the
    developer's ruling; planner decisions 1 to 3 of `26-13-PLAN.md`; see `_run_pipeline`).

    Replay **re-executes** the collectors and evaluators from those inputs (D26-03) -- it is the
    strong claim that the pipeline is deterministic, not merely that the sealed package is
    internally self-consistent. Re-verifying the sealed package's own stored results was offered
    for D26-03 and was **not** selected; a later phase wanting that leg needs its own ruling.

    Which inputs come from where (a planner decision, not a developer ruling):

    - **From the package:** the two content inputs, `target_contract` and `profile`, read from
      `sealed["target_binding"]["target_contract"]` and
      `sealed["authority_binding"]["supported_control_profile"]`. Both pass through the same two
      gates a fresh run's inputs pass through, so a tampered sealed document is refused, never
      trusted.
    - **From the caller:** `registry`, `run_root`, `clock`, the two evidence seams and
      `ems_repository_root`. Replay does not, and cannot, read a fixture repository's filesystem
      location out of the sealed document.
    - **From neither:** the profile seam, the target seam and the applicability records, which
      `_run_pipeline` builds from the gated documents (CR-01), and the authority anchor, which is
      always `REPOSITORY_ROOT` (WR-07). There is no `**` catch-all through which a caller could
      forward any of them.
    """
    target_contract = sealed["target_binding"]["target_contract"]
    profile = sealed["authority_binding"]["supported_control_profile"]
    return _run_pipeline(
        target_contract=target_contract,
        profile=profile,
        registry=registry,
        run_root=run_root,
        clock=clock,
        repository_evidence_provider=repository_evidence_provider,
        platform_evidence_provider=platform_evidence_provider,
        ems_repository_root=ems_repository_root,
    )


def build_fixture_providers(
    *, repository_root: Path, registry_path: Path, platform_dir: Path | None = None
) -> dict:
    """The only place this module constructs a concrete Phase 24 provider.

    `registry_path` names a JSON document `{"<repository_name>": {"repository_root": str,
    "root_commit_sha": str, "identity_refname": str, "evidence_paths": [str, ...]}}` -- the
    `-m` surface's own declaration of the fixture repositories `run_assessment`'s `registry`
    argument resolves against, plus (beyond a bare `TargetRegistration`) the evidence paths its
    repository-evidence seam needs.

    Returns `{"registry": Mapping[str, TargetRegistration], "evidence_paths_by_repository":
    Mapping[str, tuple[str, ...]], "platform_fixture_dir": Path | None}`, where
    `platform_fixture_dir` is `platform_dir` as passed. Neither evidence seam is built here, and
    no clock is read here (CR-05, plan 26-11). Both seams are contract-specific: their
    `recorded_at_utc` is the contracted commit's committer instant, so `main` builds them once it
    has read the target contract naming which repository and commit to bind. The profile seam and
    the target seam are built by `_run_pipeline` from the gated documents, never by a caller
    (CR-01).
    """
    raw = json.loads(Path(registry_path).read_bytes().decode("utf-8"))
    registry: dict[str, target_resolution.TargetRegistration] = {}
    evidence_paths_by_repository: dict[str, tuple[str, ...]] = {}
    for repository_name, entry in raw.items():
        registry[repository_name] = target_resolution.TargetRegistration(
            repository_root=Path(entry["repository_root"]),
            root_commit_sha=entry["root_commit_sha"],
            identity_refname=entry["identity_refname"],
        )
        evidence_paths_by_repository[repository_name] = tuple(entry.get("evidence_paths", ()))

    return {
        "registry": registry,
        "evidence_paths_by_repository": evidence_paths_by_repository,
        "platform_fixture_dir": platform_dir,
    }


def _applicability_records_for(profile: dict, *, ems_repository_root: Path) -> tuple[dict, ...]:
    """`resolve_every_control` at the profile's own pinned EMS commit, filtered to the profiled
    control ids -- never retyped (mirrors `tests/test_demo1a_control_results_end_to_end.py`'s own
    composition). Total: a profile carrying no usable `ems_pin.ems_commit` yields `()` rather than
    raising, so a malformed `--profile` document surfaces as a schema-invalid package, not a crash
    here."""
    ems_pin = profile.get("ems_pin") if isinstance(profile.get("ems_pin"), dict) else {}
    ems_commit = ems_pin.get("ems_commit")
    if not isinstance(ems_commit, str):
        return ()
    profiled_ids = {
        control.get("control_id")
        for control in profile.get("controls", [])
        if isinstance(control, dict)
    }
    all_records = applicability_resolution.resolve_every_control(
        ems_commit=ems_commit, ems_repository_root=ems_repository_root
    )
    return tuple(record for record in all_records if record.get("control_id") in profiled_ids)


def main(argv: list[str] | None = None) -> int:
    """Build the assessment package from `--target-contract`, `--profile` and `--registry`, and
    seal it under the run-output root: at `evidence/demo1a_runs/<run_id>/` by default, or at the
    optional `--run-root`, which must resolve under `evidence/demo1a_runs/` (R26-02; otherwise the
    seal is refused `PATH_OUTSIDE_ROOT`). Reproduction is always
    `./.venv/Scripts/python.exe -m hayes_verify.demo1a_run_entrypoint` (T-1-28).

    There is no repository-root flag (WR-07): the Phase 23 gate's trust anchor is always
    `REPOSITORY_ROOT`, and passing the removed flag is an argparse usage error (exit 2)."""
    parser = argparse.ArgumentParser(
        description="Run the DEMO-1A assessment transaction end to end (ENTRY-01)."
    )
    parser.add_argument(
        "--target-contract", required=True, help="Path to a target contract JSON document."
    )
    parser.add_argument(
        "--profile", required=True, help="Path to a supported-control profile JSON document."
    )
    parser.add_argument(
        "--registry", required=True, help="Path to a fixture target registry JSON document."
    )
    parser.add_argument(
        "--run-root",
        default=None,
        help="Optional directory the sealed package is written under. It must resolve under "
        "evidence/demo1a_runs/, and defaults to evidence/demo1a_runs/<run_id>/.",
    )
    parser.add_argument(
        "--ems-repository-root",
        default=None,
        help="EMS repository root read for applicability resolution (defaults to the sibling "
        "'ems' directory next to this project).",
    )
    args = parser.parse_args(argv)

    ems_repository_root = (
        Path(args.ems_repository_root)
        if args.ems_repository_root is not None
        else REPOSITORY_ROOT.parent / "ems"
    )
    target_contract = json.loads(Path(args.target_contract).read_bytes().decode("utf-8"))
    profile = json.loads(Path(args.profile).read_bytes().decode("utf-8"))
    run_root = Path(args.run_root) if args.run_root is not None else None

    built = build_fixture_providers(
        repository_root=REPOSITORY_ROOT, registry_path=Path(args.registry)
    )
    registry = built["registry"]
    raw_repository_block = target_contract.get("repository")
    repository_block = raw_repository_block if isinstance(raw_repository_block, dict) else {}
    repository_name = repository_block.get("repository_name")
    commit_sha = repository_block.get("commit_sha")
    registration = registry.get(repository_name) if isinstance(repository_name, str) else None
    evidence_paths = (
        built["evidence_paths_by_repository"].get(repository_name, ())
        if isinstance(repository_name, str)
        else ()
    )

    # CR-05 (plan 26-11): every evidence record carries the contracted commit's committer instant,
    # never a run-clock read. The sentinel reaches a package only when the target resolves while
    # its commit is unreadable; the package is then schema-invalid and the seal refuses it.
    instant = (
        fixture_evidence_recorded_at_utc(
            repository_root=registration.repository_root, commit_sha=commit_sha
        )
        if registration is not None and isinstance(commit_sha, str)
        else None
    )
    recorded_at_utc = instant if instant is not None else UNRESOLVED_EVIDENCE_INSTANT

    repository_seam = repository_evidence_provider.RepositoryEvidenceSource(
        repository_root=(
            registration.repository_root if registration is not None else REPOSITORY_ROOT
        ),
        commit_sha=commit_sha if isinstance(commit_sha, str) else "",
        repository_name=repository_name if isinstance(repository_name, str) else "",
        acquisition_paths=evidence_paths,
        recorded_at_utc=recorded_at_utc,
    )
    platform_seam = platform_evidence_provider.PlatformEvidenceSource(
        recorded_at_utc=recorded_at_utc, fixture_dir=built["platform_fixture_dir"]
    )

    result = run_assessment(
        target_contract=target_contract,
        profile=profile,
        registry=registry,
        run_root=run_root,
        clock=default_clock,
        repository_evidence_provider=repository_seam,
        platform_evidence_provider=platform_seam,
        ems_repository_root=ems_repository_root,
    )

    if result["sealed"]:
        # The sealed file's exact bytes, written to the binary buffer so the platform's text-mode
        # newline translation never touches them (CR-04). Flush the text layer first so nothing
        # buffered there can interleave.
        data = contracts.canonical_json_bytes(result["package"])
        sys.stdout.flush()
        sys.stdout.buffer.write(data)
        sys.stdout.buffer.flush()
    else:
        # Nothing was sealed: no package goes to stdout, so nothing unsealed can be read as the
        # sealed artifact (WR-05). One JSON marker line goes to stderr instead.
        seal = result["seal"]
        marker = {
            "sealed": False,
            "exit_code": result["exit_code"],
            "run_refusal": result["run_refusal"],
            "stage_refusal": result["stage_refusal"],
            "seal_refusal": seal.get("refusal") if seal is not None else None,
            "seal_refusal_detail": seal.get("refusal_detail") if seal is not None else None,
        }
        print(json.dumps(marker, sort_keys=True), file=sys.stderr)
    return result["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
