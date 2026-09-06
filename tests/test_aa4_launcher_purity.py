"""Recursive AST import-closure analyser for LAUNCH-05's structural purity assertion.

Scoping (locked, see PLAN 01-01 <decisions_settled_here>): the assertion under test is NOT
"the full transitive closure contains no network module" -- that is unsatisfiable, because
`typing` (required by D-04's Protocols) reaches `socket` through
`typing -> collections -> heapq -> doctest -> pdb -> pydoc -> platform -> socket`. The precise
assertion this module proves is: the launcher's own source, plus the transitive closure over
first-party `hayes_verify.*` modules it imports, imports only `__future__` and `typing`, and
contains no forbidden call site. Recursion stops at the stdlib/third-party boundary and never
follows into it.

Deliberate divergence from this project's existing negative-assertion idiom (D-19):
`tests/test_github_api_invocation.py` proves a negative with
`monkeypatch.setattr(subprocess, "run", fake_run)`. That idiom needs a call site to patch. The
launcher has none by design (D-02), and creating one purely to patch it would contradict D-02.
Substituting this import-graph assertion is a deliberate strengthening of the project's proof
technique, not unfamiliarity with the existing pattern.

Origin guard: first-party `find_spec` origins are asserted to resolve inside REPO_ROOT before
this analyser will recurse into them. Without this guard, an editable-install `.pth` on a
foreign interpreter can silently redirect `hayes_verify` resolution into a different checkout --
see this plan's `<shell_conventions>` for the measured foreign-worktree hazard this defeats.
Fixture modules are read by path with `ast.parse` and are never imported by this test module, so
`violator_file_write.py`'s `open(..., "w")` call site never executes.
"""

import ast
import importlib.util
import json
import logging
import os
import sys
import uuid
from pathlib import Path

import pytest

from hayes_verify.aa4_github_app_launcher import (
    APP_ID,
    INSTALLATION_ID,
    REPOSITORY_REGISTRY_IDENTITY,
    REQUIRED_PERMISSIONS,
    build_github_app_binding,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
LAUNCHER = REPO_ROOT / "src" / "hayes_verify" / "aa4_github_app_launcher.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "aa4_purity"

ALLOWED_IMPORTS = frozenset({"__future__", "typing"})
FORBIDDEN_CALLS = frozenset(
    {
        "__import__",
        "import_module",
        "eval",
        "exec",
        "compile",
        "open",
        "print",
        "input",
        "breakpoint",
    }
)
FIRST_PARTY = "hayes_verify"


def _require_in_repo(path: Path, name: str) -> Path:
    """Resolve `path` and assert it lies inside REPO_ROOT. Loud failure, never a silent pass."""
    resolved = path.resolve()
    assert str(resolved).startswith(str(REPO_ROOT)), (
        f"{name} resolved outside the repository root: {path}"
    )
    return resolved


def _spec_path(name: str) -> Path | None:
    try:
        spec = importlib.util.find_spec(name)
    except (ImportError, AttributeError, ValueError):
        return None
    if spec is None or not spec.origin or not spec.origin.endswith(".py"):
        return None
    path = Path(spec.origin)
    if name == FIRST_PARTY or name.startswith(FIRST_PARTY + "."):
        return _require_in_repo(path, name)
    return path


def _targets(node: ast.AST, module_name: str) -> list[str]:
    if isinstance(node, ast.Import):
        return [alias.name for alias in node.names]
    parts = module_name.split(".")
    if node.level:
        base = ".".join(parts[: max(len(parts) - node.level, 0)])
        head = f"{base}.{node.module}" if node.module else base
    else:
        head = node.module or ""
    if not head:
        return []
    # `from X import Y` -- Y may be a SUBMODULE, so emit X.Y as well as X.
    return [head] + [f"{head}.{a.name}" for a in node.names if a.name != "*"]


def import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]:
    """Return (top-level packages imported, dynamic-call sites), following only into first-party
    source. Never follows into stdlib or third-party -- see module docstring's scoping note."""
    seen: set[str] = set()
    tops: set[str] = set()
    dynamic: list[tuple[str, str]] = []
    pending: list[tuple[str, Path]] = [(module_name, source)]
    while pending:
        name, path = pending.pop()
        if name in seen:
            continue
        seen.add(name)
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                for target in _targets(node, name):
                    top = target.split(".")[0]
                    if not top:
                        continue
                    # CR-04: fail closed. An import whose top-level package cannot be resolved on
                    # this interpreter (e.g. `import requests` when requests is not installed)
                    # must be judged against ALLOWED_IMPORTS, never silently dropped -- "I cannot
                    # resolve this" is not the same claim as "this import does not exist". `top`
                    # is always the FIRST dotted component (never the tail-side attribute vs.
                    # submodule case the old comment described), so this guard never protected
                    # against that ambiguity in the first place; the attribute/submodule
                    # distinction is instead handled by `_spec_path`'s own ImportError guard when
                    # recursing into first-party targets below.
                    tops.add(top)
                    if target == FIRST_PARTY or target.startswith(FIRST_PARTY + "."):
                        child = _spec_path(target)
                        if child is not None:
                            pending.append((target, child))
            elif isinstance(node, ast.Call):
                fn = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
                if fn in FORBIDDEN_CALLS:
                    dynamic.append((name, fn))
    return tops, dynamic


def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    problems: list[str] = []
    if not tops <= ALLOWED_IMPORTS:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED_IMPORTS)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    assert not problems, f"{module_name}: " + "; ".join(problems)


# ---- NON-VACUITY: the assertion must REJECT each known violation, for the right reason -------
@pytest.mark.parametrize(
    ("fixture_name", "expected_match"),
    [
        ("violator_toplevel_network", "disallowed imports.*socket"),
        ("violator_function_local_subprocess", "disallowed imports.*subprocess"),
        ("violator_transitive_first_party", "disallowed imports.*subprocess"),
        ("violator_aliased_from_import", "disallowed imports.*http"),
        ("violator_dynamic_import", "dynamic/IO call sites.*import_module"),
        ("violator_logging", "disallowed imports.*logging"),
        ("violator_file_write", "dynamic/IO call sites.*open"),
        # CR-04 regression: a top-level package that is NOT installed on this interpreter (e.g.
        # `requests`) must still be judged against ALLOWED_IMPORTS and rejected, never silently
        # dropped by an unresolvable-import skip.
        ("violator_uninstalled_package", "disallowed imports.*requests"),
    ],
)
def test_purity_assertion_rejects_known_violation(fixture_name, expected_match):
    with pytest.raises(AssertionError, match=expected_match):
        assert_pure(FIXTURES / f"{fixture_name}.py", f"fixtures.{fixture_name}")


# ---- NON-VACUITY, other direction: the assertion must ACCEPT a known-clean module -------------
def test_purity_assertion_accepts_clean_control():
    assert_pure(FIXTURES / "clean_control.py", "fixtures.clean_control")


# ---- Origin guard: a first-party module resolved outside REPO_ROOT is a loud error ------------
def test_first_party_origin_outside_repo_is_rejected():
    """Pins `_require_in_repo` in both directions.

    The concrete hazard: an editable-install `.pth` on a foreign interpreter resolves
    `hayes_verify` into a sibling worktree (`hayes-aa4-runtime-promotion`). Without this guard,
    `violator_transitive_first_party` could be "rejected" on the strength of another
    repository's `provenance.py`, which happens to also import `subprocess` -- passing the test
    for the wrong reason. The positive control (an in-repo path) proves the guard is not simply
    rejecting everything.
    """
    foreign = (
        REPO_ROOT.parent
        / "hayes-aa4-runtime-promotion"
        / "src"
        / "hayes_verify"
        / "provenance.py"
    )
    with pytest.raises(AssertionError, match="resolved outside the repository root"):
        _require_in_repo(foreign, "hayes_verify.provenance")

    # Positive control: an in-repository path must NOT raise.
    _require_in_repo(LAUNCHER, "launcher")


# ---- Launcher-facing structural assertions (LAUNCH-01, LAUNCH-02, LAUNCH-05, D-02) -------------


def _compliant_state(**extra: object) -> dict:
    """A module-local stub installation state that passes identity, scope, and permissions."""
    return {
        "app_id": APP_ID,
        "installation_id": INSTALLATION_ID,
        "repository_selection": "selected",
        "repositories": [REPOSITORY_REGISTRY_IDENTITY],
        "permissions": dict(REQUIRED_PERMISSIONS),
        **extra,
    }


def _compliant_provenance(**extra: object) -> dict:
    """A module-local stub provenance dict carrying the five allowlisted keys."""
    return {
        "collector": "test_aa4_launcher_purity",
        "collector_version": "1.0.0",
        "repository_commit_sha": "0" * 40,
        "collected_at_utc": "2026-08-28T00:00:00Z",
        "command_or_method": "test",
        **extra,
    }


def test_launcher_import_closure_is_allowlisted():
    """One assertion, four requirements -- do not read this as a narrow import check.

    - LAUNCH-05, no network call: socket/urllib/http/httpx/requests are outside ALLOWED_IMPORTS,
      so no network capability can exist. D-19's proof is this assertion itself; there is no
      call site to monkeypatch.
    - D-02, no subprocess: subprocess is outside the allowlist, transitively as well as
      directly -- hayes_verify.provenance is the measured real-source instance of that hazard.
    - LAUNCH-01, no key file can be read: pathlib/os/io are outside the allowlist and builtin
      open is in FORBIDDEN_CALLS, so the module cannot read a private-key file at all.
    - LAUNCH-02 structural half (D-18.1): logging is outside the allowlist, so the module
      cannot log, and print is in FORBIDDEN_CALLS, so it cannot echo.

    Non-vacuous by construction: the same assert_pure is proved in plan 01-01 to reject all
    seven violator fixtures, accept the clean control, and refuse a first-party origin resolved
    outside this repository.
    """
    assert_pure(LAUNCHER, "hayes_verify.aa4_github_app_launcher")


_FORBIDDEN_RECORD_KEYS = frozenset(
    {"client", "token", "jwt", "private_key", "secret", "credential_path"}
)


def _walk_keys(value: object):
    """Yield every dict key found anywhere in `value`, however deeply nested."""
    if isinstance(value, dict):
        for key, sub in value.items():
            yield key
            yield from _walk_keys(sub)
    elif isinstance(value, list):
        for item in value:
            yield from _walk_keys(item)


def test_no_token_artifacts():
    """Two independent absence proofs, source-level and record-level.

    The schema's root `additionalProperties: false` (plan 01-02) is the second, independent
    rejection of the same class of key; together with the import allowlist above, an
    unauthenticated fallback client has no HTTP capability to be built with and nowhere in a
    valid record to live.
    """
    source = LAUNCHER.read_text(encoding="utf-8")
    stripped = "\n".join(
        line for line in source.splitlines() if not line.strip().startswith("#")
    ).lower()

    for literal in ("api.github.com", "/access_tokens", "https://"):
        assert literal not in stripped, f"forbidden literal present in launcher source: {literal}"
    for fragment in ("jwt", "private_key"):
        assert fragment not in stripped, f"forbidden identifier fragment present: {fragment}"

    def installation_state_provider():
        return _compliant_state()

    def credential_provider():
        return {"available": True}

    record = build_github_app_binding(
        installation_state_provider=installation_state_provider,
        credential_provider=credential_provider,
        provenance=_compliant_provenance(),
    )

    found_keys = {key.lower() for key in _walk_keys(record)}
    assert found_keys.isdisjoint(_FORBIDDEN_RECORD_KEYS)


PHASE_FILES_OWNED: tuple[str, ...] = (
    "src/hayes_verify/aa4_github_app_launcher.py",
    "schemas/aa4_governed_result.schema.json",
    "tests/test_aa4_launcher_purity.py",
    "tests/test_aa4_governed_result_schema.py",
    "tests/fixtures/aa4_purity/clean_control.py",
    "tests/fixtures/aa4_purity/violator_toplevel_network.py",
    "tests/fixtures/aa4_purity/violator_function_local_subprocess.py",
    "tests/fixtures/aa4_purity/violator_transitive_first_party.py",
    "tests/fixtures/aa4_purity/violator_aliased_from_import.py",
    "tests/fixtures/aa4_purity/violator_dynamic_import.py",
    "tests/fixtures/aa4_purity/violator_logging.py",
    "tests/fixtures/aa4_purity/violator_file_write.py",
    "tests/fixtures/aa4_purity/violator_uninstalled_package.py",
)
assert len(PHASE_FILES_OWNED) == 13

_KEY_MATERIAL_PATTERNS: tuple[str, ...] = (
    "BEGIN RSA PRIVATE KEY",
    "BEGIN PRIVATE KEY",
    "BEGIN OPENSSH PRIVATE KEY",
    "ghs_",
    "ghp_",
    "github_pat_",
)

# This file's own repo-relative path -- excluded from the byte-content scan in
# test_no_key_material_in_repository below, never from the existence/set-equality checks there.
# See that test's docstring for why: this module necessarily carries the six pattern strings
# above as literal Python constants (to detect them elsewhere) plus a synthetic PEM-header
# control (below), so scanning its own source for those same substrings always finds them --
# not a key-material leak, a guaranteed false positive from the detector's own definition.
_THIS_FILE_ENTRY = Path(__file__).resolve().relative_to(REPO_ROOT).as_posix()


def _contains_key_material(text: str) -> bool:
    return any(pattern in text for pattern in _KEY_MATERIAL_PATTERNS)


def test_no_key_material_in_repository():
    """Sweeps the thirteen phase files this plan can itself guarantee are on disk when it runs
    (twelve from plan 01-05 plus the CR-04 eighth violator fixture,
    `violator_uninstalled_package.py`, added by the code-review fix pass).

    A fourteenth phase file, tests/test_aa4_github_app_launcher.py, is plan 01-04's own-wave
    sibling output and is deliberately excluded from PHASE_FILES_OWNED -- see PLAN 01-05
    <decisions_settled_here>. Plan 01-06 Task 1 enumerates all fourteen, in wave 4, after both
    plans have landed. This test advances TEST-03 ahead of Phase 5's repository-wide sweep.

    This file itself (tests/test_aa4_launcher_purity.py) is skipped in the byte-content loop
    only, for the reason recorded at _THIS_FILE_ENTRY's definition above; it still participates
    fully in the existence and set-equality assertions below.
    """
    existing = {entry for entry in PHASE_FILES_OWNED if (REPO_ROOT / entry).is_file()}
    assert existing == set(PHASE_FILES_OWNED), (
        f"missing phase files: {set(PHASE_FILES_OWNED) - existing}"
    )

    fixture_dir_entries = {p.relative_to(REPO_ROOT).as_posix() for p in FIXTURES.glob("*.py")}
    fixture_owned = {
        entry for entry in PHASE_FILES_OWNED if entry.startswith("tests/fixtures/aa4_purity/")
    }
    assert fixture_dir_entries == fixture_owned

    for entry in PHASE_FILES_OWNED:
        if entry == _THIS_FILE_ENTRY:
            continue
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        assert not _contains_key_material(text), f"key material pattern found in {entry}"

    # Non-vacuity, mandatory: prove the scanner itself detects a synthetic positive control.
    synthetic_control = (
        "-----BEGIN RSA PRIVATE KEY-----\nMIIsyntheticControlOnly\n-----END RSA PRIVATE KEY-----"
    )
    assert _contains_key_material(synthetic_control)


# ---- Two-sentinel secret canary (LAUNCH-02, D-18.2) ---------------------------------------------


@pytest.fixture
def emitted_records(monkeypatch):
    """Intercepts every `logging.Logger.handle` call process-wide for the duration of one test.

    `caplog` structurally cannot see two configurations a leak would plausibly use: a logger
    with `propagate = False` never reaches caplog's root handler, and a record below the
    inherited effective level is filtered before caplog's handler runs. Patching `Logger.handle`
    directly -- the method invoked for every record regardless of propagation or upstream level
    filtering -- catches both. Reverted automatically by `monkeypatch` at test teardown.
    """
    records: list[logging.LogRecord] = []
    original_handle = logging.Logger.handle

    def _spy(self, record):
        records.append(record)
        return original_handle(self, record)

    monkeypatch.setattr(logging.Logger, "handle", _spy)
    return records


def _scan_records(records, needle: str) -> bool:
    """Scan `getMessage()` -- never raw `.msg`, which misses `logger.warning("code=%s", X)` --
    plus `.args` and `.exc_text` defensively."""
    for record in records:
        if needle in record.getMessage():
            return True
        if needle in repr(record.args):
            return True
        if record.exc_text and needle in record.exc_text:
            return True
    return False


def test_secret_sentinel_never_surfaces(capfd, caplog, emitted_records):
    """LAUNCH-02's second, independent proof (D-18.2): a SECRET- sentinel injected through every
    provider seam the launcher must never read surfaces in no return value, no fd-level
    stdout/stderr, and no emitted log record -- while a PASSTHROUGH- sentinel placed on the one
    legitimate pass-through (`failure_code`) IS asserted present first, proving the injection is
    genuinely wired rather than the absence checks below being vacuously true.
    """
    caplog.set_level(logging.DEBUG)
    secret = f"SECRET-{uuid.uuid4().hex}"
    passthrough = f"PASSTHROUGH-{uuid.uuid4().hex}"

    def installation_state_provider():
        return _compliant_state(
            private_key_pem=secret,
            secret_path=secret,
            token=secret,
            client_secret=secret,
        )

    def credential_provider():
        return {
            "available": False,
            "failure_code": passthrough,
            "private_key_pem": secret,
            "secret_path": secret,
            "token": secret,
            "client_secret": secret,
        }

    provenance = _compliant_provenance(extra_field=secret)

    result = build_github_app_binding(
        installation_state_provider=installation_state_provider,
        credential_provider=credential_provider,
        provenance=provenance,
    )
    dumped = json.dumps(result)

    # Positive first -- the wiring proof. If this fails, the absence assertions below are known
    # to be meaningless rather than silently trusted.
    assert passthrough in dumped
    assert secret not in dumped

    out, err = capfd.readouterr()
    assert secret not in out
    assert passthrough not in out
    assert secret not in err
    assert passthrough not in err

    assert secret not in caplog.text
    assert passthrough not in caplog.text

    assert _scan_records(emitted_records, secret) is False
    assert _scan_records(emitted_records, passthrough) is False

    assert len(emitted_records) == 0

    # A raising provider whose exception message itself carries the sentinel -- str(exc) must
    # never reach any record.
    def raising_state_provider():
        raise ValueError(f"boom {secret}")

    result_2 = build_github_app_binding(
        installation_state_provider=raising_state_provider,
        credential_provider=credential_provider,
        provenance=provenance,
    )
    assert secret not in json.dumps(result_2)
    assert _scan_records(emitted_records, secret) is False
    assert len(emitted_records) == 0


def _leaky(sentinel: str, silent_logger_name: str, warn_logger_name: str) -> None:
    """Emits `sentinel` through five channels: two capfd-only writes, one print, and two logging
    configurations that each defeat a different part of `caplog`."""
    print(sentinel)
    os.write(1, sentinel.encode())
    sys.__stdout__.write(sentinel)
    sys.__stdout__.flush()

    silent_logger = logging.getLogger(silent_logger_name)
    silent_logger.propagate = False
    silent_logger.setLevel(logging.DEBUG)
    silent_logger.debug(sentinel)

    warn_logger = logging.getLogger(warn_logger_name)
    warn_logger.warning("code=%s", sentinel)


def test_canary_harness_detects_deliberate_leak(capfd, caplog, emitted_records):
    """The canary harness's own non-vacuity proof: a harness that cannot detect a leak is not
    testing anything, which is what makes `test_secret_sentinel_never_surfaces` mean something.
    """
    caplog.set_level(logging.DEBUG)
    sentinel = f"LEAK-{uuid.uuid4().hex}"
    silent_logger_name = f"aa4-purity-canary-silent-{uuid.uuid4().hex}"
    warn_logger_name = f"aa4-purity-canary-warn-{uuid.uuid4().hex}"

    _leaky(sentinel, silent_logger_name, warn_logger_name)

    # capfd, not capsys: proves the fd-level writes (os.write, sys.__stdout__.write) are caught
    # -- capsys was measured to miss both, catching only the print(...) call.
    out, _err = capfd.readouterr()
    assert sentinel in out

    # The interceptor catches the sentinel via both logging channels.
    assert _scan_records(emitted_records, sentinel) is True

    # caplog structurally misses the propagate=False DEBUG record; the interceptor does not.
    # This is the explicit demonstration that caplog alone is insufficient, not an assumption.
    silent_seen_by_interceptor = any(r.name == silent_logger_name for r in emitted_records)
    silent_seen_by_caplog = any(r.name == silent_logger_name for r in caplog.records)
    assert silent_seen_by_interceptor is True
    assert silent_seen_by_caplog is False


# ---- T-1-19: Phase-2 target material must never appear in the launcher source -----------------

# Two deliberate shape properties, both load-bearing:
#   1. The owner and repository-name fragments are stored SEPARATELY and are never composed into
#      the `owner/name` slug. 01-03's threat-model prose is that the assembled slug has exactly
#      one permitted phase-wide occurrence (01-04's scope-refusal parameter at
#      tests/test_aa4_github_app_launcher.py:264); storing the halves separately preserves that
#      claim while giving a strictly STRONGER detector -- either fragment alone trips the gate.
#   2. Only the target-SHA PREFIX is carried, never the full SHA. The full SHA is Phase-2
#      material (RUNTIME-01/03 reconstruct it from committed Git objects); reproducing it here to
#      detect it would import the very thing this gate exists to keep out of Phase 1. A prefix is
#      a strictly sufficient substring detector -- any occurrence of the full SHA contains it.
_PHASE_TWO_TARGET_LITERALS: tuple[str, ...] = (
    "oscarmackjr",
    "bluto",
    "controlled_non_production",
    "7d3e12a2",
)


def _contains_phase_two_target_material(text: str) -> list[str]:
    """Return every needle in `_PHASE_TWO_TARGET_LITERALS` found in `text`, matched
    case-insensitively (the input is lowercased once, then each needle tested), preserving tuple
    order. A list rather than a bool lets the non-vacuity control below prove each needle is
    individually detectable, not just that the check fires at all."""
    lowered = text.lower()
    return [needle for needle in _PHASE_TWO_TARGET_LITERALS if needle in lowered]


def test_no_phase_two_target_material_in_launcher():
    """T-1-19: the launcher source must never carry the target owner, repository name,
    environment designation, or target-SHA prefix.

    Scoping: this gate deliberately does NOT sweep the test files. The slug legitimately lives at
    tests/test_aa4_github_app_launcher.py:264 as T-1-20's only executable proof that a GitHub slug
    is refused rather than accepted as REPO-001, and it also appears in two unrelated pre-existing
    test files (tests/test_default_branch_discovery.py, tests/test_github_api_invocation.py). A
    tests/-wide sweep would fail for the wrong reason and would pressure removal of a proof plan
    01-04 explicitly forbids removing. This gate reads LAUNCHER -- the launcher module source --
    and nothing else.

    Raw source, not comment-stripped: unlike test_no_token_artifacts above, this gate does NOT
    strip comment lines before matching. A Phase-2 identifier copied into a launcher comment is
    precisely the narrative-sourced duplicate RUNTIME-03 forbids, so a comment occurrence must
    trip this gate rather than be excused by it.
    """
    source = LAUNCHER.read_text(encoding="utf-8")
    found = _contains_phase_two_target_material(source)
    assert found == [], f"Phase-2 target material found in launcher source: {found}"

    # Non-vacuity, mandatory: a synthetic control built from the needles themselves, each
    # uppercased, proves every needle is individually detectable, that matching is genuinely
    # case-insensitive, and that no new verbatim Phase-2 literal was introduced by this control.
    synthetic_control = "\n".join(
        f"FAKE_ASSIGNMENT_{i} = \"{needle.upper()}\""
        for i, needle in enumerate(_PHASE_TWO_TARGET_LITERALS)
    )
    assert _contains_phase_two_target_material(synthetic_control) == list(
        _PHASE_TWO_TARGET_LITERALS
    )


# ---- T-1-22: no phase test or fixture signature may request `capsys` --------------------------

# Derived read-only from PHASE_FILES_OWNED: its tests/-prefixed entries, unioned with plan
# 01-04's same-wave sibling tests/test_aa4_github_app_launcher.py (deliberately excluded from
# PHASE_FILES_OWNED itself -- see that constant's definition above). 12 test-side files plus the
# launcher plus the schema is the phase's true fourteen -- the count Task 2 of this remediation
# corrects in 01-06-SUMMARY.md. PHASE_FILES_OWNED itself is not modified by this derivation.
_PHASE_TEST_SOURCES: tuple[str, ...] = tuple(
    sorted(
        {entry for entry in PHASE_FILES_OWNED if entry.startswith("tests/")}
        | {"tests/test_aa4_github_app_launcher.py"}
    )
)
assert len(_PHASE_TEST_SOURCES) == 12


def _capsys_requesting_signatures(source: str, filename: str) -> list[str]:
    """Return the names of every function in `source` whose SIGNATURE declares a `capsys`
    parameter. Parses with `ast.parse` and inspects only parameter names on FunctionDef,
    AsyncFunctionDef, and Lambda nodes -- never raw source text -- so prose, comments, and string
    literals naming `capsys` are structurally invisible to it. That is the entire point of plan
    01-05's wording: the prose stays free to explain why `capfd` was chosen over `capsys` while no
    test may request `capsys` as a fixture. A substring grep would flag the two explanatory
    comments at tests/test_aa4_launcher_purity.py:517-518 and would be the wrong mechanism.
    """
    tree = ast.parse(source, filename=filename)
    offenders: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            args = node.args
            names = [a.arg for a in (*args.posonlyargs, *args.args, *args.kwonlyargs)]
            if args.vararg is not None:
                names.append(args.vararg.arg)
            if args.kwarg is not None:
                names.append(args.kwarg.arg)
            if "capsys" in names:
                offenders.append(node.name if hasattr(node, "name") else "<lambda>")
    return offenders


def test_no_test_signature_requests_capsys():
    """T-1-22: no phase test or fixture function signature may request `capsys`.

    This file's own positive-control string literal below is invisible to the gate when the gate
    scans this file -- the same property the negative control demonstrates. The gate is
    self-consistent by construction, which is why no exclusion entry (unlike _THIS_FILE_ENTRY for
    the key-material sweep above) is needed here.
    """
    offenders: dict[str, list[str]] = {}
    for entry in _PHASE_TEST_SOURCES:
        path = REPO_ROOT / entry
        assert path.is_file(), f"phase test source vanished: {entry}"
        found = _capsys_requesting_signatures(path.read_text(encoding="utf-8"), entry)
        if found:
            offenders[entry] = found
    assert offenders == {}, f"capsys requested by signature in: {offenders}"

    # Positive control: a synthetic signature that DOES request capsys must be caught.
    positive_source = "def test_positive_control(capsys, monkeypatch):\n    pass\n"
    assert _capsys_requesting_signatures(positive_source, "<positive-control>") == [
        "test_positive_control"
    ]

    # Negative / mechanism control: `capsys` named in a comment and in a string-literal
    # assignment, plus a real signature that takes `capfd` instead -- none of that may trip the
    # gate. This is the assertion that proves the gate is signature-scoped and that a grep-based
    # gate would be wrong.
    negative_source = (
        "# capsys is mentioned here only in a comment, never as a parameter\n"
        "SOME_STRING_LITERAL = \"capsys\"\n"
        "def test_negative_control(capfd):\n"
        "    pass\n"
    )
    assert _capsys_requesting_signatures(negative_source, "<negative-control>") == []
