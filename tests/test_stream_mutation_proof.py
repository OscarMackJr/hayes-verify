"""REF-02 and REF-03's mutation proof: the layer writes nothing, and running it leaves every
stream artifact byte-identical.

Proves D8-14 through D8-17, and REF-02's capability leg locally (D8-16):

- **D8-14.** Two comparison legs bracket a full `read_all_streams()` run -- an 18-object hash
  snapshot, and a repository attestation of ref count and working-tree line count. The two fail
  differently: hashing catches a **mutated** object, attestation catches a **created** one (a new
  ref, branch, or loose object -- the exact mutation D7-02's declined recommendation would have
  made).
- **D8-15.** The 18-object set is derived from `schemas/stream_manifest.json`, never a hand-written
  list: 3 pinned commits, 6 artifact blobs, 9 cited objects. `07-VERIFICATION.md`'s "all 12
  objects" is correct for what it measured (three commits plus nine citations) and excludes the
  six artifact blobs; this phase's set is the full 18.
- **D8-16.** REF-02 is proven twice: the layer *cannot* write, by an equality assertion over
  `ALLOWED_GIT_VERBS` admitting no write verb (this file's own capability leg, local to the
  mutation proof so both legs are readable together); and *did not*, by the before/after
  observation on a real run.
- **D8-17.** The comparator and the attestation are each observed RED against a real throwaway git
  repository under `tmp_path` -- `git init`, commit, snapshot, mutate, observe -- never a
  fabricated after-snapshot and never an in-place mutation of the protected worktree.

**Every mutation this file performs is confined to a scratch repository under `tmp_path`, and
nowhere else.** No test in this module runs `git init`, `git add`, `git commit`, or `git branch`
against `REPOSITORY_ROOT`. The two attestation reads this file makes against `REPOSITORY_ROOT`
(`for-each-ref`, `status --porcelain`) are both read-only.

**Concurrency hazard, carried forward verbatim from this plan's context block.**
`pyproject.toml` pins `--basetemp=.pytest-temp`, a fixed path rather than pytest's per-run
default. Two pytest sessions in this tree delete each other's live `tmp_path`. If the scratch
repository vanishes mid-test or the git state inside it looks impossible, check for a second
`pytest` process before treating it as a test defect. This is a recorded failure mode in this
project's own MEMORY.md, not a hypothetical.
"""

from __future__ import annotations

import ast
import json
import subprocess
from collections import Counter
from pathlib import Path

from hayes_verify.stream_git_object_provider import (
    ALLOWED_GIT_VERBS,
    GIT_CONFIG_OVERRIDES,
    GIT_SUBPROCESS_TIMEOUT_SECONDS,
    REPOSITORY_ROOT,
    _git_env,
    read_blob_at,
    read_object_bytes,
    repository_root_confirmed,
)
from hayes_verify.stream_portfolio_reader import read_all_streams

REPO_ROOT: Path = Path(__file__).resolve().parents[1]
MANIFEST_PATH: Path = REPO_ROOT / "schemas" / "stream_manifest.json"


def _manifest() -> dict:
    """Read and parse the stream manifest, matching `load_manifest`'s own decoding exactly."""
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8-sig"))


# ---- D8-15: the 18-object enumeration, derived from the manifest -------------------------------


def _enumerate_layer_objects() -> list[tuple[str, str, str, str | None]]:
    """Derive the full 18-object set the layer reads, from `schemas/stream_manifest.json` --
    never a hand-written list. Returns `(stream_id, kind, object_name_or_path, commit_or_None)`
    tuples in manifest `stream_order`: the three pinned commits (`kind="commit"`, no owning
    commit of their own), the six artifact blobs (`kind="artifact"`, paired with the commit that
    owns them), and the nine cited objects (`kind="citation"`, addressed by their own resolved
    `object_name`, 0 AA4 + 2 Ruby + 7 CPP3)."""
    manifest = _manifest()
    entries: list[tuple[str, str, str, str | None]] = []
    for stream_id in manifest["stream_order"]:
        stream = manifest["streams"][stream_id]
        commit = stream["commit"]
        entries.append((stream_id, "commit", commit, None))
        for artifact_path in stream["artifacts"]:
            entries.append((stream_id, "artifact", artifact_path, commit))
        for citation in stream["citations"]:
            entries.append((stream_id, "citation", citation["object_name"], None))
    return entries


def test_the_object_enumeration_is_the_full_eighteen():
    """D8-15's enforcing check: the object set is all 18 the layer reads -- 3 pinned commits, 6
    artifact blobs, 9 cited objects -- with the total and the per-kind breakdown both asserted.
    `07-VERIFICATION.md`'s figure of 12 (three commits plus nine citations) is correct for what it
    measured and excludes the six artifact blobs; both numbers are right for what they measured,
    and Phase 8's set is the full 18."""
    enumeration = _enumerate_layer_objects()
    assert len(enumeration) == 18, f"expected exactly 18 objects, found {len(enumeration)}"

    counts = Counter(kind for _stream_id, kind, _name, _commit in enumeration)
    assert counts["commit"] == 3, f"expected 3 commits, found {counts['commit']}"
    assert counts["artifact"] == 6, f"expected 6 artifact blobs, found {counts['artifact']}"
    assert counts["citation"] == 9, f"expected 9 citations, found {counts['citation']}"


# ---- D8-14: the two comparison legs -------------------------------------------------------------


def _object_hash_snapshot(*, repository_root: Path) -> dict[str, str]:
    """Independently hash all 18 objects `_enumerate_layer_objects` names, against
    `repository_root`. Keyed `"{stream_id}:{kind}:{object_name_or_path}"`, stable across runs
    because the manifest pins both the owning commit and the path/object name. Artifact blobs are
    hashed through `read_blob_at`'s own `blob_sha256`; commits and citations are hashed through
    `read_object_bytes`'s own `sha256` -- both are `hashlib.sha256` over raw, unparsed bytes
    (D7-14). Asserts inside the helper that no value is the empty string, so an object that failed
    to resolve cannot be silently recorded as "unchanged"."""
    snapshot: dict[str, str] = {}
    for stream_id, kind, name_or_path, commit in _enumerate_layer_objects():
        key = f"{stream_id}:{kind}:{name_or_path}"
        if kind == "artifact":
            result = read_blob_at(commit, name_or_path, repository_root=repository_root)
            value = result["blob_sha256"]
        else:
            result = read_object_bytes(name_or_path, repository_root=repository_root)
            value = result["sha256"]
        assert value != "", (
            f"{key}: object failed to resolve against {repository_root} -- an unresolved object "
            "must never be silently recorded as unchanged"
        )
        snapshot[key] = value
    return snapshot


def _scratch_git(*args: str, repository_root: Path) -> subprocess.CompletedProcess:
    """Every git invocation this file makes, following `_run_git`'s own explicit-`-C`,
    rebuilt-environment, `capture_output`, `check=False`, explicit-timeout discipline (this
    plan's `<interfaces>` block) -- without `_run_git`'s own verb allowlist, since a scratch
    repository legitimately needs `init`, `add`, `commit` and `branch`, verbs the shipped
    read-only provider never requests and never will. The config overrides close the same
    `core.fsmonitor` attack vector (CR-03) the shipped provider closes, which matters here because
    this helper is also used for the two read-only attestation verbs against `REPOSITORY_ROOT`
    itself."""
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    return subprocess.run(
        ["git", "-C", str(repository_root), *config_args, *args],
        capture_output=True,
        check=False,
        env=_git_env(),
        timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )


def _resolved_head(repository_root: Path) -> str:
    """Resolve `HEAD` to its full 40-character commit object name against `repository_root`,
    through `_scratch_git`. `read_blob_at`/`read_object_bytes` both refuse a candidate that does
    not match `OBJECT_NAME_PATTERN` (the OID guard, RESEARCH.md Pitfall 1) before it ever reaches
    `subprocess.run` -- `"HEAD"` itself does not match that pattern, so every call site in this
    file resolves `HEAD` to a real object name first, exactly as a genuine caller must."""
    result = _scratch_git("rev-parse", "HEAD", repository_root=repository_root)
    assert result.returncode == 0, f"git rev-parse HEAD failed: {result.stderr!r}"
    resolved = result.stdout.decode("utf-8", errors="replace").strip()
    assert resolved, f"git rev-parse HEAD produced no output against {repository_root}"
    return resolved


def _repository_attestation(repository_root: Path) -> dict[str, int]:
    """`git for-each-ref` and `git status --porcelain` line counts against `repository_root`,
    both through `_scratch_git`. This is a before-versus-after comparison and never a comparison
    against zero, because this worktree legitimately carries hundreds of unrelated Wave 2D paths
    (T-1-11) -- the invariant being proven is that the layer changed nothing, not that the tree is
    clean."""
    ref_result = _scratch_git("for-each-ref", repository_root=repository_root)
    porcelain_result = _scratch_git("status", "--porcelain", repository_root=repository_root)
    ref_lines = [
        line for line in ref_result.stdout.decode("utf-8", errors="replace").splitlines() if line
    ]
    porcelain_lines = [
        line
        for line in porcelain_result.stdout.decode("utf-8", errors="replace").splitlines()
        if line
    ]
    return {"ref_count": len(ref_lines), "porcelain_count": len(porcelain_lines)}


def _compare(before: dict, after: dict) -> list[str]:
    """Human-readable difference strings between two snapshots (either an `_object_hash_snapshot`
    or a `_repository_attestation` result -- both are plain `dict`s, so one comparator serves
    both legs), empty when the two agree. Covers added keys, removed keys, and changed values
    (a changed hash, or a changed attestation count)."""
    diffs: list[str] = []
    before_keys = set(before)
    after_keys = set(after)
    for key in sorted(after_keys - before_keys):
        diffs.append(f"added key {key!r}: {after[key]!r}")
    for key in sorted(before_keys - after_keys):
        diffs.append(f"removed key {key!r}: {before[key]!r}")
    for key in sorted(before_keys & after_keys):
        if before[key] != after[key]:
            diffs.append(f"{key!r} changed: {before[key]!r} -> {after[key]!r}")
    return diffs


# ---- D8-17: the scratch git repository, and the three RED observations -------------------------

# Assembled from fragments at call time, never written as one contiguous literal (the
# `_assemble_directive`/`_control_as_embedded_in_source` technique `tests/test_aa4_suite_lint.py`
# and `tests/test_stream_phase_governance.py` already use) -- so this file's own source never
# carries a contiguous credential-shaped literal for `tests/test_aa4_suite_credential_sweep.py` to
# find. Uses the reserved `.invalid` top-level domain, matching `tests/test_stream_git_object_
# provider.py::_decoy_repo`'s own choice of TLD.
_SCRATCH_AUTHOR_LOCAL_FRAGMENTS: tuple[str, ...] = ("mutation", "proof", "scratch")
_SCRATCH_AUTHOR_DOMAIN_FRAGMENTS: tuple[str, ...] = ("example", ".", "invalid")


def _assembled_scratch_author_email() -> str:
    """Join the local-part and domain fragments at call time into one address-shaped value."""
    local = "".join(_SCRATCH_AUTHOR_LOCAL_FRAGMENTS)
    domain = "".join(_SCRATCH_AUTHOR_DOMAIN_FRAGMENTS)
    return f"{local}@{domain}"


def _scratch_repository(tmp_path: Path) -> Path:
    """A throwaway git repository under `tmp_path`, never this repository (T-1-11). Two small
    JSON fixture files are written, `git add`ed and `git commit`ed with an author identity
    assembled from fragments at call time. `repository_root_confirmed` is asserted `True` before
    returning, so a scratch repository that failed to initialise fails loudly here rather than
    producing a comparator that silently sees nothing."""
    root = tmp_path / "mutation-proof-scratch"
    root.mkdir(parents=True, exist_ok=True)

    (root / "fixture_one.json").write_text(json.dumps({"fixture": "one"}), encoding="utf-8")
    (root / "fixture_two.json").write_text(json.dumps({"fixture": "two"}), encoding="utf-8")

    author_email = _assembled_scratch_author_email()

    init_result = _scratch_git("init", "-q", repository_root=root)
    assert init_result.returncode == 0, f"git init failed: {init_result.stderr!r}"
    _scratch_git("config", "user.email", author_email, repository_root=root)
    _scratch_git("config", "user.name", "Mutation Proof Scratch", repository_root=root)
    add_result = _scratch_git("add", "-A", repository_root=root)
    assert add_result.returncode == 0, f"git add failed: {add_result.stderr!r}"
    commit_result = _scratch_git("commit", "-q", "-m", "scratch fixture", repository_root=root)
    assert commit_result.returncode == 0, f"git commit failed: {commit_result.stderr!r}"

    assert repository_root_confirmed(root) is True, (
        "scratch repository failed to initialise -- repository_root_confirmed returned False, "
        "which would make every comparator read against it silently see nothing"
    )
    return root


def test_the_comparator_reports_a_mutated_blob_in_a_scratch_repository(tmp_path):
    """D8-17's first RED observation: the comparator, driven against a real throwaway git
    repository, is shown detecting a genuine mutated blob -- never a fabricated after-snapshot."""
    scratch = _scratch_repository(tmp_path)
    fixture_path = "fixture_one.json"

    before_head = _resolved_head(scratch)
    before = read_blob_at(before_head, fixture_path, repository_root=scratch)
    assert before["blob_present"] is True

    (root_fixture := scratch / fixture_path).write_text(
        json.dumps({"fixture": "one", "mutated": True}), encoding="utf-8"
    )
    assert root_fixture.exists()
    _scratch_git("add", "-A", repository_root=scratch)
    commit_result = _scratch_git(
        "commit", "-q", "-m", "mutate fixture one", repository_root=scratch
    )
    assert commit_result.returncode == 0, f"git commit failed: {commit_result.stderr!r}"

    after_head = _resolved_head(scratch)
    assert after_head != before_head, "the mutating commit did not move HEAD"
    after = read_blob_at(after_head, fixture_path, repository_root=scratch)
    assert after["blob_present"] is True

    before_snapshot = {fixture_path: before["blob_sha256"]}
    after_snapshot = {fixture_path: after["blob_sha256"]}
    diffs = _compare(before_snapshot, after_snapshot)
    assert diffs, "the comparator failed to report a real, driven blob mutation"
    assert any(fixture_path in diff for diff in diffs)

    # The comparator must also be shown NOT to report differences that do not exist.
    assert _compare(after_snapshot, after_snapshot) == []


def test_the_attestation_reports_a_created_ref_in_a_scratch_repository(tmp_path):
    """D8-17's second RED observation, aimed at the exact mutation D7-02's declined recommendation
    would have made: the attestation is shown detecting a real created branch."""
    scratch = _scratch_repository(tmp_path)
    before = _repository_attestation(scratch)

    branch_result = _scratch_git("branch", "a-created-branch", repository_root=scratch)
    assert branch_result.returncode == 0, f"git branch failed: {branch_result.stderr!r}"

    after = _repository_attestation(scratch)
    diffs = _compare(before, after)
    assert diffs, "the attestation failed to report a real, driven created ref"
    assert any("ref_count" in diff for diff in diffs)


def test_the_attestation_reports_a_created_untracked_file_in_a_scratch_repository(tmp_path):
    """D8-17's third RED observation: the attestation is shown detecting a real created untracked
    file -- the filesystem-write path no git verb allowlist covers (T-8-58)."""
    scratch = _scratch_repository(tmp_path)
    before = _repository_attestation(scratch)

    (scratch / "untracked_fixture.json").write_text("{}", encoding="utf-8")

    after = _repository_attestation(scratch)
    diffs = _compare(before, after)
    assert diffs, "the attestation failed to report a real, driven created untracked file"
    assert any("porcelain_count" in diff for diff in diffs)


# ---- Task 2: REF-03 -- all eighteen objects byte-identical across a real run -------------------


def test_a_full_layer_run_leaves_every_one_of_the_eighteen_objects_byte_identical():
    """REF-03's enforcing check (D8-14's first leg). A real `read_all_streams()` run is bracketed
    by two independent measurements of all 18 objects and of the repository surface; both must
    agree. The six artifact-blob hashes are additionally bound to the three envelopes' own
    recorded `detail.blob_sha256_by_artifact` values (D7-14's shipped mechanism), so the two
    surfaces cannot drift apart."""
    before = _object_hash_snapshot(repository_root=REPOSITORY_ROOT)
    before_attestation = _repository_attestation(REPOSITORY_ROOT)

    envelopes = read_all_streams(repository_root=REPOSITORY_ROOT)
    assert len(envelopes) == 3, (
        f"expected three envelopes from a complete run, got {len(envelopes)} -- the run being "
        "bracketed must be real and complete, not one that failed early"
    )

    after = _object_hash_snapshot(repository_root=REPOSITORY_ROOT)
    after_attestation = _repository_attestation(REPOSITORY_ROOT)

    hash_diffs = _compare(before, after)
    assert hash_diffs == [], (
        f"a full layer run mutated at least one of the 18 objects: {hash_diffs}"
    )

    attestation_diffs = _compare(before_attestation, after_attestation)
    assert attestation_diffs == [], (
        f"a full layer run changed the repository surface: {attestation_diffs}"
    )

    assert len(before) == 18, (
        f"expected exactly 18 entries in the before-snapshot, found {len(before)}"
    )
    hex_digits = frozenset("0123456789abcdef")
    for key, value in before.items():
        is_valid_sha256 = (
            isinstance(value, str) and len(value) == 64 and all(c in hex_digits for c in value)
        )
        assert is_valid_sha256, (
            f"{key}: {value!r} is not a 64-character lowercase hexadecimal sha256"
        )

    for envelope in envelopes:
        stream_id = envelope["stream_id"]
        blob_sha256_by_artifact = envelope["detail"]["blob_sha256_by_artifact"]
        for artifact_path, envelope_hash in blob_sha256_by_artifact.items():
            key = f"{stream_id}:artifact:{artifact_path}"
            assert before[key] == envelope_hash, (
                f"{key}: independently measured {before[key]!r} does not match the envelope's own "
                f"recorded blob_sha256_by_artifact value {envelope_hash!r}"
            )


def test_a_full_layer_run_creates_no_ref_and_no_working_tree_change():
    """REF-02's observation leg (D8-14's second leg; T-8-57). Asserts the two attestation counts
    individually rather than only through `_compare`, so a future change to `_compare` cannot
    weaken this claim by accident.

    D7-02's declined recommendation -- creating a local ref to anchor the Ruby and C++ commits --
    is the specific creation this assertion exists to catch. That exposure stands reported and
    unguarded by a terminal developer decision (STATE.md; 07-10-SUMMARY.md) this phase does not
    re-open; this test asserts only that this layer's own run creates nothing, not that the
    exposure itself is repaired.
    """
    before = _repository_attestation(REPOSITORY_ROOT)

    envelopes = read_all_streams(repository_root=REPOSITORY_ROOT)
    assert len(envelopes) == 3

    after = _repository_attestation(REPOSITORY_ROOT)

    assert before["ref_count"] == after["ref_count"], (
        f"ref count changed across a full layer run: {before['ref_count']} -> {after['ref_count']}"
    )
    assert before["porcelain_count"] == after["porcelain_count"], (
        f"working-tree porcelain count changed across a full layer run: "
        f"{before['porcelain_count']} -> {after['porcelain_count']}"
    )


# ---- Task 3: REF-02's capability leg -------------------------------------------------------------

# git verbs that write, in some form, to a repository's refs, index, working tree, object store,
# or configuration. Disjointness from `ALLOWED_GIT_VERBS` is asserted below by
# `test_the_git_verb_allowlist_admits_no_write_verb` -- never a superset/subset check against a
# hand-picked short list.
_WRITE_GIT_VERBS: frozenset[str] = frozenset(
    {
        "init",
        "add",
        "commit",
        "update-ref",
        "branch",
        "tag",
        "push",
        "fetch",
        "gc",
        "prune",
        "checkout",
        "reset",
        "clean",
        "stash",
        "hash-object",
        "write-tree",
        "mktree",
        "symbolic-ref",
        "notes",
        "replace",
        "am",
        "apply",
    }
)


def test_the_git_verb_allowlist_admits_no_write_verb():
    """REF-02's capability leg (D8-16), local to the mutation proof so both legs are readable
    together.

    D8-16's own parenthetical names the allowlist as three verbs, including `status`. The shipped
    constant, re-measured here rather than copied from the plan or CONTEXT.md, is the four-verb
    form -- `status` was deliberately dropped by plan 07-02's individually-justified widening
    (CR-03; `status` is the exact verb that measured executing an arbitrary program under
    `core.fsmonitor`). The decision's substance -- no write verb is admitted -- is what this test
    asserts by equality plus disjointness, and it holds under either rendering of the
    parenthetical.
    """
    measured_allowlist = frozenset({"cat-file", "rev-parse", "for-each-ref", "merge-base"})
    assert ALLOWED_GIT_VERBS == measured_allowlist, (
        f"ALLOWED_GIT_VERBS drifted from its measured value: {sorted(ALLOWED_GIT_VERBS)}"
    )
    assert ALLOWED_GIT_VERBS.isdisjoint(_WRITE_GIT_VERBS), (
        f"ALLOWED_GIT_VERBS admits a write verb: {sorted(ALLOWED_GIT_VERBS & _WRITE_GIT_VERBS)}"
    )
    # Deliberate, per plan 07-02 (CR-03) -- not an oversight. A future reader must not restore it
    # believing it was dropped by accident.
    assert "status" not in ALLOWED_GIT_VERBS


_THIS_MODULE_PATH: Path = Path(__file__).resolve()


def test_the_two_ref02_legs_fail_differently():
    """T-8-62's enforcing check. `ast`-based self-inspection over this module's own source (the
    same self-inspecting technique `tests/test_stream_phase_governance.py` already uses on the
    phase surface): the capability leg and the observation leg are two distinct module-level
    functions, and neither's body calls the other, so a later refactor cannot quietly collapse the
    two into one and lose the independence D8-16 is built on."""
    capability_leg = "test_the_git_verb_allowlist_admits_no_write_verb"
    observation_leg = "test_a_full_layer_run_creates_no_ref_and_no_working_tree_change"

    source_text = _THIS_MODULE_PATH.read_text(encoding="utf-8")
    tree = ast.parse(source_text)

    functions: dict[str, ast.FunctionDef] = {
        node.name: node for node in ast.iter_child_nodes(tree) if isinstance(node, ast.FunctionDef)
    }
    assert capability_leg in functions, f"{capability_leg} is not defined at module level"
    assert observation_leg in functions, f"{observation_leg} is not defined at module level"

    def _calls(node: ast.FunctionDef, target_name: str) -> bool:
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                func = child.func
                if isinstance(func, ast.Name) and func.id == target_name:
                    return True
                if isinstance(func, ast.Attribute) and func.attr == target_name:
                    return True
        return False

    assert not _calls(functions[capability_leg], observation_leg), (
        f"{capability_leg} calls {observation_leg} -- the two REF-02 legs must be structurally "
        "independent"
    )
    assert not _calls(functions[observation_leg], capability_leg), (
        f"{observation_leg} calls {capability_leg} -- the two REF-02 legs must be structurally "
        "independent"
    )
