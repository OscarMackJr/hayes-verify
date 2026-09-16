"""RECON-03's adoption gate: the manifest, the header format, and the provenance check (D20-12).

**Phase 20 adopts nothing (D20-09).** It classifies public `origin/main` and ships the gate that
every later adoption must pass through. `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json` is created
with zero entries.

**What the header and byte-copy scan reaches, and what it does not (T-20-38, D20-19).** The scan
covers the four `demo1a_` namespaces D20-11 reserves (`ADOPTION_SCAN_GLOBS`) and, widened by plan
20-12, also `src/hayes_verify/*.py`, `tests/test_*.py` and `schemas/*.json`
(`ADOPTION_COLLISION_SCAN_GLOBS`). It does not reach a population path: 48 of the 289 population
paths carry protected untracked Wave 2D twins that D20-08 forbids hashing, so every population
path is exempt from this scan by construction, proven by
`::test_the_byte_copy_scan_never_reaches_a_population_path`. A copy landing at a population path
is instead detected by the record's pinned presence-class counts
(`tests/test_demo1a_reconciliation.py::test_the_presence_class_counts_are_the_pinned_measurement`,
demonstrated by `::test_a_byte_copy_planted_at_an_absent_population_path_moves_its_presence_class`).
A copy landing anywhere else -- outside both glob tuples and outside the population -- is
undetected by this gate; that residual is registered as an accepted risk, T-20-115. Within the
surface it does reach, `tests/test_demo1a_adoption_manifest.py` fails the moment an entry, an
adoption header, or an unregistered byte copy of an origin blob appears, without that test's own
docstring being rewritten to record what was adopted and under what authority.

**Provenance has two forms, and this module checks both (D20-12).**

    - **The manifest** is the tracked source of truth. Each entry records the source commit, path
      and blob, the destination, the deviations, the adoption test and the reconciliation final
      state the adoption rests on. Every source blob is recomputed from committed objects through
      `demo1a_git_reader.walk_blobs` -- never trusted as written.
    - **The header** is a single line each adopted *code* file carries in its own first lines,
      citing its manifest entry. A JSON or schema destination cannot carry a comment, so it is
      manifest-only; what keeps that half honest is the on-disk scan below.

    The third leg is the one neither form gives on its own: the on-disk file set within the
    scan's surface must agree with the manifest. A file carrying a header no entry knows about,
    and a file whose normalised bytes equal an origin population blob with no entry at all, are
    both refused -- unless the file sits at a population path, which this scan never reaches.

**`git_blob_id` is Python arithmetic, not a git verb (D20-17, D20-18).** It computes git's own
object id -- SHA-1 over `blob <length>` plus a NUL plus the bytes -- in this process. It runs no
subprocess and adds no verb to `demo1a_git_reader`'s allowlist, which stays pinned `==` its four.
Plan 20-04 applied it to files in the `demo1a_` namespace only; plan 20-12 widened its application,
under D20-19, to the two glob tuples this scan covers, exempting every population path from ever
being hashed. Each of the three conditions the developer's own D20-18 ruling named for the
narrower scope still holds verbatim under the wider one: it adds no git verb, it never touches an
untracked origin twin -- now enforced by `::test_the_byte_copy_scan_never_reaches_a_population_path`
rather than by namespace scope alone -- and it serves RECON-03's adoption gate. It is not part of
the presence-class computation D20-17 governs. D20-18 is not re-litigated and its blocker is not
re-raised here: the developer adjudicated on 2026-09-15 that D20-17's prohibition on a
`hash-object` helper is scoped to the presence class and to the verb allowlist, and no shipped
module invokes `hash-object`. The function is pinned by
`tests/test_demo1a_adoption_manifest.py::test_the_git_blob_id_function_agrees_with_git_hash_object`,
which may shell out to git because it is test code.

**Why the bytes are normalised before they are hashed.** This repository runs `core.autocrlf=true`
with no `.gitattributes`, so a file copied out of a committed blob lands on disk with CRLF endings
while the blob itself is LF. A raw comparison would miss exactly the silent copy this scan exists
to catch. The normaliser is passed in rather than imported, so this module does not depend on
`demo1a_reconciliation`.

**This module never writes.** It reads the manifest, the schema and files under the workspace root,
and it reaches a subprocess only through `hayes_verify.demo1a_git_reader`. It imports no network
module, and it does not import `hayes_verify.demo1a_reconciliation`: the dependency runs one way,
because a gate that imported the record it constrains would be circular.

Reproduction is always `./.venv/Scripts/python.exe` (T-1-28): a sibling worktree shadows
`hayes_verify` on the system interpreter.
"""

from __future__ import annotations

import ast
import hashlib
import json
from collections.abc import Callable
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify.demo1a_git_reader import walk_blobs

# ---------------------------------------------------------------------------------------------
# A. Paths and the header contract.
# ---------------------------------------------------------------------------------------------

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

# Kept as a repo-relative string as well as an absolute path: the header cites the manifest by
# repo-relative path, and `demo1a_reconciliation` resolves it against whatever root it was given.
MANIFEST_RELATIVE_PATH: Final[str] = "docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json"
MANIFEST_PATH: Final[Path] = REPOSITORY_ROOT / MANIFEST_RELATIVE_PATH
SCHEMA_PATH: Final[Path] = (
    REPOSITORY_ROOT / "schemas" / "demo1a_adoption_manifest.schema.json"
)

# The header format is a cross-phase contract: Phase 22 writes headers this parser must read, so
# the prefix and the four field names are fixed here and changed only with the entries that carry
# them. Round-tripped by `::test_the_header_round_trips_and_is_read_from_the_first_lines_only`.
ADOPTION_HEADER_PREFIX: Final[str] = "# demo1a-adoption:"
ADOPTION_HEADER_FIELDS: Final[tuple[str, ...]] = (
    "manifest",
    "source_commit",
    "source_path",
    "source_blob",
)

# A header is a header only at the top of a file. Searching the whole file would let a constant, a
# docstring or a test fixture mentioning the prefix read as a provenance claim -- including in this
# module's own source, which the scan below reads like any other `demo1a_` file.
ADOPTION_HEADER_SEARCH_LINES: Final[int] = 5

# The four namespaces D20-11 reserves for an adoption, as globs over the workspace root. The
# manifest schema pins the same four as a `destination_path` pattern; this tuple is what finds a
# file that was never registered at all.
ADOPTION_SCAN_GLOBS: Final[tuple[str, ...]] = (
    "src/hayes_verify/demo1a_*.py",
    "tests/test_demo1a_*.py",
    "schemas/demo1a_*.schema.json",
    "tests/fixtures/demo1a/**/*",
)

# Widened past the four `demo1a_` namespaces by plan 20-12 (D20-19, T-20-38): the destinations
# D20-11 protects *against* rather than reserves, as globs over the workspace root. The pass over
# these globs is exactly as strong as the pass over `ADOPTION_SCAN_GLOBS`, with one exception --
# every population path is exempt, because 48 of the 289 population paths carry protected
# untracked Wave 2D twins that D20-08 forbids hashing, and the developer's D20-18 ruling states
# that `git_blob_id` never touches one. `::test_the_byte_copy_scan_never_reaches_a_population_path`
# fails if that exemption is ever removed.
ADOPTION_COLLISION_SCAN_GLOBS: Final[tuple[str, ...]] = (
    "src/hayes_verify/*.py",
    "tests/test_*.py",
    "schemas/*.json",
)

# The only final states an adoption may rest on (D20-05). Phase 22's adoption scope is read from
# the precedence predicate, and this is where that reading is enforced.
ADOPTABLE_FINAL_STATES: Final[tuple[str, ...]] = ("reuse", "adapt")

PROBLEM_CODES: Final[tuple[str, ...]] = (
    "MANIFEST_SCHEMA_INVALID",
    "SOURCE_PATH_ABSENT_AT_COMMIT",
    "SOURCE_BLOB_MISMATCH",
    "DESTINATION_MISSING",
    "DUPLICATE_DESTINATION",
    "HEADER_MISSING",
    "HEADER_DISAGREES_WITH_ENTRY",
    "UNREGISTERED_ADOPTION_HEADER",
    "UNREGISTERED_BYTE_COPY_OF_ORIGIN_BLOB",
    "ADOPTION_TEST_NOT_DEFINED",
    "SOURCE_NOT_CLASSIFIED_REUSABLE",
)

_TEST_FILE: Final[str] = "tests/test_demo1a_adoption_manifest.py"

# Cited in the reconciliation record's `adoption_gate` block, so a reader gets the checks that
# enforce the claim beside the claim. Every name must be a top-level test function defined in
# `_TEST_FILE`; `::test_every_named_enforcing_test_is_defined_in_this_file` checks that with `ast`,
# so a renamed or deleted test cannot leave a dangling citation behind in the tracked record. Same
# shape as `demo1a_readonly_proof.LAYER_ENFORCING_TESTS`.
_ENFORCING_TEST_NAMES: Final[tuple[str, ...]] = (
    "test_the_adoption_set_is_empty_and_stays_empty",
    "test_a_planted_adoption_with_a_wrong_blob_is_refused",
    "test_a_planted_adoption_with_the_correct_blob_passes",
    "test_an_adoption_of_a_source_not_classified_reusable_is_refused",
    "test_an_unregistered_adoption_header_is_refused",
    "test_a_header_that_disagrees_with_its_entry_is_refused",
    "test_a_code_adoption_without_a_header_is_refused",
    "test_an_unregistered_byte_copy_of_an_origin_blob_is_refused",
    "test_an_adoption_whose_named_test_is_not_defined_is_refused",
    "test_a_source_path_absent_at_the_origin_commit_is_refused",
    "test_two_entries_with_one_destination_are_refused",
    "test_a_destination_outside_the_demo1a_namespace_is_rejected_by_the_schema",
)

ADOPTION_ENFORCING_TESTS: Final[tuple[str, ...]] = tuple(
    f"{_TEST_FILE}::{name}" for name in _ENFORCING_TEST_NAMES
)


class AdoptionManifestRefusedError(ValueError):
    """Raised when the manifest cannot be read at all -- missing, or not parseable as JSON.

    Distinct from a problem code: a problem is something the check *found* and reports in a list a
    caller can render, while this is the check being unable to start. Failing loudly here keeps a
    deleted or truncated manifest from reading as an empty adoption set, which is precisely the
    state that would make the gate pass while enforcing nothing.
    """


# ---------------------------------------------------------------------------------------------
# B. The header, and git's own blob id.
# ---------------------------------------------------------------------------------------------


def format_adoption_header(entry: dict) -> str:
    """The one-line provenance header an adopted code file carries, built from its own entry."""
    values = {
        "manifest": MANIFEST_RELATIVE_PATH,
        "source_commit": entry["source_commit"],
        "source_path": entry["source_path"],
        "source_blob": entry["source_blob"],
    }
    fields = " ".join(f"{name}={values[name]}" for name in ADOPTION_HEADER_FIELDS)
    return f"{ADOPTION_HEADER_PREFIX} {fields}"


def parse_adoption_header(text: str) -> dict | None:
    """Parse an adoption header out of `text`'s first lines, or return None if there is none.

    Only the first `ADOPTION_HEADER_SEARCH_LINES` physical lines are searched, for the reason
    argued at that constant. A line that carries the prefix but not every declared field is not a
    header: a partially parsed one would drop a field the comparison below relies on and quietly
    turn a disagreement into a match.
    """
    for line in text.splitlines()[:ADOPTION_HEADER_SEARCH_LINES]:
        stripped = line.strip()
        if not stripped.startswith(ADOPTION_HEADER_PREFIX):
            continue
        remainder = stripped[len(ADOPTION_HEADER_PREFIX) :].strip()
        parsed: dict[str, str] = {}
        for chunk in remainder.split(" "):
            name, separator, value = chunk.partition("=")
            if separator and name in ADOPTION_HEADER_FIELDS:
                parsed[name] = value
        if set(parsed) == set(ADOPTION_HEADER_FIELDS):
            return parsed
    return None


def git_blob_id(data: bytes) -> str:
    """git's own object id for `data` as a blob: SHA-1 over `blob <length>` NUL, then the bytes.

    Pure, and subprocess-free by construction (D20-18). `usedforsecurity=False` records what this
    hash is for: it is git's content address, not a security primitive, and the flag keeps the call
    working on a FIPS-restricted interpreter without changing a single digest.
    """
    framing = f"blob {len(data)}".encode("ascii") + b"\x00"
    return hashlib.sha1(framing + data, usedforsecurity=False).hexdigest()


def load_manifest(path: Path) -> dict:
    """Load the adoption manifest. Refuses rather than returning an empty set on an unreadable
    file, for the reason argued on `AdoptionManifestRefusedError`."""
    path = Path(path)
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise AdoptionManifestRefusedError(
            f"ADOPTION_MANIFEST_UNREADABLE: {path.name}: {exc}"
        ) from exc


# ---------------------------------------------------------------------------------------------
# C. The provenance check.
# ---------------------------------------------------------------------------------------------


def _schema_problem(manifest: dict) -> str | None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    errors = sorted(
        Draft202012Validator(schema).iter_errors(manifest),
        key=lambda error: list(error.path),
    )
    if not errors:
        return None
    return f"{errors[0].json_path}: {errors[0].message}"


def _defines_function(source_text: str, name: str) -> bool:
    """True if `source_text` defines a top-level function called `name`.

    Top-level only, and by `ast` rather than by a substring search: a name that appears in a
    docstring, a comment or a string literal is not a test that can run.
    """
    try:
        tree = ast.parse(source_text)
    except SyntaxError:
        return False
    return any(
        isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef) and node.name == name
        for node in tree.body
    )


def _entry_problems(
    entry: dict,
    *,
    workspace_root: Path,
    blob_at: Callable[[str, str], str | None],
    final_states: dict[str, str | None],
    seen_destinations: dict[str, str],
) -> list[str]:
    """Every problem one manifest entry carries. Ordered checks, each independent of the others."""
    problems: list[str] = []
    source_path = entry["source_path"]
    destination = entry["destination_path"]
    commit = entry["source_commit"]

    # 1. The source blob, recomputed from committed objects rather than trusted as written.
    recomputed = blob_at(commit, source_path)
    if recomputed is None:
        problems.append(f"SOURCE_PATH_ABSENT_AT_COMMIT: {commit}:{source_path}")
    elif recomputed != entry["source_blob"]:
        problems.append(
            f"SOURCE_BLOB_MISMATCH: {commit}:{source_path} is {recomputed}, "
            f"the entry says {entry['source_blob']}"
        )

    # 2. One destination, one entry.
    if destination in seen_destinations:
        problems.append(
            f"DUPLICATE_DESTINATION: {destination} is adopted from both "
            f"{seen_destinations[destination]} and {source_path}"
        )
    else:
        seen_destinations[destination] = source_path

    # 3. The destination exists, and a code destination agrees with its own header.
    target = workspace_root / destination
    if not target.is_file():
        problems.append(f"DESTINATION_MISSING: {destination}")
    elif entry["destination_kind"] == "code":
        header = parse_adoption_header(target.read_text(encoding="utf-8", errors="replace"))
        if header is None:
            problems.append(f"HEADER_MISSING: {destination}")
        else:
            disagreements = [
                name
                for name, value in (
                    ("source_commit", commit),
                    ("source_path", source_path),
                    ("source_blob", entry["source_blob"]),
                )
                if header.get(name) != value
            ]
            if disagreements:
                problems.append(
                    f"HEADER_DISAGREES_WITH_ENTRY: {destination} on {sorted(disagreements)}"
                )

    # 4. The named adoption test is really defined (RECON-03).
    test_file, _separator, test_name = entry["adoption_test"].partition("::")
    test_source = workspace_root / test_file
    if not test_source.is_file() or not _defines_function(
        test_source.read_text(encoding="utf-8", errors="replace"), test_name
    ):
        problems.append(f"ADOPTION_TEST_NOT_DEFINED: {entry['adoption_test']}")

    # 5. The source row was classified adoptable (D20-05). An unjudged row is not adoptable: no
    # classification is not a permissive classification.
    if final_states.get(source_path) not in ADOPTABLE_FINAL_STATES:
        problems.append(
            f"SOURCE_NOT_CLASSIFIED_REUSABLE: {source_path} is "
            f"{final_states.get(source_path)!r}, not one of {list(ADOPTABLE_FINAL_STATES)}"
        )
    return problems


def _scan_glob_set(
    globs: tuple[str, ...],
    *,
    workspace_root: Path,
    registered: frozenset[str],
    population_paths: frozenset[str],
    already_reported: set[str],
    origin_blob_ids: frozenset[str],
    normalise: Callable[[bytes], bytes],
) -> list[str]:
    """One pass over one glob tuple. Skips a path already reported by an earlier pass (so a file
    matching both `ADOPTION_SCAN_GLOBS` and `ADOPTION_COLLISION_SCAN_GLOBS` is reported once), a
    registered destination, and -- the D20-08/D20-18 exemption -- every population path, which
    this scan never hashes or reads for classification."""
    problems: list[str] = []
    for glob in globs:
        for path in sorted(workspace_root.glob(glob)):
            if not path.is_file():
                continue
            relative = path.relative_to(workspace_root).as_posix()
            if relative in already_reported or relative in registered:
                continue
            if relative in population_paths:
                continue
            data = path.read_bytes()
            reported = False
            if parse_adoption_header(data.decode("utf-8", errors="replace")) is not None:
                problems.append(f"UNREGISTERED_ADOPTION_HEADER: {relative}")
                reported = True
            if git_blob_id(normalise(data)) in origin_blob_ids:
                problems.append(f"UNREGISTERED_BYTE_COPY_OF_ORIGIN_BLOB: {relative}")
                reported = True
            if reported:
                already_reported.add(relative)
    return problems


def _scan_problems(
    *,
    workspace_root: Path,
    registered: frozenset[str],
    origin_blob_ids: frozenset[str],
    normalise: Callable[[bytes], bytes],
    population_paths: frozenset[str],
) -> list[str]:
    """Every file on disk, within the scan's two glob tuples, that the manifest does not account
    for -- excluding every population path (D20-08, D20-18: see the module docstring's
    "What the header and byte-copy scan reaches" section for what this does and does not cover).

    Two ways a file can give itself away: a provenance header no entry knows about, and -- for a
    JSON or schema file, which cannot carry a header at all -- bytes that are an origin population
    blob after line-ending normalisation. A file matching both `ADOPTION_SCAN_GLOBS` and
    `ADOPTION_COLLISION_SCAN_GLOBS` is reported once, not twice.
    """
    already_reported: set[str] = set()
    problems = _scan_glob_set(
        ADOPTION_SCAN_GLOBS,
        workspace_root=workspace_root,
        registered=registered,
        population_paths=population_paths,
        already_reported=already_reported,
        origin_blob_ids=origin_blob_ids,
        normalise=normalise,
    )
    problems.extend(
        _scan_glob_set(
            ADOPTION_COLLISION_SCAN_GLOBS,
            workspace_root=workspace_root,
            registered=registered,
            population_paths=population_paths,
            already_reported=already_reported,
            origin_blob_ids=origin_blob_ids,
            normalise=normalise,
        )
    )
    return problems


def check_adoption_provenance(
    *,
    repository_root: Path,
    workspace_root: Path,
    manifest: dict,
    origin_blob_ids: frozenset[str],
    final_states: dict[str, str | None],
    normalise: Callable[[bytes], bytes],
    population_paths: frozenset[str],
) -> list[str]:
    """Check the adoption manifest, the headers and the on-disk file set -- within the scan's two
    glob tuples -- against each other, and return every problem as a sorted `"<CODE>: <detail>"`
    string.

    `repository_root` is where committed objects are read from; `workspace_root` is the tree whose
    files are checked. They are separate parameters so a test can plant an adoption under
    `tmp_path` and still recompute its source blob from this repository's real objects, without
    writing a single file into this repository (T-1-11).

    `population_paths` is required, with no default: a call site that forgets it would silently
    disable the D20-08/D20-18 exemption rather than fail loudly at the call.

    Writes nothing, anywhere. An empty list means every form of provenance agrees -- never that an
    adoption was approved, which is a judgement no check makes.
    """
    schema_problem = _schema_problem(manifest)
    if schema_problem is not None:
        # Returned alone: a manifest that does not validate cannot be resolved entry by entry
        # without producing a cascade of downstream noise about a shape that is already wrong.
        return [f"MANIFEST_SCHEMA_INVALID: {schema_problem}"]

    entries = manifest["entries"]
    blob_maps: dict[str, dict[str, tuple[str, str]]] = {}

    def blob_at(commit: str, path: str) -> str | None:
        """The blob at `commit:path`, walking each commit's tree at most once per call."""
        if commit not in blob_maps:
            blob_maps[commit] = walk_blobs(commit, repository_root=Path(repository_root))
        found = blob_maps[commit].get(path)
        return None if found is None else found[1]

    problems: list[str] = []
    seen_destinations: dict[str, str] = {}
    for entry in entries:
        problems.extend(
            _entry_problems(
                entry,
                workspace_root=Path(workspace_root),
                blob_at=blob_at,
                final_states=final_states,
                seen_destinations=seen_destinations,
            )
        )

    problems.extend(
        _scan_problems(
            workspace_root=Path(workspace_root),
            registered=frozenset(entry["destination_path"] for entry in entries),
            origin_blob_ids=origin_blob_ids,
            normalise=normalise,
            population_paths=population_paths,
        )
    )
    return sorted(problems)
