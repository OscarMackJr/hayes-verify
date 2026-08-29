---
phase: 03-real-evidence-acquisition
reviewed: 2026-08-29T00:00:00Z
depth: standard
files_reviewed: 13
files_reviewed_list:
  - src/hayes_verify/aa4_real_evidence.py
  - src/hayes_verify/aa4_fixture_evidence_provider.py
  - src/hayes_verify/aa4_evidence_contract.py
  - schemas/aa4_governed_result.schema.json
  - schemas/aa4_one_run_authorization.schema.json
  - schemas/aa4_one_run_authorization.json
  - tests/test_aa4_real_evidence.py
  - tests/test_aa4_real_evidence_purity.py
  - tests/test_aa4_real_evidence_checkpoint_record.py
  - tests/test_aa4_evidence_contract.py
  - tests/test_aa4_fixture_evidence_provider.py
  - tests/test_aa4_one_run_authorization_artifact.py
  - tests/test_aa4_governed_result_schema.py
findings:
  critical: 3
  warning: 3
  info: 1
  total: 7
status: issues_found
---

# Phase 3: Code Review Report

**Reviewed:** 2026-08-29T00:00:00Z
**Depth:** standard
**Files Reviewed:** 13
**Status:** issues_found

## Summary

All 104 existing tests for this phase pass unmodified (`pytest tests/test_aa4_real_evidence.py
tests/test_aa4_real_evidence_purity.py tests/test_aa4_real_evidence_checkpoint_record.py
tests/test_aa4_evidence_contract.py tests/test_aa4_fixture_evidence_provider.py
tests/test_aa4_one_run_authorization_artifact.py tests/test_aa4_governed_result_schema.py`).
That green run is not evidence of correctness for the same reason the phase's own history says it
isn't: the suite proves every path it was written to exercise, and this review found three
concrete inputs, none of them exercised by the suite, that flip `acquire_governed_evidence`'s
governed decision the wrong way — from `BLOCKED` to `READY_STATIC`, or from a real evidence-read
failure to five silent `PASS` verdicts. Each was reproduced by direct execution against the
checked-out module (`./.venv/Scripts/python.exe`, this worktree), not inferred from reading code.

The purity/import-closure claims hold (`test_real_evidence_import_closure_is_allowlisted`,
`test_real_evidence_does_not_import_its_providers`, and the module's own zero-argument seam
contract were all re-verified). The D-11 `.strip()` discipline on `granted_to` is implemented
correctly and is not the defect this review found — the defect class recurred one layer down,
in provider-contract fields the pure module either never reads (`read_error`) or reads with a
weaker check than the one already proven correct elsewhere in the same file (`granted_to`'s
`.strip()` vs. `repository_path_or_url`'s bare key-presence test).

## Critical Issues

### CR-01: A fixture-read failure is silently reported as a clean `READY_STATIC` pass

**File:** `src/hayes_verify/aa4_real_evidence.py:396-411` (`_call_fixture_evidence_provider`) and
`src/hayes_verify/aa4_real_evidence.py:684-704` (the call site in `acquire_governed_evidence`)

**Issue:** The `FixtureEvidenceProvider` Protocol's documented contract
(`aa4_real_evidence.py:327-336`) includes a fourth key, `read_error: str | None`, which
`aa4_fixture_evidence_provider.FixtureEvidenceSource.__call__` (`aa4_fixture_evidence_provider.py:306-346`)
sets to the exception's type name and resets `records`/`record_validation_errors` to `[]` whenever
any fixture file in the directory fails to parse (line 330: `read_error = type(exc).__name__`).
`_call_fixture_evidence_provider` never reads this key — it only classifies "the provider raised"
or "the provider returned a non-dict" as a failure. A dict result with `read_error` set is treated
as a **successful** call, and the caller in `acquire_governed_evidence` (lines 684-692) only
inspects `fixture_result.get("records")` and `.get("record_validation_errors")`, both correctly
empty. With zero records, `_check_provenance_stamp`, `_check_contract_conformance`,
`_check_evidence_source`, and `_check_promotion_boundary` all vacuously pass (empty loops), and the
envelope reports `state: "READY_STATIC"` with all five checks `PASS` and `reasons: []` — no
indication anywhere that evidence acquisition failed.

Reproduced directly: with a valid, in-window authorization and an `evidence_provider` seam
returning exactly the shape the real `FixtureEvidenceSource` returns on a parse failure —
`{"fixture_directory": "...", "records": [], "record_validation_errors": [], "read_error":
"JSONDecodeError"}` — `acquire_governed_evidence` returns:
```json
{"state": "READY_STATIC", "reasons": [], "primary_reason": null,
 "checks": [{"check": "authorization", "verdict": "PASS", ...},
            {"check": "provenance_stamp", "verdict": "PASS", ...},
            {"check": "contract_conformance", "verdict": "PASS", ...},
            {"check": "evidence_source", "verdict": "PASS", ...},
            {"check": "promotion_boundary", "verdict": "PASS", ...}]}
```
This is exactly the "missing evidence must ALWAYS produce a governed stop — never an inferred
PASS" invariant `CLAUDE.md`/the phase's own governing claim exists to enforce, and it is violated
by an input the real, shipped provider actually produces (any one corrupted or malformed
`evidence_*.json` fixture file triggers it). No test in `tests/test_aa4_real_evidence.py` or
`tests/test_aa4_fixture_evidence_provider.py` feeds a `read_error`-bearing result through
`acquire_governed_evidence`; `test_malformed_fixture_is_classified_not_raised`
(`tests/test_aa4_fixture_evidence_provider.py:229-247`) only asserts the provider's own return
value, never the pure module's reaction to it.

**Fix:**
```python
def _call_fixture_evidence_provider(
    provider: FixtureEvidenceProvider,
) -> tuple[dict, str | None]:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001
        return (
            {"provider_exception_type": type(exc).__name__},
            EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE,
        )
    if not isinstance(result, dict):
        return (
            {"provider_result_type": type(result).__name__},
            EVIDENCE_FIXTURE_RESULT_MALFORMED,
        )
    read_error = result.get("read_error")
    if isinstance(read_error, str) and read_error.strip():
        return {"read_error": read_error}, EVIDENCE_FIXTURE_RESULT_MALFORMED
    return result, None
```
(and add a dedicated behavioural test that constructs an evidence-provider seam returning a
`read_error`-bearing dict and asserts `state == "BLOCKED"`.)

---

### CR-02: Character-shape-only timestamp validation lets a semantically invalid window boundary or clock value pass as valid, flipping an expired/malformed authorization to `READY_STATIC`

**File:** `src/hayes_verify/aa4_real_evidence.py:237-264` (`_is_canonical_utc_instant`,
`_is_zulu_utc_instant`) called from `normalize_utc_instant` (`:276-287`)

**Issue:** The pure module restates timestamp validation as a character predicate because its
import closure forbids `datetime` (documented, `:208-210`). That predicate checks length, the
positions of `-`, `T`, `:`, the suffix, and that every date/time character is a digit — it never
checks that the digits form a real calendar date or time (month `01`-`12`, day valid for the
month, hour `00`-`23`, etc.). `aa4_fixture_evidence_provider.normalize_utc_instant`
(`aa4_fixture_evidence_provider.py:178-203`), by contrast, feeds the same candidate through
`datetime.strptime(candidate, "%Y-%m-%dT%H:%M:%S%z")`, which does reject out-of-range fields. The
two normalizers therefore diverge for any 20/25-character, correctly-punctuated string whose
digits are out of calendar range — exactly the case `tests/test_aa4_real_evidence.py:556-574`
(`test_pure_and_provider_normalizers_agree`) exists to pin, but its parametrize list contains no
such value (only well-formed instants, empty/whitespace, `"NOT-A-DATE"`, a sub-second form, and a
non-UTC offset — none of which are shape-valid-but-calendar-invalid), so the pin is vacuous
against this exact divergence.

Reproduced directly:
```
>>> module.normalize_utc_instant("9999-99-99T99:99:99+00:00")
'9999-99-99T99:99:99+00:00'          # accepted as a valid instant
>>> provider.normalize_utc_instant("9999-99-99T99:99:99+00:00")
None                                  # correctly rejected
```
Feeding an authorization record with `status: "active"`, a valid `granted_to`, a plausible
`window_start_utc`, and `window_end_utc: "9999-99-99T99:99:99+00:00"` through
`acquire_governed_evidence`, with a clock value inside the apparent window, returns
`state: "READY_STATIC"` and `checks: [{"check": "authorization", "verdict": "PASS", ...}, ...]` —
no `EVIDENCE_AUTHORIZATION_MALFORMED` code at all, even though the window boundary is not a real
instant and expiry could not actually be evaluated. This is the same invariant CR-01 violates: a
malformed authorization must always produce a governed stop, and here it produces the inferred
`READY_STATIC` that invariant forbids.

**Fix:** Either extend `_is_canonical_utc_instant`/`_is_zulu_utc_instant` with range checks on each
digit group (month `01`-`12`, day bounded by month, hour `00`-`23`, minute/second `00`-`59`), or
accept the character-only approximation but close the vacuity in
`test_pure_and_provider_normalizers_agree` by adding a parametrized case such as
`"9999-99-99T99:99:99+00:00"` and `"2026-13-40T25:99:99+00:00"`, so a future change to either
normalizer that reintroduces (or fails to fix) the divergence fails the pin loudly instead of
silently.

---

### CR-03: The checkpoint-ruling gate can be satisfied by an empty verbatim response

**File:** `tests/test_aa4_real_evidence_checkpoint_record.py:72-104`
(`_has_nonempty_line_after`, `_summary_state`)

**Issue:** `_summary_state` classifies a SUMMARY as `"RULED"` when `VERBATIM_MARKER` is present and
`_has_nonempty_line_after(section, VERBATIM_MARKER)` is `True`. `_ruling_section` returns
everything in the file from `RULING_HEADING` onward — not just the paragraph following the
checkpoint heading — and `_has_nonempty_line_after` checks whether *any* non-blank line exists
anywhere in that remainder, not whether non-blank content immediately follows the marker itself.
Any SUMMARY that has further sections after the checkpoint block (a `## Verification` section, a
closing note, anything) will satisfy this check even if the developer's verbatim response between
the marker and the next heading is completely empty. This is exactly the failure mode this file's
own module docstring says it exists to police: "an approval asserted in agent-authored prose, with
no structure distinguishing a recorded response from an invented one" — except here the danger is
an *absent* response read as a present one, because the check never scopes to the marker's own
paragraph.

Reproduced directly against the module's own classifier:
```python
text = f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\n\n## Verification\nAll tests pass.\n"
_summary_state(text)  # -> "RULED"
```
No developer text follows `VERBATIM_MARKER` at all — the "non-empty line" found is
`"All tests pass."`, which belongs to an unrelated later section. This is precisely the D3-29
gate's job and precisely the shape of the T-1-07 defect `CLAUDE.md` was written after (an
unattended/absent ruling recorded as if it had been given). None of the six non-vacuity controls
already in this file (`RULED`, `NOT PERFORMED`, `PARTIAL`, and three `DEFECT` shapes) exercise
"marker present, immediately empty, later unrelated content present" — the exact shape every real
multi-section SUMMARY has.

**Fix:** Scope `_has_nonempty_line_after` to the marker's own paragraph — stop at the next
Markdown heading (a line starting with `#`) or a configured maximum line count, rather than
scanning to end-of-file:
```python
def _has_nonempty_line_after(section: str, marker: str) -> bool:
    remainder = section[section.index(marker) + len(marker):]
    for line in remainder.splitlines():
        if line.startswith("#"):
            break
        if line.strip():
            return True
    return False
```
and add a seventh non-vacuity control asserting the "marker immediately followed by a blank line
and then a later heading" text classifies as `DEFECT`, not `RULED`.

## Warnings

### WR-01: `CommittedAuthorizationSource` raises an uncaught `ValueError` instead of a classified "absent" result for a path outside the repository root

**File:** `src/hayes_verify/aa4_fixture_evidence_provider.py:214-245` (`_read_authorization_contract`)

**Issue:** `_read_authorization_contract` computes `relative = _repository_relative(artifact_path)`
(line 223) before checking `artifact_path.exists()`, and outside the function's own
`try`/`except` (lines 231-239). `_repository_relative` calls `.relative_to(REPOSITORY_ROOT)`
(`:93-95`), which raises `ValueError` for any path outside the repository tree.
`CommittedAuthorizationSource` (unlike `FixtureAuthorizationSource`) does not apply
`_require_in_fixture_dir` to its constructor argument, so nothing prevents an out-of-repo path
from reaching this function. The class's own docstring claims: "A missing file and a
present-but-unparsable file are distinguishable by key combination, never by exception... following
`aa4_git_object_provider.py:254-261`" — which this input contradicts directly: the file is missing,
but the function raises rather than returning `authorization_present: False`.

Reproduced directly:
```
>>> CommittedAuthorizationSource(Path(tempfile.gettempdir()) / "does_not_exist.json")()
ValueError: 'C:\\Users\\...\\Temp\\does_not_exist_outside_repo.json' is not in the subpath of
'C:\\temp\\standars\\hayes-verify'
```
Because `aa4_real_evidence._call_authorization_provider` wraps this in a broad `except Exception`,
the pure module does not crash — but it reports `EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE`
(the code documented for "the provider itself is broken") rather than `EVIDENCE_AUTHORIZATION_ABSENT`
(the code documented for "nothing is presented to evaluate"), which is exactly the
"distinct could-not-verify causes must never be collapsed" defect class this phase's own D3-10
principle is written to prevent. This is currently masked in the test suite only because
`pyproject.toml`'s `addopts = "--basetemp=.pytest-temp"` happens to place pytest's `tmp_path`
fixture inside the repository tree (`tests/test_aa4_fixture_evidence_provider.py:214-227` passes
today only for that reason).

**Fix:** Guard the `relative` computation, e.g.:
```python
try:
    relative = _repository_relative(artifact_path)
except ValueError:
    relative = str(artifact_path)
```
or move the entire body of `_read_authorization_contract` inside one `try`/`except` boundary so an
out-of-repo path degrades to the same classified shape rather than an uncaught exception.

---

### WR-02: A whitespace-only `repository_path_or_url` passes both the provenance-stamp check and contract conformance

**File:** `src/hayes_verify/aa4_real_evidence.py:573-577` (`_check_provenance_stamp`)

**Issue:**
```python
has_stamp = isinstance(provenance, dict) and "repository_path_or_url" in provenance
```
tests key *presence* only, not `.strip()`-cleaned non-emptiness — inconsistent with the
`.strip()` discipline this same file correctly applies to `granted_to`
(`:554-560`, explicitly citing CR-01/T-3-31). The contracts schema's own constraint
(`contracts/schemas/wave2d_provenance_envelope.schema.json:22-25`,
`"repository_path_or_url": {"type": "string", "minLength": 1}`) does not close this gap either —
a single space satisfies `minLength: 1`.

Reproduced directly: an evidence record with `provenance["repository_path_or_url"] = "   "`
(three spaces) passes `aa4_evidence_contract.evidence_record_errors(record) == []` and, run
through `acquire_governed_evidence` with an otherwise-valid authorization, yields
`state: "READY_STATIC"` with `provenance_stamp` and `contract_conformance` both `PASS` — no
indication that the provenance stamp carries no usable value.

**Fix:**
```python
value = provenance.get("repository_path_or_url") if isinstance(provenance, dict) else None
has_stamp = isinstance(value, str) and value.strip() != ""
```

---

### WR-03: `GovernedProvenanceProvider` failures collapse three distinct causes into one reason code, unlike the module's other three seams

**File:** `src/hayes_verify/aa4_real_evidence.py:414-423` (`_call_governed_provenance_provider`)
and `:633-643` (`_normalize_provenance`)

**Issue:** For the authorization, clock, and fixture-evidence seams, this module explicitly
distinguishes "the provider raised" from "the provider returned the wrong shape" with two
different reason codes, and documents why (`:378-383`: "a broken clock and an unreadable clock
value are different could-not-verify causes and must never be collapsed (D3-10)"). The governed
provenance seam does not follow the same discipline: `_call_governed_provenance_provider` reports
`EVIDENCE_PROVENANCE_MALFORMED` both when the provider raises and when it returns a non-dict, and
`_normalize_provenance` reports the same single code again when the provider returns a dict with a
badly-typed field. All three distinct failure shapes ("crashed," "returned garbage," "returned a
plausible dict with a bad field") are indistinguishable in the resulting envelope. This does not
change the governed outcome (all three still block), but it is a direct inconsistency with the
module's own stated D3-10 principle applied everywhere else in the same file, and it removes a
diagnostic distinction a downstream reader would otherwise have for every other seam.

**Fix:** Introduce a companion `EVIDENCE_PROVENANCE_PROVIDER_UNAVAILABLE` code for the "raised or
returned non-dict" case in `_call_governed_provenance_provider`, reserving
`EVIDENCE_PROVENANCE_MALFORMED` for a dict result with a badly-typed field (as
`_normalize_provenance` already reports it), mirroring the authorization/clock/fixture pattern; or
explicitly document in the module docstring why provenance is the one seam exempted from D3-10.

## Info

### IN-01: The local-fixture source-prefix check accepts an empty path after the prefix

**File:** `src/hayes_verify/aa4_real_evidence.py:604-609` (`_check_evidence_source`)

**Issue:** `source.startswith(_FIXTURE_SOURCE_PREFIX)` accepts a bare `"fixture:"` string (nothing
after the prefix) as a valid local-fixture source; no check that the remainder is non-empty. Low
practical impact — the real `FixtureEvidenceSource` always appends a real relative path — but it
is a narrower version of WR-02's pattern applied to a different field, and worth closing for the
same reason.

**Fix:**
```python
remainder = source[len(_FIXTURE_SOURCE_PREFIX):] if isinstance(source, str) else ""
valid = isinstance(source, str) and source.startswith(_FIXTURE_SOURCE_PREFIX) and remainder.strip() != ""
```

---

_Reviewed: 2026-08-29T00:00:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
