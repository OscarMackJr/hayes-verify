---
phase: 11-controls-that-actually-enforce
verified: 2026-09-05T00:00:00Z
status: passed
status_history:
  - status: partial
    at: 2026-09-05
    note: >
      Original verifier verdict, preserved verbatim below. The single gap it found was closed after
      verification; see § Gap Resolution at the end of this report. The verdict was not rewritten —
      only this frontmatter status was advanced, and only after the gap's own evidence was re-measured
      by the orchestrator.
  - status: passed
    at: 2026-09-05
    note: "Gap closed at commits 06e008fd5b (production docstring) and bf06b5c8d2 (durable planning artifacts + disclosure)."
score: 3/3 criteria verified (CONTROL-01 pass, CONTROL-03 pass, CONTROL-02 pass after the gap below was closed)
gaps:
  - truth: "CONTROL-02's single corrected/canonical passage accurately states evaluate_claim's consumption"
    status: resolved
    resolved_at: 2026-09-05
    resolved_by: "06e008fd5b (docstring), bf06b5c8d2 (09-CONTEXT.md, 11-CONTROL-DECISIONS.md § Section 7 disclosure)"
    original_status: partial
    reason: >
      src/hayes_verify/stream_identity_authority.py's module docstring (D11-06's chosen canonical
      home) states "`evaluate_claim` has exactly one call site anywhere in this repository, and it
      is a test call -- tests/test_portfolio_certification_gate.py::
      test_no_certification_refusal_rests_on_another_streams_authority." This is checkably false:
      `grep -c "evaluate_claim(" tests/test_stream_identity_authority.py` returns 15 (the module's
      own dedicated unit-test file calls it 15 times across 12 distinct test functions), plus 2
      calls inside test_portfolio_certification_gate.py's own cited test. No test in the repository
      asserts "exactly one call site anywhere" -- the only enforcing test that exists
      (`test_no_production_module_imports_the_stream_identity_authority`) asserts the narrower and
      genuinely true claim that no *production* module imports the identity-authority module. The
      broader "anywhere in this repository" quantifier is uncovered by any gate, including
      CONTROL-03's own sweep, because it sits in free-floating module-docstring prose not attached
      to a specific module-level constant (D11-11's swept surface is constant-plus-attached-comment
      only). The same overclaim is copied verbatim into 11-06-PLAN.md, 11-06-SUMMARY.md,
      11-08-PLAN.md and 11-CONTROL-DECISIONS.md, all sourced from a research measurement
      (11-RESEARCH.md § "evaluate_claim's only call site") that was scoped to `grep -rn
      "evaluate_claim(" src/` -- production code only -- then generalised to "anywhere" without
      re-running the grep against `tests/`.
    artifacts:
      - path: "src/hayes_verify/stream_identity_authority.py:41-42"
        issue: >
          Docstring literally claims "exactly one call site anywhere in this repository." True
          claim available and already used elsewhere in this same phase's own planning documents:
          "evaluate_claim's only current consumer" (11-CONTEXT.md canonical_refs) -- i.e. the
          module's own dedicated test file is not a "consumer," it is the unit-test suite for the
          function under test. The shipped docstring uses a stronger, literal, and false wording
          instead of that already-available accurate phrasing.
    missing:
      - "Reword the sentence to something checkably true, e.g. \"evaluate_claim has exactly one call site outside its own dedicated unit-test file, and that one call site is a test call: tests/test_portfolio_certification_gate.py::test_no_certification_refusal_rests_on_another_streams_authority.\" (or drop the literal count and say \"no production module calls it\", which is what the D11-08 absence pin actually proves)."
      - "Optionally, a regression test pinning that no future edit reintroduces this specific overclaim -- not required by ROADMAP criterion 2, but consistent with the phase's own stated purpose."
---

# Phase 11: Controls That Actually Enforce — Verification Report

**Phase Goal:** Cross-stream module-level constants that documentation claims are "cross-checked"
are provably read by production code or asserted by a test — closing WARNING-1 and GAP-2, and
generalizing the fix into a continuous gate so the class doesn't get found by hand a third time.

**Verified:** 2026-09-05
**Status:** partial (2 of 3 criteria fully verified; the third substantively resolved but its
canonical statement contains one checkably-false, unenforced sentence — the same defect class this
phase exists to close, reproduced inside its own remediation)

**Re-verification:** No — initial verification.

---

## Method

Every claim below was checked against the tree directly, not against SUMMARY.md prose. Tests named
as "enforcing" a property were opened and read; where practical they were also executed. Two
targeted (non-full-suite, per the environment invariant) pytest runs were performed:

```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q
  → 14 passed in 1.78s

./.venv/Scripts/python.exe -m pytest tests/test_stream_portfolio_reader.py tests/test_stream_identity_authority.py -q
  → 62 passed in 109.08s

./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py tests/test_portfolio_coverage_matrix.py tests/test_stream_adapter_aa4.py tests/test_stream_adapter_ruby.py tests/test_stream_adapter_cpp3.py -q
  → 153 passed in 167.93s

./.venv/Scripts/python.exe -m pytest tests/test_portfolio_purity.py tests/test_stream_adapters_purity.py -q
  → 19 passed in 18.54s
```

Two throwaway `--basetemp` directories this verifier created (`.pytest-temp-verify`,
`.pytest-temp-verify2`) were removed afterward; the worktree's untracked-file count was confirmed
back at the phase's own recorded baseline of 249 before this report was written. No other file was
touched. The full suite was **not** re-run, per the explicit environment instruction that the
orchestrator already ran it cleanly (1282 passed, 0 failed, 418.70s) immediately before this
verification began.

---

## Criterion-by-Criterion Verdict

### Criterion 1 (CONTROL-01) — VERIFIED

> A new test asserts `_REASON_PREFIX_BY_STREAM`'s values *equal* the corresponding stream
> adapters' own prefix constants — not merely present, but equal — and is observed to fail when an
> adapter's prefix constant is mutated; the table's comment is corrected.

**Evidence personally checked:**

- `tests/test_stream_portfolio_reader.py:311-334` —
  `test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes` asserts, per stream,
  `table_value == derived` where `derived = _derived_reason_prefix(adapter.PRIMARY_REASON_PRECEDENCE)`.
  This is a genuine equality assertion, not a `startswith`/subset check. It additionally asserts the
  table's key set is exactly `{"aa4", "ruby", "cpp3"}`.
- `_derived_reason_prefix` (`tests/test_stream_portfolio_reader.py:293-308`) computes two
  *independent* derivations — `_common_prefix_of` (longest common prefix) and `_structural_prefix_of`
  (regex `^(PORT_[A-Z0-9]+_)`) — and pins them `==` to each other before either is compared to the
  table, exactly matching D11-02.
- **Mutation control, run and read:**
  `test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code`
  (`tests/test_stream_portfolio_reader.py:337-366`) builds a synthetic mutated
  `PRIMARY_REASON_PRECEDENCE` tuple (never edits a real file — D11-13/T-1-11) and asserts, in two
  legs: (a) a singly-mutated tuple makes the two internal derivations disagree
  (`pytest.raises(AssertionError)`), and (b) a uniformly-mutated tuple still agrees internally but
  disagrees with the real table (`mutated_prefix != reader_module._REASON_PREFIX_BY_STREAM["aa4"]`).
  Both legs are real assertions, not merely a comment claiming they exist. This test passed when
  run (part of the 62/62 run above), i.e. the whole *pin* fires as designed today.
- Degeneracy control:
  `test_the_structural_prefix_derivation_rejects_a_degenerate_single_code_stream`
  (`:369-382`) demonstrates the one named fragility (a single-code tuple defeats
  `_common_prefix_of` by design, `_structural_prefix_of` survives it) — matches D11-02's own text.
- **Corrected comment**, `src/hayes_verify/stream_portfolio_reader.py:123-133`: now cites, by
  symbol, `test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes` and the
  mutation-control test by name, states the table "gates `_verify_envelope_provenance` below at
  runtime, so a drift here is a live control failure, not documentation hygiene," and carries an
  `# enforced-by:` marker. Read against the test body: the comment claims exactly what the test
  does — no drift, no overclaim.
- **No-collateral-change proof, independently re-run:** `git show 64e51b0e2f -- ...
  stream_portfolio_reader.py | grep -E "^[+-]" | grep -vE "^[+-]\s*#"` returned nothing — every
  changed line in the WARNING-1-fix commit is a `#` comment line. Confirmed directly, not taken on
  SUMMARY's word.
- `tests/test_stream_identity_authority.py:159-192` —
  `test_the_stream_tables_match_the_adapters` was independently strengthened (D11-03 leg 3) from
  `startswith` to the same `==` pin against the *same imported* `_derived_reason_prefix`
  (`from test_stream_portfolio_reader import _derived_reason_prefix` at line 44 — confirmed a real
  import, not a copy). All 62 tests in both files passed.

**Verdict: VERIFIED.** Not merely present — genuinely equal, genuinely observed to fail on
mutation, comment accurately describes the check.

---

### Criterion 3 (CONTROL-03) — VERIFIED

*(checked out of ROADMAP order because its evidence base is largest and it substantiates CONTROL-01
and CONTROL-02's own "enforced-by" markers)*

> A new continuous test enumerates every claimed module-level constant across the eight
> `portfolio_*.py`/`stream_*.py` modules and asserts each is read by production code or asserted by
> a test — observed to fail against a synthetic false claim before it passes on the real modules.

**Evidence personally checked**, in `tests/test_portfolio_enforced_claim_gate.py` (962 lines, read
in full):

- **Discovery pin (D11-14).** `test_the_swept_module_surface_equals_the_declared_eight_modules`
  globs `src/hayes_verify/{portfolio,stream}_*.py`, compares `==` against a hand-typed
  `_SWEPT_MODULE_STEMS` frozenset of exactly the eight named modules, and separately asserts
  `len(discovered_files) == 8`. Independently confirmed by `ls
  src/hayes_verify/portfolio_*.py src/hayes_verify/stream_*.py` — exactly the same eight files.
  **Non-vacuity leg, both directions**, `test_the_swept_module_discovery_pin_is_not_vacuous`
  (`:163-177`): a narrowed synthetic set reports the dropped stem missing, a widened one reports the
  added stem unexpected. Both legs pass.
- **Claim vocabulary frozen `==`.** `test_the_claim_vocabulary_is_frozen_and_word_boundary_anchored`
  (`:401-439`) pins the ten-stem tuple literally a second time inside the test, then proves the
  pattern still fires on four frozen historical claim texts (transcribed from the pre-retrofit tree)
  and does **not** self-match `"hayes_verify"` or a path string containing it. This closes the
  specific false-positive 11-RESEARCH.md found against `ALLOWED_GIT_ENV_NAMES`.
- **The historical WARNING-1 negative leg — the phase's central claim, checked directly, not
  assumed.** `test_the_reference_walk_catches_the_warning_one_historical_citation`
  (`:722-765`) reads the real `tests/test_stream_portfolio_reader.py` source and asserts
  `_constant_is_referenced_by(source, "test_the_reason_vocabularies_do_not_overlap_across_streams",
  "_REASON_PREFIX_BY_STREAM") is False` — i.e. the walk correctly determines that WARNING-1's real,
  collected, passing, falsely-cited test genuinely never reads the table — while
  `_marker_resolution_failure` on the same citation returns `None` (the citation *resolves*
  cleanly). This is exactly the historical case: resolution-only would have certified it; the
  reference walk does not. This test passed in the run above.
- **Positive legs proven non-always-False.**
  `test_the_reference_walk_accepts_a_direct_and_an_attribute_reference` (`:768-792`) proves the
  walk accepts a real bare-name reference (`MODULE_NAME_BY_STREAM` in
  `test_the_stream_tables_match_the_adapters`) and a real attribute reference
  (`aa4_module.PRIMARY_REASON_PRECEDENCE`).
  `test_the_reference_walk_follows_a_helper_the_test_calls` (`:795-822`) proves the walk follows a
  called helper and does **not** follow an uncalled one — via `_called_names_within`'s transitive
  closure, imported (not copied) from Phase 10's boundary-agreement file.
  `test_the_reference_walk_rejects_a_name_that_appears_only_in_prose` (`:825-838`) proves a
  name appearing only in a docstring/assertion-message string does not count.
- **The real-surface enforcing sweep.**
  `test_every_claimed_module_level_constant_names_a_test_that_reads_it` (`:853-920`) runs the whole
  analyser/resolver/reference-walk pipeline against the real eight modules, asserts
  `len(files) == 8`, `len(all_constants) >= 100` (a floor, correctly *not* an `==` pin, since new
  constants are legitimately added over time), and `offenders == {}`. This test currently passes —
  confirmed in the 14/14 run above. Its docstring records that it was *observed to fail* (nine named
  offenders) before plan 11-05–11-07's retrofit; that observation is disclosed in
  `11-CLAIM-INVENTORY.md`'s Measurement section (verbatim command + output, 8 modules / 115
  constants / 12 unmarked hits) rather than merely asserted, and I independently confirmed the 11
  `# enforced-by:` markers the retrofit added actually exist in the eight production files (grep,
  below) and match the disposition table's per-row `Enforcing test` column exactly, including the
  one deliberate `REWORD, no marker` case (`stream_portfolio_reader.py:137`,
  `_ARTIFACT_PATHS_BY_STREAM`, a false-positive "duplicated" match inside a negated clause — I
  independently confirmed the word "duplicated" no longer appears in that comment).
- **Interpreter-binding self-check**, `test_this_gate_file_names_no_bare_python_invocation`
  (`:928-962`): scoped to this one file only (never widened onto `tests/` generally), with its own
  non-vacuity leg (asserts the file *does* name a bound invocation, so the negative assertion is not
  vacuous).
- **Deliberately excluded vocabulary, measured not estimated.** `11-CLAIM-INVENTORY.md` §
  *Deliberately Excluded Vocabulary* discloses that adding `pinned`/`checked` to the frozen ten
  stems raises the hit count from 12 to 19 (+7), with the verbatim re-runnable command and its
  output — this is the "12 vs 19 hits disclosed in a durable artifact" the verification brief asked
  me to check for. Found and confirmed.

**Verdict: VERIFIED.** The gate is provably non-vacuous in the direction that matters (a narrowed
swept surface is caught; a resolution-only citation is caught), it demonstrably would have caught
WARNING-1 (proven against the real historical citation, not a synthetic stand-in), and its real-world
run against the uncleaned tree, then the cleaned one, is disclosed with verbatim commands and
output rather than asserted.

---

### Criterion 2 (CONTROL-02) — PARTIAL

> Resolved in exactly one direction and stated once: `evaluate_claim`'s test-tier-only consumption
> recorded as deliberate, naming the production protection that runs instead, with
> `09-CONTEXT.md:391-394` and `09-02-PLAN.md:110-118` reconciled to agree — verified by reading both
> passages side by side.

**What is genuinely resolved, checked directly:**

- **Direction chosen and stated once.** `src/hayes_verify/stream_identity_authority.py`'s module
  docstring (read in full, lines 1-63) carries a **CONTROL-02** paragraph (D11-06's canonical home)
  stating `evaluate_claim` is consumed at the test tier only, naming both rejected wiring
  alternatives and why each was rejected, and naming the production protection that runs instead:
  `stream_portfolio_reader._verify_envelope_provenance`'s `declared_by`-membership and
  reason-code-namespace legs, plus `portfolio_certification_gate`'s own checks. I independently
  confirmed `_verify_envelope_provenance` genuinely performs both named legs
  (`stream_portfolio_reader.py:170-216`, read in full).
- **Absence pin, genuinely enforced, both directions.**
  `test_no_production_module_imports_the_stream_identity_authority`
  (`tests/test_stream_identity_authority.py:477-512`) sweeps every `src/hayes_verify/*.py` file
  except the module itself, asserts `discovered` non-empty and `> 1` (so the sweep cannot be
  trusted-by-vacuity), and asserts `offenders == {}`. Passed in the run above.
  `test_the_identity_authority_import_sweep_fires_on_a_synthetic_importer` (`:515-525`) proves the
  same `_import_targets` helper (imported, not copied, from `test_aa4_suite_offline` — confirmed by
  `from test_aa4_suite_offline import _import_targets` at line 43) fires on a synthetic importing
  source and does not fire on a non-importing one.
- **The two Phase 9 passages, read side by side, personally, not deferred to a test.**
  `09-CONTEXT.md:391-394` (post-edit) states: *"`evaluate_claim` is consumed at the test tier only,
  by `tests/test_portfolio_certification_gate.py::
  test_no_certification_refusal_rests_on_another_streams_authority`; no production module calls it,
  and `stream_identity_authority.py`'s own module docstring is this claim's canonical, up-to-date
  statement..."* `09-02-PLAN.md:110-118`'s rewritten Assumption A3 close states: *"consumed at the
  test tier only — in plan 09-05, by [the same test] — and no production module under
  `src/hayes_verify/` imports or calls `stream_identity_authority`, pinned by
  [the D11-08 absence-pin test]... `stream_identity_authority.py`'s own module docstring is this
  claim's canonical statement."* Both passages: (a) state test-tier-only consumption in the same
  words, (b) name the same single enforcing test, (c) point at the same canonical home, and (d) do
  **not** contradict each other or claim production consumption anywhere. **They genuinely agree.**
  Both edits are disclosed in `11-CONTROL-DECISIONS.md` § Section 2 with before/after text, and I
  independently re-ran the disclosed no-collateral-change commands:
  `git diff --stat -- .planning/phases/09-.../` → 2 files, 16 insertions / 4 deletions (matches);
  `git diff ... | grep -ci "checkpoint\|approved\|ruling"` → `0` (matches, and I confirm no
  checkpoint record anywhere in the repository was touched by this phase).

**What is not fully accurate — the reason for `partial`:**

`stream_identity_authority.py`'s own canonical CONTROL-02 paragraph (the "single corrected passage"
the criterion calls for) opens with: *"`evaluate_claim` has exactly one call site anywhere in this
repository, and it is a test call — `tests/test_portfolio_certification_gate.py::
test_no_certification_refusal_rests_on_another_streams_authority`."*

I checked this literally, the way the phase's own `<how_to_verify_this_particular_phase>` brief
instructs: **it is false.** `grep -c "evaluate_claim(" tests/test_stream_identity_authority.py`
returns **15** — the module's own dedicated unit-test file calls `evaluate_claim` fifteen times
across twelve distinct test functions (`test_stream_identity_authority.py:231, 269, 293, 297, 309,
314, 325, 334, 368, 392, 419, 420, 426, 427, 440`), and
`tests/test_portfolio_certification_gate.py` itself calls it twice (lines 915 and 929, both inside
the one named test — that part is consistent). "Exactly one call site anywhere in this repository"
is checkably contradicted by seventeen call expressions total, fifteen of which are in the module's
own test file.

This is not a trivial nitpick for three reasons specific to this phase:

1. **A materially true and already-available phrasing exists and was not used.**
   `11-CONTEXT.md`'s own canonical_refs section describes the same fact accurately: *"the module
   [`tests/test_portfolio_certification_gate.py:890-929`] `evaluate_claim`'s only current
   consumer"* — "consumer" correctly excludes a function's own dedicated unit-test file, which by
   definition must call the function it tests. The shipped docstring uses a stronger, literal,
   different, and false claim ("call site anywhere in this repository") instead.
2. **The overclaim traces to a scoping error, not just imprecise wording.** `11-RESEARCH.md` §
   *"`evaluate_claim`'s only call site"* and `11-06-PLAN.md`'s "measured ground truth" both cite
   `grep -rn "evaluate_claim(" src/` — scoped to `src/` only, which correctly returns zero
   production call sites — and then generalize the finding to "the one call site anywhere in the
   repository" without a corresponding `tests/`-scoped grep. The literal claim written into the
   shipped module docstring exceeds what was actually measured.
3. **No gate in this phase would catch it, and none was built to.** The overclaim sits in
   free-floating module-docstring prose that precedes any constant assignment, not in a comment
   block or attribute docstring attached to a specific module-level constant — so it falls outside
   CONTROL-03's own swept surface by construction (D11-11 scopes the sweep to constant-plus-attached
   -claim only). The only test that touches this area of the docstring's *substance*
   (`test_no_production_module_imports_the_stream_identity_authority`) asserts the narrower, true
   claim ("no production module imports it"), not the broader, false one ("exactly one call site
   anywhere"). The phase's own `<how_to_verify_this_particular_phase>` brief specifically asked:
   *"does it now claim exactly what the new test enforces, or has it drifted into claiming more? An
   overstated comment here would reproduce the defect inside the fix."* Here it has.

This does not undo the substantive resolution: direction is chosen, stated once, the two Phase 9
passages genuinely agree with each other and with the (mostly accurate) canonical docstring, and the
absence of a production caller is genuinely pinned by a real, passing, non-vacuous test. But the
"single corrected passage" ROADMAP criterion 2 calls for is not fully accurate as shipped, and the
inaccuracy is of exactly the shape ("a claim broader than what any test verifies") this whole phase
exists to eliminate.

**Verdict: PARTIAL.** Substance resolved and reconciled; the canonical statement itself needs a
one-sentence correction before this criterion should be considered fully discharged.

---

## Claims I Could Not Confirm From a SUMMARY (none material)

- `11-08-VALIDATION.md`'s Validation Sign-Off states the full suite is not independently re-run by
  plan 11-08 itself, relying on the orchestrator's own subsequent full run. I did not re-run the
  full suite either, per this verification's own environment instruction (the orchestrator had
  already run it cleanly at 1282/0/418.70s immediately prior). This is a disclosed evidentiary gap
  in the phase's own record, not one I introduced, and it is explicitly flagged as such in
  `11-VALIDATION.md` itself rather than silently asserted — acceptable.

## Absences / Unasserted Directions Found

1. **The CONTROL-02 quantifier overclaim**, detailed above — the only material finding.
2. **Scope discipline — confirmed clean, not merely trusted.** Independently confirmed:
   `test_portfolio_purity.py` (19/19) and `test_stream_adapters_purity.py` still pass their exact-set
   closure pins; the two commits that edited production files
   (`64e51b0e2f`, `858717a12f`, `43fd5fe27f`, `5f6d161247`/`1be8ba67ea` test-only) change only
   comment/docstring lines in every production file touched — verified by diffing each commit and
   filtering non-comment `+`/`-` lines, all empty; the `aa4_*` module family was not swept (D11-11's
   stated scope); the worktree's untracked-file count matches the phase's own recorded 249 baseline
   (after removing two throwaway temp directories this verifier itself created).
3. No checkpoint record anywhere in the repository was read, touched, or re-ruled by this phase —
   confirmed by the phase's own disclosed grep (`grep -ci "checkpoint\|approved\|ruling"` → `0`) and
   independently re-run by this verifier with the same result.

## Recommendation on REQUIREMENTS.md

- **CONTROL-01**: tick `[x]`. Genuinely cross-checked, equal (not merely present), observed to fail
  on mutation, comment accurate.
- **CONTROL-03**: tick `[x]`. Continuous gate exists, non-vacuous in both required directions,
  demonstrably would have caught WARNING-1 against the real historical citation, and the real-surface
  sweep passes with all twelve measured hits dispositioned and disclosed.
- **CONTROL-02**: do **not** tick yet. Recommend a small follow-up (reword one sentence in
  `stream_identity_authority.py`'s module docstring, and propagate the correction to
  `11-06-PLAN.md`/`11-06-SUMMARY.md`/`11-08-PLAN.md`/`11-CONTROL-DECISIONS.md`'s quoted copies) before
  checking the box. This is a small, well-scoped, low-risk fix — not a re-opening of the direction
  decision (D11-05 stands; test-tier-only consumption is still correct) — and does not require a new
  gap-closure wave's worth of work, but it should not be silently accepted, since accepting it
  silently would be exactly the failure mode this phase exists to close.

---

## VERIFICATION PARTIAL

CONTROL-01 and CONTROL-03 are fully verified against the tree, with tests read and run, not merely
trusted. CONTROL-02 is substantively resolved — direction chosen, stated once, the two named Phase 9
passages genuinely reconciled and agreeing, the absence of a production caller genuinely pinned by a
non-vacuous test — but its canonical docstring passage contains one checkably false, unenforced
sentence ("`evaluate_claim` has exactly one call site anywhere in this repository") that overclaims
beyond what any test in the repository verifies, sourced from a `src/`-only grep generalized to
"anywhere" without re-measuring against `tests/`. A more accurate phrasing was already available
elsewhere in this phase's own planning documents ("only current consumer") and was not used. This is
a small, disclosed, easily-fixed defect, not a structural failure of the phase's design or gates —
but per this phase's own stated purpose, it should be corrected and the correction disclosed before
CONTROL-02 is ticked in REQUIREMENTS.md.

---

## Gap Resolution (appended after verification, 2026-09-05)

Appended by the execute-phase orchestrator. **The verifier's report above is unmodified** apart from
the frontmatter `status` and `gaps[].status` fields. Its finding stands as written; this section
records what was done about it.

### The finding

The verifier found that `src/hayes_verify/stream_identity_authority.py`'s CONTROL-02 canonical
statement claimed `evaluate_claim` has *"exactly one call site anywhere in this repository"*. That is
checkably false, and no test enforced it. Root cause: `11-RESEARCH.md` measured with a grep scoped to
`src/`, and the finding was then generalised to "anywhere" without re-running it against `tests/`.

This is the phase's own defect class — a claim broader than what any test verifies — reproduced
inside the phase's remediation. Finding it is exactly what the verification pass is for.

### Re-measured by the orchestrator

```
grep -rn "evaluate_claim(" src/ | grep -v "def evaluate_claim"   -> 0     (production callers)
grep -rc "evaluate_claim(" tests/                                 -> 15 + 2 = 17 call sites
```

The narrower claim was true all along; only the "anywhere" quantifier layered on top of it was false.

### What was changed

| Artifact | Change | Commit |
|---|---|---|
| `src/hayes_verify/stream_identity_authority.py` | Canonical statement now asserts only what is enforced: no module under `src/hayes_verify/` imports or calls `evaluate_claim`; every call site lives under `tests/`. Names the enforcing test. Docstring-only — 0 code lines changed. | `06e008fd5b` |
| `09-CONTEXT.md` | The one reconciled passage corrected to match. Nothing else in the file touched. | `bf06b5c8d2` |
| `11-CONTROL-DECISIONS.md` | Overclaim corrected in both sites; new § Section 7 discloses the error, how it was found, the disproving measurement, and the true claim. | `bf06b5c8d2` |
| `09-02-PLAN.md` | Checked — never carried the overclaim. No edit. | — |

`11-06-PLAN.md`, `11-06-SUMMARY.md` and `11-08-PLAN.md` still carry the original wording and were
**deliberately left unedited**: they are historical execution records of what was done at the time,
and § Section 7 is what makes the record honest. This follows the project's existing split between
rewriting a canonical statement (D11-07) and preserving an execution record (Phase 6 precedent).

### Verification of the fix

- All three passages — production docstring, `09-CONTEXT.md`, `11-CONTROL-DECISIONS.md` — read side
  by side and agree: *no production module calls `evaluate_claim`; every call site lives under
  `tests/`*, enforced by
  `tests/test_stream_identity_authority.py::test_no_production_module_imports_the_stream_identity_authority`.
- `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py tests/test_stream_identity_authority.py tests/test_portfolio_purity.py -q` -> **48 passed**.
- Full suite before the fix: **1282 passed, 0 failed** in 418.70s, run with nothing else executing.
- Protected worktree preserved: 7 modified tracked / 249 untracked.

### Residual

The corrected claim is enforced by a named test. The `"anywhere in this repository"` phrasing is not
itself pinned against reintroduction — the verifier noted a regression test for that would be
consistent with the phase's purpose but is not required by ROADMAP criterion 2. Recorded here as a
known residual rather than closed silently.
