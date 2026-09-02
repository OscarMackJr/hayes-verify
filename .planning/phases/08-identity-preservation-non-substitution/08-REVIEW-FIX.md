---
phase: 08-identity-preservation-non-substitution
fixed_at: 2026-09-02T00:00:00Z
review_path: .planning/phases/08-identity-preservation-non-substitution/08-REVIEW.md
iteration: 1
findings_in_scope: 14
fixed: 14
skipped: 0
status: all_fixed
---

# Phase 8: Code Review Fix Report

**Fixed at:** 2026-09-02
**Source review:** `.planning/phases/08-identity-preservation-non-substitution/08-REVIEW.md`
**Iteration:** 1

**Summary:**

- Findings in scope: 14 (CR-01..CR-04, WR-01..WR-10)
- Fixed: 14
- Skipped: 0
- Info findings (IN-01..IN-04): out of scope, deliberately untouched

## Test suite result

Run once at the end, in full, with the bound interpreter:

```
./.venv/Scripts/python.exe -m pytest -q
1048 passed in 356.07s (0:05:56)
```

**1048 passed, 0 failed.** The orchestrator's baseline was 1008 passed, 0 failed. Nothing dropped:
the +40 are the driving tests and negative controls added below, each of which CLAUDE.md's
threat-model rule requires alongside the gate it enforces.

`ruff check --no-fix` was run against each edited file individually after every fix (never
repo-wide, never `--fix`, per CLAUDE.md § Protected worktree). All clean.

**One transient failure, recorded rather than smoothed over.** During the CR-04 verification run,
`tests/test_stream_adapter_cpp3.py::test_the_aggregate_result_is_transcribed_intact` failed once
with `KeyError` on the CPP3 artifact path, meaning that run's real-git read reported the blob as
absent or unparsed. It passed on immediate re-run in isolation, then again across the full cpp3
file (30 passed), then again in the final full-suite run. It touches no code path this session
changed — CPP3's adapter source is untouched by every commit below. I could not reproduce it and
have not explained it; it is logged here because an unexplained intermittent failure in a
real-object-store read is worth a future reader knowing about, not because it is believed to be
caused by these fixes.

## Deviations from the review's suggested fixes

Recorded explicitly, per the instruction to say so when the applied fix differs from the sketch.

1. **CR-01 precedence placement.** The review suggested slotting the new code beside
   `PORT_RB_CITED_HASH_MISMATCH`, after `PORT_RB_CITATION_AMBIGUOUS`. I placed it *last*, below the
   mismatch, because the module's own D7-12 docstring states the ranking: "a citation resolving to
   *different bytes* than the record claims is worse than one that fails to resolve at all." A
   mismatch is the more specific finding; an unverifiable claim is the coarser one. The comment
   above the tuple states this reasoning.

2. **CR-01 scope guards.** Two guards not in the sketch. The vanished-claim arm fires only when the
   record actually parsed (otherwise `PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT`/`..._MALFORMED`
   already carries the more specific cause — the guard `stream_adapter_cpp3.py`'s own divergence
   check uses). The no-computed-hash arm fires only when the citation drew no resolution-state code
   of its own, so an unresolved citation is not also reported as an unverifiable hash. A code that
   attaches itself to every neighbouring failure stops meaning anything specific; there is a
   dedicated test for each guard.

3. **CR-02 non-dict citation entries.** The review's minimum was "record a code rather than dropping
   the entry". I did that and deliberately did *not* additionally emit a stub citation into the
   `citations` array. A non-dict entry names no citation, and synthesising an all-empty-string
   citation record the seam never described would fabricate envelope content to make a comment
   read well. Instead the comment above the loop now states precisely what happens: the entry draws
   `PORT_RB_CITATION_MALFORMED`, and because it contributes no `cited_by_field`, it also drives the
   new set-divergence gate. Both are asserted.

4. **CR-02 derived field paths.** The review sketched a literal `("published_closure.commit",
   "published_closure.blob_oid")` tuple. I derived `CITED_FIELD_PATHS` from `CITATIONS` instead, so
   the chain manifest → `CITATIONS` → `CITED_FIELD_PATHS` is asserted end to end (WR-08's new arm
   closes the first link) and no link can drift alone.

5. **CR-02 widened `_ARITHMETIC_EXEMPTIONS`.** The new divergence detail uses `sorted(declared -
   pinned)` / `sorted(pinned - declared)`, two `ast.Sub` nodes, which the AVERAGED gate pins by
   equality. I added the Ruby key with the identical justification the CPP3 key already carries
   (set difference over sets of field *names*, never arithmetic over a transcribed value). This is
   the widening that map's own comment sanctions; the counts stay exact, so a third `Sub` in either
   function still fails the gate. I considered rewriting the expression to avoid `Sub` entirely and
   rejected it: it would have made the two adapters' twin gates textually divergent for no gain in
   strength.

6. **CR-03 went slightly wider than the envelope.** The review named `envelope` as the one unguarded
   input. It is also true that `for reason in 7` raises as loudly as `None.get`, and the docstring's
   never-raise claim is unconditional, so `reasons` and `cross_stream_assertions` are handled too —
   with different dispositions, deliberately. A malformed `reasons` **refuses** (returns `None`),
   matching the existing "a code whose prefix matches no stream is contamination — refuse" branch;
   coercing it to "no signal" would let a contaminated envelope derive authority it has not earned.
   A malformed `cross_stream_assertions` carries no authority signal, so it iterates nothing and
   lets check 4 decide. My first draft of the test asserted the wrong thing here (that a malformed
   `cross_stream_assertions` makes derivation fail); the test was wrong, not the code, and I fixed
   the test and split it rather than weakening either.

7. **WR-01 took the documenting option, not the consulting option.** The review offered both. I did
   not add a value-comparison refusal: `Claim`'s docstring never claimed the value was checked, and
   comparing a claim's asserted value against the envelope's would be the beginning of adjudicating
   the claim's *content*, which is exactly the line D7-12/D7-13 draws and this module's closing
   paragraph restates. The fix states the non-consultation explicitly in the docstring and pins it
   with a test that drives both a faithful and a fabricated value through both the upheld and the
   refused path, asserting the verdicts are identical. If a future change starts consulting the
   field, that test goes red and the docstring must be revisited rather than quietly becoming wrong.

8. **WR-02 did both halves.** Deleted the length check that cannot fire and rewrote the docstring to
   describe what does fire; separately kept the provenance re-run but rewrote its comment to say
   what it actually is (defence in depth against a future refactor that stops routing through
   `read_stream`) rather than what it is not ("some other caller", which the local construction two
   statements above makes impossible).

9. **WR-05 and WR-06 also closed the schema holes the review measured but did not name in its Fix
   block.** WR-05's fix text named only the two per-adapter tests, but its Issue section measured
   "BLOCKED with partial 2-entry identity: ACCEPTED" and concluded the property "has no enforcing
   check on either side". A BLOCKED envelope's `identity` must now be either empty or the full five
   distinct kinds — which is the only pair of shapes the three adapters can actually produce — with
   both a negative control and a positive control proving the arm does not simply ban identity on
   BLOCKED envelopes. WR-06 likewise gained the schema arm requiring `DECLARED`/`DECLARED_NULL`
   entries to name both paths, which is the half-null row the review's table marked as passing both
   layers.

10. **One test was renamed.** `tests/test_stream_adapter_ruby.py::test_all_ten_reason_codes_are_
    named_in_this_file` became `::test_every_declared_reason_code_is_named_in_this_file`, because
    the Ruby vocabulary went from ten codes to twelve and the count was in the function name. The
    enumeration inside stays hand-written — deriving it from `PRIMARY_REASON_PRECEDENCE` would make
    the equality tautological. **This leaves a stale citation** at
    `.planning/phases/07-stream-evidence-readers/07-05-SUMMARY.md:193`, which names the old function
    by its old name. That summary is a historical record of a closed phase and was not edited; a
    future reader following that citation will not find the function. The CPP3 and AA4 equivalents
    (`test_all_ten_...`, `test_all_six_...`) were not renamed — their vocabularies did not change.

## Process note: no isolated worktree was used

The standing instruction is to run in a dedicated `git worktree`. **I did not, deliberately**, and
worked in the main tree instead.

`.venv/Lib/site-packages/_editable_impl_hayes_verify.pth` contains the single line
`C:\temp\standars\hayes-verify\src`. Any pytest run launched from a sibling worktree would import
`hayes_verify` from *this* tree's `src` — so every test would have exercised the unmodified code
while appearing to verify the worktree's edits. That is precisely the T-1-28 shadowing failure
CLAUDE.md § Environment invariants records as measured, not hypothetical, and the project's hard
constraints override the generic isolation instruction.

Compensating discipline, since the protected worktree was live throughout: no `git clean`, `reset`,
`stash`, or `checkout --` was ever run; no `ruff --fix` and no repo-wide lint; every commit named its
files explicitly via `gsd-sdk query commit --files`; never `git add -A`. `git status --porcelain --
src/hayes_verify schemas tests` after the final commit shows no modified tracked paths — only the
same pre-existing untracked Wave 2D files present at session start. Only one pytest process ran at
any time (the fixed-basetemp hazard).

## Fixed Issues

### CR-01: The Ruby adapter fails open when the record stops stating the hash it pins as verifiable

**Files modified:** `src/hayes_verify/stream_adapter_ruby.py`, `tests/test_stream_adapter_ruby.py`,
`tests/test_stream_phase_governance.py`
**Commit:** `bc7c812b7d`

Added `PORT_RB_CITED_HASH_UNVERIFIABLE` (eleventh Ruby code), its `_MESSAGES` entry, and its
precedence slot. The manifest pinning `stated_sha256_field` is a declaration that the citation is
hash-bearing; an absent, explicitly-null, or uncomputable hash is now a governed stop instead of a
silent downgrade to "no claim was ever made". Four driving tests: the vanished field, the explicit
null, the resolved-but-uncomputed case, and the guard proving an unresolved citation does *not*
additionally draw the new code. The vanished-field test also asserts the commit citation — which
legitimately states no hash and never did — draws nothing, so the code distinguishes a
declared-then-vanished claim from a never-declared one rather than firing on both. Governance count
26 → 27.

### CR-02: The Ruby adapter has no citation-set completeness gate; dropped citations read RESOLVED

**Files modified:** `src/hayes_verify/stream_adapter_ruby.py`, `tests/test_stream_adapter_ruby.py`,
`tests/test_stream_phase_governance.py`
**Commit:** `656cc6caa9`

Added `PORT_RB_CITATION_SET_DIVERGED`, mirroring `stream_adapter_cpp3.py`'s twin: derive which of
this stream's pinned citation fields the record itself still declares (membership, never
truthiness), compare against what the seam actually supplied, fail closed on a difference in either
direction. Both directions have their own test. The non-dict `continue` under the "never drop an
unresolvable citation" comment now records `PORT_RB_CITATION_MALFORMED` and, contributing no
`cited_by_field`, also drives the divergence gate. Governance count 27 → 28;
`_ARITHMETIC_EXEMPTIONS` widened by one measured key (see deviation 5).

### CR-03: `stream_identity_authority` raises on malformed input while documenting that it never does

**Files modified:** `src/hayes_verify/stream_identity_authority.py`,
`tests/test_stream_identity_authority.py`
**Commit:** `0a02b53bcf`

`derive_authority_stream` now returns `None` for a non-mapping envelope; `evaluate_claim` builds its
refusal detail from a guarded local rather than the raw argument. The module docstring and both
function docstrings now cite the enforcing test by name instead of asserting the invariant as prose.
`test_a_malformed_envelope_is_refused_rather_than_raising` is parametrized over `None`, `str`, `int`,
`list`, `tuple` and a mapping with a non-sequence `reasons`, asserting each is refused with
`CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE` and carries an inspectable detail dict — a Phase 9
certification gate needs a `Verdict` to cite, not an `AttributeError`. Paired with a positive control
proving the predicate does not simply refuse everything.

### CR-04: The envelope schema does not enforce that `identity` covers the five kinds

**Files modified:** `schemas/stream_portfolio_envelope.schema.json`,
`tests/test_stream_portfolio_envelope_schema.py`
**Commit:** `756cc7f1bf`

New `$defs/identity_covering_the_five_kinds` — the cardinality arms plus five
`contains`/`minContains: 1`/`maxContains: 1` arms — referenced from the `RESOLVED` branch. Three
negative controls, all keeping the list at exactly five entries so `minItems`/`maxItems` cannot be
what rejects them: a duplicated `target` with `certification` dropped, a duplicated `evidence` with
`reviewer` dropped, and a loop dropping each of the five kinds in turn so a single deleted `contains`
arm turns red. Non-vacuity measured directly: the pre-CR-04 schema accepts the duplicate-label
record with zero errors; the repaired one rejects it with `Too many items match the given schema`.
The existing `..._carrying_six_identity_entries_...` test gained a docstring recording that it is a
cardinality control, not the uniqueness control it reads like.

### WR-01: `Claim.assertion_value` is read by no code path

**Files modified:** `src/hayes_verify/stream_identity_authority.py`,
`tests/test_stream_identity_authority.py`
**Commit:** `a0799f708c`

See deviation 7. `Claim`'s docstring now states that `assertion_value` is carried for the caller's
record-keeping and deliberately not consulted, gives the D7-12/D7-13 reason, and names
`test_assertion_value_is_carried_for_the_caller_and_never_consulted` as the check that fails if that
stops being true.

### WR-02: Two checks in `read_all_streams` cannot fire, and their docstrings assert they protect something

**Files modified:** `src/hayes_verify/stream_portfolio_reader.py`
**Commit:** `ec61be27de`

See deviation 8. The docstring now records where D7-19's cardinality is *actually* enforced —
`load_manifest`'s key-set check and `read_stream`'s `_ADAPTERS` membership check, both upstream —
rather than leading with a check that could not fire on any input.

### WR-03: The "exactly `{__future__, typing}`" claim for the new pure module is enforced only as a subset

**Files modified:** `tests/test_stream_adapters_purity.py`,
`src/hayes_verify/stream_identity_authority.py`
**Commit:** `a6b7f68bb4`

Added `test_stream_identity_authority_closure_is_exactly_the_two_allowed_modules`, calling
`import_closure` directly. A dedicated function rather than a fourth `ADAPTERS` entry, because
`test_the_adapters_do_not_import_the_provider` iterates that same tuple and its name would stop
being true. The module docstring now distinguishes the subset check from the exact-set pin instead
of citing the weaker one for the stronger claim.

### WR-04: The CPP3 approver PII sweep does not reach Phase 8's own planning documents

**Files modified:** `tests/test_stream_phase_governance.py`
**Commit:** `ecb5fa1d40`

`_PHASE_SEVEN_DOC_DIR` became `_STREAM_PHASE_DOC_DIRS`, now including
`.planning/phases/08-identity-preservation-non-substitution`. The non-vacuity guard pins one named
Phase 8 document *and* asserts the set of swept planning directories equals the declared tuple, so a
future phase directory added to the tree but not to the tuple turns red rather than being silently
unswept. The gate is green over Phase 8's twenty markdown documents, which confirms by measurement
(not by assertion) that the approver token appears in none of them — including `08-REVIEW.md` and
this report, both of which the widened sweep now covers.

### WR-05: The "all-or-nothing identity implies BLOCKED" coupling holds by coincidence, not by construction

**Files modified:** `schemas/stream_portfolio_envelope.schema.json`,
`tests/test_stream_portfolio_envelope_schema.py`, `tests/test_stream_adapter_aa4.py`,
`tests/test_stream_adapter_ruby.py`, `tests/test_stream_adapter_cpp3.py`
**Commit:** `6165949ab0`

Each adapter's test file gained
`test_every_identity_source_artifact_is_also_a_recorded_state_source` (the containment the
`identity = []; break` reset silently depends on, asserted over the constants, with a non-vacuity
guard on the derived set) and `test_an_empty_identity_list_only_ever_accompanies_a_blocked_read_state`
(the same coupling observed end to end through the adapter). The schema's `BLOCKED` branch now
requires `identity` to be either empty or the full five distinct kinds — see deviation 9 — with both
a negative and a positive control.

### WR-06: `declared_by`/`field_path` co-nullity is enforced in one direction only, at both layers

**Files modified:** `src/hayes_verify/stream_portfolio_reader.py`,
`schemas/stream_portfolio_envelope.schema.json`, `tests/test_stream_portfolio_reader.py`,
`tests/test_stream_portfolio_envelope_schema.py`
**Commit:** `8260ad15ea`

The reader's leg is now the symmetric iff `(declared_by is None) != (field_path is None)`, and it
compares `presence` against the path fields: a `NOT_DECLARED` entry carrying an own-stream
`declared_by` — T-8-07's "smuggling evidence of an attempted declaration", invisible to the
membership leg precisely because it is own-stream — now raises. Two new reader offender variants
drive both. The schema gained the `DECLARED`/`DECLARED_NULL` ⇒ both paths non-null arm, with three
negative controls, closing the row the review's table marked as passing both layers.

### WR-07: Two schema constraints ship without the negative control that proves rejection fires

**Files modified:** `tests/test_stream_portfolio_envelope_schema.py`
**Commit:** `98e3e3b7a4`

Added `test_a_not_declared_identity_entry_with_a_non_null_field_path_is_rejected` and
`test_a_declared_null_identity_entry_with_a_non_null_value_is_rejected`. Both arms already fired;
the gap was that the suite would not have noticed if either were removed, while the adapters' inline
comments cite them as the reason `NOT_DECLARED` entries carry nulls.

### WR-08: The Ruby manifest cross-check omits a field its CPP3 twin checks

**Files modified:** `tests/test_stream_adapter_ruby.py`
**Commit:** `bc2e000f5d`

Added the `cited_by_field` equality arm. This matters more after CR-02 than it did at review time:
`CITED_FIELD_PATHS` and the new divergence gate are both derived from that field.

### WR-09: `read_stream` raises bare `KeyError` on a manifest entry missing `commit` or `artifacts`

**Files modified:** `src/hayes_verify/stream_portfolio_reader.py`,
`tests/test_stream_portfolio_reader.py`
**Commit:** `6ca0092317`

`load_manifest` now validates each stream entry's shape and raises `PortfolioStreamSetError` — the
type its own docstrings name as the failure mode for manifest drift. Also rejects an entry that is
not a mapping at all, since `key not in entry` would raise `TypeError` on one. Parametrized over
both required keys, plus a positive control asserting the shipped manifest passes the new arm.

### WR-10: `_ADAPTERS` is typed `dict[str, object]` and then called

**Files modified:** `src/hayes_verify/stream_portfolio_reader.py`
**Commit:** `618a5a43a7`

Added an `_EnvelopeBuilder` Protocol (`Callable` imported from `collections.abc`, not the deprecated
`typing` alias). The three adapters' own `StreamSnapshotSeam` protocols could not be reused — each is
declared inside its own pure module and they are three distinct types — so the seam is spelled as its
structural equivalent, which the docstring records.

## Skipped Issues

None. All 14 in-scope findings were fixed.

The four Info findings (IN-01 the reversed docstring cross-reference, IN-02 the pure-surface
non-vacuity pin, IN-03 the byte-duplicated adapter helpers with no divergence check, IN-04 the
hardcoded cross-stream token heuristic) were out of scope for `fix_scope: critical_warning` and are
untouched. IN-03 is worth a note for whoever picks it up: CR-02 has now added a second pair of
near-identical citation-set divergence blocks across `stream_adapter_ruby.py` and
`stream_adapter_cpp3.py`, so the AST equivalence check IN-03 proposes would have slightly more
surface to cover than it did at review time.

---

_Fixed: 2026-09-02_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 1_
