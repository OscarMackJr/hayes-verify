---
phase: 07-stream-evidence-readers
reviewed: 2026-09-01T00:00:00Z
depth: deep
files_reviewed: 15
files_reviewed_list:
  - schemas/stream_manifest.json
  - schemas/stream_portfolio_envelope.schema.json
  - src/hayes_verify/stream_adapter_aa4.py
  - src/hayes_verify/stream_adapter_cpp3.py
  - src/hayes_verify/stream_adapter_ruby.py
  - src/hayes_verify/stream_git_object_provider.py
  - src/hayes_verify/stream_portfolio_reader.py
  - tests/test_stream_adapter_aa4.py
  - tests/test_stream_adapter_cpp3.py
  - tests/test_stream_adapter_ruby.py
  - tests/test_stream_adapters_purity.py
  - tests/test_stream_git_object_provider.py
  - tests/test_stream_phase_governance.py
  - tests/test_stream_portfolio_envelope_schema.py
  - tests/test_stream_portfolio_reader.py
findings:
  critical: 1
  warning: 3
  info: 2
  total: 6
status: issues_found
---

# Phase 7: Code Review Report

**Reviewed:** 2026-09-01
**Depth:** deep (cross-file call-chain trace: manifest → provider → adapters → reader; schema
cross-checked against every code path that constructs an envelope)
**Files Reviewed:** 15
**Status:** issues_found

## Summary

Phase 7 verification passed 10/10 must-haves, and this review does not dispute that measurement:
the fixture suite genuinely drives the real provider against the real object store for the
documented positive and negative paths, `assert_pure` genuinely rejects the (impure) reader, and the
schema's `allOf`/`if`/`then` coupling genuinely rejects a silent-default record.

Adversarial reading of the actual data flow — manifest → `StreamObjectSnapshotProvider` →
`build_*_stream_envelope` → schema — surfaces one genuine logic defect in the CPP3 adapter's own
central claim ("the citation set is exactly what the record declares, no more, no fewer") and three
lower-severity robustness gaps. All are in the family the phase's own context document asked this
review to hunt for: a check whose prose promises an absence-detection that the code, on inspection,
does not actually perform for every input it claims to cover.

## Critical Issues

### CR-01: The CPP3 citation-divergence check assumes `review_git_blob_oid` is always declared, so a record that drops it is not caught

**File:** `src/hayes_verify/stream_adapter_cpp3.py:469-476`

**Issue:** The module's own docstring (lines 25-37) and the D7-01/ADAPT-05 doctrine it implements
state the check's purpose without qualification: *"A divergence in **either** direction — a
citation the record now declares that the manifest does not pin, or a citation the manifest pins
that the record no longer declares — contributes `PORT_CPP3_CITATION_SET_DIVERGED` rather than
passing quietly."* The implementation does not honor this for the `review_git_blob_oid` field:

```python
if isinstance(primary_record, dict):
    required_evidence_commits = primary_record.get("required_evidence_commits")
    if not isinstance(required_evidence_commits, dict):
        required_evidence_commits = {}
    declared_fields = {"review_git_blob_oid"} | {
        f"required_evidence_commits.{key}" for key in required_evidence_commits
    }
    if declared_fields != pinned_fields:
        _record(codes, detail_by_code, PORT_CPP3_CITATION_SET_DIVERGED, ...)
```

`declared_fields` unconditionally seeds itself with the literal string `"review_git_blob_oid"`,
regardless of whether that key is actually present in `primary_record`. Every other declared field
is derived by walking `required_evidence_commits`'s own keys — only `review_git_blob_oid` is
hardcoded rather than checked for presence.

Consequence: if the CPP3 record were ever amended to drop `review_git_blob_oid` (the record's
*only* non-`required_evidence_commits` citation, and the one field this module's own docstring
calls out by name as central to ADAPT-05), `declared_fields` would still contain it, `pinned_fields`
(from the manifest) would still contain it, the two sets would still compare equal, and
`PORT_CPP3_CITATION_SET_DIVERGED` would never fire — even though the record itself stopped
declaring that citation as required evidence. The adapter would keep citing the manifest-pinned OID
as if the record still asked for it, silently implying evidence the record no longer claims to
retain — the exact outcome ADAPT-05 exists to prevent.

This is provably untested: `tests/test_stream_adapter_cpp3.py::
test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges` only removes a key
from `required_evidence_commits` (`demonstration_handoff_acceptance`); no test in the suite removes
`review_git_blob_oid` itself and asserts the divergence code fires. The one path the check most
needs to prove — its own namesake field — is unexercised, and would fail to fire if exercised.

**Fix:** Derive `review_git_blob_oid`'s membership the same way every other field is derived —
from actual presence in the record, not a hardcoded assumption:

```python
declared_fields = (
    ({"review_git_blob_oid"} if "review_git_blob_oid" in primary_record else set())
    | {f"required_evidence_commits.{key}" for key in required_evidence_commits}
)
```

and add a test that deletes `parsed["review_git_blob_oid"]` from a good snapshot and asserts
`PORT_CPP3_CITATION_SET_DIVERGED` fires, mirroring the existing
`test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges`.

## Warnings

### WR-01: Citation classification silently no-codes an unrecognized or missing `resolution_state`, in both the Ruby and CPP3 adapters

**File:** `src/hayes_verify/stream_adapter_ruby.py:379-381`, `src/hayes_verify/stream_adapter_cpp3.py:435-437`

**Issue:** Both adapters classify a citation the same way:

```python
citation_resolution_state = citation.get("resolution_state")
classification_code = _CITATION_CODE_BY_RESOLUTION_STATE.get(citation_resolution_state)
if classification_code is not None:
    _record(codes, detail_by_code, classification_code, ...)
```

`_CITATION_CODE_BY_RESOLUTION_STATE` maps exactly `{"MALFORMED", "NOT_FOUND", "AMBIGUOUS"}` to a
code; every other value — including a missing key (`.get()` returning `None`) or any future/unknown
string — silently produces no code at all, i.e. is treated as equivalent to `"RESOLVED"`. Meanwhile
the citation actually emitted into the envelope's `citations` array independently normalizes the
same field:

```python
"resolution_state": (
    citation_resolution_state if isinstance(citation_resolution_state, str) else "NOT_FOUND"
),
```

so a citation dict missing `resolution_state` entirely would display as `"NOT_FOUND"` in the
envelope's own `citations` array while contributing **no** `PORT_*_CITATION_UNRESOLVED` reason and
**not** blocking `read_state`. This is a fail-*open* pattern in a codebase whose stated discipline
(D-05, D7-18) is fail-closed: an allowlist of *known* bad states, rather than a denylist of the one
*known* good state (`"RESOLVED"`), is the same class of gap CR-03 identified in the sibling Phase 2
provider's verb handling (bounding by name, not by property).

Not reachable through the shipped `StreamObjectSnapshotProvider` today — `resolve_object` always
returns one of the four schema-enumerated states — so this is latent, not active. It is exactly the
kind of latent gap this phase's own doctrine says to name rather than assume away, because the two
independent normalizations (classification vs. display) are free to drift the next time either is
edited without the other.

**Fix:** Invert the check to a denylist of the one good state, e.g.:

```python
if citation_resolution_state != "RESOLVED":
    classification_code = _CITATION_CODE_BY_RESOLUTION_STATE.get(
        citation_resolution_state, PORT_RB_CITATION_UNRESOLVED  # or a new UNKNOWN_STATE code
    )
    _record(codes, detail_by_code, classification_code, ...)
```

so an unrecognized or absent state fails closed rather than passing silently.

### WR-02: The Ruby cited-hash comparison is exact string equality, with no hex-case normalization

**File:** `src/hayes_verify/stream_adapter_ruby.py:401-410`

**Issue:**

```python
hash_verified: bool | None = None
if stated_value is not None and computed_value is not None:
    hash_verified = stated_value == computed_value
```

`computed_value` always comes from `hashlib.sha256(...).hexdigest()` (lowercase). `stated_value` is
whatever the record's own JSON states for `published_closure.raw_git_blob_sha256` — a plain string
compared with no case-folding. If the source record ever states its own hash in uppercase (or mixed
case) hex, a byte-for-byte-correct citation would be misclassified as
`PORT_RB_CITED_HASH_MISMATCH` and the whole envelope would go `BLOCKED`, even though D7-12's actual
question ("does the citation resolve to the bytes the record says?") is answered "yes." Today's real
record happens to use lowercase (confirmed by the live-data test), so this is not observed, but the
comparison's correctness depends on an assumption about hex casing that the code never states or
enforces.

**Fix:** Normalize both sides before comparing, e.g. `stated_value.lower() == computed_value.lower()`
guarded by an `isinstance(stated_value, str)` check (a non-string stated value should still compare
unequal, not raise).

### WR-03: The manifest's per-citation `object_type` field is never read or cross-checked by the runtime provider/adapters

**File:** `src/hayes_verify/stream_git_object_provider.py:539-564`, `schemas/stream_manifest.json`

**Issue:** `schemas/stream_manifest.json` pins an `object_type` value for every citation (e.g.
`"object_type": "commit"`). `StreamObjectSnapshotProvider.__call__` reads each citation dict only
for `recorded_form`, `cited_by_field`, and `stated_sha256_field` — the manifest's own
`object_type` value is never consulted:

```python
for citation in self._citations:
    recorded_form = citation["recorded_form"]
    citation_resolution = resolve_object(recorded_form, repository_root=self._repository_root)
    stated_sha256_field = citation.get("stated_sha256_field")
    ...
```

The `object_type` that ends up in the envelope is whatever `resolve_object` derives live from
`cat-file -t`, which is correct and is not itself a bug — but it means the manifest's pinned
`object_type` is dead data from the composition root's point of view: nothing in
`read_all_streams()` ever asserts the live-resolved type still matches what was pinned. The only
place that comparison happens is a parametrized pytest fixture
(`tests/test_stream_git_object_provider.py::test_every_manifest_citation_resolves_with_the_recorded_object_type`),
which is a genuine, real check — but it runs only when the test suite runs, not when the reader is
actually invoked (e.g. by a future Phase 8/9 consumer calling `read_all_streams()` directly). A
citation whose underlying object type changed (e.g. a rewritten history where the abbreviated OID
now disambiguates to a same-length object of a different type) would not be caught by the reader
itself, only by re-running the suite.

**Fix:** Either cross-check the manifest's pinned `object_type` against the live-resolved
`object_type` inside the provider (and surface a divergence as its own governed condition), or
remove the field from the manifest schema/data if it is deliberately advisory-only, so the data
shape does not imply a check that is not actually performed at read time.

## Info

### IN-01: `resolve_object`'s follow-up `cat-file -t` call is not atomic with the disambiguation that classified the object `RESOLVED`

**File:** `src/hayes_verify/stream_git_object_provider.py:291-295`

**Issue:**

```python
object_name = lines[0]
type_rc, type_out, _type_err = _run_git("cat-file", "-t", object_name, repository_root=repository_root)
object_type = type_out.decode("utf-8", errors="replace").strip() if type_rc == 0 else ""
```

If the second subprocess call (`cat-file -t`) fails for any reason after the first
(`rev-parse --disambiguate`) already succeeded, `resolution_state` stays `"RESOLVED"` and
`object_type` silently becomes `""`. Downstream, the Ruby adapter's hash-verification gate depends
on `object_type == "blob"` to attempt a hash computation (in the provider's own citation-building
loop in `stream_git_object_provider.py:547-555`), so a citation that resolved but whose type lookup
failed would silently skip hash verification rather than surfacing any condition. This is
extremely unlikely in practice — the two calls target the identical, already-resolved object name —
but the two calls are not guarded as a unit, and nothing forces them to agree.

**Fix:** Treat a `type_rc != 0` following a successful disambiguation as its own governed condition
(e.g. `provider_error` on the resolution dict) rather than silently downgrading `object_type` to an
empty string while keeping `resolution_state` at `"RESOLVED"`.

### IN-02: Pinned commit/artifact-path/citation data is triplicated (manifest + three adapter modules) with only test-time consistency checks

**Files:** `schemas/stream_manifest.json`, `src/hayes_verify/stream_adapter_aa4.py:56-63`,
`src/hayes_verify/stream_adapter_ruby.py:68-91`, `src/hayes_verify/stream_adapter_cpp3.py:80-134`

**Issue:** This is a deliberate, documented consequence of the purity constraint (D7-09: adapters
must not read files), and each adapter's own docstring names the tradeoff explicitly. Noting it here
only because it is a real maintenance risk, not because it is an oversight: the pinned commit,
artifact paths, and citation list exist in four independent places (the manifest plus each of the
three adapters' own module-level constants), and the only thing keeping them in sync is a per-module
test (`test_module_constants_match_the_manifest_pinned_values`). An edit to the manifest that is not
mirrored into the corresponding adapter constant — or vice versa — is caught only the next time the
suite runs, never at import time or at read time. Given the project's general philosophy that
"prose asserting a control reads exactly like a control," this is a case where the actual control
(the cross-check test) does exist and does work — but it is worth flagging that its absence would
be very easy to miss, since nothing about the adapter's own behavior would look wrong until the
citations under test diverge from the manifest.

**Fix:** No change required if the test coverage is considered sufficient (it is currently
exercised and passing for all three adapters). If a future phase widens this surface, consider
whether a single generated-and-golden-compared source (mirroring the `aa4_suite_structural_map.py`
precedent this phase's own canonical references cite) would reduce the four-way duplication.

---

_Reviewed: 2026-09-01_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
