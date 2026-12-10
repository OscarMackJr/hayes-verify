"""The run service's entry: one accepted request run to exactly one sealed terminal record.

D43-01 and D43-15. `run(...)` drives the run store and the certified demo3 `build_document`, and it
publishes the package, the terminal record and the final event. Every write goes through the store
(D43-01); this module creates no directory and imports no `os`, `io`, `shutil` or `tempfile`
module. The only files it reads itself are the command's request and authorization files, the
pinned applicability file, the five bound files of `PINNED_BOUND_FILE_SHA256S`, and the retained
set's index file (`retained.INDEX_NAME`), read to learn the corpus digest a retained package
must bind (D48-07). The fixture and the retained set's responses are read through demo3 and
`run_service_retained`.

Write order (43-RESEARCH.md Pattern 2, "intent before action"): the ledger record is published
immediately before CONSUMED (D44-02); CONSUMED, ACQUIRING and EVALUATING are appended before
`build_document`; then the package is published, then the terminal record, then
the final event. The terminal record is always published before the final event that cites its
sha256 (D42-14). So in this phase BLOCKED always stops at AUTHORIZED and FAILED always at
EVALUATING.
For the v6.7 authorization id only, the store publishes the repository's v6.7 consumption record
just before the ledger record, and a new start under any id is refused once that record or a
v6.7 close marker exists (D72-01, D72-02, D72-04, R72-03, R72-E1).
The SEALED terminal record is built, purely, before the package is published, so a builder refusal
inside SEALED seals FAILED with no package beside the record (R43-16, CR43-03). The package's
retained and corpus binding is checked before it is published too, so a binding refusal seals
FAILED SVC_FIXTURE_ASSEMBLY_REFUSED with no package beside the record (D48-01, D48-02).

Input checks (D43-10): three checks run as a first-match chain of `(CODE, predicate_name)` pairs,
looked up by name at call time, after the run is opened and before CONSUMED. The R43-18 bound-file
chain `_RUN_BOUND_FILE_CHECKS` runs first, then the three: the applicability records are bound to
the request's EMS triple and are of the package kind (D43-04), the fixture manifest is readable,
and its corpus digest equals the one the manifest bound at acceptance. A refusal seals BLOCKED at
AUTHORIZED, so a refused input never spends the authorization. Once consumed, everything from
`build_document` on FAILS. No request-target versus fixture-target check is made; the input-check
list is closed at three (R43-10). The applicability check also runs as a pre-run copy before
`submit_request`, so unbound records are refused at exit 34 with nothing written (R43-17, R43-19).

Consumption (D44-01, superseding D43-03's "CONSUMED event only"): consumption is the write-once
ledger record `consumed/<authorization_id>.json` of the store. It is published first, after the
input checks, and so it is the consumption boundary (D44-02); the CONSUMED event is kept as the
lifecycle step that follows it. `consumed_ids` stays an argument (D44-03), and `run` unions a
frozenset `consumed_ids` with a fresh ledger read, so a stale set cannot open a run for a spent
authorization; a ledger read refusal is exit 33 (D48-06). `LEDGER_LIMITATION` in
`run_service_terminal` is kept byte-unchanged by ruling R44-02: its words "before Phase 44" stay
literally true, and a run from Phase 44 on is also recorded in the ledger. An identical request is
answered by the existing-run path below, or else refused by the store's STORE_RECORD_EXISTS on its
manifest. Acquisition goes through the one
counted seam `_acquire_document`, looked up by name at call time (D44-16, R44-05).

Existing runs (D44-05..D44-08). In `run`, directly after the instant check and before the fixture
is read, the existing-run probe `_existing_run` (looked up by name at call time) takes every
request that passes stage 1 (`check_request`); a request refused at stage 1 has no identity and is
journaled as before, with no probe. The probe computes the run id and, when `runs/<run_id>/`
holds a manifest, answers from the stored files alone: no journal entry, no evaluation and no
write, even when the authorization has since expired or is in the ledger. It never reads the
supplied authorization (D44-06). The stored run is verified read-only (`verify_chain`,
`seal_problems` and the package digest the terminal record cites) and reduced to the seven keys
of `run_service_recovery.decide`. A sealed, intact run is a duplicate: its stored `run_id`,
`terminal_state`, `terminal_record_sha256` and `package_sha256` under the submission token
`RUN_EXISTS`, with the original outcome's exit 0, 30 or 31 (D44-07). A run that is not intact is
`STORE_LOG_NOT_INTACT`, exit 33, and nothing is written (D44-08). A consumed, unsealed run is
sealed or finished there (D44-13, D44-14; see below), and an unconsumed, unsealed run is resumed
there (see Resume). On VERIFY_PACKAGE_THEN_SEAL, supplied inputs that do not bind to the manifest
return a refusal envelope (34 for bound-file drift, 35 otherwise) and leave the run open; only a
manifest-bound rebuild that differs, or one over applicability records that do not bind
(D64.1-01), seals FAILED interrupted (D48-05, R48-01). A store refusal
raised by the probe is exit 33. Because the probe reads the store root first, a refused store
root answers 33 before an applicability (34) or fixture (35) refusal of the same call (R44-14,
change 1).

Resume (D44-09..D44-12, R44-04, R44-06, R44-09). Resume is implicit: the same command with the
same request continues an unsealed run that has no ledger record; there is no flag and no second
entry point. In R44-09's order it raises the caller errors `submit_request` raises, appends
whichever of RECEIVED, VALIDATED and AUTHORIZED are missing, compares every binding of the stored
manifest with one recomputed from the supplied inputs (`_resume_drift`), then re-checks the
authorization at the resume `now` (`_resume_authorization_refusal`), and only then continues
through the shared tail `_run_opened`. The first differing binding seals BLOCKED
SVC_RESUME_INPUT_CHANGED with that binding upper-cased as its cause (D44-10); a refused
authorization seals BLOCKED SVC_RESUME_AUTHORIZATION_REFUSED with the stage-3 code as its cause
(D44-11, R44-04). An unconsumed run whose authorization another run's ledger record holds seals
the same way, cause SVC_AUTHORIZATION_ALREADY_CONSUMED, without a drift compare; and a run whose
own ledger publish loses to another run's record seals so at once, with nothing consumed
(R44-06). Every resume seal stops at AUTHORIZED. Resume never re-runs a consumed run (D44-13).

Rulings applied:

* R43-03: a fixture manifest unreadable before a run writes nothing and returns
  SVC_FIXTURE_MANIFEST_UNREADABLE (exit 35). The fixture is read through the one module function
  `_fixture_manifest`, looked up by name at call time.
* R43-15 and R43-16 (CR43-04): a path flag of the command that is empty or not absolute is exit
  35 with nothing read or written, and a fixture manifest that parses but is not a JSON object is
  refused before a run exactly as an unreadable one (exit 35, nothing written).
* R43-18 (CR43-02): the five files `build_document` reads from the repository root (the design
  record, the design ruling, the criteria ruling and both package schemas) are pinned in the
  closed table `PINNED_BOUND_FILE_SHA256S`. `main` checks it after the pinned applicability
  file and before submission (exit 34 SVC_BOUND_FILE_DIGEST_MISMATCH, nothing written); `run`
  checks it after the run opens and before the input checks and CONSUMED, sealing BLOCKED
  SVC_BOUND_FILES_NOT_PINNED at AUTHORIZED; replay re-derives that stop. An absent or
  unreadable file is the same refusal as a changed one. One predicate yields two codes:
  SVC_BOUND_FILE_DIGEST_MISMATCH from `main` (exit 34) and SVC_BOUND_FILES_NOT_PINNED from a
  run (BLOCKED); DIGEST_MISMATCH also names an absent or unreadable file (GC43-IN-07).
* R43-17 and R43-19 (CR43-05): for a request the pure contract accepts, `run` checks the
  applicability binding over the request's own in-memory manifest before `submit_request`; a
  refusal is exit 34 SVC_APPLICABILITY_NOT_BOUND with nothing written, so the authorization stays
  usable. The post-open copy, the fixture checks and the bound-file check stay after the run opens.
* R43-22 and R43-24 (GC43-WR-01): after `build_document` returns, `run` re-runs the bound-file
  chain; a mismatch seals FAILED SVC_BOUND_FILES_CHANGED_DURING_RUN with no package. Replay of a
  SEALED run re-runs it over the supplied root and reports REPLAY_BOUND_FILES_NOT_PINNED.
* R43-25 and R43-26 (GC43B-WR-01, GC43B-WR-02): after `build_document` returns, the
  document's own bindings must also carry the pinned sha256 of the three bound records; and
  a demo3 refusal first re-runs the bound-file chain, so over a changed tree it is not the
  R43-08 assembly refusal. Either mismatch seals FAILED SVC_BOUND_FILES_CHANGED_DURING_RUN
  with a null cause and no package.
* R43-04: only after CONSUMED, an uncoded `Exception` raised before the coded seals seals FAILED
  with SVC_RUN_RAISED_UNEXPECTEDLY and a null cause. A failure inside a coded seal, or after the
  package publish, escapes `run`, and `main` answers it with one envelope
  SVC_COMMAND_RAISED_UNEXPECTEDLY, exit 36 (D48-03, D48-04). On VERIFY_PACKAGE_THEN_SEAL, an
  uncoded error inside `_existing_run`'s input pre-check is answered as no refusal, so the
  rebuild runs (R48-09, R48-10). An interrupt outside `Exception` is never caught, and before
  CONSUMED nothing is caught.
* R43-08: a demo3 refusal from `build_document`, including its post-evaluation refusals, seals
  FAILED with SVC_FIXTURE_ASSEMBLY_REFUSED and the demo3 code as `cause_code`.
* R43-11: SC1 is read in two classes. An accepted run ends in exactly one sealed terminal record.
  A request refused before a run leaves no run directory: one journal entry (exit 32), or no file
  at all (exits 33, 34 and 35).

A store refusal or an interrupt mid-run (an append, the terminal publish or the final event) still
answers exit 33 with its STORE code and the run id, or propagates, within that invocation: no seal
is possible when the store refuses its own write (the T-43-12/52 tests are unchanged). The next
invocation of the same request seals it -- FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION once
consumed (D44-13, R44-08), or finished from a durable terminal record or package (D44-14,
R44-05) -- and never acquires again.

`run` returns an envelope of exactly the eight keys of `ENVELOPE_KEYS`, carrying codes and digests
only, never a path or a detail (D43-17); `exit_code_of` maps it to the ruled exit.

Every root, instant and the Hayes code commit are arguments. This module reads no environment, no
clock, no module location and no git (D43-16, SC5). `run` takes its root arguments as given, so a
relative root is opened against the caller's working directory by this module's own reads, by
demo3 and by the store; only `main` refuses a relative or empty path flag (R43-15).

The command (SVC-02, D43-15..17). `main` is the service's one `-m` command, started as

    ./.venv/Scripts/python.exe -m hayes_verify.run_service_entry --request <file>
        --authorization <file> --fixture-dir <dir> --store-root <dir> --repository-root <dir>
        --now <Z instant> --hayes-commit <40 hex>

It reads its arguments with a closed hand-written parser of the seven flags (R43-14): each flag
exactly once as `--flag value`, in any order, and nothing else, plus one optional eighth flag
`--retained-set <dir>` (D45-10): a directory of already-retained responses, an input and not a
mode (R45 Q5). With it, `run` verifies the set and its target at acceptance and binds its digest
in the manifest (D45-01, D45-06); `--fixture-dir` stays required; no fetch happens anywhere in
this module. The set in the tests is the Phase 30 synthetic corpus (S16), and its origin label
means "retained through the transport fetch seam", never "obtained from GitHub".

Any other argument list, an unreadable or undecodable request or authorization file, an instant
that is not a Z instant or a commit that is not 40 lowercase hex is exit 35 SVC_ARGUMENTS_REFUSED
with nothing written (R43-07). Before submission the checks run in this order, each refusal
writing nothing: each of the five path flags (and the retained-set flag, when given) absolute and
non-empty, else exit 35 with nothing read (R43-15); the request
and authorization files read and decoded, the instant and the commit (exit 35); the pinned
applicability file under the repository root readable, its sha256 equal to
`PINNED_APPLICABILITY_SHA256` and its records bound to the 2.0.3 applicability triple
(D63-01, exit 34);
and the five bound files equal to `PINNED_BOUND_FILE_SHA256S` (R43-18, exit 34). It then calls
`run` with the ledger's consumed set (D44-03), which may itself refuse before a run (a fixture
unreadable at acceptance, exit 35, R43-03; unbound applicability records, exit 34, R43-17 and
R43-19), and writes one JSON envelope line to stdout for every outcome.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path, PureWindowsPath
from typing import Final

import hayes_verify.demo3_fixture_run as fixture_run
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_recovery as recovery
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_retained as retained
from hayes_verify import run_service_store as store
from hayes_verify import run_service_terminal as terminal

ENVELOPE_RECORD_KIND: Final[str] = "RUN_SERVICE_RESULT_ENVELOPE"
# D44-07: the submission token of a duplicate answered from an existing run's stored files.
SUBMISSION_RUN_EXISTS: Final[str] = "RUN_EXISTS"
ENVELOPE_KEYS: Final[tuple[str, ...]] = (
    "journal_entry",
    "package_sha256",
    "reason_code",
    "record_kind",
    "run_id",
    "submission",
    "terminal_record_sha256",
    "terminal_state",
)

EXIT_RUN_SEALED: Final[int] = 0
EXIT_RUN_BLOCKED: Final[int] = 30
EXIT_RUN_FAILED: Final[int] = 31
EXIT_REQUEST_JOURNALED: Final[int] = 32
EXIT_STORE_REFUSED: Final[int] = 33
EXIT_APPLICABILITY_FILE_REFUSED: Final[int] = 34
EXIT_ARGUMENTS_REFUSED: Final[int] = 35
EXIT_COMMAND_RAISED: Final[int] = 36

SVC_APPLICABILITY_FILE_UNREADABLE: Final[str] = "SVC_APPLICABILITY_FILE_UNREADABLE"
SVC_APPLICABILITY_FILE_DIGEST_MISMATCH: Final[str] = "SVC_APPLICABILITY_FILE_DIGEST_MISMATCH"
SVC_APPLICABILITY_FILE_NOT_BOUND: Final[str] = "SVC_APPLICABILITY_FILE_NOT_BOUND"
SVC_ARGUMENTS_REFUSED: Final[str] = "SVC_ARGUMENTS_REFUSED"
SVC_STORE_RETAINED_OVERLAP: Final[str] = "SVC_STORE_RETAINED_OVERLAP"
# D72-04, D72-01, R72-03: a new start refused after the v6.7 close or the v6.7 record; envelope
# only, exit 35. D72-05, R72-E1: the one authorization id whose run writes the v6.7 record.
SVC_AUTHORIZATION_EXPIRED: Final[str] = "SVC_AUTHORIZATION_EXPIRED"
SVC_CONSUMPTION_RECORD_EXISTS: Final[str] = "SVC_CONSUMPTION_RECORD_EXISTS"
V67_RUN_AUTHORIZATION_ID: Final[str] = "RSA-V67-RISKMVP-42AA362C"
_EXTENDED_PREFIXES: Final[tuple[str, str]] = ("\\\\?\\", "\\\\.\\")
SVC_BOUND_FILE_DIGEST_MISMATCH: Final[str] = "SVC_BOUND_FILE_DIGEST_MISMATCH"
# D48-03 (CR43-07): the envelope code of `main`'s guard; envelope-only, never a stop code.
SVC_COMMAND_RAISED_UNEXPECTEDLY: Final[str] = "SVC_COMMAND_RAISED_UNEXPECTEDLY"
APPLICABILITY_FILE_CODES: Final[tuple[str, ...]] = (
    SVC_APPLICABILITY_FILE_UNREADABLE,
    SVC_APPLICABILITY_FILE_DIGEST_MISMATCH,
    SVC_APPLICABILITY_FILE_NOT_BOUND,
)
BOUND_FILE_CODES: Final[tuple[str, ...]] = (SVC_BOUND_FILE_DIGEST_MISMATCH,)

PINNED_APPLICABILITY_RELATIVE_PATH: Final[str] = (
    "docs/run_service/PINNED_APPLICABILITY_RECORDS.json"
)
PINNED_APPLICABILITY_SHA256: Final[str] = (
    "f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6"
)
_PINNED_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (SVC_APPLICABILITY_FILE_UNREADABLE, "_pinned_file_readable"),
    (SVC_APPLICABILITY_FILE_DIGEST_MISMATCH, "_pinned_file_digest_matches"),
    (SVC_APPLICABILITY_FILE_NOT_BOUND, "_pinned_records_bound"),
)
# R43-18 (CR43-02): the five files `build_document` reads from the repository root, each with
# its sha256 measured from the tree at HEAD bee5c8b098. Closed and written out by hand.
PINNED_BOUND_FILE_SHA256S: Final[dict[str, str]] = {
    "docs/demo3/PER_CONTROL_DESIGN_RECORD.json": (
        "275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60"
    ),
    "docs/demo3/DESIGN_RULING_RECORD.json": (
        "b18c3250c5ed63e061e198d4914c62478d94b2f667302e2227e99bf5f1ca54e9"
    ),
    "docs/demo3/CRITERIA_RULING_RECORD.json": (
        "91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6"
    ),
    "docs/demo3/FIXTURE_RUN_PACKAGE.schema.json": (
        "6e3d57ce7f6ccaacfcf50bd423f7fa29d881a94baa903043c15590ad2ec0ab00"
    ),
    "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json": (
        "fcb175a1c9e87907a49c97724a352f006f5e59ef447807f6ada08ccd6dd56fa3"
    ),
}
_BOUND_FILE_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (SVC_BOUND_FILE_DIGEST_MISMATCH, "_bound_files_pinned"),
)
# R43-25 (GC43B-WR-01): the document binding of each bound record, with its pinned path. The
# two schemas have no binding in the document; the recheck and replay cover them.
_BINDING_OF_BOUND_FILE: Final[tuple[tuple[str, str], ...]] = (
    ("design_record", "docs/demo3/PER_CONTROL_DESIGN_RECORD.json"),
    ("design_ruling_record", "docs/demo3/DESIGN_RULING_RECORD.json"),
    ("criteria_record", "docs/demo3/CRITERIA_RULING_RECORD.json"),
)
# The command's five path flags, as parsed keys; each must be absolute and non-empty (R43-15).
_PATH_FLAGS: Final[tuple[str, ...]] = (
    "request",
    "authorization",
    "fixture_dir",
    "store_root",
    "repository_root",
)
# D45-10: the one optional input flag, checked apart so `_PATH_FLAGS` stays the five-tuple.
_OPTIONAL_PATH_FLAGS: Final[tuple[str, ...]] = ("retained_set",)

REPLAY_RECORDS_UNREADABLE: Final[str] = "REPLAY_RECORDS_UNREADABLE"
REPLAY_SEAL_INCONSISTENT: Final[str] = "REPLAY_SEAL_INCONSISTENT"
REPLAY_REQUEST_MISMATCH: Final[str] = "REPLAY_REQUEST_MISMATCH"
REPLAY_AUTHORIZATION_MISMATCH: Final[str] = "REPLAY_AUTHORIZATION_MISMATCH"
REPLAY_CORPUS_MISMATCH: Final[str] = "REPLAY_CORPUS_MISMATCH"
REPLAY_APPLICABILITY_NOT_BOUND: Final[str] = "REPLAY_APPLICABILITY_NOT_BOUND"
REPLAY_BOUND_FILES_NOT_PINNED: Final[str] = "REPLAY_BOUND_FILES_NOT_PINNED"
REPLAY_STOP_DIFFERS: Final[str] = "REPLAY_STOP_DIFFERS"
REPLAY_PACKAGE_ABSENT: Final[str] = "REPLAY_PACKAGE_ABSENT"
REPLAY_PACKAGE_UNREBUILDABLE: Final[str] = "REPLAY_PACKAGE_UNREBUILDABLE"
REPLAY_PACKAGE_DIFFERS: Final[str] = "REPLAY_PACKAGE_DIFFERS"
REPLAY_TERMINAL_UNREBUILDABLE: Final[str] = "REPLAY_TERMINAL_UNREBUILDABLE"
REPLAY_TERMINAL_DIFFERS: Final[str] = "REPLAY_TERMINAL_DIFFERS"
REPLAY_FINDING_CODES: Final[tuple[str, ...]] = (
    REPLAY_RECORDS_UNREADABLE,
    REPLAY_SEAL_INCONSISTENT,
    REPLAY_REQUEST_MISMATCH,
    REPLAY_AUTHORIZATION_MISMATCH,
    REPLAY_CORPUS_MISMATCH,
    REPLAY_APPLICABILITY_NOT_BOUND,
    REPLAY_BOUND_FILES_NOT_PINNED,
    REPLAY_STOP_DIFFERS,
    REPLAY_PACKAGE_ABSENT,
    REPLAY_PACKAGE_UNREBUILDABLE,
    REPLAY_PACKAGE_DIFFERS,
    REPLAY_TERMINAL_UNREBUILDABLE,
    REPLAY_TERMINAL_DIFFERS,
)

_INPUT_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (terminal.SVC_APPLICABILITY_NOT_BOUND, "_applicability_bound"),
    (terminal.SVC_FIXTURE_MANIFEST_UNREADABLE, "_fixture_readable"),
    (terminal.SVC_FIXTURE_CORPUS_MISMATCH, "_corpus_matches"),
)
# R43-18: the run's own bound-file chain, consulted before `_INPUT_CHECKS`, which stays at three.
_RUN_BOUND_FILE_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (terminal.SVC_BOUND_FILES_NOT_PINNED, "_bound_files_pinned"),
)

_STORE_CODES: Final[frozenset[str]] = frozenset(
    {
        *store.ROOT_REFUSAL_CODES,
        *store.WRITE_REFUSAL_CODES,
        *store.LEDGER_REFUSAL_CODES,
        store.STORE_LOG_NOT_INTACT,
        store.STORE_JOURNAL_NOT_INTACT,
    }
)

# The failures a fixture read can raise; each is answered by a code, never propagated.
_READ_ERRORS: Final[tuple[type[Exception], ...]] = (
    OSError,
    UnicodeDecodeError,
    ValueError,
    TypeError,
    KeyError,
    RecursionError,
)

# The journal entry name is `NNNNNN-<REASON_CODE>.json`.
_JOURNAL_PREFIX_LENGTH: Final[int] = 7
_JOURNAL_SUFFIX: Final[str] = ".json"


# ---------------------------------------------------------------------------------------------
# Input checks (D43-10): a first-match chain, predicates looked up by name at call time
# ---------------------------------------------------------------------------------------------


def _fixture_manifest(fixture_directory: object) -> dict:
    """The parsed fixture manifest; the one fixture read seam of this module (R43-03)."""
    return fixture_run.load_fixture(Path(fixture_directory))


def _retained_keyword(retained_set_directory: object) -> dict:
    """The keyword a retained replay adds to a call, or `{}` for a fixture-only run.

    Every new keyword travels only through this helper, so a fixture-only invocation makes
    exactly the calls it made before Phase 45 (stand-ins with fixed signatures keep working).
    """
    if retained_set_directory is None:
        return {}
    return {"retained_set_directory": retained_set_directory}


def _fixture_carries_retained_alias(fixture_directory: object) -> bool:
    """True when the fixture manifest names a `fixture:retained/` source (CR45-C1).

    An unreadable fixture is False: the later checks keep owning an unreadable fixture.
    """
    try:
        manifest = globals()["_fixture_manifest"](fixture_directory)
    except _READ_ERRORS:
        return False
    return retained.carries_retained_alias(manifest)


def _stage_two_arguments(arguments: dict) -> dict:
    """The build keywords of a call, with the retained set verified and swapped in (D45-01).

    Without `retained_set_directory` the arguments are returned unchanged, unless the fixture
    carries a retained alias: a fixture-only call refuses it with `RETAINED_OUTER_RECORD_ABSENT`,
    for the inner document is never sealed without the outer record (CR45-C1). With it, the keys
    `retained_set_directory` and `retained_set_sha256` are removed, the set is verified against
    the base fixture, its digest must equal the one bound at acceptance, and the fixture
    directory handed to the build is the verified materialised directory (stage 2, D45-05).
    A refusal is a `RetainedSetRefusedError`, a `FixtureRunRefusedError`.
    """
    if "retained_set_directory" not in arguments:
        try:
            fixture = globals()["_fixture_manifest"](arguments["fixture_directory"])
        except _READ_ERRORS:
            return arguments
        if retained.carries_retained_alias(fixture):
            raise retained.RetainedSetRefusedError(
                retained.RETAINED_OUTER_RECORD_ABSENT,
                "a retained alias in the fixture of a fixture-only run",
            )
        return arguments
    given = dict(arguments)
    if given["retained_set_directory"] is None:
        # CR45-I3, D49-11: a None directory is a binding refusal, never `Path(None)`'s TypeError.
        raise retained.RetainedSetRefusedError(
            retained.RETAINED_SET_BINDING_DIFFERS, "no retained set directory for a bound set"
        )
    directory = Path(given.pop("retained_set_directory"))
    bound_digest = given.pop("retained_set_sha256", None)
    base = globals()["_fixture_manifest"](given["fixture_directory"])
    view = retained.verify_retained_set(directory, base)
    if view["retained_set_sha256"] != bound_digest:
        raise retained.RetainedSetRefusedError(
            retained.RETAINED_SET_BINDING_DIFFERS,
            "the retained set differs from the one bound at acceptance",
        )
    given["fixture_directory"] = directory / retained.MATERIALISED_DIRNAME
    return given


def _acquire_document(**arguments: object) -> object:
    """The counted acquisition seam (D44-16, R44-05).

    D45-01 supersedes R44-05's fetch half: no fetch happens here. With a supplied retained set
    this runs stage 2 (verify, then `build_document` over the materialised manifest); without
    one it is the fixture build it always was. R44-05's replay half stands.
    """
    return fixture_run.build_document(**globals()["_stage_two_arguments"](dict(arguments)))


def _rebuild_document(**arguments: object) -> object:
    """The uncounted rebuild seam (D44-14, R44-05); stage 2 over a supplied retained set when one
    is given (D45-01, which supersedes R44-05's fetch half), the fixture build otherwise."""
    return fixture_run.build_document(**globals()["_stage_two_arguments"](dict(arguments)))


def _retained_package_problem(
    manifest: object, package: object, retained_set_directory: object
) -> str | None:
    """The cause a package is not bound to the manifest's retained set, else None (D45-03)."""
    return retained.package_binding_problem(manifest, package, retained_set_directory)


def _pre_publish_problem(
    manifest: dict, document: object, retained_set_directory: object
) -> str | None:
    """The cause the package may not be published, else None (D48-01, D48-02, CR43-08).

    It is called in `_run_opened` before the package is published, so a binding refusal leaves
    no package beside its FAILED record. It is `_retained_package_problem`, looked up by name.
    For a retained binding it checks the set digest and the index's materialised-manifest
    digest. For a null retained binding it compares the package's
    `bindings.fixture_corpus_sha256` with the manifest's, as `_expected_package_corpus` would.
    Per R48-05, a fixture-only corpus difference carries the cause
    `RETAINED_OUTER_RECORD_ABSENT`. That name is a misnomer for a run with no retained set; it
    is kept so that the FAILED record is byte-identical to the one the `_seal` backstop wrote
    before Phase 48.
    """
    return globals()["_retained_package_problem"](manifest, document, retained_set_directory)


def _expected_package_corpus(manifest: dict, retained_set_directory: object) -> str | None:
    """The corpus digest a rebuilt package must bind, or None when it cannot be known (D45-01).

    The manifest's `fixture_corpus_sha256` when it binds no retained set, else the verified
    index's materialised-manifest digest; None when the set refuses or is not supplied.
    """
    if manifest.get("retained_set_sha256") is None:
        return manifest["fixture_corpus_sha256"]
    if retained_set_directory is None:
        return None
    try:
        directory = Path(retained_set_directory)
        if retained.retained_set_sha256(directory) != manifest["retained_set_sha256"]:
            return None
        index = json.loads((directory / retained.INDEX_NAME).read_bytes().decode("utf-8"))
        digest = index["materialised_manifest_sha256"]
    except (retained.RetainedSetRefusedError, *_READ_ERRORS):
        return None
    return digest if type(digest) is str else None


def _resume_retained_digest(retained_set_directory: object) -> str | None:
    """The retained-set digest a resume binds fresh: None without a set, 64 zeros when it
    refuses, so the binding names the difference (D44-10, D45-04)."""
    if retained_set_directory is None:
        return None
    try:
        return retained.retained_set_sha256(Path(retained_set_directory))
    except (retained.RetainedSetRefusedError, *_READ_ERRORS):
        return "0" * 64


def _replay_retained_matches(manifest: dict, retained_set_directory: object) -> bool:
    """Replay's retained compare: for a null manifest binding True only when no set is given
    (CR45R2-W3), else True only when the directory is given, verifies and has the manifest's
    digest (D45-01)."""
    recorded = manifest.get("retained_set_sha256")
    if recorded is None:
        return retained_set_directory is None
    if retained_set_directory is None:
        return False
    try:
        return retained.retained_set_sha256(Path(retained_set_directory)) == recorded
    except (retained.RetainedSetRefusedError, *_READ_ERRORS):
        return False


def _stage_two_keywords(manifest: dict, retained_set_directory: object) -> dict:
    """The stage-2 build keywords of a rebuild or replay: `{}` for a fixture-only run (D45-01)."""
    if retained_set_directory is None and manifest.get("retained_set_sha256") is None:
        return {}
    return {
        "retained_set_directory": retained_set_directory,
        "retained_set_sha256": manifest.get("retained_set_sha256"),
    }


def _acceptance_digest(fixture_directory: object) -> str | None:
    """The fixture corpus digest bound at acceptance, or None when the manifest is unreadable."""
    try:
        manifest = globals()["_fixture_manifest"](fixture_directory)
        if not globals()["_manifest_is_object"](manifest):
            return None
        return fixture_run.fixture_corpus_sha256(manifest)
    except _READ_ERRORS:
        return None


def _retained_acceptance_problem(
    retained_set_directory: object,
    fixture_directory: object,
    request: object,
    bound_digest: str | None = None,
) -> str | None:
    """The cause a supplied retained set is refused at acceptance, else None (D45-06).

    The set is verified against the base fixture and its target must equal the request's
    repository and commit; with `bound_digest` the one verified view must have that digest
    (CR45-W1). A fixture-only run never calls this (R43-10).
    """
    try:
        base = globals()["_fixture_manifest"](fixture_directory)
        return retained.acceptance_problem(
            Path(retained_set_directory), base, request, bound_digest=bound_digest
        )
    except _READ_ERRORS:
        return retained.RETAINED_SET_UNREADABLE


def _retained_target_problem(
    manifest: dict, retained_set_directory: object, fixture_directory: object
) -> str | None:
    """The cause the set given differs from the target and digest the manifest binds, else None.

    None for a null binding. Stage 2 re-checks one verified view against the manifest before it
    builds, at acquisition and at rebuild (CR45-W1). Never raises.
    """
    recorded = manifest.get("retained_set_sha256")
    if recorded is None:
        return None
    if retained_set_directory is None:
        return retained.RETAINED_SET_BINDING_DIFFERS
    try:
        base = globals()["_fixture_manifest"](fixture_directory)
        bound = {
            "target_repository": manifest["target_repository"],
            "commit_sha": manifest["commit_sha"],
        }
        return retained.acceptance_problem(
            Path(retained_set_directory), base, bound, bound_digest=recorded
        )
    except _READ_ERRORS:
        return retained.RETAINED_SET_UNREADABLE


def _manifest_is_object(manifest: object) -> bool:
    """True when the parsed fixture manifest is a JSON object (R43-16 "CR43-04", R43-03)."""
    return type(manifest) is dict


def _applicability_bound(
    applicability_records: object, manifest: object, fixture_directory: object
) -> bool:
    """True only when every record carries exactly the request's EMS triple as its one citation,
    the records name exactly the manifest's controls, and they are of the package kind.

    The citation loop is a copy of `fixture_package_launcher._citations_bound`, never imported;
    the wanted citation is the 2.0.3 applicability triple from the request module (D63-01); the
    manifest supplies only the control ids. D65-03 (CR641-W1): exact types, as
    `_pinned_records_bound`; a subclass is refused. D65.1-02 (CR65-W1, CR65-IN-01): every records
    key, citation field name and citation value must be exactly `str`, and every check after the
    first two runs inside one `except Exception` that returns False. Never raises: an input whose
    comparison, ordering or kind check raises is not bound. R65.1-E5 (CR651-C1): each record's
    `applicability_source` stamp must be exactly `str` before the kind check compares it.
    R65.1-E8 (CR651R2-W1): each record's own field names must be exactly `str` before either
    read. CR651-I1 (R71-13): the manifest is exactly a dict and its control ids exactly a list
    of `str`.
    """
    if type(applicability_records) is not dict or not applicability_records:
        return False
    if type(manifest) is not dict:
        return False
    wanted = {
        "ems_commit": request_contract.APPLICABILITY_EMS_COMMIT,
        "path": request_contract.APPLICABILITY_AUTHORITY_PATH,
        "blob": request_contract.APPLICABILITY_AUTHORITY_BLOB,
    }
    try:
        if any(type(key) is not str for key in applicability_records):
            return False
        for record in applicability_records.values():
            if type(record) is not dict:
                return False
            if any(type(name) is not str for name in record):
                return False
            stamp = dict.get(record, "applicability_source")
            if type(stamp) is not str:
                return False
            citations = dict.get(record, "applicability_rule_citations")
            if (
                type(citations) is not list
                or len(citations) != 1
                or type(citations[0]) is not dict
                or any(type(field) is not str for field in citations[0])
                or any(type(value) is not str for value in citations[0].values())
                or citations[0] != wanted
            ):
                return False
        control_ids = sorted(applicability_records)
        ids = dict.get(manifest, "control_ids")
        if type(ids) is not list or any(type(control_id) is not str for control_id in ids):
            return False
        if control_ids != ids:
            return False
        return fixture_run.document_kind_of(applicability_records) == fixture_run.PACKAGE_KIND
    except Exception:  # noqa: BLE001 -- D65.1-02, R65.1-01: never raises; an error is not bound
        return False


def _fixture_readable(
    applicability_records: object, manifest: object, fixture_directory: object
) -> bool:
    """True when the fixture manifest reads again as a dict."""
    try:
        return type(globals()["_fixture_manifest"](fixture_directory)) is dict
    except _READ_ERRORS:
        return False


def _corpus_matches(
    applicability_records: object, manifest: object, fixture_directory: object
) -> bool:
    """True when a fresh read's corpus digest equals the one the run manifest bound."""
    if not isinstance(manifest, dict):
        return False
    try:
        fresh = globals()["_fixture_manifest"](fixture_directory)
        digest = fixture_run.fixture_corpus_sha256(fresh)
    except _READ_ERRORS:
        return False
    return digest == manifest.get("fixture_corpus_sha256")


def _bound_files_pinned(repository_root: object) -> bool:
    """True only when each file of `PINNED_BOUND_FILE_SHA256S`, read at call time, reads under the
    repository root with its pinned sha256 (R43-18). An empty table, an unreadable file or another
    digest is False. Never raises."""
    table = globals()["PINNED_BOUND_FILE_SHA256S"]
    if type(table) is not dict or not table:
        return False
    for relative, pinned in table.items():
        try:
            data = (Path(repository_root) / relative).read_bytes()
        except (OSError, TypeError, ValueError):
            return False
        if chain.sha256_hex(data) != pinned:
            return False
    return True


def _bound_files_unchanged(repository_root: object) -> bool:
    """True when the bound-file chain `_RUN_BOUND_FILE_CHECKS` refuses nothing for the repository
    root (R43-22). Total: the chain's predicates never raise."""
    return _first_refusal(_RUN_BOUND_FILE_CHECKS, repository_root) is None


def _document_bindings_pinned(document: object) -> bool:
    """True only when the document's own bindings carry, for each bound record of
    `_BINDING_OF_BOUND_FILE`, the sha256 that `PINNED_BOUND_FILE_SHA256S` (read at call time)
    pins: the digests of the bytes `build_document` itself read (R43-25). Never raises."""
    table = globals()["PINNED_BOUND_FILE_SHA256S"]
    bindings = document.get("bindings") if isinstance(document, dict) else None
    if type(table) is not dict or not isinstance(bindings, dict):
        return False
    for key, relative in _BINDING_OF_BOUND_FILE:
        held = bindings.get(key)
        if not isinstance(held, dict) or relative not in table:
            return False
        if held.get("sha256") != table[relative]:
            return False
    return True


def _first_refusal(checks: tuple[tuple[str, str], ...], *arguments: object) -> str | None:
    namespace = globals()
    for code, predicate_name in checks:
        if not namespace[predicate_name](*arguments):
            return code
    return None


def _pre_run_applicability_refusal(
    request: object,
    authorization: object,
    applicability_records: object,
    fixture_directory: object,
    *,
    consumed_ids: frozenset,
    now: str,
    hayes_code_commit: str,
    fixture_corpus_sha256: str,
) -> str | None:
    """SVC_APPLICABILITY_NOT_BOUND when the records do not bind the request's own in-memory
    manifest, else None (R43-17, R43-19).

    A pre-run copy of `_applicability_bound`, looked up by name at call time, run before
    `submit_request` and only for a request the pure contract accepts; any other request, or a
    manifest that does not build, is None, and `submit_request` answers it as before.
    """
    try:
        if request_contract.evaluate_request(request, authorization, consumed_ids, now) is not None:
            return None
        manifest = chain.manifest_for(
            request,
            authorization,
            hayes_code_commit=hayes_code_commit,
            fixture_corpus_sha256=fixture_corpus_sha256,
        )
    except (TypeError, ValueError):
        return None
    bound = globals()["_applicability_bound"](applicability_records, manifest, fixture_directory)
    if bound is True:
        return None
    return terminal.SVC_APPLICABILITY_NOT_BOUND


# ---------------------------------------------------------------------------------------------
# Envelope and seal
# ---------------------------------------------------------------------------------------------


def _envelope(
    *,
    submission: str | None = None,
    run_id: str | None = None,
    terminal_state: str | None = None,
    terminal_record_sha256: str | None = None,
    package_sha256: str | None = None,
    reason_code: str | None = None,
    journal_entry: str | None = None,
) -> dict:
    """The result envelope: exactly `ENVELOPE_KEYS`, codes and digests only (D43-17)."""
    return {
        "journal_entry": journal_entry,
        "package_sha256": package_sha256,
        "reason_code": reason_code,
        "record_kind": ENVELOPE_RECORD_KIND,
        "run_id": run_id,
        "submission": submission,
        "terminal_record_sha256": terminal_record_sha256,
        "terminal_state": terminal_state,
    }


def _seal(
    *,
    run_id: str,
    manifest: dict,
    manifest_bytes: bytes,
    terminal_state: str,
    reason_code: str | None,
    cause_code: str | None,
    package: dict | None,
    now: str,
    store_root: Path,
    repository_root: Path,
    retained_set_directory: object = None,
) -> dict:
    """Publish the run's one terminal record, then the final event citing it (D42-14, D43-11).

    D45-03: a SEALED package whose retained binding differs from the manifest's is never sealed;
    it seals FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED` with the binding's cause, so the inner
    document is never sealed without its outer record. Since D48-01 `_run_opened` checks the
    same binding before the package is published, so this check is a backstop: it fires only
    when the retained set changes between that pre-publish check and this seal. The package is
    then already published and stays beside the FAILED record, and the next invocation answers
    `STORE_LOG_NOT_INTACT`, never SEALED (the race residue accepted by R48-03).
    """
    if terminal_state == lifecycle.SEALED and package is not None:
        problem = globals()["_retained_package_problem"](manifest, package, retained_set_directory)
        if problem is not None:
            terminal_state = lifecycle.FAILED
            reason_code = terminal.SVC_FIXTURE_ASSEMBLY_REFUSED
            cause_code = problem
            package = None
    _manifest_bytes, events = store.read_run(
        run_id=run_id, store_root=store_root, repository_root=repository_root
    )
    stopped_at = None if terminal_state == lifecycle.SEALED else chain.current_state(events)
    record = terminal.terminal_record_for(
        manifest=manifest,
        manifest_sha256=chain.sha256_hex(manifest_bytes),
        terminal_state=terminal_state,
        stopped_at=stopped_at,
        reason_code=reason_code,
        cause_code=cause_code,
        package=package,
        sealed_at_utc=now,
    )
    data = chain.record_bytes(record)
    terminal_sha256 = chain.sha256_hex(data)
    store.publish_terminal_record(
        data, run_id=run_id, store_root=store_root, repository_root=repository_root
    )
    store.append_event(
        run_id=run_id,
        entered_state=terminal_state,
        entered_at_utc=now,
        store_root=store_root,
        repository_root=repository_root,
        terminal_record_sha256=terminal_sha256,
        reason_code=reason_code,
    )
    return _envelope(
        submission=store.SUBMISSION_RUN_OPENED,
        run_id=run_id,
        terminal_state=terminal_state,
        terminal_record_sha256=terminal_sha256,
        package_sha256=record["package_sha256"],
        reason_code=reason_code,
    )


def _sealed_record_for(*, manifest: dict, manifest_bytes: bytes, package: dict, now: str) -> dict:
    """The SEALED terminal record `_seal` will build, built before the package is published.

    Pure; it raises what `terminal_record_for` raises, so a builder refusal inside SEALED stops
    the run before any package is written (R43-16, CR43-03).
    """
    return terminal.terminal_record_for(
        manifest=manifest,
        manifest_sha256=chain.sha256_hex(manifest_bytes),
        terminal_state=lifecycle.SEALED,
        stopped_at=None,
        reason_code=None,
        cause_code=None,
        package=package,
        sealed_at_utc=now,
    )


# ---------------------------------------------------------------------------------------------
# The command's inputs (D43-04, R43-07, R43-14)
# ---------------------------------------------------------------------------------------------


def _read_pinned_bytes(repository_root: object) -> bytes | None:
    """The pinned applicability file's bytes under the repository root, or None when unreadable."""
    try:
        return (Path(repository_root) / PINNED_APPLICABILITY_RELATIVE_PATH).read_bytes()
    except (OSError, TypeError, ValueError):
        return None


def _pinned_file_readable(data: object) -> bool:
    """True when the bytes decode as UTF-8 JSON to an object. Never raises."""
    if type(data) is not bytes:
        return False
    try:
        return type(json.loads(data.decode("utf-8"))) is dict
    except (ValueError, RecursionError):
        return False


def _pinned_file_digest_matches(data: object) -> bool:
    """True when the bytes' sha256 is the pinned constant, read at call time. Never raises."""
    return type(data) is bytes and chain.sha256_hex(data) == PINNED_APPLICABILITY_SHA256


def _pinned_records_bound(data: object) -> bool:
    """True when the records name exactly the approved controls, are of the package kind, and
    every record's one citation is the 2.0.3 applicability triple (D63-01). Never raises."""
    if type(data) is not bytes:
        return False
    try:
        records = json.loads(data.decode("utf-8"))
    except (ValueError, RecursionError):
        return False
    if type(records) is not dict:
        return False
    if sorted(records) != sorted(request_contract.APPROVED_CONTROL_IDS):
        return False
    wanted = [
        {
            "ems_commit": request_contract.APPLICABILITY_EMS_COMMIT,
            "path": request_contract.APPLICABILITY_AUTHORITY_PATH,
            "blob": request_contract.APPLICABILITY_AUTHORITY_BLOB,
        }
    ]
    for record in records.values():
        if type(record) is not dict or record.get("applicability_rule_citations") != wanted:
            return False
    return fixture_run.document_kind_of(records) == fixture_run.PACKAGE_KIND


def _read_json_file(path: object) -> tuple[bool, object]:
    """`(True, value)` when the file reads, decodes as UTF-8 and parses as JSON (a JSON null is
    `(True, None)`); `(False, None)` otherwise (R43-07)."""
    try:
        return True, json.loads(Path(path).read_bytes().decode("utf-8"))
    except (OSError, TypeError, ValueError, RecursionError):
        return False, None


def _parse_arguments(arguments: object) -> dict | None:
    """The closed hand-written parser of the seven required flags and one optional (R43-14, D45-10).

    Exactly fourteen string tokens, `--flag value` for each required flag once, in any order, or
    sixteen when `--retained-set value` is also given once. Anything else is None: a help flag, an
    unknown or abbreviated flag, `--flag=value`, a missing or repeated flag, an odd token count, a
    non-string token, or a value starting with `--`. The optional flag is an input directory, not a
    mode: nothing in the command selects a live read (R45 Q5).
    """
    flags = {
        "--request": "request",
        "--authorization": "authorization",
        "--fixture-dir": "fixture_dir",
        "--store-root": "store_root",
        "--repository-root": "repository_root",
        "--now": "now",
        "--hayes-commit": "hayes_commit",
    }
    optional = {"--retained-set": "retained_set"}
    if type(arguments) is not list or len(arguments) not in (2 * len(flags), 2 * len(flags) + 2):
        return None
    if any(type(token) is not str for token in arguments):
        return None
    parsed: dict[str, str] = {}
    for flag, value in zip(arguments[0::2], arguments[1::2], strict=True):
        key = flags.get(flag) or optional.get(flag)
        if key is None or key in parsed or value.startswith("--"):
            return None
        parsed[key] = value
    if any(key not in parsed for key in flags.values()):
        return None
    return parsed


def _paths_absolute(parsed: object) -> bool:
    """True only when each of the five path flags, and the optional retained-set flag when it is
    present, holds a non-empty absolute path (R43-15, D45-10).

    `Path.is_absolute` is pure and reads no working directory; on Windows it is False for a
    drive-relative `C:x` and a root-relative `\\x`. Never raises.
    """
    if type(parsed) is not dict:
        return False
    for key in _PATH_FLAGS:
        value = parsed.get(key)
        if type(value) is not str or value == "" or not Path(value).is_absolute():
            return False
    for key in _OPTIONAL_PATH_FLAGS:
        if key not in parsed:
            continue
        value = parsed[key]
        if type(value) is not str or value == "" or not Path(value).is_absolute():
            return False
    return True


def _fold(name: str) -> str:
    """`name` upper-cased one code point to one code point; a code point whose upper case is longer
    takes its title case when that is one code point (CR82-CR-02), else it is kept as is."""
    return "".join(
        c.upper() if len(c.upper()) == 1 else (c.title() if len(c.title()) == 1 else c)
        for c in name
    )


def path_key(path: str) -> tuple[str, ...]:
    """The comparable form of one absolute Windows path: drive, then each part, upper-cased one
    code point to one code point (NTFS compares through its upcase table); a code point whose
    upper case is longer takes its one-code-point title case, else it is kept as it is
    (CR72-IN-01, CR82-CR-02; CR71-IN-05, R72-07).

    D71-02 (CR70-WR-02): trailing dots and spaces are stripped from each part, a part that strips
    to empty is dropped, `..` pops the part before it, and one `\\\\?\\` or `\\\\.\\` prefix is
    reduced (`UNC\\` becomes a `\\\\` drive). Lexical; nothing is resolved on disk; 8.3 names,
    junctions and symlinks are not seen (T-71-08).
    """
    pure = PureWindowsPath(path)
    drive = pure.drive
    rest = list(pure.parts[1:]) if pure.root else list(pure.parts)
    if drive[:4] in _EXTENDED_PREFIXES:
        drive = drive[4:]
        if drive[:4].upper() == "UNC\\":
            drive = "\\\\" + drive[4:]
        elif drive.upper() == "UNC" and len(rest) >= 2:
            # CR71-WR-01: `\\.\UNC\host\share` parses with drive `\\.\UNC`, the share in `rest`.
            drive, rest = "\\\\" + rest[0] + "\\" + rest[1], rest[2:]
    kept: list[str] = []
    for part in rest:
        if part == "..":
            if kept:
                kept.pop()
            continue
        stripped = part.rstrip(". ")
        if stripped:
            kept.append(stripped)
    return (_fold(drive), *(_fold(name) for name in kept))


def paths_overlap(first: str, second: str) -> bool:
    """True when one path is at or under the other, either way, by `path_key`.

    D71-02 (CR70-WR-01): component-wise, so `C:/s/ab` is not under `C:/s/a`. Lexical; nothing is
    resolved on disk; 8.3 names, junctions and symlinks are not seen (T-71-08).
    """
    one, two = path_key(first), path_key(second)
    return one[: len(two)] == two or two[: len(one)] == one


def _store_retained_overlap(parsed: object) -> bool:
    """True only when `parsed` holds a retained set and it overlaps the store root either way.

    D71-02 (CR70-WR-01, CR70-WR-02): False for an argument set with no `--retained-set`. Lexical;
    nothing is resolved on disk; 8.3 names, junctions and symlinks are not seen (T-71-08).
    """
    if type(parsed) is not dict or "retained_set" not in parsed:
        return False
    return _roots_overlap(parsed["store_root"], parsed["retained_set"])


def _roots_overlap(store_root: object, retained_set_directory: object) -> bool:
    """True only when a retained set is given and it overlaps the store root either way.

    D72-09 (CR71-IN-06): the one guard `main`, `run` and `replay` share. False when the retained
    set is None or either value is neither `str` nor a `PureWindowsPath`. Lexical; nothing is
    resolved on disk.
    """
    if retained_set_directory is None:
        return False
    if not all(
        type(value) is str or isinstance(value, PureWindowsPath)
        for value in (store_root, retained_set_directory)
    ):
        return False
    return paths_overlap(str(store_root), str(retained_set_directory))


# ---------------------------------------------------------------------------------------------
# Existing runs (D44-05..D44-08)
# ---------------------------------------------------------------------------------------------


def _on_disk_state(
    *, run_id: str, authorization_id: str, store_root: Path, repository_root: Path
) -> dict | None:
    """What is on disk for `run_id`, read only; None exactly when it has no manifest.

    Returns `{"decision", "manifest_bytes", "events", "package", "terminal", "ledger_bytes"}`,
    where `decision` holds the seven keys of `recovery.decide`. The ledger is classified by
    `_ledger_class` from the record of `authorization_id` alone (never from a consumed-id set):
    absent, naming this run, or naming another. A record naming this run must also bind this
    manifest's sha256, else the read refuses `STORE_LEDGER_NOT_INTACT` (D44-04, R44-33).
    `seal_intact` is True only for a final last state that `_sealed_consistent` holds over the
    stored files (D44-08, R44-36); each is looked up by name at call time.
    `STORE_RUN_ABSENT` is None; any other store refusal propagates.
    """
    roots = {"store_root": store_root, "repository_root": repository_root}
    try:
        manifest_bytes, events = store.read_run(run_id=run_id, **roots)
    except store.StoreRefusedError as exc:
        if exc.code == store.STORE_RUN_ABSENT:
            return None
        raise
    package, terminal_bytes = store.read_sealed_files(run_id=run_id, **roots)
    ledger_bytes = store.read_consumption(authorization_id=authorization_id, **roots)
    ledger = globals()["_ledger_class"](ledger_bytes, run_id=run_id, manifest_bytes=manifest_bytes)
    chain_intact = chain.verify_chain(manifest_bytes, events) == ()
    last_state = chain.current_state(events) if chain_intact else None
    seal_intact = False
    if last_state in lifecycle.FINAL_STATES:
        seal_intact = globals()["_sealed_consistent"](
            manifest_bytes=manifest_bytes,
            events=events,
            terminal_bytes=terminal_bytes,
            package=package,
        )
    return {
        "decision": {
            "manifest_present": True,
            "chain_intact": chain_intact,
            "last_state": last_state,
            "ledger": ledger,
            "package_present": package is not None,
            "terminal_present": terminal_bytes is not None,
            "seal_intact": seal_intact,
        },
        "manifest_bytes": manifest_bytes,
        "events": events,
        "package": package,
        "terminal": terminal_bytes,
        "ledger_bytes": ledger_bytes,
    }


def _ledger_class(ledger_bytes: bytes | None, *, run_id: str, manifest_bytes: bytes) -> str:
    """The ledger class of the record of a run's authorization id (D44-03, D44-04): absent,
    naming another run, or naming this run and binding this manifest's sha256. A record naming
    this run that binds another manifest's sha256 is not intact: `STORE_LEDGER_NOT_INTACT`
    with the run id, exit 33, nothing written (R44-33, R44-44)."""
    if ledger_bytes is None:
        return recovery.LEDGER_ABSENT
    document = chain.consumption_document(ledger_bytes)
    if document["run_id"] != run_id:
        return recovery.LEDGER_OTHER_RUN
    if document["manifest_sha256"] != chain.sha256_hex(manifest_bytes):
        raise store.StoreRefusedError(store.STORE_LEDGER_NOT_INTACT, detail=run_id)
    return recovery.LEDGER_THIS_RUN


def _sealed_consistent(
    *, manifest_bytes: bytes, events: tuple, terminal_bytes: bytes | None, package: bytes | None
) -> bool:
    """True exactly when the R43-05 cross-check `seal_problems` finds nothing over the given
    manifest, events, terminal bytes and package bytes and, when a package is present, the
    terminal record cites the package's sha256 (D44-08). The one seal check of this module:
    `_on_disk_state`, `_finishable` and `_finishable_beside_stray_package` (the last with the
    package left out) each call it, looked up by name at call time (R44-36). Never raises."""
    if (
        terminal.seal_problems(
            manifest_bytes=manifest_bytes,
            events=events,
            terminal_bytes=terminal_bytes,
            package_bytes=package,
        )
        != ()
    ):
        return False
    record = chain._canonical_document(terminal_bytes)
    return record is not None and (
        package is None or record.get("package_sha256") == chain.sha256_hex(package)
    )


def _finishable(state: dict, event_bytes: bytes, event_name: str) -> bool:
    """True exactly when `_sealed_consistent` holds over the stored manifest, the stored events
    plus the would-be final event, the stored terminal bytes and the stored package bytes
    (D44-14, D44-08, R44-36). Never raises."""
    return globals()["_sealed_consistent"](
        manifest_bytes=state["manifest_bytes"],
        events=(*state["events"], (event_name, event_bytes)),
        terminal_bytes=state["terminal"],
        package=state["package"],
    )


def _finishable_beside_stray_package(state: dict, event_bytes: bytes, event_name: str) -> bool:
    """True when FINISH_SEAL may finish a stored FAILED record beside a stored package (R44-106,
    R44-110, D44-14): the log stops at EVALUATING with this run's ledger record or none, a
    package is stored, the stored record is FAILED with reason
    SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION or SVC_RUN_RAISED_UNEXPECTEDLY, a null cause, a null
    package digest and `stopped_at` EVALUATING, and `_sealed_consistent` holds over the stored
    manifest, the stored events plus the would-be final event and the stored terminal bytes
    with the package left out. It cannot tell the VERIFY arm's FAILED-interrupted record from
    the identical record SEAL_FAILED_INTERRUPTED (R11) publishes, and it checks only that a
    package is stored, never its bytes: any bytes at `package.json`, from any origin, pass.
    The finished run is byte for byte the one the same seal leaves when nothing interrupts it,
    and its duplicate is exit 33, as row 86's is under R44-13. Looked up by name at call time.
    Never raises."""
    decision = state["decision"]
    if (
        decision["last_state"] != lifecycle.EVALUATING
        or decision["ledger"] not in (recovery.LEDGER_THIS_RUN, recovery.LEDGER_ABSENT)
        or state["package"] is None
    ):
        return False
    record = chain._canonical_document(state["terminal"])
    if not (
        isinstance(record, dict)
        and record.get("terminal_state") == lifecycle.FAILED
        and record.get("reason_code")
        in (terminal.SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION, terminal.SVC_RUN_RAISED_UNEXPECTEDLY)
        and record.get("cause_code") is None
        and record.get("package_sha256") is None
        and record.get("stopped_at") == lifecycle.EVALUATING
    ):
        return False
    return globals()["_sealed_consistent"](
        manifest_bytes=state["manifest_bytes"],
        events=(*state["events"], (event_name, event_bytes)),
        terminal_bytes=state["terminal"],
        package=None,
    )


def _resume_drift(
    stored_manifest: object,
    request: object,
    authorization: object,
    *,
    fixture_directory: object,
    hayes_code_commit: str,
    retained_set_directory: object = None,
) -> str | None:
    """The cause of the first D44-10 binding that differs between the stored manifest and one
    recomputed from the supplied inputs, or None when all eleven are equal (D44-10, R44-09,
    D45-04). The retained-set binding is the digest of the supplied set (64 zeros when it
    refuses), or null without one, so a changed or omitted set names `RETAINED_SET_SHA256`.

    The fresh manifest binds the authorization when it is a dict (else `{}`, so the
    authorization binding names the difference) and the corpus digest a fresh read gives (else
    64 zeros, so the corpus binding names it). A request `manifest_for` refuses compares as no
    manifest, which `recovery.manifest_drift` names by its first binding. Never raises.
    """
    digest = globals()["_acceptance_digest"](fixture_directory)
    try:
        fresh = chain.manifest_for(
            request,
            authorization if type(authorization) is dict else {},
            hayes_code_commit=hayes_code_commit,
            fixture_corpus_sha256=digest if digest is not None else "0" * 64,
            retained_set_sha256=globals()["_resume_retained_digest"](retained_set_directory),
        )
    except (TypeError, ValueError):
        fresh = None
    return recovery.manifest_drift(stored_manifest, fresh)


def _resume_authorization_refusal(
    request: object, authorization: object, consumed_ids: frozenset, now: str
) -> str | None:
    """The stage-1..3 refusal of the request and its authorization at the resume instant `now`,
    or None (D44-11, R44-04): a closed window or an id in `consumed_ids` refuses."""
    return request_contract.evaluate_request(request, authorization, consumed_ids, now)


def _spent_by_another_run(
    *, run_id: str, authorization_id: str, store_root: Path, repository_root: Path
) -> bool:
    """True when the ledger record of `authorization_id` names a run other than `run_id`
    (R44-06). A store refusal propagates."""
    data = store.read_consumption(
        authorization_id=authorization_id, store_root=store_root, repository_root=repository_root
    )
    if data is None:
        return False
    document = chain.consumption_document(data)
    return document is not None and document["run_id"] != run_id


def _verify_inputs_refusal(
    manifest: dict,
    *,
    fixture_directory: object,
    repository_root: object,
    retained_set_directory: object,
) -> str | None:
    """The refusal code when VERIFY_PACKAGE_THEN_SEAL's supplied inputs do not bind to the
    manifest, else None (D48-05, R48-01, WR44-03).

    D44-14 re-verifies a durable package by rebuilding it from the manifest-bound inputs, so
    inputs that are not the bound ones are refused here instead of sealing FAILED. First match,
    each helper looked up by name at call time: bound-file drift is
    SVC_BOUND_FILE_DIGEST_MISMATCH (exit 34, `main`'s order); a missing or unreadable fixture
    directory, a fixture corpus other than the manifest's `fixture_corpus_sha256`, a retained
    set omitted, other or mismatched (`_retained_target_problem`), and a set supplied for a run
    that binds none (CR45R2-W3, CR48-01) are SVC_FIXTURE_MANIFEST_UNREADABLE (exit 35). Each
    refusal leaves the consumed run unsealed for a later invocation with the bound inputs.
    Unbound applicability records are deliberately not inspected here, so they stay "a bound
    rebuild differs" and seal FAILED (R48-01). It reads no file itself. The helpers it calls are
    not expected to raise; an uncoded error is answered by the caller as no refusal (R48-09).
    """
    if not globals()["_bound_files_unchanged"](repository_root):
        return SVC_BOUND_FILE_DIGEST_MISMATCH
    digest = globals()["_acceptance_digest"](fixture_directory)
    if digest is None:
        return terminal.SVC_FIXTURE_MANIFEST_UNREADABLE
    if digest != manifest.get("fixture_corpus_sha256"):
        return terminal.SVC_FIXTURE_MANIFEST_UNREADABLE
    if manifest.get("retained_set_sha256") is None and retained_set_directory is not None:
        # CR45R2-W3, CR48-01: a set given for a null binding does not bind to the manifest.
        return terminal.SVC_FIXTURE_MANIFEST_UNREADABLE
    problem = globals()["_retained_target_problem"](
        manifest, retained_set_directory, fixture_directory
    )
    if problem is not None:
        return terminal.SVC_FIXTURE_MANIFEST_UNREADABLE
    return None


def _verified_rebuild(
    *,
    found: dict,
    manifest: dict,
    manifest_bytes: bytes,
    now: str,
    fixture_directory: object,
    applicability_records: object,
    repository_root: Path,
    retained_set_directory: object = None,
) -> object:
    """The rebuilt package when VERIFY_PACKAGE_THEN_SEAL may seal SEALED, else None (D44-14).

    D45-01: a retained run's rebuild runs stage 2 over the supplied set, and its package must
    bind the corpus `_expected_package_corpus` names, not the manifest's base fixture digest.

    The uncounted rebuild through `_rebuild_document`, the byte, corpus, bound-file,
    pinned-binding and applicability-binding checks (`_applicability_bound`, the 2.0.3 triple;
    WBIND-01, D64.1-01), then the SEALED record `_sealed_record_for` returns, as `_run_opened`
    does before it publishes. A demo3 refusal, a difference, or any uncoded error here is None,
    so the run seals FAILED interrupted (R44-27, R44-43). A store refusal propagates, and only an
    `Exception` is caught (R43-04, D44-16).

    D48-05: `_existing_run` first checks the supplied inputs (`_verify_inputs_refusal`), but a
    None here means only that the rebuild from the supplied inputs differs or raised; the
    pre-check refuses only the unbound causes it names, and the retained re-check below stays
    as the backstop (WR48-02, WR48-03). A supplied applicability set that does not bind (for
    example a citation other than the 2.0.3 triple) is therefore None here and the run seals
    FAILED interrupted, never a refusal; `_verify_inputs_refusal` still does not inspect it
    (R48-01 unchanged; D64.1-01).
    """
    try:
        try:
            problem = globals()["_retained_target_problem"](
                manifest, retained_set_directory, fixture_directory
            )
            if problem is not None:
                raise retained.RetainedSetRefusedError(problem, "the set and the manifest differ")
            rebuilt = globals()["_rebuild_document"](
                fixture_directory=fixture_directory,
                applicability_records=applicability_records,
                repository_root=repository_root,
                **globals()["_stage_two_keywords"](manifest, retained_set_directory),
            )
        except fixture_run.FixtureRunRefusedError:
            return None
        bindings = rebuilt.get("bindings") if isinstance(rebuilt, dict) else None
        expected = globals()["_expected_package_corpus"](manifest, retained_set_directory)
        if not (
            isinstance(bindings, dict)
            and chain.record_bytes(rebuilt) == found["package"]
            and expected is not None
            and bindings.get("fixture_corpus_sha256") == expected
            and globals()["_bound_files_unchanged"](repository_root)
            and globals()["_document_bindings_pinned"](rebuilt)
            and globals()["_applicability_bound"](
                applicability_records, manifest, fixture_directory
            )
        ):
            return None
        globals()["_sealed_record_for"](
            manifest=manifest, manifest_bytes=manifest_bytes, package=rebuilt, now=now
        )
    except store.StoreRefusedError:
        raise
    except Exception:  # noqa: BLE001 -- R44-27, D44-14: an uncoded error seals FAILED interrupted
        return None
    return rebuilt


def _existing_run(
    request: object,
    authorization: object,
    *,
    applicability_records: object,
    fixture_directory: object,
    consumed_ids: frozenset,
    now: str,
    hayes_code_commit: str,
    store_root: Path,
    repository_root: Path,
    retained_set_directory: object = None,
) -> dict | None:
    """The envelope of a request whose run is already on disk, or None for the fresh path.

    D44-05: a request refused at stage 1 has no identity and is None before anything is read.
    Otherwise the run id is computed and `_on_disk_state` (looked up by name at call time) reads
    the run directory. D44-06: `authorization` is never read; the answer comes from the stored
    files alone. D44-07: an intact sealed run is a duplicate under `RUN_EXISTS`, carrying its
    stored state, reason, package digest and the sha256 of its terminal bytes. D44-08: a run that
    is not intact is `STORE_LOG_NOT_INTACT`, exit 33. A store refusal is exit 33: a refused root
    without a run id, any other with it. Up to here this function calls no store writer, no
    fixture read and no acquisition.

    Post-consumption recovery (D44-13, D44-14, R44-05, R44-08, R44-12), under `RUN_OPENED`:
    SEAL_FAILED_INTERRUPTED appends CONSUMED when the run stopped at AUTHORIZED, then seals FAILED
    SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION with a null cause; VERIFY_PACKAGE_THEN_SEAL first
    returns a refusal envelope and leaves the run open when the supplied inputs do not bind to
    the manifest (`_verify_inputs_refusal`: 34 for bound-file drift, 35 otherwise; D48-05,
    R48-01), then rebuilds through the uncounted seam `_rebuild_document` and seals SEALED when
    the bytes and the run's post-build checks match; only a bound rebuild that differs, or one
    over applicability records `_applicability_bound` does not accept (D64.1-01), seals FAILED
    interrupted, never publishing a package, as is an uncoded error in
    `_verified_rebuild` (R44-27); FINISH_SEAL
    appends the final event citing the stored terminal record when `_finishable`, or when
    `_finishable_beside_stray_package` holds for a FAILED record beside a package (R44-110), else
    `STORE_LOG_NOT_INTACT`. None of them acquires or writes a ledger record. A store refusal
    during recovery is exit 33 with the run id, and the run is left for the next invocation.

    Pre-consumption recovery (D44-09..D44-12, R44-04, R44-06, R44-09), under `RUN_OPENED`: an
    unreadable fixture on RESUME is the fresh path's exit 35 with nothing written (R44-28). RESUME
    and SEAL_BLOCKED_SPENT raise TypeError for a `consumed_ids` that is not a frozenset and
    ValueError for a Hayes commit that is not 40 lowercase hex before any write, then append the
    missing accept events. SEAL_BLOCKED_SPENT seals BLOCKED SVC_RESUME_AUTHORIZATION_REFUSED,
    cause SVC_AUTHORIZATION_ALREADY_CONSUMED. RESUME seals BLOCKED SVC_RESUME_INPUT_CHANGED on
    the first changed binding, else BLOCKED SVC_RESUME_AUTHORIZATION_REFUSED on a stage-3
    refusal at `now`, else continues through `_run_opened`. Every seal uses the stored manifest.
    """
    if request_contract.check_request(request) is not None:
        return None
    run_id = request_contract.run_id_for(request)
    try:
        found = globals()["_on_disk_state"](
            run_id=run_id,
            authorization_id=request["run_authorization_id"],
            store_root=store_root,
            repository_root=repository_root,
        )
    except store.StoreRefusedError as exc:
        if exc.code in store.ROOT_REFUSAL_CODES:
            return _envelope(reason_code=exc.code)
        return _envelope(submission=SUBMISSION_RUN_EXISTS, run_id=run_id, reason_code=exc.code)
    if found is None:
        return None
    action = recovery.decide(found["decision"])
    if action == recovery.RETURN_DUPLICATE:
        record = chain._canonical_document(found["terminal"])
        return _envelope(
            submission=SUBMISSION_RUN_EXISTS,
            run_id=run_id,
            terminal_state=record["terminal_state"],
            terminal_record_sha256=chain.sha256_hex(found["terminal"]),
            package_sha256=record["package_sha256"],
            reason_code=record["reason_code"],
        )
    not_intact = _envelope(
        submission=SUBMISSION_RUN_EXISTS, run_id=run_id, reason_code=store.STORE_LOG_NOT_INTACT
    )
    if action == recovery.REFUSE_NOT_INTACT:
        return not_intact
    if action not in (
        recovery.RESUME,
        recovery.SEAL_BLOCKED_SPENT,
        recovery.SEAL_FAILED_INTERRUPTED,
        recovery.VERIFY_PACKAGE_THEN_SEAL,
        recovery.FINISH_SEAL,
    ):
        # START_FRESH needs no manifest, so `_on_disk_state` already answered None for it; any
        # other action is the fresh path's, whose manifest publish refuses STORE_RECORD_EXISTS.
        return None
    roots = {"store_root": store_root, "repository_root": repository_root}
    manifest_bytes = found["manifest_bytes"]
    manifest = chain.manifest_document(manifest_bytes)
    if manifest is None:
        return not_intact
    sealing = {
        "run_id": run_id,
        "manifest": manifest,
        "manifest_bytes": manifest_bytes,
        "now": now,
        **roots,
        **_retained_keyword(retained_set_directory),
    }
    interrupted = {
        "terminal_state": lifecycle.FAILED,
        "reason_code": terminal.SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION,
        "cause_code": None,
        "package": None,
    }
    try:
        if action in (recovery.RESUME, recovery.SEAL_BLOCKED_SPENT):
            # R44-28: an unreadable fixture on RESUME is the fresh path's exit 35, before the
            # caller errors, as in `run`; nothing is written.
            if (
                action == recovery.RESUME
                and globals()["_acceptance_digest"](fixture_directory) is None
            ):
                return _envelope(reason_code=terminal.SVC_FIXTURE_MANIFEST_UNREADABLE)
            # The caller errors `submit_request` raises, before anything is written (R42-02).
            if type(consumed_ids) is not frozenset:
                raise TypeError(
                    "consumed_ids must be a frozenset of consumed authorization ids, not "
                    + type(consumed_ids).__name__
                )
            if type(hayes_code_commit) is not str or not request_contract._matches(
                request_contract.COMMIT_SHA_PATTERN, hayes_code_commit
            ):
                raise ValueError("hayes_code_commit must be a 40-hex lowercase commit")
            # D44-12, R44-09: the missing accept events first, a bare manifest included.
            for state in recovery.missing_accept_states(found["decision"]["last_state"]):
                store.append_event(run_id=run_id, entered_state=state, entered_at_utc=now, **roots)
            blocked = {"terminal_state": lifecycle.BLOCKED, "package": None}
            if action == recovery.SEAL_BLOCKED_SPENT:
                # D44-11, R44-06: another run's ledger record spent the authorization.
                return globals()["_seal"](
                    reason_code=terminal.SVC_RESUME_AUTHORIZATION_REFUSED,
                    cause_code=request_contract.SVC_AUTHORIZATION_ALREADY_CONSUMED,
                    **blocked,
                    **sealing,
                )
            # R44-09: every binding is compared before the authorization is re-checked.
            cause = globals()["_resume_drift"](
                manifest,
                request,
                authorization,
                fixture_directory=fixture_directory,
                hayes_code_commit=hayes_code_commit,
                **_retained_keyword(retained_set_directory),
            )
            if cause is not None:
                return globals()["_seal"](
                    reason_code=terminal.SVC_RESUME_INPUT_CHANGED,
                    cause_code=cause,
                    **blocked,
                    **sealing,
                )
            cause = globals()["_resume_authorization_refusal"](
                request, authorization, consumed_ids, now
            )
            if cause is not None:
                return globals()["_seal"](
                    reason_code=terminal.SVC_RESUME_AUTHORIZATION_REFUSED,
                    cause_code=cause,
                    **blocked,
                    **sealing,
                )
            # D44-09: the unconsumed run continues through the shared tail of plan 44-02.
            return globals()["_run_opened"](
                run_id=run_id,
                request=request,
                applicability_records=applicability_records,
                fixture_directory=fixture_directory,
                now=now,
                store_root=store_root,
                repository_root=repository_root,
                **_retained_keyword(retained_set_directory),
            )
        if action == recovery.FINISH_SEAL:
            # D65-01, D65-02 (DDEBT-01): refuse before either arm; nothing is written; the run
            # stays open for a later invocation with the bound set.
            if (
                globals()["_applicability_bound"](
                    applicability_records, manifest, fixture_directory
                )
                is not True
            ):
                return _envelope(reason_code=terminal.SVC_APPLICABILITY_NOT_BOUND)
            # D44-14: a durable terminal record is finished by the final event citing it, at
            # its own `sealed_at_utc`; it is never re-sealed.
            terminal_bytes = found["terminal"]
            record = chain._canonical_document(terminal_bytes)
            events = found["events"]
            terminal_sha256 = chain.sha256_hex(terminal_bytes)
            try:
                final = {
                    "entered_state": record["terminal_state"],
                    "entered_at_utc": record["sealed_at_utc"],
                    "terminal_record_sha256": terminal_sha256,
                    "reason_code": record["reason_code"],
                }
                event = chain.event_for(
                    run_id=run_id,
                    sequence=len(events) + 1,
                    previous_sha256=chain.sha256_hex(events[-1][1] if events else manifest_bytes),
                    **final,
                )
                name = chain.event_name(len(events) + 1, final["entered_state"])
            except (TypeError, KeyError, ValueError):
                return not_intact
            event_bytes = chain.record_bytes(event)
            # R44-106, R44-110: a FAILED interrupted or RAISED record beside a stored package is
            # finished too, so a crash between that record and its final event still ends in it.
            if not (
                globals()["_finishable"](found, event_bytes, name)
                or globals()["_finishable_beside_stray_package"](found, event_bytes, name)
            ):
                return not_intact
            store.append_event(run_id=run_id, **final, **roots)
            return _envelope(
                submission=store.SUBMISSION_RUN_OPENED,
                run_id=run_id,
                terminal_state=final["entered_state"],
                terminal_record_sha256=terminal_sha256,
                package_sha256=record["package_sha256"],
                reason_code=final["reason_code"],
            )
        if action == recovery.VERIFY_PACKAGE_THEN_SEAL:
            # D44-14, R44-05, R44-12: a durable package is re-verified by an uncounted rebuild
            # and the run's own post-build checks; no package and no ledger record is written.
            # R44-27: an uncoded error there seals FAILED interrupted.
            # D48-05, R48-01: inputs that do not bind to the manifest refuse with nothing
            # written, and the run is left open for an invocation with the bound inputs.
            try:
                refusal = globals()["_verify_inputs_refusal"](
                    manifest,
                    fixture_directory=fixture_directory,
                    repository_root=repository_root,
                    retained_set_directory=retained_set_directory,
                )
            except store.StoreRefusedError:
                raise
            except Exception:  # noqa: BLE001 -- R48-09: an uncoded error is no refusal
                refusal = None
            if refusal is not None:
                return _envelope(reason_code=refusal)
            rebuilt = globals()["_verified_rebuild"](
                found=found,
                manifest=manifest,
                manifest_bytes=manifest_bytes,
                now=now,
                fixture_directory=fixture_directory,
                applicability_records=applicability_records,
                repository_root=repository_root,
                **_retained_keyword(retained_set_directory),
            )
            if rebuilt is not None:
                return globals()["_seal"](
                    terminal_state=lifecycle.SEALED,
                    reason_code=None,
                    cause_code=None,
                    package=rebuilt,
                    **sealing,
                )
            return globals()["_seal"](**interrupted, **sealing)
        # D44-13, R44-08: a consumed run is never resumed. A crash between the ledger record and
        # CONSUMED gets CONSUMED first; nothing is acquired, rebuilt or written to the ledger.
        if found["decision"]["last_state"] == lifecycle.AUTHORIZED:
            store.append_event(
                run_id=run_id, entered_state=lifecycle.CONSUMED, entered_at_utc=now, **roots
            )
        return globals()["_seal"](**interrupted, **sealing)
    except store.StoreRefusedError as exc:
        return _envelope(
            submission=store.SUBMISSION_RUN_OPENED, run_id=run_id, reason_code=exc.code
        )


# ---------------------------------------------------------------------------------------------
# Public functions
# ---------------------------------------------------------------------------------------------


def _run_opened(
    *,
    run_id: str,
    request: object,
    applicability_records: object,
    fixture_directory: object,
    now: str,
    store_root: Path,
    repository_root: Path,
    retained_set_directory: object = None,
) -> dict:
    """The shared tail of an opened run: input checks, the ledger record, CONSUMED, then
    acquisition, evaluation and the seal (D44-02). Moved verbatim from `run`; plan 44-07's
    resume calls the same tail. An uncoded error is caught in four places only: this tail's
    pre-seal body (R43-04), `_verified_rebuild` (R44-27, R44-43), `_existing_run`'s VERIFY
    input pre-check, whose uncoded error is no refusal (R48-09, R48-10), and `main`'s guard
    (D48-03).

    Design B (D48-03 half 1, R48-04): every coded seal sits in a handler other than the broad
    one, or in the `else:` clause, so a failure inside a coded seal, or after the package
    publish, escapes and is never re-coded SVC_RUN_RAISED_UNEXPECTEDLY. Before the publish, the
    package's retained and corpus binding is checked through `_pre_publish_problem`, and a
    difference raises into the existing SVC_FIXTURE_ASSEMBLY_REFUSED seal (D48-01, D48-02).
    The post-acquisition predicates raise no demo3 refusal, so none of them reaches that seal.

    D72-01, D72-02 (R72-E1): after the input checks pass and before the ledger record, a run under
    the v6.7 authorization id, and no other, publishes the repository's v6.7 consumption record;
    from there the run is consumed whatever its outcome (D72-04 and R72-03 refuse later starts)."""
    roots = {"store_root": store_root, "repository_root": repository_root}
    try:
        manifest_bytes, _events = store.read_run(run_id=run_id, **roots)
        manifest = chain.manifest_document(manifest_bytes)
        if manifest is None:
            return _envelope(
                submission=store.SUBMISSION_RUN_OPENED,
                run_id=run_id,
                reason_code=store.STORE_LOG_NOT_INTACT,
            )
        code = _first_refusal(_RUN_BOUND_FILE_CHECKS, repository_root)
        if code is None:
            code = _first_refusal(_INPUT_CHECKS, applicability_records, manifest, fixture_directory)
        if code is not None:
            return globals()["_seal"](
                run_id=run_id,
                manifest=manifest,
                manifest_bytes=manifest_bytes,
                terminal_state=lifecycle.BLOCKED,
                reason_code=code,
                cause_code=None,
                package=None,
                now=now,
                **roots,
            )
        if request["run_authorization_id"] == V67_RUN_AUTHORIZATION_ID:
            store.publish_v67_consumption_record(
                _v67_record_bytes(request, run_id, manifest_bytes), repository_root=repository_root
            )
        try:
            store.publish_consumption(
                chain.record_bytes(
                    chain.consumption_record_for(
                        authorization_id=request["run_authorization_id"],
                        run_id=run_id,
                        manifest_sha256=chain.sha256_hex(manifest_bytes),
                        consumed_at_utc=now,
                    )
                ),
                authorization_id=request["run_authorization_id"],
                **roots,
            )
        except store.StoreRefusedError as exc:
            # R44-06: the loser of a ledger race seals BLOCKED at once and consumes nothing.
            # Any other refusal, or a record naming this run, is the tail's exit 33.
            if exc.code != store.STORE_RECORD_EXISTS or not globals()["_spent_by_another_run"](
                run_id=run_id, authorization_id=request["run_authorization_id"], **roots
            ):
                raise
            return globals()["_seal"](
                run_id=run_id,
                manifest=manifest,
                manifest_bytes=manifest_bytes,
                terminal_state=lifecycle.BLOCKED,
                reason_code=terminal.SVC_RESUME_AUTHORIZATION_REFUSED,
                cause_code=request_contract.SVC_AUTHORIZATION_ALREADY_CONSUMED,
                package=None,
                now=now,
                **roots,
            )
        store.append_event(
            run_id=run_id, entered_state=lifecycle.CONSUMED, entered_at_utc=now, **roots
        )
    except store.StoreRefusedError as exc:
        return _envelope(
            submission=store.SUBMISSION_RUN_OPENED, run_id=run_id, reason_code=exc.code
        )
    sealing = {
        "run_id": run_id,
        "manifest": manifest,
        "manifest_bytes": manifest_bytes,
        "now": now,
        **roots,
        **_retained_keyword(retained_set_directory),
    }
    try:
        try:
            for state in (lifecycle.ACQUIRING, lifecycle.EVALUATING):
                store.append_event(run_id=run_id, entered_state=state, entered_at_utc=now, **roots)
            problem = globals()["_retained_target_problem"](
                manifest, retained_set_directory, fixture_directory
            )
            if problem is not None:
                raise retained.RetainedSetRefusedError(problem, "the set and the manifest")
            stage_two = (
                {}
                if retained_set_directory is None
                else {
                    "retained_set_directory": retained_set_directory,
                    "retained_set_sha256": manifest["retained_set_sha256"],
                }
            )
            document = globals()["_acquire_document"](
                fixture_directory=fixture_directory,
                applicability_records=applicability_records,
                repository_root=repository_root,
                **stage_two,
            )
            # D48-01, D48-02: the package's binding is checked before it is published.
            problem = globals()["_pre_publish_problem"](manifest, document, retained_set_directory)
            if problem is not None:
                raise retained.RetainedSetRefusedError(problem, "the package and the manifest")
            pinned = globals()["_bound_files_unchanged"](repository_root) and globals()[
                "_document_bindings_pinned"
            ](document)
            if pinned:
                globals()["_sealed_record_for"](
                    manifest=manifest, manifest_bytes=manifest_bytes, package=document, now=now
                )
        except fixture_run.FixtureRunRefusedError as exc:
            # R43-26: a refusal over a changed tree is the bound-file stop, not demo3's.
            if not globals()["_bound_files_unchanged"](repository_root):
                return globals()["_seal"](
                    terminal_state=lifecycle.FAILED,
                    reason_code=terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN,
                    cause_code=None,
                    package=None,
                    **sealing,
                )
            return globals()["_seal"](
                terminal_state=lifecycle.FAILED,
                reason_code=terminal.SVC_FIXTURE_ASSEMBLY_REFUSED,
                cause_code=exc.code,
                package=None,
                **sealing,
            )
        except store.StoreRefusedError:
            raise
        except Exception:  # noqa: BLE001 -- R43-04: after CONSUMED, an uncoded error seals FAILED
            return globals()["_seal"](
                terminal_state=lifecycle.FAILED,
                reason_code=terminal.SVC_RUN_RAISED_UNEXPECTEDLY,
                cause_code=None,
                package=None,
                **sealing,
            )
        else:
            # D48-03 half 1 (Design B): a failure in these coded seals, or after the publish,
            # escapes; it is never re-coded RAISED.
            if not pinned:
                return globals()["_seal"](
                    terminal_state=lifecycle.FAILED,
                    reason_code=terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN,
                    cause_code=None,
                    package=None,
                    **sealing,
                )
            try:
                store.publish_package(chain.record_bytes(document), run_id=run_id, **roots)
            except store.StoreRefusedError as exc:
                return globals()["_seal"](
                    terminal_state=lifecycle.FAILED,
                    reason_code=terminal.SVC_PACKAGE_PUBLISH_REFUSED,
                    cause_code=exc.code,
                    package=None,
                    **sealing,
                )
            return globals()["_seal"](
                terminal_state=lifecycle.SEALED,
                reason_code=None,
                cause_code=None,
                package=document,
                **sealing,
            )
    except store.StoreRefusedError as exc:
        return _envelope(
            submission=store.SUBMISSION_RUN_OPENED, run_id=run_id, reason_code=exc.code
        )


def _v67_start_refusal(repository_root: Path) -> str | None:
    """D72-04 then D72-01 (R72-03): the v6.7 close marker first, then the v6.7 record; the
    refusal code of a new start, or None when neither exists. Checked for every authorization
    id (R72-E1); the store reads both, so this module reads no file for it."""
    if store.v67_close_marker_exists(repository_root=repository_root):
        return SVC_AUTHORIZATION_EXPIRED
    if store.v67_consumption_record_exists(repository_root=repository_root):
        return SVC_CONSUMPTION_RECORD_EXISTS
    return None


def _v67_record_bytes(request: object, run_id: str, manifest_bytes: bytes) -> bytes:
    """The canonical v6.7 consumption record (D72-01): no time field and no path, so a resumed
    run of the same id builds the same bytes and its publish is idempotent."""
    return chain.record_bytes(
        {
            "record_kind": "V67_RISKMVP_CONSUMPTION",
            "schema_version": 1,
            "authorization_id": request["run_authorization_id"],
            "run_id": run_id,
            "manifest_sha256": chain.sha256_hex(manifest_bytes),
            "target_repository": request["target_repository"],
            "commit_sha": request["commit_sha"],
        }
    )


def run(
    request: object,
    authorization: object,
    *,
    applicability_records: object,
    fixture_directory: object,
    consumed_ids: frozenset,
    now: str,
    hayes_code_commit: str,
    store_root: Path,
    repository_root: Path,
    retained_set_directory: object = None,
) -> dict:
    """Run one request to its envelope; an accepted run ends in exactly one terminal record.

    An instant that is not a calendar-valid Z instant is a caller error, raised before anything is
    read or written; ValueError and TypeError from the store's caller checks propagate (R42-02).
    The ledger read below and then the existing-run probe `_existing_run` run next, before the
    fixture is read (D44-05); a run already on disk is answered from its stored files. Both read
    the store root first, so a refused store root answers 33 before an applicability (34) or
    fixture (35) refusal of the same call (R44-14, change 1).

    D48-06 (W1): a frozenset `consumed_ids` is unioned with a fresh `store.read_consumed_ids`
    read, so a stale set journals a spent authorization (exit 32) and opens no run. A ledger
    read refusal answers its store code (exit 33) with nothing written, as `main` does. Any
    other type passes through untouched to the store's caller checks.

    `retained_set_directory` (D45-01) is the supplied retained set of a retained replay, or None
    for a fixture-only run. It is verified and its target compared with the request's before a
    run opens; a refusal is `SVC_FIXTURE_MANIFEST_UNREADABLE` (exit 35, nothing written, R45 Q3),
    and its digest is bound in the manifest as `retained_set_sha256` (D45-04). A fixture-only
    run's fixture may carry no `fixture:retained/` alias: it is refused the same way (CR45-C1).

    D72-04, D72-01, R72-03, R72-E1: after the existing-run probe, so a duplicate or resume of the
    consumed run is still answered (D72-02), a new start under any authorization id is refused
    with SVC_AUTHORIZATION_EXPIRED when a v6.7 close marker exists, else with
    SVC_CONSUMPTION_RECORD_EXISTS when the v6.7 record exists (exit 35, nothing written).

    D72-09 (CR71-IN-06): directly after the instant check, a retained set that overlaps the store
    root either way is SVC_STORE_RETAINED_OVERLAP (exit 35), nothing read or written.
    """
    if not request_contract.is_utc_instant(now):
        raise ValueError(f"{request_contract.SVC_CLOCK_INSTANT_INVALID}: now is not a Z instant")
    if _roots_overlap(store_root, retained_set_directory):
        return _envelope(reason_code=SVC_STORE_RETAINED_OVERLAP)
    if type(consumed_ids) is frozenset:
        # D48-06 (W1): a stale set cannot open a run for a spent authorization.
        try:
            fresh = store.read_consumed_ids(store_root=store_root, repository_root=repository_root)
        except store.StoreRefusedError as exc:
            return _envelope(reason_code=exc.code)
        consumed_ids = consumed_ids | fresh
    found = globals()["_existing_run"](
        request,
        authorization,
        applicability_records=applicability_records,
        fixture_directory=fixture_directory,
        consumed_ids=consumed_ids,
        now=now,
        hayes_code_commit=hayes_code_commit,
        store_root=store_root,
        repository_root=repository_root,
        **_retained_keyword(retained_set_directory),
    )
    if found is not None:
        return found
    code = _v67_start_refusal(repository_root)
    if code is not None:
        return _envelope(reason_code=code)
    digest = globals()["_acceptance_digest"](fixture_directory)
    if digest is None:
        return _envelope(reason_code=terminal.SVC_FIXTURE_MANIFEST_UNREADABLE)
    bound_retained: dict = {}
    if retained_set_directory is not None:
        try:
            set_digest = retained.retained_set_sha256(Path(retained_set_directory))
        except (retained.RetainedSetRefusedError, *_READ_ERRORS):
            return _envelope(reason_code=terminal.SVC_FIXTURE_MANIFEST_UNREADABLE)
        if (
            globals()["_retained_acceptance_problem"](
                retained_set_directory, fixture_directory, request, bound_digest=set_digest
            )
            is not None
        ):
            return _envelope(reason_code=terminal.SVC_FIXTURE_MANIFEST_UNREADABLE)
        bound_retained = {"retained_set_sha256": set_digest}
    elif globals()["_fixture_carries_retained_alias"](fixture_directory):
        # CR45-C1: a fixture-only run's fixture may carry no retained alias.
        return _envelope(reason_code=terminal.SVC_FIXTURE_MANIFEST_UNREADABLE)
    code = globals()["_pre_run_applicability_refusal"](
        request,
        authorization,
        applicability_records,
        fixture_directory,
        consumed_ids=consumed_ids,
        now=now,
        hayes_code_commit=hayes_code_commit,
        fixture_corpus_sha256=digest,
    )
    if code is not None:
        return _envelope(reason_code=code)
    try:
        submission, name = store.submit_request(
            request,
            authorization,
            consumed_ids=consumed_ids,
            now=now,
            hayes_code_commit=hayes_code_commit,
            fixture_corpus_sha256=digest,
            store_root=store_root,
            repository_root=repository_root,
            **bound_retained,
        )
    except store.StoreRefusedError as exc:
        return _envelope(reason_code=exc.code)
    if submission == store.SUBMISSION_JOURNALED:
        return _envelope(
            submission=store.SUBMISSION_JOURNALED,
            reason_code=name[_JOURNAL_PREFIX_LENGTH : -len(_JOURNAL_SUFFIX)],
            journal_entry=name,
        )
    return globals()["_run_opened"](
        run_id=name,
        request=request,
        applicability_records=applicability_records,
        fixture_directory=fixture_directory,
        now=now,
        store_root=store_root,
        repository_root=repository_root,
        **_retained_keyword(retained_set_directory),
    )


def exit_code_of(envelope: dict) -> int:
    """The ruled exit of an envelope (D43-17); ValueError for an envelope no path returns."""
    state = envelope.get("terminal_state")
    if state == lifecycle.SEALED:
        return EXIT_RUN_SEALED
    if state == lifecycle.BLOCKED:
        return EXIT_RUN_BLOCKED
    if state == lifecycle.FAILED:
        return EXIT_RUN_FAILED
    if envelope.get("submission") == store.SUBMISSION_JOURNALED:
        return EXIT_REQUEST_JOURNALED
    reason = envelope.get("reason_code")
    if reason in _STORE_CODES:
        return EXIT_STORE_REFUSED
    if (
        reason in APPLICABILITY_FILE_CODES
        or reason in BOUND_FILE_CODES
        or reason == terminal.SVC_APPLICABILITY_NOT_BOUND
    ):
        return EXIT_APPLICABILITY_FILE_REFUSED
    if reason in (
        SVC_ARGUMENTS_REFUSED,
        SVC_STORE_RETAINED_OVERLAP,
        SVC_AUTHORIZATION_EXPIRED,
        SVC_CONSUMPTION_RECORD_EXISTS,
        terminal.SVC_FIXTURE_MANIFEST_UNREADABLE,
    ):
        return EXIT_ARGUMENTS_REFUSED
    if reason == SVC_COMMAND_RAISED_UNEXPECTEDLY:
        return EXIT_COMMAND_RAISED
    raise ValueError(f"no exit for reason code {reason!r}")


def replay(
    run_id: object,
    *,
    request: object,
    authorization: object,
    applicability_records: object,
    fixture_directory: object,
    store_root: Path,
    repository_root: Path,
    retained_set_directory: object = None,
) -> tuple[str, ...]:
    """Replay one sealed run from the inputs its manifest binds; `()` when everything matches.

    D45-01: a retained run is rebuilt through stage 2 over `retained_set_directory`. A SEALED
    retained run replayed without its set, with another set or with a set that refuses is
    `REPLAY_CORPUS_MISMATCH`; a FAILED retained assembly refusal needs its bound set too, and
    binds the stored cause (CR45-C2, R45-05); so does every other FAILED class of a retained
    run, and a set given for a null binding is `REPLAY_CORPUS_MISMATCH` (SEALED and FAILED only)
    (CR45R2-C1, W3, CR45R3-I2).

    D43-05, R43-09, R43-12. Replay reads the manifest, the events and the sealed files through the
    store's readers, checks the R43-05 cross-check `seal_problems`, checks the supplied request
    and authorization against the manifest's digests, and rebuilds and compares byte for byte. A
    SEALED run rebuilds both the package and the terminal record; a BLOCKED or FAILED run
    re-derives its stop from the supplied inputs and rebuilds the terminal record only. Findings
    are returned in `REPLAY_FINDING_CODES` order. Replay writes nothing.
    The cross-check is given the package bytes (R43-16): a package beside a BLOCKED or FAILED
    record is REPLAY_SEAL_INCONSISTENT, and a SEALED run without one is REPLAY_PACKAGE_ABSENT.
    A SEALED run whose supplied repository root fails the bound-file chain is
    REPLAY_BOUND_FILES_NOT_PINNED, reported before any rebuild (R43-22).

    Total over exactly these classes: a store refusal or ValueError from the readers, a
    TypeError or ValueError from serialising the request or authorization, the demo3 refusal from
    `build_document`, and a ValueError from `terminal_record_for`. Any other exception raised
    inside `build_document` propagates (T-43-54).

    D72-09 (CR71-IN-06): a retained set that overlaps the store root either way is
    `(REPLAY_RECORDS_UNREADABLE,)` before anything is read.
    """
    if _roots_overlap(store_root, retained_set_directory):
        return (REPLAY_RECORDS_UNREADABLE,)
    roots = {"store_root": store_root, "repository_root": repository_root}
    try:
        manifest_bytes, events = store.read_run(run_id=run_id, **roots)
        package_bytes, terminal_bytes = store.read_sealed_files(run_id=run_id, **roots)
    except (store.StoreRefusedError, ValueError):
        return (REPLAY_RECORDS_UNREADABLE,)
    manifest = chain.manifest_document(manifest_bytes)
    if manifest is None:
        return (REPLAY_RECORDS_UNREADABLE,)
    seal_found = terminal.seal_problems(
        manifest_bytes=manifest_bytes,
        events=events,
        terminal_bytes=terminal_bytes,
        package_bytes=package_bytes,
    )
    if seal_found == (terminal.TERMINAL_PACKAGE_PRESENCE_MISMATCH,) and package_bytes is None:
        return (REPLAY_PACKAGE_ABSENT,)
    if seal_found != ():
        return (REPLAY_SEAL_INCONSISTENT,)
    found: set[str] = set()
    for supplied, field, code in (
        (request, "request_record_sha256", REPLAY_REQUEST_MISMATCH),
        (authorization, "authorization_record_sha256", REPLAY_AUTHORIZATION_MISMATCH),
    ):
        try:
            if chain.sha256_hex(chain.record_bytes(supplied)) != manifest[field]:
                found.add(code)
        except (TypeError, ValueError):
            found.add(code)
    if found:
        return tuple(code for code in REPLAY_FINDING_CODES if code in found)
    # The cross-check passed, so the last event is the single final event and both it and the
    # terminal record are canonical documents.
    final_event = chain._canonical_document(events[-1][1])
    stored_record = chain._canonical_document(terminal_bytes)
    terminal_state = final_event["entered_state"]
    reason_code = final_event.get("reason_code")
    sealed_at_utc = final_event["entered_at_utc"]
    rebuilding = {
        "fixture_directory": fixture_directory,
        "applicability_records": applicability_records,
        "repository_root": repository_root,
    }
    stage_two = globals()["_stage_two_keywords"](manifest, retained_set_directory)
    rebuilding_with_set = {**rebuilding, **stage_two}
    if terminal_state == lifecycle.SEALED:
        if _acceptance_digest(fixture_directory) != manifest[
            "fixture_corpus_sha256"
        ] or not globals()["_replay_retained_matches"](manifest, retained_set_directory):
            found.add(REPLAY_CORPUS_MISMATCH)
        if not _applicability_bound(applicability_records, manifest, fixture_directory):
            found.add(REPLAY_APPLICABILITY_NOT_BOUND)
        if not globals()["_bound_files_unchanged"](repository_root):
            found.add(REPLAY_BOUND_FILES_NOT_PINNED)
        if found:
            return tuple(code for code in REPLAY_FINDING_CODES if code in found)
        try:
            package = fixture_run.build_document(
                **globals()["_stage_two_arguments"](rebuilding_with_set)
            )
        except fixture_run.FixtureRunRefusedError:
            return (REPLAY_PACKAGE_UNREBUILDABLE,)
        bindings = package.get("bindings") if isinstance(package, dict) else None
        bound_corpus = bindings.get("fixture_corpus_sha256") if isinstance(bindings, dict) else None
        expected = globals()["_expected_package_corpus"](manifest, retained_set_directory)
        if chain.record_bytes(package) != package_bytes or (
            expected is None or bound_corpus != expected
        ):
            found.add(REPLAY_PACKAGE_DIFFERS)
        stop = {"stopped_at": None, "reason_code": None, "cause_code": None}
    else:
        package = None
        derived = _first_refusal(_RUN_BOUND_FILE_CHECKS, repository_root)
        if derived is None:
            derived = _first_refusal(
                _INPUT_CHECKS, applicability_records, manifest, fixture_directory
            )
        if terminal_state == lifecycle.BLOCKED and reason_code in (
            terminal.SVC_RESUME_INPUT_CHANGED,
            terminal.SVC_RESUME_AUTHORIZATION_REFUSED,
        ):
            # R44-01 (d): the resume stops depend on the inputs or the instant of a resume, or
            # on a ledger race, which no supplied input reproduces; no stop is derived and the
            # cross-check binds them, as T-43-50 does for the FAILED class.
            cause_code = stored_record["cause_code"]
        elif terminal_state == lifecycle.BLOCKED:
            if derived is None or derived != reason_code:
                return (REPLAY_STOP_DIFFERS,)
            cause_code = None
        elif derived is not None:
            return (REPLAY_STOP_DIFFERS,)
        elif not globals()["_replay_retained_matches"](manifest, retained_set_directory):
            # R45-05, CR45R2-C1: a FAILED retained run replays only over its bound set, whatever
            # its reason; a set given for a null binding is a mismatch too (CR45R2-W3).
            return (REPLAY_CORPUS_MISMATCH,)
        elif (
            reason_code == terminal.SVC_FIXTURE_ASSEMBLY_REFUSED
            and manifest.get("retained_set_sha256") is not None
        ):
            # CR45-C2: the stored cause came from mid-run set state no supplied input reproduces,
            # so it is bound as T-43-50 binds the FAILED class.
            cause_code = stored_record["cause_code"]
        elif reason_code == terminal.SVC_FIXTURE_ASSEMBLY_REFUSED:
            try:
                fixture_run.build_document(**globals()["_stage_two_arguments"](rebuilding_with_set))
            except fixture_run.FixtureRunRefusedError as exc:
                if exc.code != stored_record["cause_code"]:
                    return (REPLAY_STOP_DIFFERS,)
                cause_code = exc.code
            else:
                return (REPLAY_STOP_DIFFERS,)
        else:
            # SVC_PACKAGE_PUBLISH_REFUSED, SVC_RUN_RAISED_UNEXPECTEDLY,
            # SVC_BOUND_FILES_CHANGED_DURING_RUN and SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION depend
            # on store, exception, interrupt or mid-run state no input reproduces; the
            # cross-check binds them (T-43-50).
            cause_code = stored_record["cause_code"]
        stop = {
            "stopped_at": chain.current_state(events[:-1]),
            "reason_code": reason_code,
            "cause_code": cause_code,
        }
    try:
        record = terminal.terminal_record_for(
            manifest=manifest,
            manifest_sha256=chain.sha256_hex(manifest_bytes),
            terminal_state=terminal_state,
            package=package,
            sealed_at_utc=sealed_at_utc,
            **stop,
        )
    except ValueError:
        found.add(REPLAY_TERMINAL_UNREBUILDABLE)
    else:
        if chain.record_bytes(record) != terminal_bytes:
            found.add(REPLAY_TERMINAL_DIFFERS)
    return tuple(code for code in REPLAY_FINDING_CODES if code in found)


def main(argv: list[str] | None = None) -> int:
    """The one `-m` command: one JSON envelope line on stdout and the ruled exit (D43-17).

    Order: the arguments, then each path flag absolute and non-empty (exit 35, R43-15), then the
    store root and the retained set must not overlap either way (exit 35,
    SVC_STORE_RETAINED_OVERLAP, D71-02; through `_roots_overlap`, which `run` and `replay` share,
    D72-09), the request and authorization files, the instant and
    the commit (each exit 35), the pinned applicability file (exit 34), the five bound files
    (exit 34, R43-18), then `run` (0, 30-34, or 35: 34 for applicability records refused before
    a run, R43-17 and R43-19, and 35 for a fixture unreadable before a run, R43-03). An
    exception `run` raises is answered by one envelope SVC_COMMAND_RAISED_UNEXPECTEDLY, exit 36,
    never a traceback (D48-03, CR43-07).
    Every root is a `Path` of the given string, never resolved.

    The ledger is read with `store.read_consumed_ids` after the exit-34 checks and before `run`,
    and its set is passed as `consumed_ids` (D44-03). A duplicate whose pinned or bound files have
    changed therefore exits 34 before the duplicate path, writing nothing (R44-10). A ledger or
    store-root refusal is exit 33 and `run` is not called; because the read precedes `run`, a bad
    store root or a malformed ledger answers 33 before `run()`'s 35 for an unreadable fixture
    manifest (R44-14, change 2).
    """
    arguments = sys.argv[1:] if argv is None else argv
    envelope = _envelope(reason_code=SVC_ARGUMENTS_REFUSED)
    parsed = globals()["_parse_arguments"](arguments)
    if parsed is not None and not globals()["_paths_absolute"](parsed):
        parsed = None
    elif parsed is not None and globals()["_store_retained_overlap"](parsed):
        envelope = _envelope(reason_code=SVC_STORE_RETAINED_OVERLAP)
        parsed = None
    if parsed is not None:
        request_read, request = _read_json_file(parsed["request"])
        authorization_read, authorization = _read_json_file(parsed["authorization"])
        if (
            request_read
            and authorization_read
            and request_contract.is_utc_instant(parsed["now"])
            and request_contract._matches(
                request_contract.COMMIT_SHA_PATTERN, parsed["hayes_commit"]
            )
        ):
            data = _read_pinned_bytes(parsed["repository_root"])
            code = _first_refusal(_PINNED_CHECKS, data)
            if code is None:
                code = _first_refusal(_BOUND_FILE_CHECKS, parsed["repository_root"])
            if code is not None:
                envelope = _envelope(reason_code=code)
            else:
                try:
                    consumed = store.read_consumed_ids(
                        store_root=Path(parsed["store_root"]),
                        repository_root=Path(parsed["repository_root"]),
                    )
                except store.StoreRefusedError as exc:
                    envelope = _envelope(reason_code=exc.code)
                else:
                    retained_flag = (
                        {"retained_set_directory": Path(parsed["retained_set"])}
                        if "retained_set" in parsed
                        else {}
                    )
                    # D48-03 (CR43-07): one envelope, never a traceback (D43-17).
                    try:
                        envelope = run(
                            request,
                            authorization,
                            applicability_records=json.loads(data.decode("utf-8")),
                            fixture_directory=Path(parsed["fixture_dir"]),
                            consumed_ids=consumed,
                            now=parsed["now"],
                            hayes_code_commit=parsed["hayes_commit"],
                            store_root=Path(parsed["store_root"]),
                            repository_root=Path(parsed["repository_root"]),
                            **retained_flag,
                        )
                    except Exception:  # noqa: BLE001 -- D48-03: one envelope, never a traceback
                        envelope = _envelope(reason_code=SVC_COMMAND_RAISED_UNEXPECTEDLY)
    sys.stdout.write(json.dumps(envelope, sort_keys=True) + "\n")
    return exit_code_of(envelope)


if __name__ == "__main__":
    raise SystemExit(main())
