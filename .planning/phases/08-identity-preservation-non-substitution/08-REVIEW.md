---
phase: 08-identity-preservation-non-substitution
reviewed: 2026-09-02T00:00:00Z
depth: standard
files_reviewed: 16
files_reviewed_list:
  - schemas/stream_manifest.json
  - schemas/stream_portfolio_envelope.schema.json
  - src/hayes_verify/stream_adapter_aa4.py
  - src/hayes_verify/stream_adapter_cpp3.py
  - src/hayes_verify/stream_adapter_ruby.py
  - src/hayes_verify/stream_identity_authority.py
  - src/hayes_verify/stream_portfolio_reader.py
  - tests/test_stream_adapter_aa4.py
  - tests/test_stream_adapter_cpp3.py
  - tests/test_stream_adapter_ruby.py
  - tests/test_stream_adapters_purity.py
  - tests/test_stream_identity_authority.py
  - tests/test_stream_mutation_proof.py
  - tests/test_stream_phase_governance.py
  - tests/test_stream_portfolio_envelope_schema.py
  - tests/test_stream_portfolio_reader.py
findings:
  critical: 4
  warning: 10
  info: 4
  total: 18
status: issues_found
---

# Phase 8: Code Review Report

**Reviewed:** 2026-09-02
**Depth:** standard
**Files Reviewed:** 16
**Status:** issues_found

## Summary

This phase is unusually well-instrumented. The non-vacuity discipline is real and mostly load-bearing:
`_independent_walk` has its own three-case control before it is trusted; the identity comparison loops
carry exact `compared == N` counters rather than `> 0`; `_collapse_offenders` and `_ArithmeticVisitor`
are each driven against synthetic offenders before being pointed at real source; `_ARITHMETIC_EXEMPTIONS`
and `_PHASE_SANCTIONED_IMPORTS` are set-**equality** comparisons, not containment; the CR-01 repair in
`stream_adapter_cpp3.py:547-549` is genuine and both directions of the divergence now fire (verified by
reading and by the two paired tests). The purity gate's rejection control (`test_the_purity_gate_rejects_the_reader`)
is a real impure module, not a synthetic one.

That said, the adversarial pass found four defects that ship incorrect behaviour, and they cluster in
exactly the place the phase's own stated core value lives: **a missing identity or a missing evidence
binding must produce a governed stop, never an inferred pass.**

The Ruby adapter has two measured fail-open arms with no reason code behind them. `stream_identity_authority`
documents a never-raise (D-05 classify) contract that is demonstrably false. And the envelope schema —
the phase's named *structural* mitigation, and the artifact whose description asserts `identity` is "a
per-stream map of the five identity kinds" — does not enforce that the five kinds are present or distinct.
All four were confirmed empirically against the shipped code using `./.venv/Scripts/python.exe`.

Every measurement below was performed read-only. No source file was modified. `ruff check --no-fix` over
the 16 in-scope files only: clean.

**Method note.** Findings are ordered by how directly they defeat the phase's own goal, not by how easy
they are to fix. CR-01 through CR-04 each have a reproduced observation attached, not an argument.

## Critical Issues

### CR-01: The Ruby adapter fails open when the record stops stating the hash it pins as verifiable

**File:** `src/hayes_verify/stream_adapter_ruby.py:458-476`

**Issue:** `schemas/stream_manifest.json:70` pins `stated_sha256_field: "published_closure.raw_git_blob_sha256"`
for the blob citation — a declaration that *this citation is hash-bearing and must be verified*. The adapter
walks that field out of the parsed record at build time (line 461) and, when the walk fails, silently leaves
`stated_value = None`. Line 468 then makes hash verification conditional on `stated_value is not None`, so
the entire REF-01 hash-integrity path evaporates with no reason code, no `read_state` change, and no
distinguishable signal in the envelope.

`published_closure.raw_git_blob_sha256` is **not** in `RECORDED_STATE_SOURCES` (lines 199-203: only
`certification_id`, `status`, `result`), so `PORT_RB_RECORDED_STATE_FIELD_ABSENT` does not cover it either.

Measured against the shipped adapter:

```
A. stated-hash field removed -> RESOLVED None | stated: None computed: cfcf... verified: None
A validates against schema: True
```

The resulting envelope is indistinguishable from the commit citation, which legitimately states no hash
(`hash_verified: None`, `stated_sha256: None`). This is precisely the conflation the phase exists to
prevent — a *declared-then-vanished* claim rendered identical to a *never-declared* one — applied to
hashes instead of identities. The same arm fires when `computed_sha256` is empty on a `RESOLVED`
citation (case D below), because line 465's `or None` coerces `""` to `None`:

```
D. computed_sha256 empty -> RESOLVED None | verified: None
```

The module docstring (lines 24-31) states the governing principle and asserts an enforcing test:
*"A citation resolving to different bytes than the record claims is worse than one that fails to
resolve at all, so a mismatch sets read_state BLOCKED ... the observed-red proof of this is
`test_a_cited_hash_mismatch_blocks_rather_than_reports`."* That test exists and does fire — for a
*mismatch*. The third case, a hash claim that disappeared, is unhandled and unnamed.

**Fix:** Give the vanished-claim case its own code and fail closed. The precedence tuple already has a
natural slot beside `PORT_RB_CITED_HASH_MISMATCH`:

```python
PORT_RB_CITED_HASH_UNVERIFIABLE: Final[str] = "PORT_RB_CITED_HASH_UNVERIFIABLE"
# ... in PRIMARY_REASON_PRECEDENCE, after PORT_RB_CITATION_AMBIGUOUS ...

stated_field_path = citation.get("stated_sha256")
if isinstance(stated_field_path, str):
    # The manifest pins this citation as hash-bearing: an unwalkable or absent stated hash
    # is a governed stop, never a silent downgrade to "no claim made".
    value, present = _walk_dotted_field(primary_record, stated_field_path) \
        if isinstance(primary_record, dict) else (None, False)
    if not present or value is None:
        _record(codes, detail_by_code, PORT_RB_CITED_HASH_UNVERIFIABLE,
                cited_by_field=citation.get("cited_by_field"),
                stated_sha256_field=stated_field_path)
    else:
        stated_value = value
        if computed_value is None:
            _record(codes, detail_by_code, PORT_RB_CITED_HASH_UNVERIFIABLE, ...)
```

Per CLAUDE.md's rule, the new code needs its own driving test in the same change — `test_stream_phase_governance.py::test_every_declared_port_reason_code_is_driven_by_a_positive_assertion`
will fail it otherwise, and `len(declared) == 26` at line 355 must be updated to 27 deliberately.

---

### CR-02: The Ruby adapter has no citation-set completeness gate; dropped citations read RESOLVED

**File:** `src/hayes_verify/stream_adapter_ruby.py:436-443, 490-493`

**Issue:** The Ruby adapter iterates whatever citations the seam hands it and classifies each one. It never
compares that set against anything. Two consequences, both measured:

```
B. all citations dropped -> RESOLVED None | citations: 0
C. non-dict citation entry -> RESOLVED None | citations: 1
```

A provider or manifest that loses both of RB6G18's declared citations produces a fully `RESOLVED`, fully
schema-valid Ruby envelope carrying zero citations. Case C is the narrower one: line 442-443's
`if not isinstance(citation, dict): continue` silently discards a malformed entry with no reason code —
directly under the comment at line 434-435 which reads *"never drop an unresolvable citation from the
array (REF-01)"*.

This is the same defect class as CR-01 in `07-VERIFICATION.md`, and the CPP3 adapter is the proof that
the project already knows it: `stream_adapter_cpp3.py:538-557` derives the record's own declared evidence
set and raises `PORT_CPP3_CITATION_SET_DIVERGED` on a difference **in either direction**, with two paired
tests. Ruby's `CITATIONS` constant (lines 78-91) is the equivalent pinned set — and it is referenced
**nowhere** in `build_ruby_stream_envelope`. It exists only for tests to construct providers with.

The one place this is currently caught is `test_the_ruby_envelope_reads_resolved...` / `test_both_declared_citations_resolve_with_their_recorded_types`,
which assert `len(citations) == 2` against the *real* provider. That is a test observation, not an adapter
gate: no path through `build_ruby_stream_envelope` refuses a shortened citation set. Ruby's `evidence`
identity binding *is* `published_closure.blob_oid` (line 223) — the very object whose citation can silently
disappear.

**Fix:** Mirror the CPP3 mechanism. Ruby's record declares its citations at `published_closure.commit`
and `published_closure.blob_oid`, so the declared set is derivable from the parsed record exactly as
CPP3's is:

```python
PORT_RB_CITATION_SET_DIVERGED: Final[str] = "PORT_RB_CITATION_SET_DIVERGED"
# ... appended to PRIMARY_REASON_PRECEDENCE and _MESSAGES ...

# after the citation loop, guarded on the record having parsed:
if isinstance(primary_record, dict):
    declared_fields = {
        field for field in ("published_closure.commit", "published_closure.blob_oid")
        if _walk_dotted_field(primary_record, field)[1]
    }
    if declared_fields != pinned_fields:   # pinned_fields accumulated in the loop, as cpp3 does
        _record(codes, detail_by_code, PORT_RB_CITATION_SET_DIVERGED,
                declared_only=sorted(declared_fields - pinned_fields),
                manifest_only=sorted(pinned_fields - declared_fields))
```

At minimum, the non-dict `continue` at line 442-443 must record a code rather than dropping the entry,
so the comment above it becomes true.

---

### CR-03: `stream_identity_authority` raises on malformed input while documenting that it never does

**File:** `src/hayes_verify/stream_identity_authority.py:23-25, 105, 147-148, 157`

**Issue:** The module docstring states, unconditionally:

> *"Neither `derive_authority_stream` nor `evaluate_claim` ever raises for a malformed or contaminating
> input; each returns a typed, inspectable result instead."*

and `evaluate_claim`'s own docstring repeats it: *"Never raises (D-05's classify branch): a claim is
untrusted input about data, not a capability-boundary defect."*

Both claims are false. `derive_authority_stream` calls `envelope.get(...)` at line 105 with no type guard,
so any non-dict envelope propagates an `AttributeError` straight out of `evaluate_claim`:

```
1.  non-dict envelope RAISED: AttributeError 'NoneType' object has no attribute 'get'
1b. str envelope   RAISED: AttributeError 'str' object has no attribute 'get'
```

Every *other* untrusted shape in this module is guarded — `reasons` entries (line 119), `cross_stream_assertions`
entries (line 175-176), `primary_reason` (line 123). The envelope itself is the one input that is not.
`tests/test_stream_identity_authority.py` drives eight envelope shapes, all of them dicts; no test drives
a non-dict. So the documented invariant has no enforcing check, which is exactly the pattern CLAUDE.md
§ "Threat models" records as the Phase 1 failure.

This matters beyond hygiene: the module's own opening docstring says this predicate exists so *"ROADMAP
criterion 3 has something Phase 9's certification gate can call rather than reimplement."* A certification
gate that receives an `AttributeError` instead of a `Verdict` has no refusal record to cite.

**Fix:** Guard the one unguarded input and add the driving test.

```python
def derive_authority_stream(envelope: dict) -> str | None:
    if not isinstance(envelope, dict):
        return None          # fail-closed (D8-11): an envelope that is not a mapping
                             # has no derivable authority and can never uphold a claim.
    signal_one = envelope.get("stream_id")
    ...

def evaluate_claim(claim: Claim) -> Verdict:
    ...
    derived_stream = derive_authority_stream(claim.sourced_envelope)
    if derived_stream is None:
        sourced = claim.sourced_envelope if isinstance(claim.sourced_envelope, dict) else {}
        return Verdict(
            upheld=False,
            reason=CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE,
            derived_authority_stream=None,
            detail={"stream_id": sourced.get("stream_id"), "module": sourced.get("module")},
        )
```

Add, in `tests/test_stream_identity_authority.py`, a parametrized test over `[None, "not-a-dict", 42, []]`
asserting `derive_authority_stream(x) is None` and that `evaluate_claim(Claim("k", True, "aa4", x))`
returns `CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE` rather than raising. Without that test the docstring's
claim remains prose asserting a control.

---

### CR-04: The envelope schema does not enforce that `identity` covers the five kinds

**File:** `schemas/stream_portfolio_envelope.schema.json:51-54, 92-102, 212-253`

**Issue:** The schema's own description says `identity` is *"a per-stream map of the five identity kinds
(target, authorization, reviewer, evidence, certification) to their DECLARED/DECLARED_NULL/NOT_DECLARED
presence (D8-02, D8-05)."* A map implies each key appears exactly once. The schema enforces only
`minItems: 5, maxItems: 5` on a `RESOLVED` envelope, plus an enum on `label`. It carries no `uniqueItems`,
no per-label `contains`, and no dependency between count and coverage.

Measured against the shipped schema:

```
1. five duplicate 'target' labels, zero certification: ACCEPTED (no error)
```

A `RESOLVED` envelope declaring `target` five times and never mentioning `certification` is valid. Under
IDENT-01/IDENT-02 that is a stream whose certification identity has been silently dropped and whose target
identity has been quintupled — the "MERGED"/"COLLAPSED" shape the phase spent plan 08-04 building
detectors for, admitted by the phase's own contract document.

The test that looks like the control for this is not one. `test_a_resolved_record_carrying_six_identity_entries_is_rejected`
(`tests/test_stream_portfolio_envelope_schema.py:254-258`) appends `copy.deepcopy(record["identity"][0])`
— it constructs a **duplicate-label** list and then proves only that `maxItems: 5` fires. Read quickly it
reads as a uniqueness control; it is a cardinality control. Nothing in the suite ever asserts the five
labels are distinct or complete.

The reader does not close this either: `_verify_envelope_provenance` (`stream_portfolio_reader.py:145-161`)
inspects `declared_by` and never looks at `label`.

**Fix:** Make the schema say what its description claims.

```json
"identity": {
  "type": "array",
  "items": { "$ref": "#/$defs/identity_entry" },
  "uniqueItems": false,
  "allOf": [
    { "contains": { "properties": { "label": { "const": "target"        } }, "required": ["label"] }, "minContains": 1, "maxContains": 1 },
    { "contains": { "properties": { "label": { "const": "authorization" } }, "required": ["label"] }, "minContains": 1, "maxContains": 1 },
    { "contains": { "properties": { "label": { "const": "reviewer"      } }, "required": ["label"] }, "minContains": 1, "maxContains": 1 },
    { "contains": { "properties": { "label": { "const": "evidence"      } }, "required": ["label"] }, "minContains": 1, "maxContains": 1 },
    { "contains": { "properties": { "label": { "const": "certification" } }, "required": ["label"] }, "minContains": 1, "maxContains": 1 }
  ]
}
```

Note the `maxContains: 1` arms must be scoped so they do not fire on the legitimately empty `identity`
list a `BLOCKED` envelope carries — put the `allOf` inside the existing `read_state == RESOLVED` branch
at lines 92-102 rather than on the property. Per CLAUDE.md, add the negative control that proves rejection
fires: a `RESOLVED` fixture with `identity[4]["label"] = "target"` must raise `ValidationError`.

## Warnings

### WR-01: `Claim.assertion_value` is read by no code path

**File:** `src/hayes_verify/stream_identity_authority.py:69-76, 174-191`

**Issue:** `Claim` splits the assertion into `assertion_key` and `assertion_value`, and the docstring says
this is *"so a claim can be constructed directly from a `cross_stream_assertions` entry without reassembly."*
`assertion_value` is then never referenced again anywhere in the module — check 3 matches on
`assertion.get("key") == claim.assertion_key` alone. Measured:

```
2. fabricated assertion_value, ruby authority -> upheld=True reason=None
```

A claim whose value bears no relation to anything in the sourced envelope is upheld. That may be
defensible under the module's "reference integrity, not result adjudication" framing — but a field carried
in the typed contract, named in the docstring, and never read creates the strong impression of a check
that does not exist, and the tests always pass the *matching* value (`assertion["value"]`), so nothing
would notice.

**Fix:** Either consult it (`and assertion.get("value") == claim.assertion_value` in check 3, adding a
`CLAIM_ASSERTION_VALUE_DIVERGES_FROM_ENVELOPE` refusal), or state explicitly in the `Claim` docstring that
`assertion_value` is carried for the caller's own record-keeping and is deliberately not consulted, and
add a test named for that fact so the deliberateness is executable rather than assumed.

### WR-02: Two checks in `read_all_streams` cannot fire, and their docstrings assert they protect something

**File:** `src/hayes_verify/stream_portfolio_reader.py:268-290`

**Issue:** Two of the three protections this function documents are structurally unreachable:

1. Lines 272-275: `envelopes` is built by `tuple(... for stream_id in STREAM_IDS)`, so `len(envelopes)`
   is `len(STREAM_IDS)` on every path that reaches the check. It can never be unequal. The docstring
   nevertheless leads with *"Raises `PortfolioStreamSetError` if the result does not have exactly three
   entries."*
2. Lines 283-289: `_verify_envelope_provenance` was already run against every one of these envelopes
   inside `read_stream` (line 255). The comment justifies the re-run as protecting against *"some other
   caller"* supplying already-verified envelopes — but `envelopes` is constructed locally two statements
   above and has no other provenance.

Neither is harmful, but per CLAUDE.md a check that cannot fire, documented as a control, is exactly the
shape the security audit had to go looking for. The genuinely live check is the distinct-module-names
assertion at lines 277-281, which the `_ADAPTERS` monkeypatch tests can reach.

**Fix:** Delete the length check and reword the docstring to describe the two checks that can fire, or
keep the re-run and rewrite the comment to say what it actually is (defence-in-depth against a future
refactor that stops routing through `read_stream`), not what it is not.

### WR-03: The "exactly `{__future__, typing}`" claim for the new pure module is enforced only as a subset

**File:** `src/hayes_verify/stream_identity_authority.py:11-13`; `tests/test_stream_adapters_purity.py:45-49, 96-117`

**Issue:** The module docstring claims its closure is *"exactly `{__future__, typing}`, provable by
`assert_pure` verbatim"* and names `test_stream_identity_authority_import_closure_is_allowlisted` as the
continuous form of that claim. `assert_pure` (`tests/test_aa4_launcher_purity.py`) asserts
`tops <= ALLOWED_IMPORTS` — a **subset** relation. The exact-set pin lives in
`test_each_adapter_closure_is_exactly_the_two_allowed_modules`, and that test iterates the `ADAPTERS`
tuple (lines 45-49), which was not extended when the new pure module was added.

The same test file already documents the distinction in its own docstring for that function:
*"`assert_pure` checks a subset relation (`tops <= ALLOWED_IMPORTS`); this pins the exact set."* The new
module gets the weaker half while its docstring cites the stronger claim.

The claim happens to hold today (the module imports exactly those two). That is the Phase 1 pattern
verbatim: the invariant holds, so nothing fails and nothing notices.

**Fix:** Add the module to the pinned set. Either extend `ADAPTERS` to a `PURE_MODULES` tuple including
`(SRC / "stream_identity_authority.py", "hayes_verify.stream_identity_authority")` — and rename the test
accordingly — or add a dedicated exact-set assertion:

```python
def test_stream_identity_authority_closure_is_exactly_the_two_allowed_modules():
    tops, dynamic = import_closure(SRC / "stream_identity_authority.py",
                                   "hayes_verify.stream_identity_authority")
    assert tops == frozenset({"__future__", "typing"}), sorted(tops)
    assert dynamic == []
```

### WR-04: The CPP3 approver PII sweep does not reach Phase 8's own planning documents

**File:** `tests/test_stream_phase_governance.py:172, 190-205, 227-244`

**Issue:** `_derive_approver_sweep_surface` unions the derived code/test surface with `*.md` under
`_PHASE_SEVEN_DOC_DIR = .planning/phases/07-stream-evidence-readers` and the two `schemas/stream_*` files.
Phase 8's directory contains 19 markdown documents and is not swept by this or any other gate (verified:
`_PHASE_SEVEN_DOC_DIR` is the only planning-directory reference in the file; the `aa4_*` suite sweeps do
not reach `stream_*` or Phase 8 by construction — that is the reason this file exists).

This matters more in Phase 8 than in Phase 7: Phase 8 is the plan that *newly binds*
`review_authorization.approver` as the `reviewer` identity (`stream_adapter_cpp3.py:267`,
`schemas/stream_manifest.json:169`), so Phase 8's RESEARCH/PLAN/SUMMARY documents are exactly the prose
most likely to restate the value while explaining the binding. `stream_adapter_cpp3.py`'s own docstring
(lines 58-64) names `test_no_phase_seven_file_carries_the_cpp3_approver_identifier` as the enforcing
check for *"a comment, a docstring, or a constant"* — accurate for source, silent for this phase's plans.

I measured the current state: the token occurs zero times across Phase 8's 19 markdown files and under
`docs/`. This is a coverage gap in a live gate, not an active disclosure.

**Fix:** Widen the swept surface to the phase directories this milestone's `stream_*` work spans, keeping
the existing derived-surface-plus-pinned-exception discipline:

```python
_STREAM_PHASE_DOC_DIRS = (
    REPO_ROOT / ".planning" / "phases" / "07-stream-evidence-readers",
    REPO_ROOT / ".planning" / "phases" / "08-identity-preservation-non-substitution",
)
```

and extend `test_the_approver_sweep_surface_is_not_vacuous` to pin one named Phase 8 document, so a
future phase directory that is added but not swept turns the non-vacuity guard red.

### WR-05: The "all-or-nothing identity implies BLOCKED" coupling holds by coincidence, not by construction

**File:** `src/hayes_verify/stream_adapter_aa4.py:343-348`; `stream_adapter_ruby.py:394-399`;
`stream_adapter_cpp3.py:446-451`

**Issue:** All three adapters carry the same comment: *"An unreadable artifact already forces
PORT_*_RECORD_ABSENT_AT_PINNED_COMMIT/PORT_*_RECORD_MALFORMED and therefore a BLOCKED read_state, where
the schema does not require five entries."* That argument is only true because every artifact named in
`IDENTITY_SOURCES` also happens to be named in `RECORDED_STATE_SOURCES`. Nothing enforces the containment.
Add one identity binding pointing at an artifact absent from `RECORDED_STATE_SOURCES` — entirely plausible
for a stream whose identity lives in a document it does not transcribe state from — and the `identity = []; break`
path produces a `RESOLVED` envelope with an empty identity list.

That envelope would be schema-invalid (the `RESOLVED ⇒ minItems: 5` arm at schema lines 92-102 catches it),
but neither `read_stream` nor `read_all_streams` validates against the schema, so the reader would return
it. And the converse gap is live today: a `BLOCKED` envelope carrying a *partial* identity list validates
cleanly —

```
5. BLOCKED with partial 2-entry identity: ACCEPTED (no error)
```

— so the "all-or-nothing" property has no enforcing check on either side.

**Fix:** Make the coupling executable. In each adapter's test file:

```python
def test_every_identity_source_artifact_is_also_a_recorded_state_source():
    """The all-or-nothing identity reset is only safe because an unreadable identity artifact
    already forces a recorded-state reason code. This is that dependency, made executable."""
    identity_artifacts = {ap for _label, ap, _fp in module.IDENTITY_SOURCES if ap is not None}
    recorded_artifacts = {ap for ap, _fp in module.RECORDED_STATE_SOURCES}
    assert identity_artifacts <= recorded_artifacts

def test_an_empty_identity_list_only_ever_accompanies_a_blocked_read_state():
    snapshot = _good_snapshot()
    snapshot["artifacts"][<identity-bearing path>]["parsed"] = None
    snapshot["artifacts"][<identity-bearing path>]["parse_error"] = "JSONDecodeError"
    envelope = module.build_..._stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["identity"] == []
    assert envelope["read_state"] == "BLOCKED"
```

### WR-06: `declared_by`/`field_path` co-nullity is enforced in one direction only, at both layers

**File:** `src/hayes_verify/stream_portfolio_reader.py:145-161`; `schemas/stream_portfolio_envelope.schema.json:227-252`

**Issue:** Three half-null shapes exist; coverage is uneven.

| Shape | Schema | Reader |
|---|---|---|
| `NOT_DECLARED` with non-null `declared_by` | rejects (measured) | not checked |
| `NOT_DECLARED` with non-null `field_path` | rejects (measured) | not checked |
| `DECLARED` with `declared_by=None`, `field_path` set | **accepts** (measured) | rejects (co-nullity leg) |
| `DECLARED` with `declared_by` set, `field_path=None` | **accepts** | **accepts** |

The last row passes both layers. The reader's check is deliberately one-directional (line 148: `if declared_by is None:`),
and it never compares `presence` against the two path fields at all — so an entry claiming
`presence: "NOT_DECLARED"` while carrying a valid own-stream `declared_by` (T-8-07's "smuggling evidence of
an attempted declaration") is stopped only by the schema, which the reader does not run.

The per-adapter tests assert the iff correctly (`assert (artifact_path is None) == (field_path is None)`)
but only over the module *constants*, never over a produced envelope.

**Fix:** Make the reader's leg symmetric and presence-aware:

```python
if (declared_by is None) != (field_path is None):
    raise PortfolioStreamProvenanceError(
        f"{stream_id!r}: identity entry {entry.get('label')!r} carries a half-null binding "
        f"(declared_by={declared_by!r}, field_path={field_path!r})"
    )
if entry.get("presence") == "NOT_DECLARED" and declared_by is not None:
    raise PortfolioStreamProvenanceError(
        f"{stream_id!r}: NOT_DECLARED entry {entry.get('label')!r} carries declared_by="
        f"{declared_by!r} -- it must not smuggle evidence of an attempted declaration (T-8-07)"
    )
```

and add the matching schema arm so `DECLARED`/`DECLARED_NULL` entries require both paths non-null.

### WR-07: Two schema constraints ship without the negative control that proves rejection fires

**File:** `tests/test_stream_portfolio_envelope_schema.py:229-245`

**Issue:** CLAUDE.md § "What satisfies the rule" is explicit that a structural constraint counts as a
mitigation only *"with the negative control that proves rejection fires."* Two of the `identity_entry`
`allOf` arms have no such control:

- Schema lines 239-251 null `field_path` for `NOT_DECLARED`. The suite tests the sibling `declared_by`
  arm (`test_a_not_declared_identity_entry_with_a_non_null_declared_by_is_rejected`) and the `value` arm,
  but not `field_path`.
- Schema lines 228-238 null `value` for `DECLARED_NULL`. No test drives it at all.

I confirmed both arms do currently fire. The gap is that the suite would not notice if either were
removed — and both are cited in the adapters' inline comments (`stream_adapter_*.py:367-370` and siblings)
as the reason `NOT_DECLARED` entries carry nulls.

**Fix:**

```python
def test_a_not_declared_identity_entry_with_a_non_null_field_path_is_rejected():
    record = copy.deepcopy(_resolved_record())
    not_declared = record["identity"][3]
    assert not_declared["presence"] == "NOT_DECLARED"
    not_declared["field_path"] = "some.field"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)

def test_a_declared_null_identity_entry_with_a_non_null_value_is_rejected():
    record = copy.deepcopy(_resolved_record())
    declared_null = record["identity"][2]
    assert declared_null["presence"] == "DECLARED_NULL"
    declared_null["value"] = "leaked"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)
```

### WR-08: The Ruby manifest cross-check omits a field its CPP3 twin checks

**File:** `tests/test_stream_adapter_ruby.py:196-205` vs `tests/test_stream_adapter_cpp3.py:192-204`

**Issue:** The CPP3 version asserts list equality on three citation fields — `cited_by_field`,
`recorded_form`, `stated_sha256_field`. The Ruby version asserts only the latter two. `cited_by_field` is
the key the adapter uses to correlate a citation with the record's own declared evidence (and the field
CR-02's proposed divergence gate would key on), so a drift between `stream_adapter_ruby.CITATIONS` and
`schemas/stream_manifest.json`'s ruby citations in that field would go unreported.

**Fix:** Add the missing arm to `tests/test_stream_adapter_ruby.py:200`:

```python
assert [c["cited_by_field"] for c in module.CITATIONS] == [
    c["cited_by_field"] for c in ruby_entry["citations"]
]
```

### WR-09: `read_stream` raises bare `KeyError` on a manifest entry missing `commit` or `artifacts`

**File:** `src/hayes_verify/stream_portfolio_reader.py:227-228`; `load_manifest` at 184-207

**Issue:** `load_manifest` validates only that the `streams` object's *keys* equal `set(STREAM_IDS)`. It
never validates any stream entry's shape. `read_stream` then does `stream_entry["commit"]` and
`tuple(stream_entry["artifacts"])` unguarded, so a manifest whose `aa4` entry lost `commit` produces a bare
`KeyError('commit')` rather than the `PortfolioStreamSetError` this module's docstrings describe as the
failure mode for manifest drift (*"a drift in either direction ... fails here"*). `citations` and `anchor`
are correctly defensive (lines 229, 231); `commit` and `artifacts` are not, so the inconsistency also reads
as an oversight rather than a decision.

**Fix:** Validate the per-entry shape inside `load_manifest`, where the error type is already correct:

```python
for stream_id, entry in streams.items():
    missing = [k for k in ("commit", "artifacts") if k not in entry]
    if missing:
        raise PortfolioStreamSetError(
            f"manifest stream {stream_id!r} is missing required key(s) {missing}"
        )
```

### WR-10: `_ADAPTERS` is typed `dict[str, object]` and then called

**File:** `src/hayes_verify/stream_portfolio_reader.py:100-104, 251-252`

**Issue:** `_ADAPTERS: Final[dict[str, object]]` annotates the values as `object`, which is not callable;
line 252 then calls `build_envelope(snapshot_seam=_snapshot_seam)`. Any static checker rejects this, and
the annotation discards the one contract that matters — that each value is a keyword-only builder returning
a `dict`. Given the module deliberately imports the three adapters for `_ARTIFACT_PATHS_BY_STREAM`, the
precise type is available at no extra cost.

**Fix:**

```python
from typing import Callable, Final, Protocol

class _EnvelopeBuilder(Protocol):
    def __call__(self, *, snapshot_seam: Callable[[], dict]) -> dict: ...

_ADAPTERS: Final[dict[str, _EnvelopeBuilder]] = { ... }
```

## Info

### IN-01: A test docstring's cross-reference points the wrong way

**File:** `tests/test_stream_adapter_cpp3.py:376-381`

**Issue:** `test_the_evidence_identity_is_the_field_cr01_left_unguarded`'s docstring says
*"(see `test_a_record_that_no_longer_declares_review_git_blob_oid_diverges` **above**)"*. That test is
defined at line 662, below this one at 376. Small, but this is the CR-01 audit trail — the one docstring a
future reader will follow when re-checking whether the repair is real.

**Fix:** Change "above" to "below", or drop the positional word.

### IN-02: The pure-surface non-vacuity guard does not pin the module it was widened for

**File:** `tests/test_stream_phase_governance.py:877-887`

**Issue:** The section comment at lines 831-841 states the derivation exists *"never an enumerated list,
so plan 08-06's new pure module is covered the moment it exists (T-8-39)."* `test_the_pure_stream_module_surface_is_not_vacuous`
then pins only the three adapters and the two exemptions. The new module *is* covered by derivation, but
the test that exists to prove the derivation is not vacuous does not assert the one membership the comment
advertises.

**Fix:** Add `assert "src/hayes_verify/stream_identity_authority.py" in discovered`.

### IN-03: Five helpers are byte-duplicated across the three adapters with no divergence check

**File:** `stream_adapter_aa4.py:180-218`, `stream_adapter_ruby.py:236-273`, `stream_adapter_cpp3.py:281-318`

**Issue:** `_walk_dotted_field`, `_classify_identity_presence`, `_record`, `_Message` and
`_blocked_provider_unavailable_envelope` are identical across all three modules. The duplication is
deliberate and correct — importing a shared helper would break each module's `{__future__, typing}` closure,
and the module comments say so. But unlike `PINNED_COMMIT`/`ARTIFACT_PATHS`/`IDENTITY_SOURCES`, which all
carry explicit duplicate-then-cross-check tests against the manifest, these three copies have no
cross-check. A fix applied to one `_classify_identity_presence` and not the others would produce three
adapters that classify presence differently, and nothing would report it.

**Fix:** Add a source-level equivalence check to `tests/test_stream_phase_governance.py`, in the AST style
that file already uses — compare `ast.dump(ast.parse(...))` of the named function definitions across the
three adapter files and assert equality, so a one-sided edit turns red.

### IN-04: The unflagged-cross-stream-key detector uses a hardcoded token heuristic

**File:** `tests/test_stream_adapter_ruby.py:486-504`

**Issue:** `other_stream_tokens = ("aa4", "cpp3", "rb6g")` is a substring heuristic over
`negative_invariants` key names. It is asserted by equality against the flagged set, which is the right
shape — but a future cross-stream key named for a stream some other way (`ruby_`, `cpp_`, `benchmark_`)
would be invisible to it, and the test would still pass with an empty-versus-empty comparison on that key.
The token list is also not derived from `STREAM_IDS`.

**Fix:** Derive the tokens from the reader's own `STREAM_IDS` plus an explicitly-justified alias list,
so adding a fourth stream extends the detector automatically:

```python
other_stream_tokens = tuple(
    sid for sid in reader_module.STREAM_IDS if sid != module.STREAM_ID
) + ("rb6g",)  # RB6G18's own record-internal alias for this stream
```

---

_Reviewed: 2026-09-02_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
