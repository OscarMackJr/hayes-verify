# Lane B — The false comment that survived four quality passes

> ## ✅ EXECUTED — 2026-09-01
>
> **⚠︎ This spec's § 2 was wrong about what needed building.** It recommended adding a structural
> import-set gate as "Option 1". **That gate already existed** —
> `test_orchestration_does_not_import_its_providers` (`tests/test_aa4_run_orchestration_purity.py`)
> has pinned the first-party import set to exactly the sanctioned pair since Phase 4. I wrote the
> spec without checking, and a team following it would have built a duplicate.
>
> What the lane actually needed was smaller and sharper: correct the comment, cite the existing
> gate — and then discover that the *arm* backing the citation had never been proven able to fire.
> The gate has a blacklist arm and an exact-set arm; only the exact-set arm can catch a first-party
> import nobody listed, and its non-vacuity check exercised a helper instead. That control now
> exists as `test_the_sanctioned_import_set_arm_catches_an_unlisted_first_party_import`.
>
> The § 2 "design trap" warning was correct and load-bearing: T-3-56's `__doc__` gate asserts against
> `__doc__` *specifically so a comment cannot satisfy it*, and W5's falsehood lives in a comment.
> Copying it would have produced a fourth green gate that misses the defect.

**Audit id:** W5
**Source:** `.planning/milestones/v1.0-MILESTONE-AUDIT.md`, tech-debt item W5
**Owns:** `src/hayes_verify/aa4_run_orchestration.py`,
`tests/test_aa4_run_orchestration_purity.py`
**Must not touch:** `tests/test_aa4_run_orchestration.py` (Lane A)
**Prerequisite:** read `.planning/lanes/README.md` § Shared Rules first.

---

## 1. Spec

`src/hayes_verify/aa4_run_orchestration.py:318` states:

```python
# This module itself never imports those three modules (D4-06).
```

Line 38 of the same file:

```python
from hayes_verify.aa4_real_evidence import normalize_utc_instant
```

The comment is **false as written**. The import is legitimate — it is sanctioned by D4-08, gated
three ways, and the module's own docstring (line ~23) already records that it "is sanctioned by
D4-08 and is a reuse rather than an exception to the purity claim". Only the line-318 sentence is
wrong.

**Why this one matters more than its size suggests.** W5 has now survived a phase verification, a
code review, a security audit, and a fix pass that *invented the exact countermeasure for this
defect class* — the `__doc__` gate built for T-3-56 — and did not apply it here. It is the
milestone's most-surviving finding and the clearest instance of Shared Practice 4 (sweep for the
shape, not the file).

## 2. The design trap in this lane

The obvious move is to copy T-3-56's gate
(`tests/test_aa4_real_evidence_purity.py:270-291`). **Read that gate's own docstring before you do:**

> Asserted against `__doc__`, never file text, so a comment cannot satisfy the check.

That gate is deliberately blind to comments. Pointed at W5 it would not fire, because W5's false
claim lives in a `#` comment, not in `__doc__`. Copying it verbatim produces a fourth green gate
that does not cover the defect — the exact T-4-19 / T-6-84 shape this milestone kept producing.

**Two defensible resolutions. Pick one and say why in the commit message.**

**Option 1 (recommended) — delete the comment, gate the true claim structurally.**
Remove or correct line 318, then add a check that makes the *real* invariant enforceable: assert that
`aa4_run_orchestration`'s set of `hayes_verify.*` imports is **exactly**
`{("hayes_verify.aa4_real_evidence", "normalize_utc_instant")}`. That gate fails the moment a second
sibling module is imported, which is what D4-06 was actually protecting. It enforces a property
rather than policing prose.

**Option 2 — promote the claim into `__doc__` and reuse the T-3-56 gate.**
Move a *corrected* statement into the module docstring (where the D4-08 sanction already lives) and
extend the existing `__doc__` assertion to pin it. Weaker: it gates the wording, not the imports.

Option 1 is preferred because it survives a future rewording. Do not do both halves badly.

## 3. Testing

**Demonstrate red before the fix.** The property under Option 1 holds today, so:

1. Add the import-set gate.
2. Temporarily add a second sibling import (e.g. `from hayes_verify.aa4_live_runtime import ...`)
   and run the gate. **It must fail.** Paste that failure into the summary.
3. Remove the temporary import. Re-run: green.

That mutation *is* the answer to "what mutation would make this fail?" (Shared Practice 2). A gate
you cannot make fail on demand is not finished.

Additionally, prove the *old* state was undetected: confirm that with line 318 unchanged and the
whole suite run, nothing reports it. That is the finding's evidence, and it belongs in the summary.

**Regression commands:**

```
./.venv/Scripts/python.exe -m pytest -q
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_run_orchestration.py tests/test_aa4_run_orchestration_purity.py
```

The purity contract must not regress: `aa4_run_orchestration`'s transitive import closure outside
`hayes_verify` stays exactly `{__future__, typing}`. The existing `assert_pure` machinery in
`tests/test_aa4_run_orchestration_purity.py` covers this — run it and confirm.

## 4. Design practices

- **A control must call the predicate it validates, never restate it.** Do not write "assert the
  module does not import siblings" as a re-implementation of the import scan; drive the real scan.
- **Prefer a structural gate over a prose gate.** Prose gates pin wording; structural gates pin
  behaviour. Where both are cheap, the structural one is the mitigation and the prose one is
  documentation.
- **Do not delete a comment and call it closed.** Deleting the false sentence removes the *symptom*.
  Without a gate, the next author writes it again — which is how W5 reached four quality passes.
- **Keep `_THIS_FILE_ENTRY`-style exclusions narrowly armed.** If your new gate needs a
  self-exclusion, scope it to the byte-content arm only, and note that widening it into the
  existence/import/call arms is the accepted risk AR-01 in `04-SECURITY.md`.
- **Beware the enum-widening precedent.** Phase 4's enum widening silently invalidated two Phase 3
  register citations. If your change renames anything cited elsewhere, grep for the old name across
  `.planning/` and `docs/` before committing.

## 5. Register reconciliation

W5 is a milestone-wide tech-debt item, not a numbered threat row, so no `open_threats` list changes.
But if your fix renames or moves any function cited by a `T-N-NN` row in any `*-SECURITY.md`, update
that citation in the same commit. Registers are to be re-derived at close, not trusted from plan
time.

## 6. Acceptance criteria

- [ ] `src/hayes_verify/aa4_run_orchestration.py:318` no longer contains a false statement — the
      sentence is deleted or corrected to reflect the D4-08-sanctioned import at line 38.
- [ ] An enforcing check exists that would fail if the invariant broke, and **it has been observed
      failing** against a deliberately-introduced second sibling import.
- [ ] The chosen option (1 or 2) and its rationale are stated in the commit message.
- [ ] The purity contract is unchanged: import closure outside `hayes_verify` is exactly
      `{__future__, typing}`, proven by the existing `assert_pure` test.
- [ ] No citation elsewhere in `.planning/` or `docs/` was invalidated by a rename — verified by grep.
- [ ] Suite passes at **765 + (tests you added)**, 0 failed; offline run gives the identical count.
- [ ] Ruff clean on exactly the two files touched.
- [ ] `git status --short` totals return to 7 modified tracked / 248 untracked plus this lane's
      intended changes only.

## 7. Out of scope

The `W3` `codes[0]` primary-reason ordering guarantee (it lives on Phase 3's side and needs its own
design decision). The `W4` tier-placement interlock. Any change to `docs/` governance records. Any
widening of a closed phase's gate.
