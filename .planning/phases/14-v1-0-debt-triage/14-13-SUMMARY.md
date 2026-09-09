---
phase: 14-v1-0-debt-triage
plan: 13
subsystem: testing
tags: [governance-gate, mutation-testing, commonmark, ast, pytest]

requires:
  - phase: 14-v1-0-debt-triage (plan 14-12)
    provides: the fence-aware checkpoint and debt-closure gates this plan repairs and mutation-tests
provides:
  - CommonMark 0-3-space indent binding for both marker/heading scans and both fence openers
  - 14 negative-and-positive fence spec cases per gate (5 new negatives), each the sole killer of one mutant
  - A reusable mutation harness (tests/test_governance_gate_mutation_kills.py) and kill ledger
  - A relative-import-aware _import_targets in both purity test files, closing a fail-open gate
  - A genuine fenced regression pin in 14-DEBT-CLOSURE.md with shell-quoting-safe self-count commands
  - Written disposition of all 18 14-REVIEW-WAVE12.md findings
  - A corrected ROADMAP.md Plans-list entry (third occurrence of the five-form overclaim, now fixed)
affects: [14-v1-0-debt-triage verification, any future wave touching these two governance gates]

tech-stack:
  added: []
  patterns:
    - "Mutation-kill acceptance bar: every added/repaired control must be shown to kill a named mutant, not merely pass"
    - "CommonMark 0-3-space indent binding applied uniformly to marker scans, heading scans, and fence openers"
    - "In-process test-suite mutation harness (apply_mutant contextmanager + run_module_tests), never nested pytest"

key-files:
  created:
    - tests/test_governance_gate_mutation_kills.py
    - .planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md
    - .planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE12-DISPOSITIONS.md
  modified:
    - tests/test_governance_coverage_phase_fourteen_checkpoint.py
    - tests/test_governance_coverage_phase_fourteen_debt_closure.py
    - tests/test_aa4_evidence_contract.py
    - tests/test_aa4_live_runtime_purity.py
    - .planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md
    - .planning/ROADMAP.md

key-decisions:
  - "GD-02's own suggested four-space leg repair is wrong once the opener is bound to 0-3 spaces; three spaces is the measured-correct repair"
  - "GD-05's pin is added, not the claim deleted, but only after repairing the record's own two self-count commands in the same edit, which the pin would otherwise silently break"
  - "The mutation harness builds the backtick character via chr(96) rather than embedding it literally in a -c argument, after measuring that a literal backtick breaks under both Bash and PowerShell shell quoting"
  - "GD-18 dispositioned accept, consistent with plan 14-12's GC-11 precedent for the identical structural concern"
  - "GD-13, GD-16, GD-17 dispositioned closed via structural/documentation fixes rather than a new dedicated regression test, stated plainly rather than citing a check that does not exist"

requirements-completed: [DEBT-02]

duration: ~3h
completed: 2026-09-09
---

# Phase 14 Plan 13: Wave-13 Gap Closure Summary

**Both governance gates now bind CommonMark's 0-3-space indent limit uniformly, carry 14
fence-spec cases each (5 negative, previously 0), and every added/repaired control is proved to
kill a named mutant by a standing harness (`tests/test_governance_gate_mutation_kills.py`) rather
than merely passing a suite — closing all five BLOCKER findings `14-REVIEW-WAVE12.md` opened
against wave 12's own governance gates, plus 13 warning/info findings, with the mutation-kill
table as this plan's principal deliverable.**

## Performance

- **Tasks:** 5 completed
- **Files modified:** 6 (2 gate test files, 2 purity test files, 1 governance record, 1 ROADMAP)
- **Files created:** 3 (the mutation harness, the mutation ledger, the disposition record)
- **Commits:** 6 (one per task, plus one Rule-1 line-length fix discovered by Task 5's own
  blast-radius sweep)

## RED Captures (Original Defect Shape, Pre-Fix, Verbatim)

### Task 1 — the four-state governance gate

**(a) GD-01 indented fixture:**
```
sections found: 1
classification: RULED
byte-equivalent fenced form RAISES: malformed checkpoint section, no recognisable field marker: '## Task 3 -- Checkpoint Status'
```

**(b) leg 4, fence-awareness DISABLED (all-`False` mask):**
```
sections = 1 (assertion expects 1)
```

**(c) whole suite under a lenient-closer mutant:**
```
9 run, 0 failures
```

### Task 2 — debt-closure gate

**(a) leg 4 fixture scanned raw:**
```
raw row-shaped lines: 1 (review says should be 2, is 1)
parsed ids (fence-aware): ['V1-01']
parsed ids with fence-awareness DISABLED: ['V1-01'] (identical to above == vacuous)
```

**(b) whole suite under a lenient-closer mutant:**
```
12 run, 0 failures
```

**(c) `14-DEBT-CLOSURE.md` measured raw/parsed/masked:**
```
raw row-shaped = 19  parsed = 19  masked row candidates = 0  (docstring claims a pin -- absent)
```

**(d) fence-blind mutant vs. `test_the_closure_record_covers_all_nineteen_items`:**
```
test_the_closure_record_covers_all_nineteen_items PASSES under fence-blind mask (should fail once pin lands)
```

### Task 3 — import-purity gate and freeze-pin control

**(a) `_import_targets` (evidence-contract), five forms:**
```
'import hayes_verify.contracts'        -> {'hayes_verify.contracts'}
'from hayes_verify import contracts'   -> {'hayes_verify.contracts', 'hayes_verify'}
'from . import contracts'              -> set()                                      MISSED
'from .contracts import CONTRACTS_DIR' -> {'contracts.CONTRACTS_DIR', 'contracts'}    MISSED
'from .provenance import build_provenance' -> {'provenance', 'provenance.build_provenance'} MISSED
```

**(b) `_import_targets` (live-runtime-purity's own copy) — identical result, same three forms MISSED.**

**(c) freeze-pin control against a stub echoing the pin back
(`frozen_schema_sha256 = lambda name: pinned_schema_sha256(name_to_freeze_key[name])`):**
```
freeze-pin control PASSES unchanged with frozen_schema_sha256 stubbed to echo pin (the exact degradation)
```

## Mutation-Kill Table (Principal Deliverable)

All eight mutants, applied by `tests/test_governance_gate_mutation_kills.py`, killed by name, with
the observed failure message verbatim from the run (identical to `14-MUTATION-LEDGER.md`'s own
table):

| ID | Mutant | Surface | Killer | Observed message (verbatim) |
|---|---|---|---|---|
| M-01 | fence_blind | `_fenced_line_mask`, both gates | `test_the_fence_mask_conforms_to_the_declared_specification` (each module) | `fence mask spec case 'bare_backtick' did not conform to its declared specification` |
| M-02 | lenient_closer | `_fenced_line_mask`, both gates | same test, each module | `fence mask spec case 'info_string_line_does_not_close_a_fence' did not conform to its declared specification` |
| M-03 | cross_character_closer | `_fenced_line_mask`, both gates | same test, each module | `fence mask spec case 'closer_of_the_other_character_does_not_close' did not conform to its declared specification` |
| M-04 | two_character_run | `_fenced_line_mask`, both gates | same test, each module | `fence mask spec case 'two_backticks_are_not_a_fence' did not conform to its declared specification` |
| M-05 | backtick_in_info_string | `_fenced_line_mask`, both gates | same test, each module | `fence mask spec case 'backtick_in_a_backtick_info_string_is_not_an_opener' did not conform to its declared specification` |
| M-06 | unbounded_opener_indent | `_fenced_line_mask`, both gates | same test, each module | `fence mask spec case 'four_space_indent_is_code_not_a_fence' did not conform to its declared specification` |
| M-07 | unbounded_marker_scan | `_marker_line_re`, checkpoint gate | `test_the_marker_scan_declines_an_indented_code_block` | `leg 1: an indent-4 marker line (CommonMark code, not a record line) was accepted -- the unbounded_marker_scan mutant (M-07) would survive this` |
| M-08 | drop_node_level | `_import_targets`, both purity files | `test_the_import_target_extractor_resolves_relative_imports` (each file) | `'from . import contracts\n': expected {'hayes_verify.contracts', 'hayes_verify'} to be a subset of set() -- a relative import form escaped resolution` |

**Additional M-01 fact, measured, not this table's primary killer:** under `fence_blind`,
`test_the_closure_record_covers_all_nineteen_items` also now fails (verbatim:
`row-shaped line missing its trailing pipe terminator: '| V1-91 | live regression pin (GD-05) |
not-a-real-row | This line is deliberately fenced. It is'`) — the live-corpus kill
`<measured_facts>` item 8 of `14-13-PLAN.md` measured did NOT happen before this plan.

**Task 1's own seven-mutant demonstration** (checkpoint gate alone, before Task 4's harness
existed) reproduces the same seven kills listed above (M-01 through M-07 as applicable to the
checkpoint module), confirming the repair independently of the harness.

**Task 2's own six-mutant demonstration** (debt-closure gate alone) reproduces M-01 through M-06
for that module, plus the additional M-01 fact above.

**Task 3's own drop_node_level demonstration**, both files:
```
MUTANT drop_node_level in evidence_contract:
  KILLED BY: test_module_does_not_import_contracts_or_any_first_party_module -> non-vacuity: 'from . import contracts\n' produced no first-party offender
  KILLED BY: test_the_import_target_extractor_resolves_relative_imports -> 'from . import contracts\n': expected {...} to be a subset of set() -- a relative import form escaped resolution
MUTANT drop_node_level in live_runtime_purity:
  KILLED BY: test_runtime_does_not_import_the_git_provider -> non-vacuity: 'from . import aa4_git_object_provider\n' produced no first-party offender
  KILLED BY: test_the_import_target_extractor_resolves_relative_imports -> ... a relative import form escaped resolution
```

**GD-10's post-fix demonstration** (the stub that fooled the old control):
```
GD-10 demonstration: freeze-pin control now RAISES with stub: frozen_schema_sha256 did not track a mutation to _read_schema_bytes' own output -- it is not deriving its digest from the schema file's current bytes
```

## Harness-Can-Fail Demonstration

In a scratchpad copy of `tests/test_governance_coverage_phase_fourteen_checkpoint.py` (never
written to `tests/`), the `info_string_line_does_not_close_a_fence` spec case — M-02's sole named
killer — was deleted. Re-running the harness's own kill logic against that copy:

```
CONFIRMED: M-02 (lenient_closer) SURVIVES in the weakened scratchpad copy -- named killer
'test_the_fence_mask_conforms_to_the_declared_specification' did not fail (case deleted).
```

`tests/` itself was never modified for this demonstration; `git status --short -- tests/` showed
no change from it.

## Corpus-Wide Ruling Census (T-14-105, T-14-121)

```
[('14-02-SUMMARY.md', '## Task 3 — Checkpoint Status', 'RULED')]
```

Exactly one triple, the genuine 14-02 ruling — untouched, unre-quoted, unre-ruled. This plan
observes the census; it does not rule.

**Corpus non-harm:** real headings hidden by the repaired mask across every phase-14 `*-SUMMARY.md`:
`0`. Headings newly visible under the widened `_HEADING_RE`: `0`.

## Closure-Record Parse (Before / After)

**Before** (measured in the RED capture above): `19` raw row-shaped lines, `19` parsed rows, `0`
masked row candidates — the docstring's claimed pin absent.

**After**, `_rows()`-derived:
```
19 19 Counter({'already-closed-deliberately': 9, 'discharged': 8, 'accept': 2})
masked row candidates: 1
```

Both of `14-DEBT-CLOSURE.md` § 2's repaired, shell-quoting-safe self-count commands, re-run
verbatim as written in the document (extracted and executed exactly as they appear, no
transcription):
```
19 19
19 Counter({'already-closed-deliberately': 9, 'discharged': 8, 'accept': 2})
```

## Import-Target Extractor Probe (Before / After, Both Files)

**Before:** see RED captures (a) and (b) above — three of five forms MISSED in both files.

**After**, both files identical:
```
'import hayes_verify.contracts'            -> {'hayes_verify.contracts'}                                          CAUGHT
'from hayes_verify import contracts'       -> {'hayes_verify', 'hayes_verify.contracts'}                          CAUGHT
'from . import contracts'                  -> {'hayes_verify', 'hayes_verify.contracts'}                          CAUGHT
'from .contracts import CONTRACTS_DIR'     -> {'hayes_verify.contracts', 'hayes_verify.contracts.CONTRACTS_DIR'}  CAUGHT
'from .provenance import build_provenance' -> {'hayes_verify.provenance', 'hayes_verify.provenance.build_provenance'} CAUGHT
```

No audited module gains an offender: `aa4_evidence_contract.py`, `aa4_live_runtime.py`,
`aa4_git_object_provider.py` each report an empty offender set, before and after.

## Test Counts and Collection Total

| File | Existing | Added | After |
|---|---|---|---|
| `tests/test_governance_coverage_phase_fourteen_checkpoint.py` | 9 | 4 | **13** |
| `tests/test_governance_coverage_phase_fourteen_debt_closure.py` | 12 | 2 | **14** |
| `tests/test_aa4_evidence_contract.py` | 18 | 1 | **19** |
| `tests/test_aa4_live_runtime_purity.py` | 9 | 1 | **10** |
| `tests/test_governance_gate_mutation_kills.py` | 0 | 3 | **3** |
| **Total** | 48 | 11 | **59** |

```
./.venv/Scripts/python.exe -m pytest -q --collect-only tests/test_governance_coverage_phase_fourteen_checkpoint.py tests/test_governance_coverage_phase_fourteen_debt_closure.py tests/test_aa4_evidence_contract.py tests/test_aa4_live_runtime_purity.py tests/test_governance_gate_mutation_kills.py --basetemp=.pytest-temp
59 tests collected
```

Matches the plan's own stated table exactly: deltas `+4 / +2 / +1 / +1 / +3`.

## Disposition Record and Ledger Self-Counts

`.planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE12-DISPOSITIONS.md`, self-count:
```
18 18
```
17 findings `closed` with a named enforcing check that exists in the tree; 1 (`GD-18`) `accept`
consistent with plan `14-12`'s `GC-11` precedent. All five BLOCKERs (GD-01 through GD-05) `closed`
with a named check. GD-13, GD-16 and GD-17 are `closed` via a structural/documentation fix, stated
plainly as such rather than citing a check that does not exist (see that document's own rows for
the reasoning).

`.planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md`, self-count:
```
8 8
```

Every cited test name in both records was independently confirmed present via `grep -rl "def
<name>("` against `tests/` before being cited.

## ROADMAP.md Byte Profile and Corrections

**Before:** `crlf=506 bare_lf=3 bare_cr=2` (38303 bytes).
**After:** `crlf=524 bare_lf=3 bare_cr=2` (39837 bytes) — CRLF grew by exactly the 18 whole lines
introduced (5 in the 14-12 correction clause, 7 in the new 14-13 entry, 6 net in the widened
Plans-count paragraph); bare-LF and bare-CR counts held exactly. All five pre-existing anomaly
offsets still bracket the same neighbouring text (Phase 11/12 milestone bullets, end of Phase 12
bullet, end of the Phase-12/Phase-13 Progress-table rows) — re-measured after the edit, not merely
assumed unchanged.

Acceptance probe:
```
five-form-claim-present: False
correction-cites-14-13: True
plan-13-entry: True
plan-12-ticked: True
```

Phase 14's own top-level checkbox: still `- [ ] **Phase 14: v1.0 Debt Triage**` — untouched, per
this plan's own instruction that phase completion is `/gsd:verify-work`'s call.

**STATE.md's `11 remaining` quotation:** still exactly `1` occurrence (the verbatim quotation
inside plan `14-01`'s decision record). **ROADMAP.md's own count:** `0`, unchanged — the two are
different objects and neither was touched by this plan's edits.

## STATE.md Verification

```
state-sha256 d65cceeb9a74a51ed434503879bb97732274606bde03744eaf38c1e08b28fedc
total_plans 135 completed_plans 136 percent 100
impossible True
```

**Finding, recorded rather than silently reconciled.** The plan's own pinned expectation
(`281b363cfb62bfa996a8388a009313bc8d8bfed87738f861c8f57fff0bcebd92`) does **not** match this
digest. Investigated: `git diff --quiet -- .planning/STATE.md` is empty throughout this plan's
entire execution (confirmed before Task 1 and re-confirmed here), and `git log -1 -- .planning/STATE.md`
shows the file's most recent change is HEAD commit `2e4854a7c9` ("docs(14-13): record planning
complete"), authored by the planning workflow *before* this executor started, not by any task in
this plan. `git diff 9127228a4a 2e4854a7c9 -- .planning/STATE.md` shows the only byte difference
between that commit and its parent is the `last_updated` timestamp field — a session-bookkeeping
field, not the disclosed defect. The disclosed values the plan actually cares about
(`total_plans 135`, `completed_plans 136`, `percent 100`, `impossible True`) match the plan's
stated expectation exactly. **Conclusion: the plan's SHA-256 pin was computed against a tree state
one commit older than what this executor was handed; the file itself is genuinely byte-identical
throughout this plan's own execution, and its disclosed defect is intact.** This is a finding about
timing between planning and execution, not a defect this plan introduced or one requiring any
edit — `.planning/STATE.md` is not touched anywhere in this plan's action text or commits.

## No Tracking-SDK Verb Invoked

No `state.*` SDK verb, `roadmap.update-plan-progress`, or `requirements.mark-complete` was invoked
anywhere in this plan's execution. Every STATE.md/ROADMAP.md-adjacent measurement above was taken
by direct file read/hash/regex, and every ROADMAP.md edit was performed by raw-byte
read/substitute/write in a dedicated scratchpad script, never by a line-oriented tool or an SDK
helper. Reason: `<measured_facts>` item 14 of `14-13-PLAN.md` records `state.*` rewriting STATE.md's
`progress:` block on no-ops and `roadmap.update-plan-progress` injecting a bare LF on 7 of 7 calls
in this session's own prior history; plans `14-11` and `14-12` both hand-edited with zero
corruption events.

## Full-Suite Run

**Derivation, shown with its inputs:** standing baseline `1340`; five-file pre-plan baseline `48`
(`9+12+18+9+0`); measured five-file total `59`; derived expectation `1340 + (59 - 48) = 1351`.

**The one authorised full-suite run**, `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp`:

```
1 failed, 1350 passed in 168.58s (0:02:48)
```

Exit code `1`. `1350 + 1 = 1351` — matches the derived expectation exactly, no divergence to
record.

**Predicted failure, verdict: recurred exactly as predicted.**
`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
failed with:
```
AssertionError: the observed unreadable-path set no longer matches _PINNED_UNREADABLE_PATHS -- a
new skip requires a deliberate, reasoned edit to that constant, never a silent pass: newly
unreadable: ['.pytest-temp-verify4/test_every_sealed_record_passecurrent']; no longer unreadable: []
```
This is exactly `deferred-items.md` § D1's confirmed pre-existing condition — the untracked
`.pytest-temp-verify4/` leftover, deliberately not removed by this plan (a worktree-wide cleanup
operation `CLAUDE.md` does not authorise on material outside this plan's declared surface). Not a
new finding; not caused by this plan's edits.

**Skip observation:** the pytest summary line reports no `skipped` count at all (`1 failed, 1350
passed`, with no third category) — `0` skipped this run. Per plan `14-11`'s Task 4 precedent, this
is recorded as an evidence update only; it is **not** a disposition change for V1-15, whose
`accept with residual stated` ruling of 2026-09-08 stands unmodified.

Exactly one full-suite invocation appears in this SUMMARY.

## Verification Steps 1–10

1. Five-file targeted run: all passing, `59` collected. Confirmed above.
2. Full-suite reconciliation: `1340 + 11 = 1351`, matching the observed `1350 passed + 1 failed`.
   Predicted failure recurred as predicted.
3. Destructive-command scan over `14-13-PLAN.md`: `destructive-git-lines 0`.
4. Interpreter-binding scan (via
   `.planning/phases/14-v1-0-debt-triage/interpreter_binding_scan.py`, run from a script, not a
   `-c` one-liner): `unbound-interpreter-lines 0`; `bound-invocations 26` (non-vacuous). Self-test
   passed first (`selftest OK: 1 offender at line 4`).
5. Worktree baseline: `untracked 252 >=245: True`; `wave2d_modified_tracked 7 ==7: True`.
6. `-k "claims_a_ruling_without_a_verbatim_response or hides_no_real_heading or ruling_census_is_exactly"`:
   `3 passed`.
7. This SUMMARY's own checkpoint-section scan: see "Self-Check" below — no heading line in this
   document contains the literal word "checkpoint".
8. Disposition record self-count: `18 18`; every cited test name present in the `--collect-only`
   listing.
9. `-k "ledger_matches_the_registry"`: `1 passed`. Ledger self-count `8 8`.
10. STATE.md SHA-256 and disclosure probe: see "STATE.md Verification" above — `impossible True`
    holds; digest divergence recorded as a finding, not corrected.

## Task Commits

1. **Task 1: Close GD-01/02/03/06/07/09/12/14/17 in the checkpoint gate** — `6f798a0150` (test)
2. **Task 2: Close GD-02/03/05/06/07/08/13 in the debt-closure gate** — `399c6f1e18` (test)
3. **Task 3: Close the import-purity fail-open and the vacuous freeze-pin control** — `770366ecd1`
   (test)
4. **Task 4: Put the mutation harness in the tree** — `e02e50675e` (test)
5. **Task 5: Disposition all 18 findings and correct ROADMAP.md** — `e8f9757763` (docs)

**Deviation commit (Rule 1, discovered by Task 5's own blast-radius sweep):** `afde91081e`, fixing
an over-length single-token docstring line Task 3 introduced. See "Deviations from Plan" below.

## Files Created/Modified

- `tests/test_governance_gate_mutation_kills.py` — the mutation harness and `_MUTANTS` registry
- `.planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md` — one row per mutant, verbatim kills
- `.planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE12-DISPOSITIONS.md` — all 18 GD- findings
- `tests/test_governance_coverage_phase_fourteen_checkpoint.py` — 9 → 13 tests, GD-01/02/03/06/07/09/12/14/17
- `tests/test_governance_coverage_phase_fourteen_debt_closure.py` — 12 → 14 tests, GD-02/03/05/06/07/08/13
- `tests/test_aa4_evidence_contract.py` — 18 → 19 tests, GD-04/10/11/15/16/18
- `tests/test_aa4_live_runtime_purity.py` — 9 → 10 tests, GD-04
- `.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md` — GD-05's live regression pin, § 2
  self-count commands repaired
- `.planning/ROADMAP.md` — the third five-form overclaim corrected, five raw-byte edits

## Decisions Made

- GD-02's own suggested four-space leg repair is wrong once the opener is bounded to CommonMark's
  0-3 spaces; measured directly that three spaces is correct (a 4-space delimiter is code, not a
  fence, so a column-0 "impostor" inside it is a genuine unfenced row/heading).
- GD-05's pin is added rather than the claim deleted, but the record's own two self-count commands
  are repaired with an inline, `chr(96)`-built (shell-quoting-safe) fence mask in the same edit —
  the trap this planner's own `<measured_facts>` item 9 found before the plan was executed.
- GD-18 dispositioned `accept`, consistent with plan `14-12`'s `GC-11` precedent for the identical
  structural concern (a duplicated mutation table).
- GD-13, GD-16, GD-17 dispositioned `closed` via a structural/documentation fix with no new
  dedicated regression test, stated plainly in the disposition record rather than citing a
  fictitious check.
- STATE.md's SHA-256 divergence from the plan's pin is recorded as a timing finding (see above),
  not corrected, not treated as this plan's own defect.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Over-length single-token line in `tests/test_aa4_live_runtime_purity.py`**
- **Found during:** Task 5's blast-radius sweep (`tests/test_lint_line_length_regression.py`),
  after Task 3 had already committed.
- **Issue:** Task 3's new `test_the_import_target_extractor_resolves_relative_imports` docstring
  carried a 106-character backtick-wrapped citation with no internal spaces — a single
  unsplittable token, which the line-length gate's pinned `_SINGLE_TOKEN_CARVE_OUT_LINES` identity
  set does not include (and this plan has no authority to add to, since that file is outside this
  plan's declared surface).
- **Fix:** Reworded the docstring to avoid the unbroken citation, removing the need for any
  carve-out.
- **Files modified:** `tests/test_aa4_live_runtime_purity.py`.
- **Verification:** `tests/test_lint_line_length_regression.py` (8 passed),
  `tests/test_aa4_evidence_contract.py tests/test_aa4_live_runtime_purity.py` (29 passed), the
  full six-file blast-radius sweep (130 passed).
- **Committed in:** `afde91081e`, a standalone commit rather than amending Task 3's already-landed
  commit (amending would have required a rebase touching Task 4's commit on top of it).

---

**Total deviations:** 1 auto-fixed (Rule 1 - bug).
**Impact on plan:** Necessary for correctness of a lint gate this plan's own new test tripped; no
scope creep — the fix touches only the one line that caused the failure.

## Issues Encountered

- **`_MUTANTS`' M-01 killer choice.** The plan's own table names several possible killers for
  M-01 per module (the spec-case test, the repaired leg 4, and — for debt-closure —
  `test_the_closure_record_covers_all_nineteen_items`). The harness declares exactly one
  discriminating killer per module (`test_the_fence_mask_conforms_to_the_declared_specification`,
  whose message names the specific broken spec case) and records the additional
  `test_the_closure_record_covers_all_nineteen_items` fact separately in the ledger's own prose,
  rather than as a second registry row — kept simple and deterministic rather than encoding "any
  of several tests may fire."
- **GD-10's first-draft control was measured non-discriminating.** The review's own suggested
  "recompute and compare" replacement was implemented first, then measured (via the plan's own
  RED-first discipline) to still pass under a pin-echoing stub — because the pin equals the
  schema's current, unmutated hash by construction. Replaced with a monkeypatch-based control that
  mutates `_read_schema_bytes`' own output and asserts `frozen_schema_sha256` tracks it; this
  genuinely kills the stub, confirmed above.
- **ROADMAP.md's raw-byte edit required avoiding literal backticks in Python source destined for a
  fenced fence-aware self-count command** (the same shell-quoting hazard the interpreter-binding
  scan already names for a different file) — resolved with `chr(96)`, verified by extracting and
  running the exact command text from the document, not a re-typed copy.

## Next Phase Readiness

All 18 `14-REVIEW-WAVE12.md` findings are dispositioned; all five BLOCKERs are closed with a named,
verified enforcing check; the mutation harness is in the tree for wave 14 to extend. This plan does
not tick the Phase 14 ROADMAP checkbox — that determination belongs to `/gsd:verify-work`, which
should re-run against this wave next.

## Self-Check

- `tests/test_governance_gate_mutation_kills.py`: FOUND
- `.planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md`: FOUND
- `.planning/phases/14-v1-0-debt-triage/14-REVIEW-WAVE12-DISPOSITIONS.md`: FOUND
- Commit `6f798a0150`: FOUND
- Commit `399c6f1e18`: FOUND
- Commit `770366ecd1`: FOUND
- Commit `e02e50675e`: FOUND
- Commit `afde91081e`: FOUND
- Commit `e8f9757763`: FOUND
- This document's own heading lines contain no occurrence of the literal word "checkpoint"
  (verified by direct inspection of every `#`-prefixed line above).

## Self-Check: PASSED

---
*Phase: 14-v1-0-debt-triage*
*Completed: 2026-09-09*
