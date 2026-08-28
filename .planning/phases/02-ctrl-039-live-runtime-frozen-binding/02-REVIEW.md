---
phase: 02-ctrl-039-live-runtime-frozen-binding
reviewed: 2026-08-28T00:00:00Z
depth: deep
files_reviewed: 10
files_reviewed_list:
  - schemas/aa4_ctrl039_target_binding.json
  - schemas/aa4_ctrl039_target_binding.schema.json
  - schemas/aa4_governed_result.schema.json
  - src/hayes_verify/aa4_git_object_provider.py
  - src/hayes_verify/aa4_live_runtime.py
  - tests/test_aa4_ctrl039_target_binding_schema.py
  - tests/test_aa4_git_object_provider.py
  - tests/test_aa4_governed_result_schema.py
  - tests/test_aa4_live_runtime.py
  - tests/test_aa4_live_runtime_purity.py
findings:
  critical: 3
  warning: 8
  info: 5
  total: 16
status: issues_found
---

# Phase 2: Code Review Report

**Reviewed:** 2026-08-28
**Depth:** deep (cross-module, with empirical probes)
**Files Reviewed:** 10
**Status:** issues_found
**Gate posture:** advisory / non-blocking. Phase verification passed 5/5; nothing below re-litigates that verdict.

## Summary

**The priority lead resolved to a real defect, and it is worse than the D-11 instance fixed in
plan 02-04.** `reconstruct_frozen_target_binding` validates every committed field with bare
truthiness (`isinstance(x, str) and x`), exactly the pattern `_check_revision_match` was fixed to
stop using. A whitespace-only `reviewer_identity` in the committed blob reconstructs cleanly, and
the `identity_collision` check then reports a **definite PASS** with the whole record
`READY_STATIC` — *even when the operator is the reviewer of record*. The RUNTIME-06 / D2-14
collision control is silently defeated rather than producing a governed stop. Whitespace-only
committed revision produces the mirror image: a definite `RUNTIME_TARGET_REVISION_MISMATCH`
(verified-and-failed tier) where the correct answer is `RUNTIME_BINDING_ARTIFACT_UNPARSABLE`
(could-not-verify tier). See **CR-01**, verified empirically, not inferred.

Two further BLOCKER-class defects surfaced in the impure provider, both empirically demonstrated
and both concerning the same property the phase exists to guarantee — *that the frozen tuple comes
from this repository's committed objects*:

- **CR-02:** an ambient `GIT_DIR` environment variable overrides the provider's `-C
  REPOSITORY_ROOT` binding entirely. The binding was reconstructed from a decoy repository as
  `REPO-666 / attacker/evil / PRODUCTION / attacker-login` with `codes == []` and
  `binding_source_ref == "HEAD"`. This is threat T-1-28's exact shape (environment silently
  redirects which repository is analysed) applied to the control's own provenance.
- **CR-03:** the three-verb read-only allowlist bounds the *verb*, not the *capability*. With
  `GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_0=core.fsmonitor` set in the environment, the allowlisted
  `status` verb executed an arbitrary program — demonstrated by calling the module's own
  `worktree_matches_head()` and observing the program's marker file appear. The module docstring's
  central claim ("Every verb this module can execute is read-only … a `checkout`, `reset`,
  `clean`, or `stash` verb reaching `subprocess.run` here would destroy that work irrecoverably")
  is therefore an overclaim: the destructive capability it denies is reachable *through* an
  allowlisted verb.

Underneath all three sits **WR-04**: nothing in `src/` ever validates the committed artifact
against `schemas/aa4_ctrl039_target_binding.schema.json`. Every value constraint that schema
carries (40-hex revision, `^[A-Za-z0-9-]{1,39}$` reviewer, `REPO-[0-9]{3}`, `artifact_id` const,
`additionalProperties: false`) is inert on the reconstruction path, enforced only by one test
against one hardcoded path.

**What checked out clean, verified rather than assumed:**

- **No argument injection.** Every caller-controlled value reaching argv lands in a safe position:
  `artifact_path` is always prefixed (`HEAD:<path>`) or placed after `--`. Probed with `--help`,
  `-h`, `--porcelain`, `; rm -rf /`, `../../etc/passwd`, `a b` — none was read as a flag.
- **No path reaches `subprocess.run` bypassing the verb check.** There is exactly one
  `subprocess.run` and the allowlist guard precedes it unconditionally. Git also refuses to let
  aliases shadow built-in commands, so `status`/`cat-file`/`rev-parse` cannot be redefined.
- **Named gates fire under mutation.** `_contains_target_material` on a mutated runtime source
  returns `['oscarmackjr', 'bluto']`; `_needle_lines` + `_pinning_test_span` on a mutated pinning
  file reports the out-of-span line. Both are non-vacuous.
- 109/109 tests pass on the in-scope suite; `ruff check` (no `--fix`, files scoped) is clean.
- Worktree untouched: 8 modified paths before and after, the known protected baseline.

All probes ran under `./.venv/Scripts/python.exe` (confirmed resolving `hayes_verify` to
`C:\temp\standars\hayes-verify\src`). The `core.fsmonitor` execution probe was run against a
throwaway decoy repository in the scratchpad; the protected worktree was never its
`repository_root`. No source file was modified.

## Critical Issues

### CR-01: Committed-field validation uses bare truthiness — a whitespace-only reviewer identity yields a definite PASS and defeats the collision control

**Classification:** BLOCKER
**File:** `src/hayes_verify/aa4_live_runtime.py:374-377` (and consequently `:386-394`, `:485`)

**Issue.** This is the second instance of the D-11 conflation fixed in `_check_revision_match`
during plan 02-04 (commit `3d1df76e49`), now on the *frozen* side of every comparison:

```python
target_valid = isinstance(target, dict) and all(
    isinstance(target.get(field), str) and target.get(field) for field in TARGET_TUPLE_FIELDS
)
reviewer_valid = isinstance(reviewer_identity, str) and bool(reviewer_identity)
```

`"   "` is truthy. Both guards therefore accept whitespace-only committed values, the binding
reconstructs with `codes == []`, and downstream checks compare against a value that is not a
value. Three measured consequences, in descending severity:

**(a) Definite PASS with the collision control defeated — the worst case.**
Committed `reviewer_identity = "   "`, operator `"fixture-reviewer"` (i.e. the reviewer of record):

```
reconstruct codes: []   binding.reviewer_identity = '   '
state=READY_STATIC  primary=None  codes=[]
checks={'tuple_reconstruction': 'PASS', 'revision_match': 'PASS',
        'request_method': 'PASS', 'identity_collision': 'PASS'}
```

`_check_identity_collision` computes `login.strip().casefold() == "   ".strip().casefold()`, i.e.
compares against `""`, which nothing non-blank equals. The result is a *verified non-collision*
recorded for a binding whose reviewer of record is unknown. `_check_identity_collision`'s own
docstring says an empty operator identity "is its own could-not-verify stop, never a pass and
never a verified non-collision — the direct lesson of Phase 1's Finding A"; the same reasoning is
simply absent on the frozen side. The guard is asymmetric: the operator side uses
`not login.strip()` (line 477), the reviewer side uses bare `bool()`.

**(b) Could-not-verify recorded as verified-and-failed.**
Committed `immutable_repository_revision = "   "`, supplied `"a"*40`:

```
state=BLOCKED  primary=RUNTIME_TARGET_REVISION_MISMATCH
checks={'tuple_reconstruction': 'PASS', 'revision_match': 'FAIL', ...}
```

The record asserts "The supplied revision does not match the frozen binding's revision" — a
tier-2 verified-and-failed claim — when the frozen binding has no usable revision at all. The
correct code is `RUNTIME_BINDING_ARTIFACT_UNPARSABLE` (tier 1). This inverts D-11's precedence
exactly as Phase 1's Finding A did.

**(c) READY_STATIC on an unusable tuple.** Whitespace-only
`repository_registry_identity`, `repository_identity`, or `scope` each reconstruct with
`codes == []` and yield `state=READY_STATIC`.

The existing test parametrization at `tests/test_aa4_live_runtime.py:327-336` covers `""` only
(`_mutate_empty_revision`); the `"   "` case is covered for the *supplied* revision
(`:531`) but for no committed field. That asymmetry in the fixtures is how the fix in 02-04
stopped one line short.

**Fix.**

```python
target_valid = isinstance(target, dict) and all(
    isinstance(target.get(field), str) and target.get(field).strip()
    for field in TARGET_TUPLE_FIELDS
)
reviewer_valid = isinstance(reviewer_identity, str) and bool(reviewer_identity.strip())
```

Add fixtures mirroring the supplied-revision parametrization: for each of the five committed
fields, `"   "`, `"\t"`, and `"\n"` must produce `RUNTIME_BINDING_ARTIFACT_UNPARSABLE` and
`binding is None` — never `READY_STATIC`, never `RUNTIME_TARGET_REVISION_MISMATCH`, and never a
`PASS` verdict on `identity_collision`. Also worth asserting as a standing invariant: *no*
committed-blob mutation may produce `state == "READY_STATIC"` together with a check verdict of
`PASS` on `identity_collision` unless the reviewer identity strips to something non-empty.

---

### CR-02: Ambient `GIT_DIR` overrides the provider's repository binding — the frozen tuple can be reconstructed from any repository, with clean codes

**Classification:** BLOCKER
**File:** `src/hayes_verify/aa4_git_object_provider.py:52-56`

**Issue.** `subprocess.run` is called with no `env=`, so the child git inherits the caller's
environment. `GIT_DIR` / `GIT_WORK_TREE` take precedence over `-C <repository_root>`. Measured,
same process, only the environment changed:

```
baseline:  head_revision f69cfe9a33...  binding = REPO-001 / OscarMackJr/bluto /
                                                  7d3e12a2f78... / CONTROLLED_NON_PRODUCTION / jo2082
GIT_DIR=<decoy>/.git:
           head_revision a32c23a19e...  binding = REPO-666 / attacker/evil /
                                                  ffffffffff... / PRODUCTION / attacker-login
           reconstruct codes: []        binding_source_ref: "HEAD"
```

The record is indistinguishable from a legitimate one: no reason codes, `binding_source_ref` still
`"HEAD"`, `READY_STATIC` reachable. This defeats RUNTIME-03's whole premise ("the tuple
reconstructed from committed Git objects rather than copied from a narrative source") — the
objects can be *any* repository's. `test_frozen_binding_matches_target_tuple` does not defend
against this: it passes under a clean CI environment and would only fail if the polluted
environment happened to be present when it ran.

This is threat T-1-28's structure (an environment feature silently redirects which repository is
analysed), which this project already treats as measured and serious for the interpreter.

**Fix.** Scrub the environment and pin the repository, both:

```python
_GIT_ENV_DENYLIST: Final[tuple[str, ...]] = (
    "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_NAMESPACE",
    "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_CEILING_DIRECTORIES",
)

def _git_env() -> dict[str, str]:
    env = {k: v for k, v in os.environ.items()
           if k not in _GIT_ENV_DENYLIST and not k.startswith("GIT_CONFIG")}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    return env

cp = subprocess.run([...], capture_output=True, check=False, env=_git_env(), timeout=30)
```

Then add a confinement assertion in `GitObjectSnapshotProvider.__call__`: run `rev-parse
--show-toplevel` and, if it does not resolve to `self._repository_root`, return a snapshot that
carries an explicit unobservable marker so the runtime emits
`RUNTIME_GIT_OBJECT_RESULT_MALFORMED` rather than a clean binding. Name that test — e.g.
`test_ambient_git_dir_cannot_redirect_the_binding` — and prove it fires by setting `GIT_DIR` to a
decoy repo inside the test.

---

### CR-03: The read-only verb allowlist does not bound the capability — an allowlisted verb executed an arbitrary program

**Classification:** BLOCKER
**File:** `src/hayes_verify/aa4_git_object_provider.py:9-14` (docstring claim), `:46-57`,
`:83-92`

**Issue.** The module's stated control is that only three read-only verbs can reach
`subprocess.run`, because a mutating verb "would destroy that work irrecoverably" (T-1-11). The
allowlist does constrain the verb — but git's own configuration turns `status` into a process
launcher. `core.fsmonitor = <program>` causes `git status` to execute that program, and
`GIT_CONFIG_COUNT` / `GIT_CONFIG_KEY_n` / `GIT_CONFIG_VALUE_n` inject config purely from the
environment, with no repository or file access required.

Demonstrated through the module's own public function (against a scratchpad decoy repository, not
the protected worktree):

```
marker exists before: False
GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.fsmonitor GIT_CONFIG_VALUE_0=<scratchpad>/fsmon.sh
worktree_matches_head("schemas", DECOY) -> True
marker exists after : True     contents: FSMONITOR-EXECUTED
```

The executed program runs with the caller's privileges in the caller's environment. Pointed at
`REPOSITORY_ROOT`, that program has exactly the destructive power over the 7 modified + ~248
untracked Wave 2D paths that the allowlist exists to deny — reached without any denied verb ever
being requested and without `UnsupportedGitVerbError` ever being raised. The docstring's "Every
verb this module can execute is read-only" is true of the verb and false of the capability, and
this file's docstring *is* the auditable control (`CLAUDE.md`: "Prose asserting a control reads
exactly like a control until someone checks").

**Fix.** Combine the environment scrub from CR-02 with explicit per-invocation config
suppression, and narrow the docstring claim to what is enforced:

```python
cp = subprocess.run(
    ["git", "-C", str(repository_root),
     "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
     verb, *args],
    capture_output=True, check=False, env=_git_env(), timeout=30,
)
```

(`-c` must precede the verb; the verb allowlist check stays exactly where it is.) Then add a named
gate — `test_injected_fsmonitor_config_cannot_execute_a_program` — that sets the
`GIT_CONFIG_*` triple, calls `worktree_matches_head` against a decoy repo, and asserts the marker
file was **not** created. That test fails today, which is what makes it a mitigation rather than
an intention.

## Warnings

### WR-01: The provider manufactures definite negative observations from git failures

**Classification:** WARNING
**File:** `src/hayes_verify/aa4_git_object_provider.py:60-64`, `:67-71`, `:83-92`

**Issue.** Each accessor collapses "git failed" into a definite negative answer:
`read_head_revision` → `""`, `committed_blob_exists` → `False`, `worktree_matches_head` → `False`.
The snapshot contract has no way to say *could not observe*. Measured against a non-repository
root, the snapshot is `{head_revision: "", committed_blob_present: false, worktree_matches_head:
false}` — three confident negatives manufactured from three failed invocations. And measured
directly:

```
_run_git("status", "--porcelain", "--", "../outside", root) -> rc=128,
    "fatal: '../outside' is outside repository"
worktree_matches_head("../outside-the-repo", root) -> False       # i.e. "verified drift"
```

`worktree_matches_head → False` maps to `RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT`, a *tier-2
verified-and-failed* code whose message reads "The binding artifact differs between HEAD and the
working tree." That statement is not true when git never ran. This is Phase 1's Finding A shape at
the provider layer: a could-not-verify condition recorded as a definite failure verdict.

**Fix.** Widen the contract with observability flags — e.g.
`worktree_comparison_observed: bool`, `head_revision_observed: bool`,
`committed_presence_observed: bool` — set from `rc == 0`, and have
`reconstruct_frozen_target_binding` map any `*_observed is not True` to
`RUNTIME_GIT_OBJECT_RESULT_MALFORMED` (tier 1). Alternatively return `bool | None` from each
accessor and treat `None` as could-not-verify. Extend
`test_snapshot_contract_keys_are_exactly_seven` accordingly.

---

### WR-02: A missing or non-boolean `worktree_matches_head` is classified as verified drift, not as could-not-verify

**Classification:** WARNING
**File:** `src/hayes_verify/aa4_live_runtime.py:396-406`

**Issue.** `if worktree_matches is not True:` is the correct fail-closed *shape*, but it routes to
the wrong tier. Measured:

| snapshot value | primary_reason | tier |
|---|---|---|
| `None` (key absent) | `RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT` | verified-and-failed |
| `"yes"` | `RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT` | verified-and-failed |
| `1` | `RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT` | verified-and-failed |

The sibling check three lines earlier gets this right: `committed_blob_present is not True` routes
to `RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD`, which sits in the could-not-verify group. The
asymmetry means a malformed snapshot yields a record asserting a drift that was never observed,
and — because tier 2 is outranked by everything in tier 1 — a genuine could-not-verify condition
occurring alongside it would mask nothing, but the standalone case still records a false definite.

**Fix.**

```python
if not isinstance(worktree_matches, bool):
    return binding, [RUNTIME_GIT_OBJECT_RESULT_MALFORMED], detail
if worktree_matches is not True:
    return binding, [RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT], detail
```

Parametrize `test_artifact_drift_between_head_and_worktree_blocks` over `False`, `None`, `"yes"`,
`1` and assert the first yields drift while the rest yield the malformed code.

---

### WR-03: `committed_blob_present: True` with `parsed: None` and `parse_error: None` is producible — blob-read failure is unrepresentable

**Classification:** WARNING
**File:** `src/hayes_verify/aa4_git_object_provider.py:67-71`, `:111-137`

**Issue.** `cat-file -e HEAD:<path>` succeeds for *any* object type, not only blobs, while
`cat-file blob HEAD:<path>` fails for a tree. When `read_committed_blob_bytes` returns `None`, the
`if blob_bytes is not None:` guard skips the parse entirely, leaving `committed_blob_parse_error`
at `None`. Measured with `artifact_path="schemas"`:

```
committed_blob_present: true
committed_blob_parsed:  null
committed_blob_parse_error: null
```

The runtime then emits `RUNTIME_BINDING_ARTIFACT_UNPARSABLE` with a detail dict reporting
`committed_blob_parse_error: None` — a record that says "unparsable, and there was no parse
error". It fails closed (tier 1), so this is not a false verdict, but the contract cannot express
the actual condition and the evidence is lost. The field name also overstates: it means "an object
exists at that path", not "a blob is present".

**Fix.** Either set an explicit marker when the read fails —
`committed_blob_parse_error = "BLOB_READ_FAILED"` in an `else` branch on `blob_bytes is None` —
or use `cat-file -t` and require the type to be `blob` before reporting
`committed_blob_present: True`. Add a test asserting that a tree path never reports
`committed_blob_present is True`.

---

### WR-04: The binding artifact's own schema is never enforced on the reconstruction path

**Classification:** WARNING
**File:** `src/hayes_verify/aa4_live_runtime.py:371-394`;
`schemas/aa4_ctrl039_target_binding.schema.json` (whole file)

**Issue.** Nothing under `src/` references `aa4_ctrl039_target_binding.schema.json` (grepped:
zero matches for the filename and for `artifact_id`). Reconstruction validates presence and
non-emptiness only, so every constraint the schema carries is inert at runtime. Measured — a
committed blob violating five separate schema rules at once:

```python
{"artifact_id": "SOMETHING-ELSE",              # violates const
 "schema_version": "9.9.9",                    # violates const
 "target": {..., "immutable_repository_revision": "not-a-sha",   # violates ^[0-9a-f]{40}$
                 "scope": "lowercase scope"},                    # violates ^[A-Z][A-Z0-9_]+$
 "reviewer_identity": "a"*200,                                   # violates {1,39}
 "extra_root_key": "ignored"}                                    # violates additionalProperties
```
→ `reconstruct codes: []`, `state=READY_STATIC`.

The schema is enforced only by `tests/test_aa4_ctrl039_target_binding_schema.py::
test_committed_artifact_validates`, against one hardcoded path. But
`GitObjectSnapshotProvider(artifact_path=...)` accepts any path, so a runtime binding can be
reconstructed from a committed JSON file the schema test never sees. This is the root cause that
makes CR-01 reachable and it weakens the D2-02 story that the committed artifact is the
constrained source of record.

**Fix.** Reconstruction cannot import `jsonschema` (D2-05 purity), so either (a) inline the four
value constraints in `reconstruct_frozen_target_binding` as pure regex-free predicates — 40 chars
all in `0123456789abcdef`, reviewer matching a small character allowlist, scope upper-snake — each
failure mapping to `RUNTIME_BINDING_ARTIFACT_UNPARSABLE`; or (b) have `GitObjectSnapshotProvider`
(already impure) validate the parsed blob against the schema and report a failure through
`committed_blob_parse_error`. Option (a) keeps the control in the module that owns the verdict.

---

### WR-05: Whitespace-only evidence-request fields — a blank path yields READY_STATIC, a blank method yields a verified refusal

**Classification:** WARNING
**File:** `src/hayes_verify/aa4_live_runtime.py:439-445`

**Issue.** The malformed-request guard uses the same bare truthiness as CR-01
(`not evidence_request.method` / `not evidence_request.path`). Measured:

| request | state | primary_reason |
|---|---|---|
| `EvidenceRequest("GET", "   ")` | `READY_STATIC` | `None` |
| `EvidenceRequest("   ", "/x")` | `BLOCKED` | `RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED` |
| `EvidenceRequest("\n", "/x")` | `BLOCKED` | `RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED` |

Row 1 is a definite PASS on a request with no path. Rows 2-3 record a tier-2 "the method is not on
the permitted-methods allowlist" for input that is malformed, not refused — the correct code is
`RUNTIME_EVIDENCE_REQUEST_MALFORMED` (tier 1). Same conflation class as CR-01, lower blast radius
because both still stop.

**Fix.** `not evidence_request.method.strip()` and `not evidence_request.path.strip()`. Extend the
`test_malformed_evidence_request_is_its_own_code` parametrization with
`EvidenceRequest("   ", "/x")`, `EvidenceRequest("\t", "/x")`, and `EvidenceRequest("GET", "   ")`,
asserting `RUNTIME_EVIDENCE_REQUEST_MALFORMED` and, for the last, that the state is not
`READY_STATIC`.

---

### WR-06: `BINDING_SOURCE_REF` is declared and never used — the snapshot's claimed source ref is never checked

**Classification:** WARNING
**File:** `src/hayes_verify/aa4_live_runtime.py:41`, `:360`, `:393`

**Issue.** The module defines `BINDING_SOURCE_REF: Final[str] = "HEAD"` and never reads it
(confirmed: the only occurrence in the file is the definition). `artifact_source_ref` is copied
from the snapshot straight into `binding.binding_source_ref` with no comparison, so a provider
reporting `artifact_source_ref: "refs/heads/anything"` produces a binding whose recorded
provenance is that ref and no reason code. `test_frozen_binding_matches_target_tuple` asserts
`binding.binding_source_ref == "HEAD"` — but only for the real provider, which hardcodes it, so
the assertion is about the provider, not about the runtime's enforcement.

Dead constant plus a missing check is a bad combination: a reader sees the constant and reasonably
concludes the check exists.

**Fix.**

```python
if artifact_source_ref != BINDING_SOURCE_REF:
    return None, [RUNTIME_GIT_OBJECT_RESULT_MALFORMED], detail
```

placed with the other snapshot-shape checks, plus a fixture asserting a snapshot with
`artifact_source_ref: "refs/heads/other"` never reconstructs.

---

### WR-07: `LiveEnvironmentSource` is accepted on type identity alone, so the record can advertise a policy the module did not enforce

**Classification:** WARNING
**File:** `src/hayes_verify/aa4_live_runtime.py:304-312`, `:624-637`

**Issue.** `describe_live_environment_source` checks `type(value) is LiveEnvironmentSource` and
nothing about the field values, while `envelope_detail["live_source"]` copies those values into
the record verbatim. Enforcement correctly uses the module-level `PERMITTED_EVIDENCE_METHODS`, so
this is not a bypass — but the resulting record is internally contradictory. Measured with a
forged-but-correctly-typed source:

```
detail.live_source   : {"source_identity": "CTRL-999-SOMETHING-ELSE", "control_identity": "CTRL-999",
                        "permitted_methods": ["GET", "POST", "DELETE"], "dispatcher_supplied": false}
detail.request_method: {"observed_method": "POST", "permitted_methods": ["GET"], "path": "/x"}
```

One record, two different permitted-method policies, and a `control_identity` that is not
CTRL-039 while CTRL-039 logic ran. A downstream sealing step reading `detail.live_source` would
report the wrong policy.

**Fix.** Have `describe_live_environment_source` additionally require
`value.source_identity == LIVE_SOURCE_IDENTITY`, `value.control_identity == CONTROL_IDENTITY`, and
`value.permitted_methods == PERMITTED_EVIDENCE_METHODS`, returning
`RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED` otherwise. Add a fixture constructing a forged source
and asserting the refusal.

---

### WR-08: No timeout on the single `subprocess.run`, and `git` is resolved through PATH with the caller's cwd in the search order

**Classification:** WARNING
**File:** `src/hayes_verify/aa4_git_object_provider.py:52-56`

**Issue.** Two hardening gaps in one call:

1. **No `timeout=`.** A git invocation that blocks — `index.lock` contention (likely in this
   deliberately-dirty worktree while the operator runs git concurrently), a stalled fsmonitor
   helper, a slow filesystem — hangs the caller indefinitely. There is no governed stop for "the
   provider never returned"; `RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE` only covers *raising*.
2. **`"git"` is a bare name with no `cwd=`.** On Windows, `CreateProcess` searches the process's
   current directory before `PATH`, so a `git.exe` sitting in whatever directory the caller
   happened to start in is preferred over the real git. The module deliberately uses `-C` rather
   than `cwd=`, which leaves the search-relevant cwd entirely caller-controlled.

**Fix.** Add `timeout=30` (a `subprocess.TimeoutExpired` propagates to the seam and becomes
`RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE`, which is the correct tier-1 stop), and pass
`cwd=str(repository_root)` alongside the existing `-C`, or resolve the executable once with
`shutil.which("git")` and pass the absolute path. Both fold naturally into the CR-02/CR-03 fix to
`_run_git`.

## Info

### IN-01: Inconsistent stdout decoding across the three read accessors

**File:** `src/hayes_verify/aa4_git_object_provider.py:64` vs `:92`, `:57`
**Issue:** `read_head_revision` uses `out.decode("utf-8")` with no `errors=`, while
`worktree_matches_head` and the stderr path both use `errors="replace"`. An undecodable byte on a
successful `rev-parse` would raise out of the provider. It fails closed (the seam converts it to
`RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE`) and is practically unreachable for hex output, but the
inconsistency reads as an oversight rather than a decision.
**Fix:** `out.decode("utf-8", errors="replace").strip()`, matching its siblings.

### IN-02: The subprocess-importer gate scans four files, not the eight it owns

**File:** `tests/test_aa4_live_runtime_purity.py:134-139`
**Issue:** `_PHASE_TWO_SUBPROCESS_SCAN_FILES` covers the two source modules,
`tests/test_aa4_live_runtime.py`, and this file. `tests/test_aa4_git_object_provider.py`'s
exclusion is documented and correct; `tests/test_aa4_ctrl039_target_binding_schema.py` is an owned
Python file that is silently unscanned. Adding `import subprocess` there would not trip the gate
that claims "the impure surface stays one auditable file".
**Fix:** derive the scan set from `PHASE_TWO_FILES_OWNED` filtered to `.py`, minus the one
documented exclusion, so the enumeration cannot drift — the same discipline
`PHASE_TWO_FILES_OWNED`'s `== 8` assertion exists to enforce.

### IN-03: `CHECK_NAMES` is duplicated by the hardcoded `checks` list literal

**File:** `src/hayes_verify/aa4_live_runtime.py:43-48` vs `:557-578`
**Issue:** The four check names are written twice. `test_compliant_inputs_yield_ready_static`
pins the equality, so drift would be caught — but the constant exists precisely to avoid the
duplication and is not used for it.
**Fix:** build the `checks` list by zipping `CHECK_NAMES` against the four `(codes, detail)`
pairs.

### IN-04: The envelope schema does not couple check verdicts to reason codes

**File:** `schemas/aa4_governed_result.schema.json:79-91`, `:24-33`
**Issue:** The schema's stated purpose is that "a silent-default record is invalid by construction
rather than merely unasserted", and it achieves that for `state` ↔ `reasons`. But
`{"verdict": "PASS", "reason_codes": ["RUNTIME_..."]}` and a `primary_reason` absent from
`reasons[].code` both validate. The current implementation never emits either, so nothing is
broken today; the constraint is simply narrower than the description claims.
**Fix:** add an `if/then` on `check` coupling `verdict: "PASS"` to `reason_codes: {maxItems: 0}`
and `verdict: "FAIL"` to `{minItems: 1}`, with negative controls in
`test_aa4_governed_result_schema.py` proving each rejection fires.

### IN-05: `_message` is a linear scan over a tuple of pairs where a mapping is the natural shape

**File:** `src/hayes_verify/aa4_live_runtime.py:111-179`
**Issue:** `_MESSAGES` is a 15-entry tuple of 2-tuples scanned linearly, with an unknown code
falling through to returning the code itself. A module-level `dict` with `.get(code, code)` is the
same immutability guarantee (the module never mutates it) in one line, and makes a duplicate key
impossible rather than silently first-wins.
**Fix:** `_MESSAGES: Final[dict[str, str]] = {...}`; `_message = lambda code: _MESSAGES.get(code, code)`
as a plain function.

---

_Reviewed: 2026-08-28_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
_Interpreter: `./.venv/Scripts/python.exe` (verified resolving `hayes_verify` to `C:\temp\standars\hayes-verify\src`)_
_No source file was modified; worktree state unchanged (8 modified paths before and after)._
