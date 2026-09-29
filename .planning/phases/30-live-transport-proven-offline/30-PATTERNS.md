# Phase 30: Live Transport, Proven Offline - Pattern Map

**Mapped:** 2026-09-28
**Files analyzed:** 17 (7 new `src/hayes_verify/demo1b_*` modules, 8 new `tests/test_demo1b_*` files,
1 new fixture directory, 1 existing-file edit)
**Analogs found:** 17 / 17

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|--------------------|------|-----------|-----------------|----------------|
| `src/hayes_verify/demo1b_github_transport.py` | service (transport) | request-response (HTTP GET) | `src/hayes_verify/demo1a_git_reader.py` (verb-allowlist-before-call shape) | role-match (different channel, same discipline) |
| `src/hayes_verify/demo1b_live_repository_evidence_provider.py` | service (provider seam) | request-response over injected transport | `src/hayes_verify/demo1a_repository_evidence_provider.py` | exact |
| `src/hayes_verify/demo1b_live_platform_evidence_provider.py` | service (provider seam) | request-response over injected transport | `src/hayes_verify/demo1a_platform_evidence_provider.py` | exact |
| `src/hayes_verify/demo1b_live_target_resolution.py` | service (resolver, pure chain) | transform (chain-of-predicates) | `src/hayes_verify/demo1a_target_resolution.py` | exact |
| `src/hayes_verify/demo1b_retained_response_writer.py` | utility (file I/O writer) | file-I/O | `src/hayes_verify/demo1a_assessment_package_writer.py` (`_require_confined`/`_confined_target`) | role-match (confinement pattern, not the whole module) |
| `src/hayes_verify/demo1b_retained_response_replay_provider.py` | service (provider seam) | file-I/O read, no network | `src/hayes_verify/demo1a_platform_evidence_provider.py` (glob-and-build-envelope shape) | role-match |
| `src/hayes_verify/demo1b_evidence_acquisition.py` (D30-09, 5th–7th module) | service (pure orchestrator) | transform (compose four zero-argument seams) | `src/hayes_verify/demo1a_evidence_acquisition.py` | exact |
| `tests/test_demo1b_github_transport.py` | test | request-response / netblock proof | `tests/aa4_suite_netblock.py` + `tests/test_aa4_suite_offline.py` (network-import gate) | role-match |
| `tests/test_demo1b_live_repository_evidence_provider.py` | test | CRUD (read) negative control | `tests/test_demo1a_repository_evidence_provider.py` | exact |
| `tests/test_demo1b_live_platform_evidence_provider.py` | test | CRUD (read) negative control | `tests/test_demo1a_platform_evidence_provider.py` | exact |
| `tests/test_demo1b_live_target_resolution.py` | test | chain refusal-code negative control | `tests/test_demo1a_target_resolution.py` | exact |
| `tests/test_demo1b_retained_response_writer.py` | test | file-I/O negative control | `tests/test_demo1a_assessment_package_writer.py` (confinement probes) | role-match |
| `tests/test_demo1b_retained_response_replay_provider.py` | test | file-I/O read negative control | `tests/test_demo1a_platform_evidence_provider.py` | role-match |
| `tests/test_demo1b_evidence_acquisition.py` | test | pure-chain negative control | `tests/test_demo1a_evidence_acquisition.py` | exact |
| `tests/test_demo1b_phase30_governance.py` (D30-06 count, D30-07 gate) | test (governance) | event-driven (AST sweep) | `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` | exact |
| `tests/fixtures/demo1b/transport/*.json` | fixture data | batch (recorded response corpus) | `tests/fixtures/demo1a/platform/platform_response_*.json` | role-match |
| `tests/test_demo1a_profile_boundaries.py` (EDIT, D30-06) | test (governance, existing file) | event-driven (AST sweep) | DI-29-01-01's own prior edit to `test_the_module_scope_figures_are_the_measured_set` (same function, lines 1037-1058) | exact — self-analog |

## Pattern Assignments

### `src/hayes_verify/demo1b_github_transport.py` (service/transport, request-response)

**Analog:** `src/hayes_verify/demo1a_git_reader.py` — the verb-allowlist-checked-before-argv-construction
discipline, ported from a subprocess argv to an HTTP method.

**Verb allowlist declared as data, checked before any request object is built**
(`src/hayes_verify/demo1a_git_reader.py:100-104`, `:265-271`):
```python
# A whitelist, never a denylist -- four read-only verbs, argued individually in the docstring.
# D20-14 and D20-17 pin this set `==`; adding a fifth needs a fresh developer ruling.
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
    {"cat-file", "rev-parse", "for-each-ref", "merge-base"}
)
...
def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    """Run one allowlisted read-only git verb. The allowlist check is strictly before the argv is
    constructed, so a refused verb never reaches `subprocess.run`."""
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(
            f"git verb {verb!r} is not on the read-only allowlist {sorted(ALLOWED_GIT_VERBS)!r}"
        )
```
Mirror this shape exactly for `ALLOWED_HTTP_METHODS: Final[frozenset[str]] = frozenset({"GET"})`,
checked before `urllib.request.Request(...)` is constructed — this is TRANSPORT-03's enforcing
mechanism, not a docstring claim.

**The transport module's one low-level call site** — design already worked out in
`30-RESEARCH.md` (Objective 7 / Code Examples, not copied from any existing file verbatim, but
consistent with the git reader's argv-guard-first discipline and both providers'
digest-recompute-never-trust discipline):
```python
ALLOWED_HTTP_METHODS: Final[frozenset[str]] = frozenset({"GET"})
API_VERSION: Final[str] = "2022-11-28"
CREDENTIAL_ENV_VAR_NAME: Final[str] = "HAYES_DEMO1B_GITHUB_TOKEN"  # read only in Phase 31's entry script

def _github_get(
    url: str, *, token_provider: Callable[[], str], method: str = "GET"
) -> TransportResponse:
    if method not in ALLOWED_HTTP_METHODS:
        raise TransportPreconditionError(f"method {method!r} is not on the read-only allowlist")
    request = urllib.request.Request(
        url,
        method="GET",
        headers={
            "Authorization": f"Bearer {token_provider()}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": API_VERSION,
        },
    )
    try:
        with urllib.request.urlopen(request) as response:
            body = response.read()
            status = response.status
            headers = {k: v for k, v in response.headers.items() if k in _RECORDED_HEADER_NAMES}
    except urllib.error.HTTPError as exc:
        return TransportResponse(status=exc.code, headers={}, body=b"", error=f"HTTPError: {exc.code}")
    except urllib.error.URLError as exc:
        return TransportResponse(status=None, headers={}, body=b"", error=f"URLError: {exc.reason!r}")
    return TransportResponse(status=status, headers=headers, body=body, error=None)
```

**Credential injection** must be a zero-argument callable (`token_provider: Callable[[], str]`),
never a plain `str` parameter — this is what makes D30-02/TRANSPORT-04 true rather than merely
asserted, the same zero-argument-seam discipline both fixture providers document
(`demo1a_repository_evidence_provider.py:13-19`, `demo1a_platform_evidence_provider.py:15-21`).

**Import allowlist for this module (the one exception to D30-07):** `urllib.request`, `urllib.error`,
`json`, `hashlib`, `pathlib`, `typing` — nothing else reaches `urllib`/`http` anywhere else in the
demo1b surface (D30-07 below).

---

### `src/hayes_verify/demo1b_live_repository_evidence_provider.py` (service/provider seam, request-response)

**Analog:** `src/hayes_verify/demo1a_repository_evidence_provider.py` (full file read; exact seam
shape TRANSPORT-01 must reproduce).

**Never-raise `read_error` envelope, `__call__(self) -> dict`, zero-argument** (`:150-171`, `:203-239`):
```python
class RepositoryEvidenceSource:
    """`__call__(self) -> dict` seam: ...
    Never raises on a reader failure (D-05, the `_call_authorization_provider` rule):
    `__call__` returns
    `{"records": (), "missing_paths": (), "read_error": "<type>: <message>", "commit_sha": ...}`
    instead ...
    """
    def __call__(self) -> dict:
        ...
        try:
            inventory = walk_blobs(self._commit_sha, repository_root=self._repository_root)
            records: list[dict] = []
            missing_paths: list[str] = []
            for path in sorted(self._acquisition_paths):
                if path not in inventory:
                    missing_paths.append(path)
                    continue
                ...
                records.append(record)
        except (GitReadError, MalformedObjectNameError) as exc:
            return {
                "records": (), "missing_paths": (),
                "read_error": f"{type(exc).__name__}: {exc}",
                "commit_sha": self._commit_sha,
            }
        return {
            "records": tuple(records), "missing_paths": tuple(missing_paths),
            "read_error": None, "commit_sha": self._commit_sha,
        }
```
**Live divergence, per Pitfall 2 (30-RESEARCH.md):** the `except (GitReadError, MalformedObjectNameError)`
catch here is narrow by construction because the git-object failure universe has no "empty success
that looks like failure" shape. The live provider must classify `403`/`429`/`truncated: true`/an
admin-only `404` into named `read_error` strings *before* falling into a broad catch — do not copy
the broad-catch shape verbatim (see Pitfall 2 in 30-RESEARCH.md).

**Digest-recompute-never-trust record builder** (`:123-147`):
```python
def build_repository_evidence_record(
    *, repository_name: str, path: str, blob_bytes: bytes,
    evidence_record_id: str, recorded_at_utc: str,
) -> dict:
    source = f"{FIXTURE_SOURCE_PREFIX}{repository_name}/{path}"
    digest = hashlib.sha256(blob_bytes).hexdigest()
    return {
        "evidence_record_id": evidence_record_id,
        "evidence_source_class": REPOSITORY_EVIDENCE_SOURCE_CLASS,
        "source": source,
        "acquisition_method": REPOSITORY_ACQUISITION_METHOD,
        "recorded_at_utc": recorded_at_utc,
        "content_sha256": digest,
    }
```
Live divergence (30-RESEARCH.md Objective 1 table, and the Objective-8 Code Example): `source`
becomes `f"live_github_api:{owner}/{repo}@{commit_sha}:{path}"`,
`acquisition_method = "LIVE_GITHUB_COMMIT_TREE_BLOB_READ"`, `evidence_source_class` stays
`"EMS_REPOSITORY_EVIDENCE"` unchanged, digest still recomputed from bytes actually read (never a
GitHub-declared digest).

**Construction-time precondition error, raised not swallowed** (`:109-121`) — mirror
`RepositoryEvidencePreconditionError(ValueError)` for a malformed constructor argument (e.g. a
`commit_sha` that is not a `str`); the consuming orchestrator converts any provider exception into
a governed stop, so this stays distinct from the never-raise `__call__` contract.

**`CAPABILITY_CONTROL_GATES` tuple, pairing each capability with its named enforcing test**
(`:242-268`) — reuse this shape; it is what the plan-checker's threat-model rule expects a
`mitigate` row to cite.

---

### `src/hayes_verify/demo1b_live_platform_evidence_provider.py` (service/provider seam, request-response)

**Analog:** `src/hayes_verify/demo1a_platform_evidence_provider.py` (full file read).

**Envelope shape is narrower than the repository provider's — two keys only** (`:141-186`):
```python
class PlatformEvidenceSource:
    def __call__(self) -> dict:
        try:
            ...
            records = tuple(build_platform_evidence_record(...) for ... in ...)
        except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
            return {"records": (), "read_error": f"{type(exc).__name__}: {exc}"}
        return {"records": records, "read_error": None}
```
The live platform provider's public envelope must stay exactly `{"records": ..., "read_error": ...}`
per the `PlatformEvidenceProvider` Protocol (`demo1a_evidence_acquisition.py:276-288`) — it may carry
`commit_sha` **internally** for its own SHA-drift self-check (D30-05), but must not add a third public
key, since no Protocol widening is in this phase's scope.

**Class-not-mechanism record builder — Pitfall 4's fix point** (`:106-138`):
```python
def build_platform_evidence_record(
    *, fixture_path: Path, fixture_dir: Path, evidence_record_id: str, recorded_at_utc: str,
) -> dict:
    ...
    canonical = json.dumps(response, sort_keys=True)
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    source = FIXTURE_SOURCE_PREFIX + resolved.relative_to(REPOSITORY_ROOT).as_posix()
    return {
        "evidence_record_id": evidence_record_id,
        "evidence_source_class": PLATFORM_EVIDENCE_SOURCE_CLASS,
        ...
    }
```
`PLATFORM_EVIDENCE_SOURCE_CLASS` is a **module-local constant**, `"EMS_PLATFORM_EVIDENCE"` — set
explicitly by the platform provider's own record builder, never inferred from which transport call
(commit→tree→blob, shared with the repository provider) produced the bytes. This is the exact
defect Pitfall 4 in 30-RESEARCH.md names for EMS-CTRL-042.

**Digest recomputed over the canonicalised response payload**, `json.dumps(response, sort_keys=True)`
then `hashlib.sha256` — reuse this exact idiom (`:128-129`) for the live repository-metadata (CTRL-022)
response; for CTRL-042's workflow-blob reads, reuse the repository provider's blob-bytes digest
idiom instead, since that content is bytes, not a JSON envelope.

**Never-raise pattern**: same `except Exception as exc: return {"records": (), "read_error": f"{type(exc).__name__}: {exc}"}` shape (`:184-186`) — but per Pitfall 2, only after the classified-HTTP-failure
cases (403/429/truncated) have already returned a named `read_error` string; a bare `except Exception`
must not be the *only* classification layer for the live version.

---

### `src/hayes_verify/demo1b_live_target_resolution.py` (service/resolver, pure chain)

**Analog:** `src/hayes_verify/demo1a_target_resolution.py` (full file read).

**Chain declared once as `(code, predicate_name)` pairs, first-match-wins, refusal codes derived
never duplicated** (`:140-156`):
```python
_TARGET_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (TARGET_SHA_TOO_SHORT, "_commit_sha_is_full_length"),
    (TARGET_REPOSITORY_NOT_REGISTERED, "_repository_is_registered"),
    (TARGET_REPOSITORY_SUBSTITUTED, "_repository_identity_matches"),
    (TARGET_OBJECT_MISSING, "_contracted_object_exists"),
    (TARGET_REF_MOVED, "_identity_ref_still_points_at_the_contracted_sha"),
)

# Derived, never hand-written a second time (IN-01 of `23-REVIEW.md`).
TARGET_RESOLUTION_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _predicate in _TARGET_CHECKS
)
```
**D30-05/D30-10 chain for the live resolver (from 30-CONTEXT.md addendum, overriding
30-RESEARCH.md's Assumption A1):** keep **five** codes, not four —
`TARGET_SHA_TOO_SHORT`, `TARGET_REPOSITORY_NOT_REGISTERED`, `TARGET_REPOSITORY_SUBSTITUTED` (live
meaning per D30-10: `GET /repos/{owner}/{repo}` `full_name`/`id` match the contracted repository),
`TARGET_OBJECT_MISSING` (404/422 on commit lookup), `TARGET_REF_MOVED` (live meaning per D30-05: the
commit the API returns for the pinned SHA does not carry exactly that SHA, or a fetched tree/blob
does not belong to that commit).

**Refusal error class carrying a code and detail string** (`:124-131`):
```python
class TargetResolutionRefusedError(RuntimeError):
    def __init__(self, code: str, *, detail: str = "") -> None:
        super().__init__(code)
        self.code = code
        self.detail = detail
```

**Precondition error, distinct from a refusal** (`:134-137`) — mirror
`TargetResolutionPreconditionError(ValueError)` for a caller error (e.g. a malformed contract dict),
never a condition the live API's own content could cause.

**`CAPABILITY_CONTROL_GATES` pairing every code + the derived-chain + the reached-verbs constant with
its named test** (`:158-174`) — reuse this shape; substitute `TARGET_REACHED_GIT_VERBS` with
whatever this module's own "reaches only the transport module's typed functions" claim is, paired
with its own named test.

**Predicate signature discipline** (`:66-74`, docstring "Behaviour"): every predicate takes the same
`(contract, registry)`-shaped tuple so a test can rebind any one; resolve by name from
`globals()` at call time so `monkeypatch.setattr` rebinding is observed. Port this to whatever the
live resolver's own two-argument shape is (contract + live API response bundle).

---

### `src/hayes_verify/demo1b_retained_response_writer.py` (utility, file-I/O)

**Analog:** `src/hayes_verify/demo1a_assessment_package_writer.py` — the confinement discipline only
(TRANSPORT-06), per 30-RESEARCH.md Objective 8's own recommendation **not** to import this module
from a demo1b module (no precedent anywhere in the tree for a cross-namespace import, and it would
need its own D30-06-shaped SEC-23-01 pin accounting).

**Confined-target resolution, symlink-hop-limited** (`:175-182`, `:205-234`):
```python
def _require_confined(current: Path, *, root: Path) -> None:
    """Raise `PACKAGE_OUTSIDE_ROOT`-refusing `PackageSealRefusedError` unless `current` is `root`
    or `root` is among `current`'s parents -- `.parents` membership, never a string-prefix test."""
    if current != root and root not in current.parents:
        raise PackageSealRefusedError(
            PATH_OUTSIDE_ROOT, f"{current} escapes the confined root {root}"
        )

def _segment_is_malformed(segment: str) -> bool:
    """True for `""`, `"."`, `".."`, an absolute segment, or one containing `:`, `\\` or `/` --
    checked on the segment text alone, before any filesystem call."""
    if segment in ("", ".", ".."):
        return True
    if os.path.isabs(segment):
        return True
    return any(character in segment for character in _TRAVERSAL_FORBIDDEN_CHARACTERS)
```
Write a small, demo1b-local version of these two functions (a handful of lines, per the research's
own sizing) rather than importing the demo1a module. The writer's `root: Path` is always
caller-supplied (never hardcoded) — tests use `tmp_path`, never `evidence/`.

**Provenance fields per retained artifact** (30-RESEARCH.md Objective 8, design): `url`, `method`
(always `"GET"`), `status`, `headers` (allowlisted subset only), `body_sha256` (recomputed, never
trusted), `retrieved_at_utc`, `artifact_id` (`RESP-NNNN`, mirroring `EV-NNNN`).

---

### `src/hayes_verify/demo1b_retained_response_replay_provider.py` (service/provider seam, file-I/O read)

**Analog:** `src/hayes_verify/demo1a_platform_evidence_provider.py` — glob-derived file list, never a
hard-coded name list (`:38-42`, `:174`):
```python
try:
    fixture_paths = sorted(self._fixture_dir.glob(PLATFORM_FIXTURE_GLOB))
    records = tuple(
        build_platform_evidence_record(fixture_path=fixture_path, ...)
        for offset, fixture_path in enumerate(fixture_paths)
    )
except Exception as exc:  # noqa: BLE001
    return {"records": (), "read_error": f"{type(exc).__name__}: {exc}"}
return {"records": records, "read_error": None}
```
Reconstruct the same envelope shape the corresponding live provider produced
(`records`/`missing_paths`/`read_error`/`commit_sha` for repository; `records`/`read_error` for
platform) from retained artifacts alone. This module imports **no** network-capable module at all —
its own import-closure proof is direct (unlike the live providers, which need the joint
import-closure + netblock proof because they do reach the transport).

---

### `src/hayes_verify/demo1b_evidence_acquisition.py` (D30-09, pure orchestrator)

**Analog:** `src/hayes_verify/demo1a_evidence_acquisition.py` (full file read; D30-09 explicitly
models this on it, replacing `fixture:` with `live_github_api:`).

**Purity: import closure is `__future__` and `typing` alone** (`:13-24`, `:96-102`):
```python
"""...This module's import closure is `__future__` and `typing` alone. It reaches ... only through
the four injected zero-argument `Protocol` seams declared below; it imports neither provider, nor
the target resolver ...

Import allowlist: `__future__` and `typing`. Nothing else -- no `json`, no `hashlib`, no `pathlib`,
no `re`, and no first-party import of any kind. Anything needing capability belongs in a provider.
"""
```

**The four zero-argument `Protocol` seams** (`:214-288`) — `ProfileProvider`/`TargetProvider`/
`RepositoryEvidenceProvider`/`PlatformEvidenceProvider`, each `def __call__(self) -> dict: ...`. Per
30-RESEARCH.md Summary/Objective 1: the live orchestrator does **not** need to reuse `TargetProvider`'s
exact dict shape (no existing consumer needs it to), but **does** need to reproduce
`RepositoryEvidenceProvider`'s and `PlatformEvidenceProvider`'s exact envelope shapes, since those are
what the new live providers built in this same phase must already satisfy.

**Exception-containing call wrapper — no provider exception ever escapes** (`:291-310`):
```python
def _call_seam(seam: object, unavailable_code: str) -> tuple[object, str | None]:
    try:
        result = seam()  # type: ignore[operator]
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate
        return {"provider_exception_type": type(exc).__name__}, unavailable_code
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, unavailable_code
    return result, None
```

**The fixture-marker gate that must change to a `live_` marker** (`:125`, `:183`,
30-RESEARCH.md Summary):
```python
FIXTURE_SOURCE_PREFIX: Final[str] = "fixture:"
...
(EVIDENCE_RECORD_NOT_FIXTURE_MARKED, "_every_record_is_fixture_marked"),
```
`demo1a_evidence_acquisition.py` is **hard-pinned to `fixture:`** (`_every_record_is_fixture_marked`,
`:448-458` per 30-RESEARCH.md) and refuses any `live_github_api:`-marked record outright — this is
exactly why a **separate** demo1b-namespace orchestrator is required rather than reusing this module;
`demo1b_evidence_acquisition.py` mirrors the same ten-check chain shape but with
`LIVE_SOURCE_PREFIX = "live_github_api:"` and validates the assembled package against
`schemas/demo1b_live_assessment_package.schema.json` through `demo1b_contracts` before writing it
(via the retained-response writer / a package writer built in this phase).

**Derived refusal-code tuple, never a second hand-written literal** (`:189-194`, IN-01 precedent) —
reuse verbatim: `tuple(code for code, _predicate in _ACQUISITION_CHECKS)`.

**Module-name discipline (Phase 15 lesson, D24-01 precedent):** the docstring at `:4-11` records
the developer's own ruled spelling for the "gathering" verb because the natural verb is a banned
DEMO-0 discovery token; `demo1b_evidence_acquisition.py`'s own docstring must state the same
constraint and never spell the banned token, and `tests/test_demo0_*.py` must be run after adding it
(Phase 15 discovery-token lesson, also flagged in 30-CONTEXT.md canonical refs).

---

### `tests/test_demo1b_github_transport.py`

**Analog:** `tests/aa4_suite_netblock.py` (`_PATCH_TARGETS`, `NetworkAccessBlockedError`) +
`tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`.

**The netblock's exact covered surface** (`tests/aa4_suite_netblock.py:67-80`):
```python
_PATCH_TARGETS: tuple[str, ...] = (
    "socket.socket.connect", "socket.socket.connect_ex", "socket.socket.sendto",
    "socket.socket.bind", "socket.create_connection", "socket.getaddrinfo",
    "socket.socketpair",
)

class NetworkAccessBlockedError(OSError):
    """Raised by every stub this module installs in place of a real network call."""
```
`urllib.request.urlopen` constructs an `http.client.HTTPConnection`/`HTTPSConnection`, whose
`.connect()` calls `socket.create_connection(...)` — one of the seven patched targets — so an
unstubbed `urllib` call under the installed block raises `NetworkAccessBlockedError` before any DNS
resolution. No new `_PATCH_TARGETS` entry is needed.

**The positive-control test to write, design already worked out in 30-RESEARCH.md Objective 3:**
```python
def test_an_unstubbed_fetch_is_refused_by_the_netblock() -> None:
    with pytest.raises(aa4_suite_netblock.NetworkAccessBlockedError):
        transport._github_get(
            "https://api.github.com/repos/oscarmackjr-twg/RiskMVP",
            token_provider=lambda: "synthetic-not-a-real-token",
        )
```
Run form: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py -k test_an_unstubbed_fetch_is_refused_by_the_netblock` (safe: raises before any
socket opens, per the module's own docstring).

**Every new demo1b test file's docstring must name `-p tests.aa4_suite_netblock` verbatim**
(Pitfall 5, 30-RESEARCH.md) — mirror `demo1a_run_entrypoint.py:102-105`'s reproduction-line pattern,
already the convention every `demo1a_*`/`demo1b_*` module docstring in this codebase follows (see
every "Reproduction" block quoted above).

**Redaction sweep test — two independent token shapes, both required** (30-RESEARCH.md Objective 7):
`test_no_token_shaped_string_appears_in_any_classified_error_or_retained_artifact`, constructed with
both a `github_pat_...`-shaped and a `ghp_...`-shaped synthetic token, forcing every distinct failure
path (401, 403, 404, malformed JSON, truncated tree) and asserting the substring is absent from every
exception string, retained artifact, and log line.

---

### `tests/test_demo1b_live_repository_evidence_provider.py`, `tests/test_demo1b_live_platform_evidence_provider.py`

**Analog:** `tests/test_demo1a_repository_evidence_provider.py` / `tests/test_demo1a_platform_evidence_provider.py`.

**Never-raise-classify test shape** (`tests/test_demo1a_platform_evidence_provider.py:196-209`):
```python
def test_the_seam_classifies_a_read_failure_instead_of_raising(tmp_path: Path) -> None:
    """D-05: a fixture whose bytes are not valid JSON is classified through `read_error`, never
    raised through the seam -- a provider exception reaching a pure orchestrator is a defect."""
    bad_dir = tmp_path / "platform"
    bad_dir.mkdir()
    (bad_dir / "platform_response_bad.json").write_bytes(b"{not valid json")

    source = provider.PlatformEvidenceSource(
        recorded_at_utc=_FIXED_RECORDED_AT_UTC, fixture_dir=bad_dir
    )
    result = source()
    assert result["records"] == ()
    assert result["read_error"] is not None
    assert "JSONDecodeError" in result["read_error"]
```
For the live providers, port this to a monkeypatched transport call returning a synthetic 403/429
with `X-RateLimit-Remaining: 0`, a synthetic 404, and a synthetic `truncated: true` tree — one test
per classified failure shape (Pitfall 2), each asserting the `read_error` string names the cause
distinctly (never a bare exception-type string reused across causes).

**`test_every_declared_capability_control_names_a_gate_that_exists`**
(`tests/test_demo1a_repository_evidence_provider.py`, same file, `ast`-parses the test file's own top-level
`def`s and checks every `CAPABILITY_CONTROL_GATES` entry resolves) — reuse verbatim in shape.

---

### `tests/test_demo1b_live_target_resolution.py`

**Analog:** `tests/test_demo1a_target_resolution.py` — one `test_the_<code>_refusal_is_load_bearing`
per refusal code, each driving the chain to that exact code and no further, plus
`test_the_declared_refusal_codes_are_derived_from_the_enforced_chain` and
`test_the_resolver_reaches_only_the_two_declared_verbs`-shaped named-surface test (ported to "reaches
only the transport module's typed functions").

---

### `tests/test_demo1b_retained_response_writer.py`

**Analog:** confinement probes over `demo1a_assessment_package_writer.py`'s `_require_confined`/
`_confined_target` (path outside root, malformed segment, symlink hop limit) — port the same probe
shapes against the new demo1b-local confinement helper, always under `tmp_path`.

---

### `tests/test_demo1b_evidence_acquisition.py`

**Analog:** `tests/test_demo1a_evidence_acquisition.py` (not read this session, but its counterpart
module was read in full) — mirror `test_evidence_acquisition_import_closure_is_allowlisted`,
`test_evidence_acquisition_does_not_import_its_providers`, and
`test_every_acquisition_seam_call_signature_is_zero_argument`, retargeted at
`demo1b_evidence_acquisition.py` and its live seam Protocols, plus a
`test_the_module_docstring_names_both_enforcing_checks`-shaped self-check.

---

### `tests/test_demo1b_phase30_governance.py` (D30-06 count assertion + D30-07 gate)

**Analog:** `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`
and its supporting machinery (`:311-598`, all read this session) — the single closest analog in the
whole tree for D30-07's new demo1b-scoped import-confinement gate.

**The sanctioned-exception mapping, keyed by exact repo-relative path** (`:438-459`):
```python
_SANCTIONED_NETWORK_CAPABLE_IMPORTS: dict[str, frozenset[str]] = {
    "src/hayes_verify/aa4_git_object_provider.py": frozenset({'subprocess'}),
    "tests/aa4_suite_netblock.py": frozenset({"socket"}),
    ...
}
```
D30-07's own analogous mapping (design, per 30-RESEARCH.md Objective 5):
```python
_NETWORK_CAPABLE_MODULES: frozenset[str] = frozenset(
    {"socket", "http", "urllib", "requests", "httpx", "ftplib", "telnetlib", "smtplib",
     "asyncio", "subprocess"}
)
_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS: dict[str, frozenset[str]] = {
    "src/hayes_verify/demo1b_github_transport.py": frozenset({"urllib"}),
}
```

**Surface derivation, from the tree not a hand-written enumeration** (`:524-556`):
```python
def _is_aa4_suite_member(entry: str, name: str) -> bool:
    if name.startswith(("aa4_", "test_aa4_")):
        return True
    parts = entry.split("/")
    if "fixtures" in parts:
        fixtures_index = parts.index("fixtures")
        if fixtures_index + 1 < len(parts) and parts[fixtures_index + 1].startswith("aa4_"):
            return True
    return False

def _derive_aa4_suite_surface() -> set[str]:
    discovered: set[str] = set()
    for directory in _AA4_SUITE_SEARCH_DIRS:
        ...
        for path in sorted(search_root.rglob("*.py")):
            ...
            entry = path.resolve().relative_to(REPO_ROOT).as_posix()
            if _is_aa4_suite_member(entry, path.name):
                discovered.add(entry)
    return discovered
```
D30-07's own `_derive_demo1b_surface()` mirrors this exactly, matching `demo1b_`/`test_demo1b_`
prefixes instead of `aa4_`/`test_aa4_`.

**The gate itself, offender-vs-sanctioned set-equality assertion** (`:559-588`):
```python
def test_suite_wide_network_capable_imports_are_confined() -> None:
    discovered = _derive_aa4_suite_surface()
    assert discovered, "AA4 suite surface derivation found nothing -- vacuous derivation"

    offenders: dict[str, frozenset[str]] = {}
    for entry in discovered:
        targets = _import_targets_with_known_transitive_capability(
            (REPO_ROOT / entry).read_text(encoding="utf-8")
        )
        heads = {target.split(".")[0] for target in targets}
        found = (targets | heads) & _NETWORK_CAPABLE_MODULES
        if found:
            offenders[entry] = frozenset(found)

    unsanctioned_offenders = {
        k: v for k, v in offenders.items() if _SANCTIONED_NETWORK_CAPABLE_IMPORTS.get(k) != v
    }
    stale_sanctioned_entries = {
        k: v for k, v in _SANCTIONED_NETWORK_CAPABLE_IMPORTS.items() if offenders.get(k) != v
    }
    assert offenders == _SANCTIONED_NETWORK_CAPABLE_IMPORTS, (
        "network-capable-import offender mapping disagrees with the sanctioned exceptions -- "
        f"unsanctioned offenders: {unsanctioned_offenders}; "
        f"sanctioned entries no longer offending: {stale_sanctioned_entries}"
    )
    for entry in _SANCTIONED_NETWORK_CAPABLE_IMPORTS:
        assert (REPO_ROOT / entry).is_file(), f"sanctioned entry no longer exists: {entry}"

    # Non-vacuity, mandatory: one synthetic control per forbidden family.
    assert 'subprocess' in _import_targets("import subprocess\n")
    assert "socket" in _import_targets("import socket\n")
    assert "urllib.request" in _import_targets("from urllib import request\n")
    assert "asyncio" in _import_targets("import asyncio\n")
```
D30-07's `test_demo1b_network_capable_imports_are_confined` mirrors this exactly, additive to (never
editing) this existing aa4-scoped test. Per 30-RESEARCH.md Objective 5: because every non-transport
demo1b module calls only `demo1b_github_transport`'s typed public functions, a plain first-level
`Import`/`ImportFrom` AST scan (`_import_targets`, `:462-500`) suffices without the AA4 gate's
transitive-sibling-capability closure — but copy `_import_targets`'s dynamic-import detection
(`importlib.import_module`/`__import__`) as defense-in-depth since it costs nothing.

**AST import-target extraction, including the dynamic-import closure** (`:462-500`) — reuse verbatim
in shape; this is what `_import_targets("import subprocess\n")`-style non-vacuity controls exercise.

---

### `tests/fixtures/demo1b/transport/*.json`

**Analog:** `tests/fixtures/demo1a/platform/platform_response_ems_ctrl_022.json` /
`platform_response_ems_ctrl_042.json` — existing recorded-fixture-response precedent (two files,
confirming the `platform_response_*.json` glob convention `PLATFORM_FIXTURE_GLOB` already reads).

**Exact synthetic recorded-response shapes to author** (30-RESEARCH.md Objective 2, already fully
designed — commit, tree, blob, repository responses, each carrying a `"$comment"` marking it
synthetic-authored-not-fetched):
```json
// tests/fixtures/demo1b/transport/commit_response.json
{
  "$comment": "Synthetic recorded response, authored for fixture use only. Never a live capture.",
  "sha": "42aa362c76980a934fbaa470e603b48c7ef4b0b7",
  "commit": {"tree": {"sha": "aaaa...", "url": "..."}, "message": "...", "author": {...}},
  "parents": [{"sha": "bbbb..."}]
}
```
See 30-RESEARCH.md Objective 2 for the full four-file set (commit, tree, blob, repository) plus the
truncation/403/404 negative-control shapes to author alongside them.

---

### `tests/test_demo1a_profile_boundaries.py` (EDIT — D30-06's pre-registration)

**Analog:** the same function's own prior edit for DI-29-01-01, which pinned `demo1b_contracts.py` —
mirror that edit's exact shape for this phase's 6- or 7-module addition.

**Current state to edit, exact lines** (`tests/test_demo1a_profile_boundaries.py:1037-1058`):
```python
def test_the_module_scope_figures_are_the_measured_set() -> None:
    """... Phase 29 (developer ruling 2026-09-28, "Bump to 36, pin the name (Recommended)"): the
    tripwire fired on `demo1b_contracts.py`, the first non-`demo1a_` module since Phase 23. The
    count is now 36, and that module is pinned as the only addition since Phase 23, so the next
    non-`demo1a_` module trips it again."""
    all_source = set(_all_source_module_names())
    globbed = set(_all_module_names())
    outside = set(_outside_glob_module_names())
    assert globbed <= all_source
    assert len(outside) == 36
    assert "demo1b_contracts.py" in outside
    assert len(outside - {"demo1b_contracts.py"}) == 35
    assert globbed.isdisjoint(outside)
    assert globbed | outside == all_source
```
D30-06's edit (per 30-RESEARCH.md Objective 4's pre-computed arithmetic, 6-module case — adjust to 7
if the plan scopes `demo1b_evidence_acquisition.py` into this phase, which 30-CONTEXT.md's D30-09
addendum confirms it does):
```python
    NEW_SINCE_PHASE_23 = frozenset({
        "demo1b_contracts.py",
        "demo1b_github_transport.py",
        "demo1b_live_repository_evidence_provider.py",
        "demo1b_live_platform_evidence_provider.py",
        "demo1b_live_target_resolution.py",
        "demo1b_retained_response_writer.py",
        "demo1b_retained_response_replay_provider.py",
        "demo1b_evidence_acquisition.py",   # if D30-09 is scoped into this phase (it is)
    })  # 8 members
    assert len(outside) == 43          # 36 + 7 new modules
    assert NEW_SINCE_PHASE_23 <= outside
    assert len(outside - NEW_SINCE_PHASE_23) == 35   # the pre-Phase-23 legacy floor, unchanged
```
**Do not hand-recompute this arithmetic without running the actual measurement** — run
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py -k "module_scope or consumer"` after every new module is added, per 30-RESEARCH.md's own
Sampling Rate section, since a stale count is silent until this test is actually executed.

**The consumer-predicate sweep to also re-run (should stay green with zero code changes, but verify,
don't assume — per the research's own "non-vacuity" discipline)**
(`tests/test_demo1a_profile_boundaries.py:1004-1009`):
```python
def test_no_module_at_all_consumes_a_profile_except_through_the_phase_23_gate() -> None:
    """SEC-23-01, T-23-50: ... turns red the moment a Phase 24-27 module of any name consumes a
    profile around the gate."""
    assert _gate_bypassing_consumers(_MODULE_DIR, _all_source_module_names()) == []
```

## Shared Patterns

### Never-raise, classify-into-`read_error` seam contract
**Source:** `demo1a_repository_evidence_provider.py:203-239` and
`demo1a_platform_evidence_provider.py:172-186`.
**Apply to:** `demo1b_live_repository_evidence_provider.py`,
`demo1b_live_platform_evidence_provider.py`, `demo1b_retained_response_replay_provider.py`.
Every seam's `__call__` catches its own failure universe and returns a classified envelope; nothing
it calls is ever allowed to raise through it. For the live providers this must be a **named**
classification per failure cause (Pitfall 2), not a single catch-all `except Exception`.

### Zero-argument seam construction
**Source:** every `Protocol` in `demo1a_evidence_acquisition.py:214-288`; restated in both fixture
providers' module docstrings (`:13-19` / `:15-21`).
**Apply to:** all seven new `src/hayes_verify/demo1b_*` modules. Every capability (transport,
credential provider, fixture/retained-response directory) is bound at `__init__`/construction time;
`__call__` (or the orchestrator's own entry point) takes only `self`/nothing. This is what makes a
purity or capability-confinement claim *true*, not merely *green* — the same distinction CLAUDE.md's
threat-model rule draws for mitigations generally.

### Digest recomputation, never trust
**Source:** `demo1a_repository_evidence_provider.py:139` (`hashlib.sha256(blob_bytes).hexdigest()`),
`demo1a_platform_evidence_provider.py:128-129` (`json.dumps(response, sort_keys=True)` then sha256).
**Apply to:** both live providers, the retained-response writer's `body_sha256`. Never read a
GitHub-declared digest or `sha` field as the record's own `content_sha256` — recompute from bytes
actually read, every time.

### Derived-not-duplicated code/name tuples (IN-01 precedent)
**Source:** `demo1a_target_resolution.py:154-156`, `demo1a_evidence_acquisition.py:189-194`.
**Apply to:** `demo1b_live_target_resolution.py`'s refusal-code tuple,
`demo1b_evidence_acquisition.py`'s refusal-code tuple, and the D30-06 module-name set in the
`test_demo1a_profile_boundaries.py` edit. `tuple(code for code, _predicate in _CHECKS)`, never a
second hand-written literal.

### Import-confinement gate, additive and path-keyed
**Source:** `tests/test_aa4_suite_offline.py:311-598` (full mechanism read this session).
**Apply to:** the new `tests/test_demo1b_phase30_governance.py` (D30-07). Exactly one entry
(`demo1b_github_transport.py`) sanctioned for `urllib`; every other demo1b-surface file (source and
test) goes red if it reaches a network-capable module, proven by set-equality assertion plus four
non-vacuity controls (one per forbidden family: `subprocess`, `socket`, `urllib.request`, `asyncio`).

### CAPABILITY_CONTROL_GATES — pairing every declared capability with its named enforcing test
**Source:** `demo1a_repository_evidence_provider.py:242-268`,
`demo1a_platform_evidence_provider.py:189-209`, `demo1a_target_resolution.py:158-174`.
**Apply to:** every new `src/hayes_verify/demo1b_*` module. This tuple, checked by `ast` against the
corresponding test file's real top-level `def`s
(`test_every_declared_capability_control_names_a_gate_that_exists`), is the concrete, per-module
version of what CLAUDE.md's threat-model rule demands project-wide: a mitigation names the test that
enforces it, and this pattern makes that check self-verifying.

### Reproduction line naming the netblock flag, in every new test file's own docstring
**Source:** every module and test docstring quoted above (`demo1a_repository_evidence_provider.py:80-82`,
`demo1b_contracts.py:18-20`, etc.); Pitfall 5 in 30-RESEARCH.md.
**Apply to:** every new `tests/test_demo1b_*.py` file.
```
Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1b_<module>.py
```

## No Analog Found

None. Every file in this phase's scope has at least a role-match analog already in the tree; the
transport module's own single low-level HTTP call site has no repository-internal HTTP precedent
(the codebase's only prior remote-capable module is `demo1a_git_reader.py`'s subprocess channel), so
its call-site shape is ported from that module's verb-allowlist discipline rather than copied from
an existing HTTP call — flagged in the assignment above as a design derivation, not a direct copy.

## Metadata

**Analog search scope:** `src/hayes_verify/demo1a_*.py` (7 files read in full or targeted: repository
provider, platform provider, target resolution, evidence acquisition, git reader, assessment package
writer, `demo1b_contracts.py`); `tests/aa4_suite_netblock.py` (full); `tests/test_aa4_suite_offline.py`
(targeted, :300-650); `tests/test_demo1a_profile_boundaries.py` (targeted, :500-545, :1000-1060);
`tests/test_demo1a_platform_evidence_provider.py` / `tests/test_demo1a_repository_evidence_provider.py`
(targeted, negative-control shape); `tests/test_demo1b_contracts.py` /
`tests/test_demo1b_contracts_hardening.py` (targeted, Phase 29 demo1b test-file style);
`tests/fixtures/demo1a/platform/*.json`, `tests/fixtures/demo1b/contracts/*.json` (existence/shape only).
**Files scanned:** 13 read, 4 glob/grep-located.
**Pattern extraction date:** 2026-09-28

## Appendix (orchestrator, after plan-check 2026-09-28): files added by the final plan set

| File | Role | Closest analog |
|------|------|----------------|
| `tests/demo1b_recorded_github.py` | Test double: `RecordedFetch`/`RecordedOpener` serving the byte-pinned synthetic corpus (30-01) | `tests/fixtures/demo1a/` recorded-response fixtures and the fixture providers' injected readers |
| `tests/test_demo1b_live_assessment_run.py` | End-to-end run composition test, including `test_the_run_assigns_no_outcome_of_its_own` (D30-11) (30-07) | `tests/test_demo1a_run_entrypoint.py` for `src/hayes_verify/demo1a_run_entrypoint.py` |
