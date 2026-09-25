"""RECON-04: DEMO-0's committed artifacts are byte-unchanged, against `v3.0` and literal blob ids.

**What D20-16 asks for, and why the baseline is doubled.** The tracked files under
`generated/demo/` and `docs/demo/` are pinned `==` the ten paths below. For each one, the HEAD
blob, the `v3.0` blob and `git hash-object` of the working file must all equal a **literal** blob
id written in this file. The literal is what makes a moved tag harmless: a comparison against
`v3.0:<path>` alone would agree with itself if someone re-pointed the tag at a tree carrying
changed artifacts, and agreeing with itself is not evidence. The tag is checked too
(`::test_the_v3_0_tag_still_names_the_pinned_commit`), so a moved tag is reported rather than
silently tolerated.

**Why the carriage returns are pinned per file, and why nine of them are zero.** `true` was the
measured value of `core.autocrlf` through Phases 20-23 (this module's premise when every literal
below was pinned). The repository-local value was re-measured `false` starting sometime between
Phase 23's close and 2026-09-24 (DI-25-01; cause undetermined from the written record) -- a
repository-local override of the system-wide `true`. A `.gitattributes` now exists too, and it
does not name any of these ten paths. Every `hash-object` read in this file therefore pins
`-c core.autocrlf=true` (`_pinned_hash_object`, `_PINNED_CLEAN_FILTER`), the setting every literal
below was measured under, so the address no longer depends on the untracked local configuration
(D27-12, 27-01). Pinned, `git hash-object -- <path>` applies the clean filter, so it returns the
committed blob id for all ten files whatever their line endings are on disk -- which is exactly
the property that makes a line-ending-only change invisible to a blob-identity comparison alone.
Measured 2026-09-15 and re-measured by the orchestrator before this plan ran:
`generated/demo/demo_0_external_target_criteria.json` carries **137** carriage returns on disk,
every one of them part of a CRLF pair, from a checkout conversion; the other nine carry zero. That
is a checkout artefact, not a finding and not a corruption -- the file is never rewritten to "fix"
it. Pinning the count per file is what turns a line-ending-only change into a failure -- this leg
still reads raw bytes and is unaffected by the clean-filter pin:
`::test_a_line_ending_only_change_is_detected_by_the_carriage_return_pin` shows the normalised
blob id still matching while the pin fails.

**Nothing under `generated/demo/` or `docs/demo/` is ever opened for writing here** (start ruling
Q8, T-1-11). Both RED controls copy a file into `tmp_path` and change the copy; the originals are
read as bytes and nothing else.

**No second implementation of anything.** `git_blob_id` and `normalise_line_endings` are imported
from the modules that own them. A private copy of either would be free to drift into agreement
with whatever it was measuring.

**RECON-04's other half lives here too.** The second section of this file checks the record's
`demo0_scope_limitation` block: that DEMO-0's two component statuses are read from its own
committed authority record rather than typed, that each sits beside the origin/main counterpart
the rows of this record classify, and that the authored disclosure says what it is required to say
without using any of the words that would turn a disclosure of scope into a re-opening of a
finding. The two halves share a file because they are one requirement: DEMO-0's artifacts are
unchanged, and the limitation being disclosed is a limitation of coverage rather than a defect in
what DEMO-0 concluded.

Reproduction (never a bare interpreter, T-1-28: a sibling worktree shadows `hayes_verify`):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_demo0_byte_unchanged.py
"""

from __future__ import annotations

import ast
import copy
import inspect
import json
import shutil
import subprocess
from pathlib import Path
from typing import Final

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_reconciliation as m
from hayes_verify.demo1a_adoption_manifest import git_blob_id
from hayes_verify.demo1a_git_reader import read_blob_bytes
from hayes_verify.demo1a_reconciliation import (
    BRANCH_MEASUREMENT_COMMIT,
    normalise_line_endings,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

# The two directories D20-16 pins. `git ls-files` over exactly these must return exactly the ten
# paths below -- an emptied or partial tracked set cannot pass by having nothing to compare.
DEMO0_TRACKED_DIRECTORIES: Final[tuple[str, ...]] = ("generated/demo", "docs/demo")

# The ten paths and their full blob ids. Pre-registered by the planner on 2026-09-15 from
# `20-RESEARCH.md` section 5, and re-measured independently by the orchestrator from committed
# objects before this plan ran. Code that disagrees with one of these is reporting a defect in
# itself; it is never a reason to move a pin.
DEMO0_PINNED_BLOBS: Final[dict[str, str]] = {
    "docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md": (
        "661893f15f3f30716fb31d4e880a589cb35869e6"
    ),
    "docs/demo/DEMO_0_REPORT_NARRATIVE.json": "08b386b4911056f18157153e7dbab08c2aad238d",
    "generated/demo/demo_0_authority_record.json": "10ee4327ec2278405240166f689e5bc540a3a5a5",
    "generated/demo/demo_0_component_reuse_matrix.json": (
        "bd3cfd9c255af540ba1fd267e7733cf9af12d314"
    ),
    "generated/demo/demo_0_control_support_matrix.json": (
        "7120311e7f7f404e6d8b2b2c212d33ac3683236e"
    ),
    "generated/demo/demo_0_evaluator_code_manifest.json": (
        "b6b96865f2f8a1bfc6d19c68bf3ceaf89e941c43"
    ),
    "generated/demo/demo_0_execution_path_reconciliation.json": (
        "cc32613bc69237bc9cbf762e4ede213fd8de4053"
    ),
    "generated/demo/demo_0_external_target_criteria.json": (
        "9be5952caf36c3b7b1ec71a3c1d2cace75acd585"
    ),
    "generated/demo/demo_0_runtime_gap_matrix.json": "cf74b19a670c1e05b7346612ccad6d0d2d11f93d",
    "generated/demo/demo_0_summary.json": "6c4c2632006453179efa759059e4c3ffc5946275",
}

# Written out in full rather than derived from a single special case: a pin is a measurement, and
# a comprehension that computed nine of these would be asserting its own rule rather than the
# measured fact. Every carriage return counted here is part of a CRLF pair (measured: lone_cr 0).
DEMO0_PINNED_RAW_CARRIAGE_RETURNS: Final[dict[str, int]] = {
    "docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md": 0,
    "docs/demo/DEMO_0_REPORT_NARRATIVE.json": 0,
    "generated/demo/demo_0_authority_record.json": 0,
    "generated/demo/demo_0_component_reuse_matrix.json": 0,
    "generated/demo/demo_0_control_support_matrix.json": 0,
    "generated/demo/demo_0_evaluator_code_manifest.json": 0,
    "generated/demo/demo_0_execution_path_reconciliation.json": 0,
    "generated/demo/demo_0_external_target_criteria.json": 137,
    "generated/demo/demo_0_runtime_gap_matrix.json": 0,
    "generated/demo/demo_0_summary.json": 0,
}

# The tag DEMO-0 shipped under, and the commit it must still name.
V3_0_TAG: Final[str] = "v3.0"
V3_0_TAG_COMMIT: Final[str] = "c197a6f3f288d17aa81dc7649fb1790e396f25f1"

# The last commit that touched any of the ten. Contained in `v3.0`, which is what makes the tag a
# baseline for these files rather than merely a nearby label.
DEMO0_LAST_COMMIT: Final[str] = "8d6d4aa10462cbea0b02c551a341086d1129f821"

# The file both RED controls copy. Chosen because it is the artifact the capability figures read,
# so a change to it would matter twice over.
RED_CONTROL_PATH: Final[str] = "generated/demo/demo_0_summary.json"

PINNED_PATHS: Final[tuple[str, ...]] = tuple(sorted(DEMO0_PINNED_BLOBS))

# DI-25-01, D27-12, 27-01. The clean-filter setting every literal in this file was measured under
# (Phases 20-23), pinned explicitly on every `hash-object` read so the address no longer depends
# on the untracked, repository-local `core.autocrlf` value (measured `false` since sometime
# between Phase 23's close and 2026-09-24; `.git/config` is never written by this fix).
_PINNED_CLEAN_FILTER: Final[tuple[str, str]] = ("-c", "core.autocrlf=true")


# ---------------------------------------------------------------------------------------------
# Read-only git, and the per-file assertion both RED controls drive.
# ---------------------------------------------------------------------------------------------


def _git(*args: str) -> str:
    """One read-only git read from test code, `--no-optional-locks` ahead of the verb (CR-01).

    This is test code, which is the latitude D20-17 and D20-18 both grant explicitly: no shipped
    module invokes `hash-object`, and this file adds no verb to `demo1a_git_reader`'s allowlist.
    """
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return completed.stdout.strip()


def _pinned_hash_object(path: str) -> str:
    """`git hash-object` with the clean filter pinned (DI-25-01, D27-12, 27-01), read-only.

    The independent, git-owned address `assert_demo0_file_matches_pin`'s comparisons and the
    parametrized per-file tests both need -- pinned rather than ambient, so the result no longer
    depends on the untracked, repository-local `core.autocrlf` value.
    """
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            *_PINNED_CLEAN_FILTER,
            "-C",
            str(REPO_ROOT),
            "hash-object",
            "--",
            path,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return completed.stdout.strip()


def _hash_object_of_bytes(data: bytes, *, path: str, autocrlf: str) -> str:
    """`git hash-object --stdin` over in-memory bytes, with the clean filter pinned explicitly by
    the caller (never ambient) -- the RED controls' own proof that the pin is load-bearing and
    that it still detects a genuine content change (T-27-01, T-27-02). Never passes `-w`: nothing
    is ever written into the object database.
    """
    if autocrlf not in ("true", "false"):
        raise ValueError(f"autocrlf must be 'true' or 'false', got {autocrlf!r}")
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-c",
            f"core.autocrlf={autocrlf}",
            "-C",
            str(REPO_ROOT),
            "hash-object",
            "--stdin",
            f"--path={path}",
        ],
        input=data,
        capture_output=True,
        check=True,
    )
    return completed.stdout.decode("utf-8").strip()


def _git_returncode(*args: str) -> int:
    """The same read, for a verb whose answer *is* its exit status (`merge-base --is-ancestor`)."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), *args],
        capture_output=True,
        text=True,
        check=False,
    )
    return completed.returncode


def assert_demo0_file_matches_pin(file_path: Path, pinned_blob: str, pinned_cr: int) -> None:
    """Both halves of the pin for one DEMO-0 artifact, on a file this function only ever reads.

    The normalised blob id answers "is this the same content", and the raw carriage-return count
    answers "is this the same bytes". Under `core.autocrlf=true` the first question alone cannot
    see a line-ending-only change, which is why the second is asked at all.

    Takes a path rather than reading a pinned location, so a RED control can point it at a mutated
    copy under `tmp_path` without anything under `generated/demo/` or `docs/demo/` being touched.
    """
    data = Path(file_path).read_bytes()
    computed = git_blob_id(normalise_line_endings(data))
    assert computed == pinned_blob, (
        f"{file_path}: normalised blob id {computed} does not equal the pin {pinned_blob}"
    )
    carriage_returns = data.count(b"\r")
    assert carriage_returns == pinned_cr, (
        f"{file_path}: {carriage_returns} carriage returns on disk, pinned {pinned_cr}"
    )


# ---------------------------------------------------------------------------------------------
# The set, the tag, and the containment.
# ---------------------------------------------------------------------------------------------


def test_the_tracked_demo0_artifact_set_is_exactly_the_ten_pinned_paths() -> None:
    """RECON-04's edge case `empty`: the set is asserted non-empty and equal to the ten pinned
    paths before any per-file comparison is believed.

    Equality, not containment, in both directions: an eleventh tracked artifact appearing under
    either directory is as much a change to DEMO-0's surface as an edit to one of the ten, and a
    partial or emptied set would otherwise let every per-file test below pass over nothing.
    Compared as sets, so git's own listing order never changes a verdict (edge case `ordering`).
    """
    listed = _git("ls-files", "--", *DEMO0_TRACKED_DIRECTORIES)
    tracked = {line.strip() for line in listed.splitlines() if line.strip()}

    assert tracked, "git ls-files found no tracked DEMO-0 artifact -- this gate would be vacuous"
    assert tracked == set(DEMO0_PINNED_BLOBS), {
        "unexpected": sorted(tracked - set(DEMO0_PINNED_BLOBS)),
        "missing": sorted(set(DEMO0_PINNED_BLOBS) - tracked),
    }
    assert len(DEMO0_PINNED_BLOBS) == 10
    assert set(DEMO0_PINNED_RAW_CARRIAGE_RETURNS) == set(DEMO0_PINNED_BLOBS)


def test_the_v3_0_tag_still_names_the_pinned_commit() -> None:
    """T-20-50. A moved tag is what would let a changed artifact compare equal to `v3.0:<path>`
    and pass. The tag is therefore pinned to its own commit, and the per-file test below pins the
    literal blob as well, so neither check depends on the other being sound."""
    assert _git("rev-parse", f"{V3_0_TAG}^{{commit}}") == V3_0_TAG_COMMIT


def test_the_demo0_artifacts_last_commit_is_contained_in_v3_0() -> None:
    """D20-16. `v3.0` is a baseline for these ten files only because the last commit that touched
    any of them is contained in it. Asserted by exit status, which is `merge-base --is-ancestor`'s
    entire answer, and beside it the claim that `8d6d4aa104` really is that last commit."""
    assert _git_returncode("merge-base", "--is-ancestor", DEMO0_LAST_COMMIT, V3_0_TAG) == 0
    last = _git("log", "-1", "--format=%H", "--", *DEMO0_TRACKED_DIRECTORIES)
    assert last == DEMO0_LAST_COMMIT, last


# ---------------------------------------------------------------------------------------------
# The per-file comparisons, parametrized over the sorted pinned paths (edge case `ordering`).
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("path", PINNED_PATHS)
def test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob(
    path: str,
) -> None:
    """T-20-49 / T-20-50. Three independent addresses of the same bytes -- the HEAD blob, the
    `v3.0` blob and `git hash-object` of the working file -- each compared to a literal written
    here rather than to each other. Comparing them only to each other would pass on a tag and a
    branch that had both moved together."""
    pinned = DEMO0_PINNED_BLOBS[path]
    head_blob = _git("rev-parse", f"HEAD:{path}")
    tag_blob = _git("rev-parse", f"{V3_0_TAG}:{path}")
    working_blob = _pinned_hash_object(path)

    assert head_blob == pinned, f"{path}: HEAD blob {head_blob}, pinned {pinned}"
    assert tag_blob == pinned, f"{path}: {V3_0_TAG} blob {tag_blob}, pinned {pinned}"
    assert working_blob == pinned, f"{path}: working blob {working_blob}, pinned {pinned}"


@pytest.mark.parametrize("path", PINNED_PATHS)
def test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact(
    path: str,
) -> None:
    """The in-process computation and git's own must agree on all ten, and both must equal the
    pin. This is what lets `assert_demo0_file_matches_pin` -- which both RED controls drive, on
    files under `tmp_path` that git knows nothing about -- stand in for a `hash-object` call."""
    pinned = DEMO0_PINNED_BLOBS[path]
    working_bytes = (REPO_ROOT / path).read_bytes()
    computed = git_blob_id(normalise_line_endings(working_bytes))

    assert computed == pinned, f"{path}: computed {computed}, pinned {pinned}"
    assert computed == _pinned_hash_object(path), path


@pytest.mark.parametrize("path", PINNED_PATHS)
def test_every_demo0_artifact_keeps_its_pinned_raw_carriage_return_count(path: str) -> None:
    """T-20-51, RECON-04's `adjacency` edge. The blob-id comparison above is blind to line endings
    under `core.autocrlf=true`; this is the leg that is not. Every carriage return counted is
    asserted to be part of a CRLF pair, which is the measured shape (lone_cr 0) and which keeps
    the count meaning what its name says."""
    data = (REPO_ROOT / path).read_bytes()
    pinned_cr = DEMO0_PINNED_RAW_CARRIAGE_RETURNS[path]
    carriage_returns = data.count(b"\r")
    crlf_pairs = data.count(b"\r\n")

    assert carriage_returns == pinned_cr, f"{path}: {carriage_returns} CR, pinned {pinned_cr}"
    assert crlf_pairs == pinned_cr, f"{path}: not every CR is part of a CRLF pair"
    assert_demo0_file_matches_pin(REPO_ROOT / path, DEMO0_PINNED_BLOBS[path], pinned_cr)


# ---------------------------------------------------------------------------------------------
# The two RED controls. Both mutate a copy under `tmp_path`; neither touches the repository.
# ---------------------------------------------------------------------------------------------


def test_a_one_byte_change_to_a_demo0_artifact_is_detected(tmp_path: Path) -> None:
    """T-20-49's RED control, observed red before the clean result above was believed.

    One byte of a copy is changed -- not appended, not truncated -- so the change is as small as a
    change can be, and the file stays the same length.
    """
    source = REPO_ROOT / RED_CONTROL_PATH
    copy = tmp_path / "demo_0_summary_one_byte_changed.json"
    shutil.copyfile(source, copy)

    original = copy.read_bytes()
    flipped = bytes([original[0] ^ 0x01]) + original[1:]
    copy.write_bytes(flipped)
    assert len(flipped) == len(original)
    assert flipped != original

    with pytest.raises(AssertionError):
        assert_demo0_file_matches_pin(
            copy,
            DEMO0_PINNED_BLOBS[RED_CONTROL_PATH],
            DEMO0_PINNED_RAW_CARRIAGE_RETURNS[RED_CONTROL_PATH],
        )

    # And the untouched original still passes, so the control discriminates rather than refusing
    # everything it is shown.
    assert_demo0_file_matches_pin(
        source,
        DEMO0_PINNED_BLOBS[RED_CONTROL_PATH],
        DEMO0_PINNED_RAW_CARRIAGE_RETURNS[RED_CONTROL_PATH],
    )


def test_a_line_ending_only_change_is_detected_by_the_carriage_return_pin(tmp_path: Path) -> None:
    """T-20-51's RED control, and the argument for the carriage-return pin existing at all.

    The copy's content is unchanged -- its normalised blob id still equals the literal, asserted
    here rather than assumed -- so the blob-identity leg alone would pass it. The pin is what
    fails.
    """
    source = REPO_ROOT / RED_CONTROL_PATH
    copy = tmp_path / "demo_0_summary_crlf.json"
    original = source.read_bytes()
    crlf = original.replace(b"\n", b"\r\n")
    copy.write_bytes(crlf)

    assert crlf != original, "the control file carries no line ending to convert"
    assert git_blob_id(normalise_line_endings(crlf)) == DEMO0_PINNED_BLOBS[RED_CONTROL_PATH]

    with pytest.raises(AssertionError):
        assert_demo0_file_matches_pin(
            copy,
            DEMO0_PINNED_BLOBS[RED_CONTROL_PATH],
            DEMO0_PINNED_RAW_CARRIAGE_RETURNS[RED_CONTROL_PATH],
        )


def test_the_pinned_hash_object_reads_a_crlf_copy_as_the_committed_blob() -> None:
    """T-27-02's RED control (DI-25-01, D27-12). Proves the pin is load-bearing rather than
    decorative: a CRLF copy of the control path's bytes reads as the committed blob only when the
    clean filter is explicitly pinned `true`; pinned `false` must disagree. Both settings are
    explicit here, so the result does not depend on the ambient `.git/config` value the local drift
    changed. Read-only: the bytes are taken from disk and never written back.
    """
    original = (REPO_ROOT / RED_CONTROL_PATH).read_bytes()
    crlf = original.replace(b"\n", b"\r\n")

    assert _hash_object_of_bytes(crlf, path=RED_CONTROL_PATH, autocrlf="true") == (
        DEMO0_PINNED_BLOBS[RED_CONTROL_PATH]
    )
    assert _hash_object_of_bytes(crlf, path=RED_CONTROL_PATH, autocrlf="false") != (
        DEMO0_PINNED_BLOBS[RED_CONTROL_PATH]
    )


def test_a_one_byte_change_is_detected_through_the_pinned_hash_object() -> None:
    """T-27-01's RED control. The pinned read must still see a genuine content change, so the pin
    can never be read as hiding one: a one-byte XOR flip of
    `generated/demo/demo_0_external_target_criteria.json`'s first byte, through the pinned helper,
    must not equal the pin, and the unflipped bytes must. The file is only read.
    """
    path = "generated/demo/demo_0_external_target_criteria.json"
    original = (REPO_ROOT / path).read_bytes()
    flipped = bytes([original[0] ^ 0x01]) + original[1:]

    assert _hash_object_of_bytes(original, path=path, autocrlf="true") == DEMO0_PINNED_BLOBS[path]
    assert _hash_object_of_bytes(flipped, path=path, autocrlf="true") != DEMO0_PINNED_BLOBS[path]


def test_every_hash_object_read_in_this_file_pins_the_clean_filter() -> None:
    """T-27-03's RED control. A later edit reverting a call site to the ambient
    `_git("hash-object"` read must fail this: both `hash-object` call sites in this file must read
    through `_pinned_hash_object`, and neither may call `_git("hash-object"` directly.
    """
    for target in (
        test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob,
        test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact,
    ):
        source = inspect.getsource(target)
        assert "_pinned_hash_object(" in source, target.__name__
        assert '_git("hash-object"' not in source, target.__name__


def test_no_commit_since_the_measurement_commit_touches_a_demo0_artifact() -> None:
    """T-20-49. The pins above are measurements of the working tree and of HEAD; this is the
    history-side statement that no Phase 20 commit has written into the DEMO-0 tree at all. An
    empty output is the whole assertion -- one commit touching either directory names itself."""
    touched = _git(
        "log",
        "--format=%H",
        f"{BRANCH_MEASUREMENT_COMMIT}..HEAD",
        "--",
        *DEMO0_TRACKED_DIRECTORIES,
    )
    assert touched == "", f"commits touching a DEMO-0 artifact since the pin:\n{touched}"


# ---------------------------------------------------------------------------------------------
# RECON-04's second half: the scope limitation, disclosed without re-opening anything (Q8).
#
# Every literal below is a pin measured from committed objects before this plan ran. They live
# here, in the tests, and `::test_no_scope_status_is_typed_into_the_builder` asserts that the
# builder carries none of them -- a builder that agreed with these by carrying them would be
# proving nothing about what it read.
# ---------------------------------------------------------------------------------------------

SCHEMA_PATH: Final[Path] = (
    REPO_ROOT / "schemas" / "demo1a_reconciliation_record.schema.json"
)

DEMO0_AUTHORITY_RECORD_PATH: Final[str] = "generated/demo/demo_0_authority_record.json"

SCOPE_SPEC_ITEMS: Final[tuple[int, ...]] = (3, 9)

# DEMO-0's own recorded statuses for the two components whose coverage this phase discloses.
EXPECTED_SCOPE_STATUSES: Final[dict[int, str]] = {
    3: "folded-into-sibling",
    9: "absent",
}
EXPECTED_SCOPE_PHRASES: Final[dict[int, str]] = {
    3: "onboarding/current-policy applicability",
    9: "AA4 live evaluator",
}

# The origin/main artifacts that stand where DEMO-0 found a folded-in status and nothing at all.
EXPECTED_COUNTERPART_PATHS: Final[dict[int, str]] = {
    3: "src/hayes_verify/onboarding_applicability.py",
    9: "src/hayes_verify/aa4_live_evaluator.py",
}
EXPECTED_COUNTERPART_GROUPS: Final[dict[int, str]] = {
    3: "onboarding-module",
    9: "aa4-live-evaluator",
}

DESCRIBES_THIS_BRANCH_ONLY: Final[str] = "THIS_BRANCH_TREE_ONLY"


@pytest.fixture(scope="module")
def fresh_record() -> dict:
    return m.build_record(repository_root=REPO_ROOT)


@pytest.fixture(scope="module")
def population() -> tuple:
    return m.enumerate_population(repository_root=REPO_ROOT)


def _record_validator() -> Draft202012Validator:
    return Draft202012Validator(json.loads(SCHEMA_PATH.read_text(encoding="utf-8")))


def test_the_scope_limitation_block_reads_demo0_statuses_from_the_committed_record(
    fresh_record: dict,
) -> None:
    """T-20-53. The two statuses are DEMO-0's own, read from the blob this phase pins byte-for-byte
    in the first half of this file, at the branch measurement commit -- never from the working-tree
    copy at the same path, and never typed into the builder.

    The blob is re-read here independently and the block compared against what it actually says,
    so this test would fail both if the builder typed the statuses and if it read a different
    source that happened to agree.
    """
    block = fresh_record["demo0_scope_limitation"]
    pinned_blob = DEMO0_PINNED_BLOBS[DEMO0_AUTHORITY_RECORD_PATH]

    assert block["authority_record_citation"] == {
        "role": "branch-counterpart",
        "commit": BRANCH_MEASUREMENT_COMMIT,
        "path": DEMO0_AUTHORITY_RECORD_PATH,
        "blob": pinned_blob,
    }

    source = json.loads(
        read_blob_bytes(pinned_blob, repository_root=REPO_ROOT).decode("utf-8-sig")
    )
    by_item = {
        component["spec_item"]: component for component in source["component_inventory"]
    }
    expected = [
        {
            "spec_item": item,
            "spec_phrase": by_item[item]["spec_phrase"],
            "status": by_item[item]["status"],
        }
        for item in SCOPE_SPEC_ITEMS
    ]
    assert block["component_statuses"] == expected

    # And against the pins measured before this plan ran.
    statuses = {entry["spec_item"]: entry["status"] for entry in block["component_statuses"]}
    phrases = {entry["spec_item"]: entry["spec_phrase"] for entry in block["component_statuses"]}
    assert statuses == EXPECTED_SCOPE_STATUSES
    assert phrases == EXPECTED_SCOPE_PHRASES


def test_the_scope_limitation_names_origin_main_counterparts_for_both_components(
    fresh_record: dict,
) -> None:
    """Each DEMO-0 status is placed beside the origin/main artifact that stands where it looked.

    The counterpart is cited as an origin dependency, and its blob must be exactly the blob the
    row of this record already classifies -- so the disclosure and the classification cannot drift
    apart, and neither cites bytes the other has not seen.
    """
    block = fresh_record["demo0_scope_limitation"]
    rows = {row["path"]: row for row in fresh_record["rows"]}
    counterparts = block["origin_main_counterparts"]

    assert [entry["spec_item"] for entry in counterparts] == list(SCOPE_SPEC_ITEMS)
    assert {
        entry["spec_item"]: entry["path"] for entry in counterparts
    } == EXPECTED_COUNTERPART_PATHS
    assert {
        entry["spec_item"]: entry["group"] for entry in counterparts
    } == EXPECTED_COUNTERPART_GROUPS

    for entry in counterparts:
        row = rows[entry["path"]]
        assert entry["group"] == row["group"]
        assert entry["citation"] == {
            "role": "origin-dependency",
            "commit": m.ORIGIN_MAIN_COMMIT,
            "path": row["path"],
            "blob": row["origin_blob"],
        }


def test_the_scope_limitation_describes_this_branch_only_and_reopens_nothing(
    fresh_record: dict,
) -> None:
    """T-20-52, structurally. The two facts a reader must not have to take on trust are consts in
    the schema rather than prose: what DEMO-0's statuses describe, and whether its acceptance was
    re-opened. Both negative controls are exercised, because a const that has never been observed
    rejecting anything is indistinguishable from a comment.
    """
    block = fresh_record["demo0_scope_limitation"]
    assert block["describes"] == DESCRIBES_THIS_BRANCH_ONLY
    assert block["acceptance_reopened"] is False

    validator = _record_validator()
    assert list(validator.iter_errors(fresh_record)) == []

    for mutation in ({"describes": "BOTH_TREES"}, {"acceptance_reopened": True}):
        mutated = copy.deepcopy(fresh_record)
        mutated["demo0_scope_limitation"].update(mutation)
        assert list(validator.iter_errors(mutated)) != [], mutation


def test_the_scope_limitation_statement_discloses_without_reopening(
    fresh_record: dict, population: tuple, tmp_path: Path
) -> None:
    """T-20-52, in prose. The statement must carry the three phrases that make it a disclosure of
    scope, and none of the stems that would make it a verdict on DEMO-0's findings.

    The second half is the writer's own refusal: a record whose statement carries a problem does
    not reach disk at all, and the failed write leaves no output and no temporary file behind.
    """
    statement = fresh_record["demo0_scope_limitation"]["statement"]
    assert m.disclosure_statement_problems(statement) == []

    lowered = statement.lower()
    for phrase in m.DISCLOSURE_REQUIRED_PHRASES:
        assert phrase.lower() in lowered, phrase
    assert set(m.DISCLOSURE_REQUIRED_PHRASES) == {
        "this branch",
        "scope limitation",
        "not re-opened",
    }

    mutated = copy.deepcopy(fresh_record)
    mutated["demo0_scope_limitation"]["statement"] = "This supersedes DEMO-0. " + statement
    output = tmp_path / "refused_record.json"
    with pytest.raises(m.ReconciliationInvalidError) as raised:
        m.write_record(
            mutated,
            output_path=output,
            population=population,
            repository_root=REPO_ROOT,
        )
    assert "DEMO0_SCOPE_STATEMENT_PROBLEM" in str(raised.value)
    assert not output.exists()
    assert not output.with_name(output.name + ".tmp").exists()


@pytest.mark.parametrize("term", m.DISCLOSURE_FORBIDDEN_TERMS)
def test_the_disclosure_guard_fires_on_an_injected_reopening(
    term: str, fresh_record: dict
) -> None:
    """The non-vacuity leg, term by term. A guard never observed firing proves nothing about a
    clean statement, and a guard proven to fire on only one of its stems proves nothing about the
    other twelve.

    The term is injected at the front, so the required phrases are all still present and the only
    problem that can fire is the one being tested.
    """
    statement = fresh_record["demo0_scope_limitation"]["statement"]
    assert m.disclosure_statement_problems(statement) == []

    problems = m.disclosure_statement_problems(f"{term} " + statement)
    assert problems != [], term
    assert any(term in problem for problem in problems), (term, problems)
    assert all("MISSING_PHRASE" not in problem for problem in problems), problems


def test_the_named_byte_check_is_defined() -> None:
    """The block cites the check that backs its claim that DEMO-0's artifacts are unchanged. A
    citation naming a test that does not exist is the failure mode CLAUDE.md's threat-model rule
    exists to stop, so the name is resolved against the file by `ast` rather than trusted."""
    named = m.DEMO0_BYTE_UNCHANGED_CHECK
    file_part, separator, test_part = named.partition("::")
    assert separator == "::", named
    assert file_part == "tests/test_demo1a_demo0_byte_unchanged.py"

    module_path = REPO_ROOT / file_part
    assert module_path.is_file(), file_part
    tree = ast.parse(module_path.read_text(encoding="utf-8"))
    defined = {
        node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)
    }
    assert test_part in defined, named


def test_no_scope_status_is_typed_into_the_builder() -> None:
    """T-20-53. DEMO-0's statuses, its spec phrases and both counterpart paths are read from data.
    An `ast` walk asserts the builder carries none of them as a string constant, so a status that
    changed in DEMO-0's record could not be contradicted by a literal here.

    The last two assertions are the non-vacuity leg: the same extractor does see constants the
    module genuinely carries, so an empty result above is a fact about the module rather than a
    broken extractor.
    """
    tree = ast.parse(Path(m.__file__).read_text(encoding="utf-8"))
    constants = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }

    for typed in EXPECTED_SCOPE_STATUSES.values():
        assert typed not in constants, typed
    for phrase in EXPECTED_SCOPE_PHRASES.values():
        assert phrase not in constants, phrase
    for counterpart in EXPECTED_COUNTERPART_PATHS.values():
        assert counterpart not in constants, counterpart

    assert DESCRIBES_THIS_BRANCH_ONLY in constants
    assert m.DEMO0_BYTE_UNCHANGED_CHECK in constants


def _scope_inputs(record: dict) -> tuple[dict, dict]:
    """The narrative and branch-blob inputs `build_demo0_scope_limitation` needs, so a control can
    drive it directly against synthetic rows without rebuilding the whole record."""
    narrative = {m.DEMO0_SCOPE_NARRATIVE_SLUG: record["demo0_scope_limitation"]["statement"]}
    branch_blobs = {
        DEMO0_AUTHORITY_RECORD_PATH: (
            "100644",
            DEMO0_PINNED_BLOBS[DEMO0_AUTHORITY_RECORD_PATH],
        )
    }
    return narrative, branch_blobs


def test_an_unresolvable_counterpart_is_refused(fresh_record: dict) -> None:
    """D20-16's refusal, driven on both of its sides and shown to discriminate.

    The disclosure names a specific origin/main artifact beside each DEMO-0 status. A rule matching
    nothing, or matching two rows and silently taking the first, would put a counterpart in the
    tracked record that may not be the one meant -- so the builder refuses rather than choosing.
    This is the named control for that refusal; it was observed red before the clean result below
    was believed.
    """
    narrative, branch_blobs = _scope_inputs(fresh_record)
    rows = fresh_record["rows"]

    with pytest.raises(m.ReconciliationRefusedError) as raised:
        m.build_demo0_scope_limitation(
            repository_root=REPO_ROOT, branch_blobs=branch_blobs, rows=[], narrative=narrative
        )
    assert "DEMO0_SCOPE_COUNTERPART_UNRESOLVED" in str(raised.value)
    assert "matched 0 rows" in str(raised.value)

    prefix, suffix = m.DEMO0_SCOPE_COUNTERPART_RULES[SCOPE_SPEC_ITEMS[0]]
    original = next(
        row for row in rows if row["path"].startswith(prefix) and row["path"].endswith(suffix)
    )
    duplicate = copy.deepcopy(original)
    duplicate["path"] = f"{prefix}hayes_verify/second{suffix}"
    with pytest.raises(m.ReconciliationRefusedError) as raised:
        m.build_demo0_scope_limitation(
            repository_root=REPO_ROOT,
            branch_blobs=branch_blobs,
            rows=[*rows, duplicate],
            narrative=narrative,
        )
    assert "matched 2 rows" in str(raised.value)

    # The clean leg, in the same test: the real rows still resolve, so the refusal is not simply
    # refusing everything it is shown.
    block = m.build_demo0_scope_limitation(
        repository_root=REPO_ROOT, branch_blobs=branch_blobs, rows=rows, narrative=narrative
    )
    assert [entry["path"] for entry in block["origin_main_counterparts"]] == [
        EXPECTED_COUNTERPART_PATHS[item] for item in SCOPE_SPEC_ITEMS
    ]


def test_the_scope_limitation_does_not_depend_on_the_derived_group(fresh_record: dict) -> None:
    """The regression guard for a defect this plan introduced and the orchestrator caught.

    An earlier form of the counterpart rule also matched `row["group"]`. That coupled a row's
    identity to a *derived* label -- D20-02 calls a group descriptive metadata that never replaces
    a row -- and plan 20-02's mutant `M20-12` collapses `derive_group` to the default for every
    path. Under that mutant the rule matched zero rows, `build_demo0_scope_limitation` refused, and
    `build_record` raised before `killer_group_counts` could assert on `group_counts`, so M20-12
    was no longer killed by its named control.

    Counterparts are now located by path shape alone. This pins that: with every row's group
    collapsed exactly as M20-12 collapses it, both counterparts still resolve, so the scope block
    can never again pre-empt a group-derivation killer.
    """
    narrative, branch_blobs = _scope_inputs(fresh_record)
    collapsed = copy.deepcopy(fresh_record["rows"])
    for row in collapsed:
        row["group"] = "other"

    block = m.build_demo0_scope_limitation(
        repository_root=REPO_ROOT, branch_blobs=branch_blobs, rows=collapsed, narrative=narrative
    )
    assert [entry["path"] for entry in block["origin_main_counterparts"]] == [
        EXPECTED_COUNTERPART_PATHS[item] for item in SCOPE_SPEC_ITEMS
    ]

    # No rule may carry a group at all: each is exactly a (prefix, suffix) pair.
    for rule in m.DEMO0_SCOPE_COUNTERPART_RULES.values():
        assert len(rule) == 2, rule
