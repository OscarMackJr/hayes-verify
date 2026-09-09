---
phase: 14-v1-0-debt-triage
plan: 12
subsystem: testing
tags: [governance-gate, fence-parsing, pytest, ast, markdown]

requires:
  - phase: 14-v1-0-debt-triage
    provides: "14-VERIFICATION.md's gaps_found 5/7 report, naming CR-01/WR-01's untested info-string
      fence form (GC-01) and classify_checkpoint_section's independent fence-blindness (GC-02) as
      the phase's two remaining blockers"
provides:
  - "A fence mask, in both governance gate files, that recognises an info-string, tilde-with-info,
    nested, indented, or unclosed-at-EOF opener, with the closing delimiter kept strictly bare"
  - "classify_checkpoint_section and the text handed to _looks_like_a_ruling_attempt, fence-aware
    on the section body, independent of the opener fix"
  - "A written disposition for all 14 findings of 14-REVIEW-GAPCLOSURE.md, self-counted 14 14"
  - "ROADMAP.md's 14-09/14-10 false closure claims corrected in place, with a dated correction"
affects: [phase-14-verification, phase-14-security]

tech-stack:
  added: []
  patterns:
    - "Fence mask specification tables (_FENCE_SPEC_CASES) declared independently in each
      governance test module's own namespace, never shared or compared against a sibling copy"
    - "Reason-discriminating resolution-failure probes (_resolution_failure_message) replacing
      bare-boolean fail-swallowing helpers"

key-files:
  created:
    - .planning/phases/14-v1-0-debt-triage/14-REVIEW-GAPCLOSURE-DISPOSITIONS.md
    - .planning/phases/14-v1-0-debt-triage/deferred-items.md
  modified:
    - tests/test_governance_coverage_phase_fourteen_checkpoint.py
    - tests/test_governance_coverage_phase_fourteen_debt_closure.py
    - tests/test_aa4_evidence_contract.py
    - .planning/ROADMAP.md

key-decisions:
  - "GC-11 dispositioned accept for the duplicated mutation table's structural half; its one
    observable consequence (the weaker control_id regex) is closed by name in the same row"
  - "GC-05's and GC-08's own suggested review fixes were measured wrong and not adopted verbatim;
    a working replacement was substituted in each case, recorded in the disposition record"
  - "The credential-sweep failure discovered by the one authorised full-suite run is a pre-existing,
    untracked, out-of-scope artifact; not fixed, logged to deferred-items.md, suite not re-run"

requirements-completed: [DEBT-02]

duration: (see Performance below)
completed: 2026-09-09
---

# Phase 14 Plan 12: Wave-12 Gap Closure Summary

**Both governance-gate fence masks repaired over five delimiter forms (info-string, tilde-with-
info, nested, indented, unclosed-at-EOF), `classify_checkpoint_section` made fence-aware on the
section body independent of the opener fix, all 14 `14-REVIEW-GAPCLOSURE.md` findings
dispositioned in a standalone record, and `ROADMAP.md`'s false CR-01/WR-01 closure claims
corrected in place.**

## Performance

- **Tasks:** 4 completed
- **Files modified:** 3 test files, 1 tracking file (`ROADMAP.md`)
- **Files created:** 2 (the disposition record, `deferred-items.md`)
- **Full-suite run:** one authorised run, `361.57s` (0:06:01)

## Accomplishments

- Both fence trackers (`tests/test_governance_coverage_phase_fourteen_checkpoint.py` and
  `tests/test_governance_coverage_phase_fourteen_debt_closure.py`) now recognise an info-string,
  tilde-with-info, nested, indented, or unclosed-at-EOF fence opener, while the closing delimiter
  stays strictly bare (the CommonMark rule, load-bearing against the inversion direction).
- `classify_checkpoint_section` and `_checkpoint_sections`' call to `_looks_like_a_ruling_attempt`
  are fence-aware on the section body via a new `_unfenced_text` helper, closing GC-02
  independently of the opener fix.
- The real, committed `14-06-SUMMARY.md` goes from 189 masked lines / 12 hidden headings to 97
  masked / 0 hidden, without that file being edited.
- Seven more findings closed in the debt-closure gate (GC-03, GC-04, GC-07, GC-09, GC-12, GC-14)
  and checkpoint gate (GC-10, GC-13); three closed in the evidence-contract file (GC-05, GC-06,
  GC-08); GC-11's material half closed, structural half accepted with a stated rationale.
- `14-REVIEW-GAPCLOSURE-DISPOSITIONS.md` created: all 14 findings dispositioned, self-count `14 14`.
- `ROADMAP.md`'s Plans-list entries for plans `14-09` and `14-10` corrected in place with dated
  `Corrected 2026-09-09` clauses; `14-11`'s checkbox ticked; `14-12`'s own entry added (unticked).
- The phase's third and final authorised full-suite run: `1340` collected (matching the derivation),
  `1339` passed, `1` failed for a reason unrelated to this plan's edits (logged, not fixed).

## Task Commits

Each task was committed atomically:

1. **Task 1: Repair the checkpoint gate** - `53c03c634a` (test)
2. **Task 2: Repair the debt-closure gate** - `4b3cf9cb03` (test)
3. **Task 3: Close the evidence-contract findings** - `9583462440` (test)
4. **Task 4a: Dispositions + ROADMAP correction** - `730aef8b59` (docs)
4. **Task 4b: Full-suite run record + deferred item** - `9b6a031bbf` (docs)

**Plan metadata:** (this commit, following this SUMMARY)

## Files Created/Modified

- `tests/test_governance_coverage_phase_fourteen_checkpoint.py` - `_FENCE_OPEN_RE`, `_unfenced_text`,
  GC-10/GC-13 fixes, four new tests (9 collected, was 5)
- `tests/test_governance_coverage_phase_fourteen_debt_closure.py` - its own `_FENCE_OPEN_RE`, GC-03
  `_resolution_failure_message`, GC-04 sentence-scoped claim gate, GC-07/09/12/14 fixes, four new
  tests (12 collected, was 8)
- `tests/test_aa4_evidence_contract.py` - GC-06 shared AST helper + new sibling pin, GC-05
  CWD-independent traversal targets, GC-08 honest sweep name, GC-11 anchored `control_id` (18
  collected, was 17)
- `.planning/phases/14-v1-0-debt-triage/14-REVIEW-GAPCLOSURE-DISPOSITIONS.md` - new, all 14 findings
- `.planning/phases/14-v1-0-debt-triage/deferred-items.md` - new, the credential-sweep finding
- `.planning/ROADMAP.md` - corrected Plans-list entries, ticked `14-11`, added `14-12` entry

## RED Captures (Task 1 - Fence Gate Repair, ORIGINAL defect shape, pre-fix)

Captured against the tracked module before any change, per this task's mandatory step 1.

**(a) Fabrication, info-string fence:**

```
sections found: 2
  '## Task 3 -- Checkpoint Status' -> NOT PERFORMED   (real)
  '## Task 9 -- Checkpoint Status' -> RULED            (fabricated, from inside the fence)
```

**(b) Inversion, info-string fence before a real heading:**

```
lines:            '```python'  -> mask False   (opener missed)
                  "print('hi')" -> mask False   (fence body exposed)
                  '```'         -> mask True    (close read as OPEN)
                  '## Task 3 -- Checkpoint Status' -> mask True   (real heading suppressed)
sections found: 0
```

**(c) GC-02, bare fence quoting a ruling inside a genuine section:**

```
sections found: 1
classification: RULED   (fabricated -- no ruling given, only an illustrative fenced example)
```

**Post-fix measurement on the real, committed `14-06-SUMMARY.md`:**

| | lines | masked | hidden headings |
|---|---|---|---|
| Before | 413 | 189 | 12 |
| After | 413 | 97 | 0 |

**Corpus sweep, both before and after the fix, over every `*-SUMMARY.md` in the phase directory:**
exactly one checkpoint-headed section found in the whole corpus, `14-02-SUMMARY.md`, classifying
`RULED` — the genuine developer ruling, untouched and unperturbed by this plan's repair.

## RED Captures (Task 2 - Debt-Closure Gate Repair, ORIGINAL defect shape, pre-fix)

```
info-string fenced impostor row IDs: ['V1-01', 'V1-91']
tilde-with-info-fenced impostor row IDs: ['V1-01', 'V1-91']
bare-fenced impostor row IDs (control): ['V1-01']
terminator-less row silently dropped -> ['V1-01']
```

**Post-fix, live `14-DEBT-CLOSURE.md` parse (unchanged in meaning):** `19` rows, `19` distinct IDs,
`Counter({'already-closed-deliberately': 9, 'discharged': 8, 'accept': 2})`.

**GC-03's three failure messages, post-fix, each containing its control's own asserted substring:**

```
control1: citation names a file that does not exist: tests/test_does_not_exist.py::test_nothing
control2: citation names a function not defined at module level in
          tests/test_aa4_run_orchestration.py: tests/test_aa4_run_orchestration.py::
          test_this_function_was_never_written
control5: citation escapes tests/ after Path.resolve() (WR-07's containment fix):
          tests/../../etc/passwd.py::test_nothing resolves to
          C:\temp\standars\etc\passwd.py
```

**GC-04's qualified/unqualified verdicts:** all four synthetic overclaims caught
(`[True, True, True, True]`); all three real qualified forms not caught (`[False, False, False]`).

**Cross-import check (both directions):** `0` occurrences of an `import`/`from` statement naming
the sibling module, in either file.

## RED Captures (Task 3 - Evidence-Contract Findings, ORIGINAL defect shape, pre-fix)

**(a) GC-06, the asymmetry — the current, unstrengthened check does not raise against a
`registry=None` mutation:**

```
(a) current check: registry in keyword_names -> True (mutation to None would still satisfy this
    -- the pin never inspects the value)
```

**(b) GC-06, the missing half — zero structural pins on `evidence_record_errors` before this plan:**

```
(b) structural pin functions naming evidence_record_errors: 0
```

**(c) GC-05, the CWD dependence:**

```
(c) in repo root: True
(c) elsewhere (cwd=C:/temp): False
```

**(d) GC-11's material half, the two differing `control_id` expectations at HEAD:**

```
:153  r"does not match '\^EMS-CTRL-"                    (unanchored, the weaker copy)
:269  "does not match '^EMS-CTRL-[0-9]{3}$'"             (fully anchored)
```

**Post-fix, the strengthened pin genuinely fires against the `registry=None` mutation:**

```
raised (validate_evidence_record): validate_evidence_record: registry= is present but hard-coded
  to None -- the keyword-name-only check this pin used to be would not have caught this
raised (evidence_record_errors): evidence_record_errors: registry= is present but hard-coded to
  None -- the keyword-name-only check this pin used to be would not have caught this
```

**The cited name survives** (`14-DEBT-CLOSURE.md`'s V1-12 citation): `--collect-only -k
"constructs_its_validator_with_the_registry_kwarg"` collects 2, one of which is exactly
`test_validate_evidence_record_constructs_its_validator_with_the_registry_kwarg`. The closure
record's own citation resolver test (`test_every_discharged_row_cites_a_resolvable_test`) reports
`1 passed`.

`src/` unchanged: `git diff --quiet -- src/` exits `0`.

## Verification (plan `<verification>` steps 1-9)

1. **Three edited files, targeted:** `39` collected (`9 + 12 + 18`), all passing.
2. **Full-suite attestation:** see § Full-Suite Run below.
3. **Destructive-command scan** over `14-12-PLAN.md`: `destructive-git-lines 0`.
4. **Interpreter-binding scan**, run from a scratchpad script per this plan's own instruction
   (the naive one-liner form is fragile under shell quoting, as `14-11` recorded): scoped to
   genuine command spans (`<automated>` blocks and backtick-delimited inline code), rather than to
   whole lines, because a whole-line scan false-positives on prose mentioning `pytest.raises` or
   `-m pytest -q` as a legitimate module argument. Over genuine command spans:
   `unbound-interpreter-lines 0`.
5. **Worktree baseline** (T-1-11), evaluated after this plan's commits: `untracked 253 (>=245:
   True)`, `wave2d_modified_tracked 7 (==7: True)`.
6. **The repaired sweep over the real corpus:**
   `-k "claims_a_ruling_without_a_verbatim_response or hides_no_real_heading"` → `2 passed`.
7. **This SUMMARY's own checkpoint-section count:** deliberately designed to be `0` by never using
   the literal word "checkpoint" in any Markdown heading line in this document (every reference to
   "the checkpoint gate" in this file appears only in body prose, never in a `#`-prefixed line).
   This is the correct way to satisfy the check: this document's RED captures above *do* quote
   `RULED` and `DEVELOPER RESPONSE (VERBATIM):`, inside fenced code blocks, but because no heading
   here contains "checkpoint", `_checkpoint_sections` never treats any section of this file as a
   checkpoint-headed candidate in the first place — the fabrication and the raise-on-malformed
   paths described in Tasks 1-2 above are both avoided by construction, not by coincidence. Probe
   result: `checkpoint-sections 0`.
8. **The disposition record's self-count:** `14 14`; every cited test name (spot-checked from the
   table above) appears in the three-file `--collect-only` listing (`39` collected).
9. **`.planning/STATE.md`'s SHA-256 and disclosure probe, re-run last:**
   `state-sha256 281b363cfb62bfa996a8388a009313bc8d8bfed87738f861c8f57fff0bcebd92` (identical
   before and after this plan's every commit — no task in this plan touches this file at all),
   `total_plans 135 completed_plans 136 percent 100`, `impossible True`, `disclosure-present True`.

## Full-Suite Run

**Derivation, from measured per-file counts, not transcribed from the plan:**

| Input | Value |
|---|---|
| Standing figure (plan `14-11`, prior HEAD) | `1331` passed |
| Three-file baseline (pre-wave, `5 + 8 + 17`) | `30` |
| Three-file total, measured this session (`9 + 12 + 18`) | `39` |
| Delta | `+9` |
| Derived expectation | `1331 + 9 = 1340` |

No other pytest process was confirmed live in this tree before the run (no `python.exe` process
listed by `tasklist`) — an operational precaution, not a claimed mitigation (T-14-96 stays
`accept`).

**The run:** `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp`, executed exactly
once. Final summary line, verbatim:

```
1 failed, 1339 passed in 361.57s (0:06:01)
```

Exit code: non-zero (one failure).

**Reconciliation:** `1339 + 1 = 1340` collected, exactly matching the derived expectation. The
*count* reconciles perfectly. The *pass rate* does not: `1339 passed` against the plan's stated
expectation of `1340 passed, 0 failed`. This is a genuine, investigated divergence, not papered
over:

- **Failing test:** `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
- **Reason:** its exact-skip pin (`_PINNED_UNREADABLE_PATHS`) tripped on
  `.pytest-temp-verify4/test_every_sealed_record_passecurrent`, a Windows symlink inside an
  **untracked** directory (`git status --porcelain` shows `?? .pytest-temp-verify4/`) left in the
  working tree by a prior `/gsd:verify-work` session that ran pytest with a non-default
  `--basetemp=.pytest-temp-verify4` (this repository's own `pyproject.toml` pins
  `--basetemp=.pytest-temp`, without the `-verify4` suffix). The directory's modification time
  (2026-09-08 20:06) predates this plan's first commit.
- **Why out of scope:** none of this plan's three edited files touch
  `tests/test_aa4_suite_credential_sweep.py`, `_PINNED_UNREADABLE_PATHS`, or anything that would
  create or remove `.pytest-temp-verify4/`. Per the executor's scope-boundary discipline, this is
  logged rather than fixed: see `.planning/phases/14-v1-0-debt-triage/deferred-items.md` § D1 for
  the full investigation.
- **Not re-run.** Per this plan's own action text, a second run is a new budget decision, not this
  task's to make; the suite is not re-run to see whether the failure clears.

**Skip observation, evidence update only (per `14-11`'s own precedent for V1-15):** the fsmonitor
gate's own test collected and ran without being reported as skipped in this run's output (it is
not among the failures above). This is an evidence update, not a disposition change — V1-15's
2026-09-08 `accept with residual stated` ruling stands untouched.

**Blast-radius files** (`<measured_facts>` item 13's five-file set) pass in isolation:
`63 passed` (`tests/test_lint_line_length_regression.py`, `tests/test_aa4_suite_lint.py`,
`tests/test_aa4_real_evidence_purity.py`, `tests/test_d8_closure_structural_map.py`,
`tests/test_aa4_fixture_evidence_provider.py`).

**Frozen surfaces unchanged:** `git diff --quiet -- pyproject.toml schemas/ contracts/
.planning/milestones/v1.0-MILESTONE-AUDIT.md .planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md
.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md
.planning/phases/14-v1-0-debt-triage/14-06-SUMMARY.md` exits `0`.

**ROADMAP.md byte profile:** before `crlf 491 bare_cr 2 bare_lf 3`; after `crlf 506 bare_cr 2
bare_lf 3` (15 whole lines added, both invariants preserved). Edits performed by raw-byte
read/substitute/write, never by a line-oriented tool, per this plan's own binding instruction.

**No SDK tracking verb invoked anywhere in this plan.** No `state.*` verb, no
`roadmap.update-plan-progress`, no `requirements.mark-complete` call was made at any point in this
plan's execution. Reason: `<measured_facts>` item 11 records that every one of these regenerates
`.planning/STATE.md`'s disclosed `progress:` block (including on no-ops and failures), or injects a
bare LF into `.planning/ROADMAP.md` on every call — both measured, both repeatable, both forbidden
here. `ROADMAP.md`'s Plans-list correction and `14-11`'s tick were made by direct, raw-byte edit
instead; `.planning/STATE.md` was not opened for writing at all.

## Decisions Made

- **GC-11 dispositioned `accept`** for the duplicated mutation table's structural half (hoisting it
  to a shared constant risks repeating the exact drift being fixed, under this plan's own time
  pressure); its one *observable* consequence — the weaker `control_id` regex — is closed by name
  in the same disposition row, not silently left with the accept.
- **Two of the review's own suggested fixes were measured wrong and not adopted verbatim**
  (GC-04's replacement regex ships RED against the module's own qualified `__doc__`; GC-05's
  suggested `"../schemas"` payload resolves back onto the frozen bundle itself and never raises the
  exception the test asserts). Working replacements were substituted in each case and the
  divergence recorded in the disposition record's own "review measured wrong" section, per the
  same discipline `<measured_facts>` items 4 and 5 apply to GC-02 and GC-04.
- **GC-08's non-vacuity bar is deliberately asymmetric across `_DUPLICATE_SEARCH_DIRS`**: `schemas`
  and `tests` must each contribute a discovered `.json` file (they measurably do); `src` is held
  only to "the directory exists and is walked," because it measurably contains zero `.json` files
  today. Requiring the stronger bar for `src` would make the renamed test permanently fail against
  a directory searched for forward-looking safety, not because it holds data today. Documented in
  the test's own docstring rather than silently narrowed.
- **The credential-sweep failure discovered by the one authorised full-suite run is dispositioned
  as an out-of-scope, pre-existing finding**, logged to `deferred-items.md` rather than fixed or
  papered over, and the suite is not re-run.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Ruff `ISC004` on the debt-closure test's `real_qualified_forms` tuple**
- **Found during:** Task 2, after adding GC-04's `test_the_citation_resolvers_own_claim_matches_what_it_enforces` rewrite
- **Issue:** An implicitly-concatenated multi-line string literal inside a tuple literal without its own parentheses tripped `ruff`'s `ISC004` ("did you forget a comma?").
- **Fix:** Wrapped the two-line string in its own parentheses.
- **Files modified:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py`
- **Verification:** `./.venv/Scripts/ruff.exe check tests/test_governance_coverage_phase_fourteen_debt_closure.py` reports no findings.
- **Committed in:** `4b3cf9cb03` (Task 2 commit)

**2. [Rule 1 - Bug] Two over-length lines in the checkpoint gate's new fence-form test**
- **Found during:** Task 1's own 100-character line-length acceptance criterion
- **Issue:** Two `f"..."` string literals for the info-string and tilde-with-info fence fixtures exceeded 100 characters.
- **Fix:** Wrapped both in parenthesized multi-line string construction.
- **Files modified:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py`
- **Verification:** Maximum line length measured at `100`.
- **Committed in:** `53c03c634a` (Task 1 commit)

**3. [Rule 4-adjacent, resolved without escalation] GC-08's non-vacuity fix, as literally
instructed, conflicts with measured reality**
- **Found during:** Task 3, implementing GC-08's "make the non-vacuity block iterate every entry"
- **Issue:** The plan's action text asks for non-vacuity to be asserted for every entry of
  `_DUPLICATE_SEARCH_DIRS`, including `src`. Measured directly (`find src -iname "*.json"`): `src`
  contains **zero** `.json` files anywhere in this tree. A literal every-directory "at least one
  file discovered" bar would make the renamed test permanently fail, not because of a defect this
  plan introduced, but because `src` was never populated with JSON in the first place.
- **Resolution:** Split the non-vacuity bar into two tiers, both closing the review's stated
  concern without breaking the suite: every searched directory must genuinely *exist and be
  walked* (closing "a misspelled or removed directory silently contributes zero files"); `schemas`
  and `tests` are additionally held to "contributed at least one discovered file," which they
  measurably satisfy; `src` is not, and this is stated in the test's own docstring rather than
  silently narrowed or hidden. This did not require a Rule 4 architectural-decision checkpoint
  because no new table, service, or schema was introduced — only the shape of an existing
  in-test assertion, within the file this task already owns.
- **Files modified:** `tests/test_aa4_evidence_contract.py`
- **Verification:** `18 passed`, 0 failed; the renamed test's docstring records the measurement and
  the reasoning.
- **Committed in:** `9583462440` (Task 3 commit)

---

**Total deviations:** 2 auto-fixed (Rule 1, both mechanical lint/line-length fixes), 1 resolved
in-scope adjustment (GC-08's non-vacuity bar, documented rather than escalated).
**Impact on plan:** None affect correctness or scope; all three are documented, verifiable, and
narrower than a Rule 4 architectural change would require.

## Issues Encountered

The one authorised full-suite run surfaced a genuine, pre-existing, out-of-scope test failure
(`tests/test_aa4_suite_credential_sweep.py`) caused by an untracked leftover directory from a prior
verification session. See § Full-Suite Run above and `deferred-items.md` § D1 for the full
investigation. Not resolved by this plan; not papered over.

## Known Stubs

None. No file created or modified by this plan carries a hardcoded empty value, placeholder text,
or an unwired data source.

## Threat Flags

None. This plan adds no new network endpoint, auth path, file-access pattern, or trust-boundary
schema change; every file it touches is a test file or a planning-tracking document, and the
threat model already covers all fourteen findings by threat ID (T-14-76 through T-14-103).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- All 14 findings of `14-REVIEW-GAPCLOSURE.md` carry a written disposition; both blockers
  `14-VERIFICATION.md` named are closed with a named enforcing check.
- `ROADMAP.md`'s Plans-list no longer asserts a false closure for `14-09`/`14-10`; the Phase 14
  checkbox remains unticked, deliberately, per this plan's own scope. Phase completion is
  `/gsd:verify-work`'s call.
- **Outstanding, unresolved by this plan:** the `.pytest-temp-verify4/` untracked artifact
  (`deferred-items.md` § D1) should be cleaned up or its symlink added to
  `_PINNED_UNREADABLE_PATHS` with its own reasoned edit before the phase's next full-suite
  attestation is trusted to read `0 failed`.
- `/gsd:secure-phase 14` remains outstanding per `.continue-here.md`'s own next-action note
  (`workflow.security_enforcement=true` and no `14-SECURITY.md` exists) — unaffected by this plan.

---
*Phase: 14-v1-0-debt-triage*
*Completed: 2026-09-09*

## Self-Check: PASSED

All seven files (three edited test files, the two created planning documents, this SUMMARY, and
`.planning/ROADMAP.md`) confirmed present on disk. All five task commit hashes
(`53c03c634a`, `4b3cf9cb03`, `9583462440`, `730aef8b59`, `9b6a031bbf`) confirmed present in
`git log --oneline --all`.
