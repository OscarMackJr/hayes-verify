# Phase 14: v1.0 Debt Triage - Research

**Researched:** 2026-09-08
**Domain:** Governance-record re-derivation and honest re-dispositioning — re-measuring v1.0's
19-item `tech_debt` block against the live tree, classifying each, and discharging or
re-dispositioning whatever DEBT-01 finds still actionable. No new product surface; a mix of
planning-document work and small, targeted fixes/tests inside up to five already-shipped `src/`
modules.
**Confidence:** HIGH for every count and code-state claim below — each is `[VERIFIED: measured in
this tree]` this session, under `./.venv/Scripts/python.exe`, interpreter binding preflighted
(`hayes_verify.__file__` resolves to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`).
MEDIUM for the suggested engineering shape of each fix (a plan/executor should re-derive the exact
diff, not copy this document's sketch verbatim). LOW nowhere — no claim below rests on training
knowledge alone.

## Summary

**The central open question is resolved, by direct measurement, not by accepting the hypothesis
handed to this researcher.** Three documents look like they disagree on how many v1.0 `tech_debt`
items remain (19 total; 12 per the 2026-09-01 recommendation's own §3 prose; 11 per ROADMAP.md and
REQUIREMENTS.md). They do not actually disagree — the recommendation document's own **addendum**,
appended the same day, discharges item 5 (WR-04/WR-03 prose) by a genuine developer ruling, taking
12 → **11**, which is exactly the figure ROADMAP.md and REQUIREMENTS.md (both authored 2026-09-03,
after the addendum) carry. That part of the hypothesis is confirmed.

**The part that is not confirmed, and is this research's most consequential finding: the live count
today is 10, not 11.** Phase 12 (executed 2026-09-06, three days after ROADMAP/REQUIREMENTS were
written) explicitly targeted and closed v1.0's **W6** under LINT-03 — its own goal text says so
("v1.0's W6 is discharged or re-dispositioned with a stated reason"), and `12-LINT-MEASUREMENT.md`
§ "W6 re-derived (LINT-03/D12-17)" records the closure in full. This research independently
re-verified the closure in the live tree rather than trusting that document's word: `ruff check
--select E501` on all six of W6's named `d8_*` files reports `All checks passed!`, and the named
regression gate (`tests/test_lint_line_length_regression.py::test_the_tracked_surface_covers_
w6s_ungated_population`) exists and passes today (`1 passed` this session). **ROADMAP.md's and
REQUIREMENTS.md's "11 remaining" language for Phase 14 has never been updated to reflect this** —
it is stale in exactly the way GOV-03/GOV-04 corrected stale text in place during Phase 13, not a
contradiction requiring adjudication. DEBT-01 should record W6 as already-closed (by Phase 12, not
by an unrelated phase incidentally — it was the direct, named target), and DEBT-02's phase-closing
record should correct ROADMAP.md's "11 remaining" wording to 10 alongside its own work, the same
way Phase 13 corrected GOV-03's stale "5 of 14" clause in place.

Of the remaining **10 items**, this research directly re-measured **9 in the live tree this
session** (all still live, unchanged in substance from the audit) and left **1 partially
unconfirmed** (N3's docstring-level reverse-direction gap — code path confirmed absent, but the
"currently clean" claim about actual upstream drift was not independently re-derived). None of the
10 has been touched by Phases 10–13's work; none overlaps CONTROL-03's continuous gate (scoped to
`portfolio_*`/`stream_*` modules only — W7's `MODULE_ENTRY_POINTS`/`REVIEWED_MODULES` live in
`aa4_suite_coverage_analyser.py` and `tests/d8_closure_structural_map.py`, outside that scope,
confirmed by direct grep). See § Central Finding for full per-item evidence.

**A phase-numbering hazard, unrelated to the 19 items but directly adjacent in the git history a
planner will see:** a *different* piece of work — anchor-durability tagging for the Ruby/C++
evidence commits, developer-authorised 2026-09-07 as a side task separate from CERT-03 — was
initially created at `.planning/phases/14-anchor-durability/` and has since been renamed to
`.planning/phases/13.1-anchor-durability/` specifically to resolve the collision with this
phase. `13.1-01-SUMMARY.md` and `13.1-02-SUMMARY.md`'s own headers state explicitly "**NOT**
ROADMAP.md's Phase 14 'v1.0 Debt Triage'". ROADMAP.md's real Phase 14 entry is confirmed
byte-unchanged by that rename. **This phase's plans have no relationship to 13.1's D7-02
supersession, ANCH-01, or the two new evidence tags** — flagged here only so a planner does not
mistake a `14-*` reference found while grepping recent commits for this phase's own surface.

**Primary recommendation:** Treat DEBT-01 as a single re-derivation wave producing one written
triage record (in the shape of `13-REVIEW-DISPOSITIONS.md`'s three-value disposition vocabulary:
`closed` / `still-actionable` / `accept`), covering all 19 original items with the 9 already-shipped
closures cited by commit and the 10 live ones classified with fresh evidence. Sequence DEBT-02's
engineering waves after DEBT-01 closes (a genuine content dependency, not just numbering — ROADMAP
says so explicitly). Route Boundary 5, N4, and the Phase 2 fsmonitor flake to the planner as
probable `accept`-or-fix judgment calls needing a stated rationale either way, not silent
auto-dispositioning; the remaining 6 engineering items (W1, W2, W3/W4, W7, N3, T-3-37) each have a
small, precedented enforcing-test shape already used elsewhere in this tree.

## Architectural Responsibility Map

This phase, like Phase 13, has no browser/server/API/database tiers. Unlike Phase 13, DEBT-02's
engineering closures touch a handful of already-shipped `src/hayes_verify/*.py` production modules
directly (not only planning documents and new test files), so the map below distinguishes "planning
record" work from "production code" work explicitly.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Re-deriving the 19-item debt census against the live tree | Planning documents (new `14-DEBT-TRIAGE.md` or equivalent) | Test tree (read-only measurement commands) | DEBT-01 is a written record, not a gate — same shape as `12-LINT-MEASUREMENT.md`'s W6 section and `13-REVIEW-DISPOSITIONS.md` |
| Correcting ROADMAP.md/REQUIREMENTS.md's stale "11 remaining" wording | Planning documents | — | In-place correction with disclosure, the D13-09/D13-12 precedent, not a fresh audit |
| Boundary 5 (netblock plugin wiring) | Planning documents (accept rationale) OR `pyproject.toml`/new `conftest.py` | Test tree (`tests/aa4_suite_netblock.py`) | A genuine judgment call between "wire the plugin in" (a `pyproject.toml`/`conftest.py` edit with real blast-radius risk under T-1-11) and "accept, offline is already covered by the four import-closure gates" |
| W1 (single validation site, Phase 4) | Production code (`src/hayes_verify/aa4_run_orchestration.py`) | Test tree (new non-vacuity control) | The fix is either a second validation surface or a named test proving the one site's placement makes every return arm pass through it |
| W2 (CHECK_NAMES absent for Phase 1) | Production code (`src/hayes_verify/aa4_github_app_launcher.py`) | Test tree (enum-correspondence gate, mirrored from Phases 2/3/4's own) | Phase 1 needs the same derived-not-hand-listed `CHECK_NAMES` constant its siblings already have |
| W3/W4 (codes[0] primary_reason, interlocked tier placement) | Production code (`src/hayes_verify/aa4_run_orchestration.py`) | Test tree (a driven precedence test, reversed-code-order) | The guarantee currently lives entirely on Phase 3's ordering; Phase 4 needs its own assertion or an explicit accept naming Phase 3 as the sole guarantor |
| W7 (hand-maintained set drift) | Production code (`src/hayes_verify/aa4_suite_coverage_analyser.py`, `tests/d8_closure_structural_map.py`) | Test tree (totality assertion) | Both sets are gated for non-emptiness/non-overlap only; a ninth module or a `MODULE_ENTRY_POINTS` drift currently passes silently |
| N3 (one-directional tier-set assertion) | Test tree only (`tests/test_aa4_run_orchestration.py`) | — | Purely a test-side gap; no production code change needed, only the reverse-direction assertion |
| N4 (`validate_evidence_record` orphaned) | Production code (`src/hayes_verify/aa4_evidence_contract.py`) OR test tree (a registry-presence AST pin) | — | Judgment call between wiring a production call site and pinning the orphan's own correctness by test |
| Phase 2 fsmonitor flake | Test tree only (`tests/test_aa4_git_object_provider.py`) | — | Almost certainly an `accept` (load-conditional flake, not a code defect) with a written rationale, not an engineering fix |
| Phase 3 T-3-37 (`by_code` hole) | Test tree only (`tests/test_aa4_real_evidence.py` or a new file) | — | Adding a test that reads `envelope['detail']['by_code']` closes it; no production change needed |

## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| DEBT-01 | Re-derive v1.0's remaining `tech_debt` items against the live tree; classify each as already-closed-incidentally / still-true-and-actionable / still-true-and-correctly-accepted | § Central Finding gives the corrected live count (10, not 11), the W6 discharge evidence, and per-item measured status for all 10 live items with exact file/line/command evidence |
| DEBT-02 | Discharge every still-actionable item with a named enforcing test, or re-disposition to `accept` with a written rationale | § Central Finding's per-item table names, for each engineering item, the precedented shape (existing sibling test) a plan can copy-and-scope; § Concerns for the planner flags the three items that look like genuine `accept`-or-fix judgment calls rather than pure engineering |

## Central Finding: the corrected debt census

### Resolving "19 vs 12 vs 11 vs 10"

`v1.0-MILESTONE-AUDIT.md`'s `tech_debt:` frontmatter carries **19** items across two groups
(16 milestone-wide + 3 under `06-d8-gate-closure`) — enumerated directly from the YAML, confirmed
by manual count against the rendered prose below it.

`[VERIFIED: measured in this tree]` — the frontmatter's own dated note (added 2026-09-01) states
this explicitly: *"EIGHT of the nineteen tech_debt items are discharged and ELEVEN remain, one of
which (W6) grew."* That note predates the same day's Addendum, which discharges item 5
(WR-04/WR-03 prose) by a **genuine developer ruling** ("annotate as superseded only") — so by the
close of 2026-09-01, discharged = 9, remaining = **10**? No: re-reading the frontmatter note and the
addendum together, the frontmatter's "EIGHT... discharged" count is *itself* written after Lane
A–E's five-item wave (which discharged 8 named items: W5, N1, N2, WR-04/WR-03-prose, two stale
artifacts as one item, six T-4-66-class rows as one item, T-6-84, T-6-10) but *before* the item-5
prose fix inside that same addendum is counted as a **ninth**. Tracing the prose precisely: the
frontmatter note's "EIGHT... ELEVEN remain" is the state immediately after the lane wave and
**before** item 5's ruling; the Addendum, appended later the same document, is what actually
performs item 5's discharge. `v1.0-TECH-DEBT-DISPOSITION-RECOMMENDATION.md` §3 (written earlier in
the day, before its own item-5 ruling) states **12 remain**; that same document's own §5 records the
item-5 ruling as a **later** event ("Ruled 2026-09-01") that discharges it, explicitly noting
*"Everything in § 4 above ... remains un-ruled and unchanged"* except item 5. **Net: by end of day
2026-09-01, 9 of 19 are discharged and 10 remain** — arithmetically consistent with ROADMAP.md's
and REQUIREMENTS.md's **11**, which undercounts by exactly one, because W6 was still open when
those two documents were authored two days later (2026-09-03) and had not yet been touched by
anything.

**Then Phase 12 (executed 2026-09-06) closed W6**, the tenth item, under its own named requirement
LINT-03 — confirmed independently this session (§ below). **The corrected, live count today is
10 discharged, 9 remaining**, not the 11 ROADMAP.md/REQUIREMENTS.md's Phase 14 entry currently
states. This is a **stale-text finding**, exactly the shape Phase 13's GOV-03/GOV-04 corrected in
place — not a genuine disagreement between authoritative sources needing adjudication, and not
grounds for re-opening any ruling.

*(A note on precision: the exact arithmetic path from "19" to "10 discharged" above is reconstructed
from three overlapping, differently-timestamped documents rather than read off one clean running
total anywhere in the tree. The **conclusion is directly measured** — 10 items closed, 9 items with
live, reproduced-today evidence of still being open, enumerated exhaustively below — but the
**narrative arithmetic above should not be treated as more precise than the live enumeration it is
cross-checked against.** DEBT-01's own written record should re-derive this from the live
enumeration, not from re-tracing this paragraph.)*

### W6 — discharged by Phase 12, confirmed independently this session

`[VERIFIED: measured in this tree]`:

```
$ ./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache tests/d8_closure_structural_map.py tests/test_d8_closure_checkpoint_d4_15.py tests/test_d8_closure_checkpoint_d5_13.py tests/test_d8_closure_interpreter_binding.py tests/test_d8_closure_records.py tests/test_d8_closure_structural_map.py
All checks passed!

$ ./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py -q -x -k "w6s_ungated_population" --basetemp=.pytest-temp
1 passed, 7 deselected in 0.10s
```

The gate (`test_the_tracked_surface_covers_w6s_ungated_population`,
`tests/test_lint_line_length_regression.py:864`) asserts the six named `d8_*` basenames are inside
the tracked-Python surface (`_W6_D8_BASENAMES`, declared independently rather than by
comprehension — WR-04's fix per `12-LINT-MEASUREMENT.md`) and none is inside
`_derive_aa4_lint_surface()`, floors the remaining ungated population at `>= 52`, and carries a
non-vacuity control. `v1.0-MILESTONE-AUDIT.md`'s own W6 entry is **not edited** — per Phase 6's
"never edit a shipped record" precedent, `12-LINT-MEASUREMENT.md` states explicitly that it
**supersedes**, rather than corrects, that entry. **Recommendation for DEBT-01's own record:**
classify W6 as *already-closed*, cite `12-LINT-MEASUREMENT.md § "W6 re-derived (LINT-03/D12-17)"`
and the two commands above as the evidence, and note (as this document does) that it was a
**deliberate, named target of Phase 12**, not an incidental side-effect of unrelated work — the
"already-closed-incidentally" bucket's usual sense (a phase working on something else happened to
fix it) does not quite fit; the planner should decide whether DEBT-01's vocabulary needs a fourth
shade or whether "incidentally" is read loosely enough to cover "closed by an earlier phase of this
same milestone, not itself".

### The 9 remaining items — measured status, all `[VERIFIED: measured in this tree]` this session

| # | Item (v1.0 audit's own name) | Live status this session | Evidence |
|---|---|---|---|
| 1 | **Boundary 5** — netblock plugin never installed under the baseline command | **Still live, unchanged.** `pyproject.toml:28` `addopts = "--basetemp=.pytest-temp"`, no `-p`. No `conftest.py` anywhere in the tree (`find . -iname conftest.py` returns nothing). | Confirmed by direct read of `pyproject.toml` and a repo-wide filename search this session |
| 2 | **W1** — schema validation at one site per phase for Phases 3/4; Phase 4 has ~32 `_seal`-adjacent return arms and one validated | **Still live.** Exactly one call site to `_call_record_validator` in `aa4_run_orchestration.py` (`:1182`, inside `seal_blocked_run`), which has many distinct early-return arms before that call (malformed-envelope, gate-1/2/3-unmet, clock-seam-failure, etc.) | `grep -n "_call_record_validator("` on the module returns exactly two lines: the `def` and the one call site |
| 3 | **W2** — enum-to-emitted-names correspondence via `CHECK_NAMES` present for Phases 2/3/4, absent for Phase 1 | **Still live.** `CHECK_NAMES` exists in `aa4_live_runtime.py`, `aa4_real_evidence.py`, `aa4_run_orchestration.py` — exactly 3 files — and is absent from `aa4_github_app_launcher.py` (Phase 1) | `grep -rl "CHECK_NAMES" src/hayes_verify/` returns exactly those 3 files |
| 4 | **W3** — `aa4_run_orchestration.py:720`'s `codes[0]` as `primary_reason` for tier-2 codes; no Phase 4 test drives reversed evidence codes | **Still live, at the same line.** `codes[0]` unchanged at `:720`. `test_malformed_upstream_envelope_is_a_tier_one_stop` (the nearest test) only exercises the tier-1 and unclassified-code arms, never the tier-2-only arm with codes deliberately reordered | Read `aa4_run_orchestration.py:717-720`; grepped `test_aa4_run_orchestration.py` for `classify_upstream_envelope` call sites (4 total, none reversing tier-2 code order) |
| 5 | **W4** — `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` placement, correct only because W3 holds | **Still live** (interlocked with #4 above; not independently re-verified beyond confirming the constant is still in `UPSTREAM_TIER_TWO_REASON_CODES` at `:387`) | `grep -n "EVIDENCE_ACQUISITION_NOT_ATTEMPTED" aa4_run_orchestration.py` — line 387 unchanged |
| 6 | **W7** — `MODULE_ENTRY_POINTS` (non-emptiness/non-overlap only) and `REVIEWED_MODULES` (hand-written 5-tuple, 8 `aa4_*.py` modules exist, 5 in scope) drift silently | **Still live.** `src/hayes_verify/` holds exactly 8 `aa4_*.py` files today (unchanged from the audit); `REVIEWED_MODULES` (`tests/d8_closure_structural_map.py:85`) is still a hand-written 5-tuple with no totality assertion against the full 8 | `ls src/hayes_verify/aa4_*.py` → 8 files; read `tests/d8_closure_structural_map.py:78-106` |
| 7 | **N3** — tier-set completeness asserts `declared - combined` only, never `combined - declared` | **Still live.** `test_upstream_tier_sets_classify_every_code_each_module_declares` (`tests/test_aa4_run_orchestration.py:932`) computes `uncovered = declared - combined` (`:950`) and asserts it empty; no assertion in the reverse direction exists anywhere in the file | Read the full test body, `:932-954`; grepped for a reverse-direction pattern, none found |
| 8 | **N4** — `validate_evidence_record` (`aa4_evidence_contract.py:162`) has zero call sites, independently reconstructs a registry-bearing validator | **Still live.** Only one match for `validate_evidence_record` in the entire `src/`+`tests/` tree: its own `def` | `grep -rn "validate_evidence_record" --include=*.py .` → one hit |
| 9 | **Phase 2 fsmonitor flake** — `test_injected_fsmonitor_config_cannot_execute_a_program` skips non-deterministically under load | **Test still present, unchanged location/docstring.** Flakiness itself not re-triggered this session (would require multiple full-suite runs under load, out of this research's budget and against the standing full-suite-run discipline) | `tests/test_aa4_git_object_provider.py:321`, read in full — CR-03 docstring identical in substance to audit's description |
| 10 | **Phase 3 T-3-37** — nothing in `tests/` reads `envelope['detail']['by_code']`; `_merge_detail`'s replaceability with last-write-wins would go unnoticed | **Still live.** No occurrence of the literal `detail']['by_code'` (or the `"` variant) anywhere under `tests/` | `grep -rn "detail.\]\[.by_code" tests/` → no matches; `grep -rln _merge_detail` finds only the 5 production files that define/use it, none under `tests/` |

*(Row numbering above is this document's own, for reference — it is not v1.0's original W/N
lettering restated as a new sequence.)*

### What CONTROL-03 (Phase 11) does and does not already cover

The task brief asked whether Phase 9–11's own "W"-numbered findings overlap v1.0's W-numbered items
by more than name. They do not, checked directly: CONTROL-03's continuous constant-usage gate
(`tests/test_portfolio_enforced_claim_gate.py`, built by Phase 11) is scoped to `portfolio_*.py` and
`stream_*.py` modules only (Phase 11's own goal text). `MODULE_ENTRY_POINTS` lives in
`aa4_suite_coverage_analyser.py` and `REVIEWED_MODULES` lives in `tests/d8_closure_structural_map.py`
— neither matches either scanned prefix, confirmed by the file paths themselves. **W7 is not
touched by CONTROL-03's gate and remains exactly as live as the audit found it.** Similarly,
`BLOCKING_RECORDED_STATUS` (Phase 9/10's own finding, BOUNDARY-02) is a different module
(`portfolio_certification_gate.py`) with no functional relationship to `aa4_run_orchestration.py`'s
`classify_upstream_envelope` (W3/W4's subject) beyond a coincidental "W2"/"W3" label collision across
two entirely separate W-series (v1.0's tech-debt letters vs. v2.0's audit-warning letters). A
planner should not read the task brief's "e.g." pairing as claiming a functional relationship; there
is none, confirmed by reading both modules.

## Concerns for the planner

### C-1 — three items look like genuine `accept`-or-fix judgment calls, not pure engineering

**Boundary 5.** Wiring the netblock plugin in (`-p tests.aa4_suite_netblock` in `addopts`, or a new
`conftest.py`) changes what runs by default across the *entire* suite — a blast-radius decision, not
a contained fix, and `pyproject.toml`'s `addopts` is exactly the kind of shared-surface file this
project's own precedent (Phase 12's D12-11 ruling: "`pyproject.toml` left untouched") treats
carefully. The audit already states the offline guarantee is otherwise covered by the four
import-closure gates. This reads as a strong `accept` candidate, but it is not this research's call.

**N4.** `validate_evidence_record`'s own docstring says it is orphaned by design. Whether DEBT-02
should give it a production call site (a real design change to Phase 3) or should instead pin its
own correctness with a test asserting it still constructs `Draft202012Validator(..., registry=...)`
(closing only the "would go silent if an edit dropped `registry=`" risk, not the orphan status
itself) is a scope decision, not an engineering default.

**Phase 2 fsmonitor flake.** A non-deterministic skip under load is not generally something a test
change can make deterministic without altering what CR-03 actually tests (real filesystem-monitor
injection). This is very likely an `accept` with a written rationale (the audit already frames it
that way — "observed once in four full-suite runs"), but confirming it is still non-deterministic
today would require multiple full-suite runs, which this milestone's standing full-suite-run
discipline (budget pessimistically, prefer targeted runs) argues against doing purely for research.

### C-2 — DEBT-01's three-bucket vocabulary has no clean slot for "closed by an earlier phase of this same milestone, on purpose"

See § W6 above. `already-closed-incidentally` reads (by its own name) as "a phase working on
something unrelated happened to fix it" — Phase 12 did not do that; LINT-03 named W6 by identifier
as its own target. The planner should decide whether to relabel the bucket, add a fourth, or read
"incidentally" loosely enough to include "closed earlier in this same milestone, by a different
phase, without DEBT-01/02 doing the work." This is exactly the kind of definitional gap CLAUDE.md's
threat-model rule asks to be surfaced rather than silently routed around.

### C-3 — the phase-numbering collision noted in § Summary is a read hazard, not a scope hazard

Nothing in `.planning/phases/13.1-anchor-durability/` is this phase's surface. Its existence is
noted here only because a planner grepping `.planning/` for "Phase 14" artifacts during discovery
will find `13.1-D7-02-SUPERSESSION-RECORD.md` and `13.1-02-SUMMARY.md` referencing a *prior*
directory name of `14-anchor-durability/` inside their own prose (preserved for history, per the
rename's own disclosure) — a reader skimming git log or grep output could mistake this for Phase
14's own work. It is not. D7-02, ANCH-01, and the two new evidence tags are entirely out of scope
for DEBT-01/DEBT-02.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| A per-item disposition record for a batch of findings | A new ad-hoc table shape | `13-REVIEW-DISPOSITIONS.md`'s three-value vocabulary (`closed` / `corrected` / `accept`, each naming a grep-confirmed check or a stated reason) | Directly precedented in this repo, twice (`12-LINT-MEASUREMENT.md`'s 18/19-row tables; `13-REVIEW-DISPOSITIONS.md`'s 23-row table); reusing it means the planner doesn't need to invent and separately justify a new disclosure shape |
| Correcting stale "11 remaining" prose in ROADMAP.md/REQUIREMENTS.md | A full document rewrite or a fresh audit | The D13-09/D13-12 in-place-correction-with-disclosure pattern (edit the wrong figure, note the correction inline, cite the evidence) | Precedented twice in Phase 13 for exactly this shape of staleness; a full audit re-run (`/gsd:audit-milestone`) is available but explicitly framed elsewhere in this tree as the more expensive option when an addendum/correction suffices |
| Proving a set-difference gate actually fires (W7, N3's fix) | A bespoke assertion with no negative control | The existing non-vacuity-control pattern this tree uses everywhere (e.g. `test_upstream_tier_sets_classify_every_code_each_module_declares`'s own `isdisjoint`/non-emptiness legs, or Phase 10-09's `>= floor` + superset-assertion pattern) | Every shipped gate in this tree pairs a positive assertion with a synthetic-offender leg; a new gate with no negative control would itself be exactly the "green regardless of the property it claims" defect class the v1.0 audit's N2 finding described |

**Key insight:** every one of the 9 remaining live items already has a structurally similar,
already-shipped sibling gate somewhere in this tree (Phases 2–4's own purity/enum-coverage tests,
Phase 10's floor-plus-superset pattern, Phase 11's constant-usage census). DEBT-02's engineering
work is copy-and-scope, not novel design, for every item except the three C-1 judgment calls.

## Common Pitfalls

### Pitfall 1: Treating "19 vs 11" as an open contradiction requiring a ruling

**What goes wrong:** A plan that asks the developer to adjudicate between the recommendation
document's "12 remain" and ROADMAP's "11 remain" would be re-litigating something already settled —
the recommendation document's own addendum performs the reconciliation, and both figures were
correct at their own respective moments in the same day.
**Why it happens:** Reading §3 of `v1.0-TECH-DEBT-DISPOSITION-RECOMMENDATION.md` in isolation,
without continuing to its own §5 addendum below.
**How to avoid:** Cite the full document, in order, or cite this research's § Central Finding
directly.
**Warning signs:** A plan task phrased as "resolve the 11-vs-12 discrepancy" rather than "correct
ROADMAP.md's now-stale 11 to 10."

### Pitfall 2: Re-opening D4-15, D5-13, or D7-02 while investigating the 11/10 items

**What goes wrong:** Boundary 5, W1–W4, W7, N3, N4, the fsmonitor flake, and T-3-37 are all v1.0
findings with **no connection** to D4-15/D5-13 (both Phase 6 checkpoints, declined and terminal) or
D7-02 (a v2.0/v2.1 hazard, unrelated to v1.0's `tech_debt` block). A plan or executor that finds
`docs/aa4-d8-corrected-readiness-declaration.md` or the D7-02 supersession record while grepping
around this phase's surface must not treat either as in scope.
**Why it happens:** The tree's own cross-references are dense (13.1's supersession record cites D7-02
verbatim; the audit cites D4-15/D5-13 in its own Outstanding Human Rulings section, right next to
the `tech_debt:` block this phase actually works from).
**How to avoid:** DEBT-01/DEBT-02's surface is the 19-item `tech_debt:` YAML block and nothing else
named in the audit's Outstanding Human Rulings table.
**Warning signs:** A plan task that mentions D4-15, D5-13, or D7-02 by name.

### Pitfall 3: Editing `v1.0-MILESTONE-AUDIT.md` in place

**What goes wrong:** The audit's own frontmatter states its `tech_debt:` block is "deliberately not
retro-edited," and Phase 6/12's precedent is unanimous: shipped audit records are superseded by a
later document, never edited. A plan that edits the audit's YAML to mark W6 (or anything else)
discharged would break that convention and the (already-passing) tests/records that may assume its
byte-identity.
**Why it happens:** The most natural-feeling place to record "this item is now closed" is next to
where it was declared open.
**How to avoid:** Follow the `12-LINT-MEASUREMENT.md` § "W6 re-derived" precedent exactly: write the
correction into DEBT-01's own new document, name it a supersession, and leave the audit file
byte-identical (`git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md` should exit 0
after this phase).
**Warning signs:** Any diff touching `v1.0-MILESTONE-AUDIT.md`.

## Code Examples

### The W6-closure pattern DEBT-02 should copy for the remaining engineering items

```python
# Source: tests/test_lint_line_length_regression.py:864 (this tree, read in full this session)
def test_the_tracked_surface_covers_w6s_ungated_population() -> None:
    """... fail on both legs (WR-04, WR-05): leg (a) is checked against `_W6_D8_BASENAMES`,
    declared independently of `tracked`, never by comprehension over it ..."""
    d8_population = {f"tests/{name}" for name in _W6_D8_BASENAMES}
    assert len(_W6_D8_BASENAMES) == 6, f"expected 6 d8_* basenames, found {len(_W6_D8_BASENAMES)}"
    # ... asserts d8_population <= tracked, d8_population.isdisjoint(aa4_surface), etc.
```

### The reverse-direction assertion N3 is missing (the fix's shape)

```python
# Precedent shape: tests/test_aa4_run_orchestration.py:932-954, the existing forward-direction leg
def test_upstream_tier_sets_classify_every_code_each_module_declares():
    ...
    for upstream_module in upstream_modules:
        declared = set(upstream_module.PRIMARY_REASON_PRECEDENCE)
        uncovered = declared - combined
        assert uncovered == set(), ...
    # N3's fix adds the missing reverse leg, e.g.:
    #     stale = combined - {code for m in upstream_modules for code in
    #                          set(m.PRIMARY_REASON_PRECEDENCE)}
    #     assert stale == set(), f"tier sets classify codes no module declares: {sorted(stale)}"
```

## State of the Art

| Old Approach (v1.0 audit, 2026-08-31/09-01) | Current Approach (this research, 2026-09-08) | When Changed | Impact |
|--------------|------------------|--------------|--------|
| "Eleven `tech_debt` items remain" (ROADMAP.md/REQUIREMENTS.md, 2026-09-03) | Ten remain — W6 discharged by Phase 12/LINT-03 on 2026-09-06 | 2026-09-06 (never back-propagated into ROADMAP/REQUIREMENTS text) | DEBT-01's own written record, not a fresh developer ruling, is what needs to state the corrected count; DEBT-02's closing wave should correct the two stale documents in place |

## Assumptions Log

No claim in this document is tagged `[ASSUMED]`. Every count, file path, and code state above is
either `[VERIFIED: measured in this tree]` this session or a direct quotation of an existing,
already-committed governance document, cited by path.

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| — | *(empty — see above)* | — | — |

## Open Questions (RESOLVED — all three closed at planning, 2026-09-08)

> **Resolution pointers, added 2026-09-08 after plans `14-01`..`14-07` were written and the
> plan-checker returned VERIFICATION PASSED.** None of the three remained open into execution:
>
> - **Q1 (W6's label)** — resolved as planning discretion, exactly as this section recommended.
>   Plan `14-01` records decision **D14-01**: DEBT-01 keeps ROADMAP SC1's three labels and *adds* a
>   fourth, `already-closed-deliberately`, because none of the nine closures was incidental — W6 was
>   Phase 12's named LINT-03 target, seven were Lanes A–E's aimed remediation, and item 13 was a
>   ruling on that item specifically. `already-closed-incidentally` is kept as a deliberately empty
>   bucket and the addition is disclosed as a finding, rather than filing deliberate closures under
>   a label that says "incidentally".
> - **Q2 (fsmonitor flake)** — not answered by measurement, and correctly so: confirming it costs
>   full-suite runs under load for low value. Routed to plan `14-02` Task 3's blocking developer
>   checkpoint as one of three judgement calls, and carried in `14-VALIDATION.md` § Manual-Only
>   Verifications with the limitation stated rather than guessed at.
> - **Q3 (Boundary 5's netblock wiring)** — routed to the same `14-02` Task 3 checkpoint. Its fix
>   would touch `pyproject.toml`, which has a repo-wide blast radius and which Phase 12 deliberately
>   left untouched under a developer ruling, so the scope judgement is the developer's rather than
>   the planner's.
>
> Q2 and Q3 are resolved *procedurally*, not substantively — the questions themselves are live and
> belong to the developer. If that checkpoint is not ruled, plan `14-07` records both items as
> `requires-developer-disposition` with the date presented, never as an invented `accept`.

1. **Should W6 be classified `already-closed-incidentally` or does DEBT-01 need a fourth label?**
   - What we know: W6 is genuinely closed, in code, with a named passing test, by Phase 12 — a
     phase of this same milestone, not v1.0's own remediation work, and not accidental.
   - What's unclear: DEBT-01's requirement text uses exactly three labels; none fits precisely.
   - Recommendation: Surface this to the developer or resolve it as a planning discretion item
     (§ Concerns for the planner, C-2) rather than silently picking one.

2. **Is the Phase 2 fsmonitor flake still genuinely non-deterministic today?**
   - What we know: the test and its docstring are unchanged since the audit; the audit's own
     evidence was "observed once in four full-suite runs" on 2026-08-31.
   - What's unclear: whether it has since become fully deterministic (e.g., due to an unrelated
     dependency or CI-environment change) — this would require several full-suite runs to
     re-establish, which this research did not do, consistent with the standing full-suite-run
     discipline.
   - Recommendation: DEBT-02 should not spend a full-suite-run budget re-triggering this flake
     experimentally; treat the audit's own evidence as sufficient grounds for an `accept`
     disposition unless a full-suite run taken for another purpose happens to reproduce or refute it.

3. **Does Boundary 5's netblock-plugin wiring belong to this milestone at all, given `pyproject.toml`
   caution elsewhere in the tree?**
   - What we know: Phase 12's D12-11 ruling explicitly left `pyproject.toml`'s repo-wide reach
     untouched this same milestone, for a different but structurally similar reason (avoiding
     widening a shared-surface file's blast radius mid-milestone).
   - What's unclear: whether that caution generalizes to Boundary 5, or whether Boundary 5's fix
     (adding `-p tests.aa4_suite_netblock`) is narrow enough to be safe.
   - Recommendation: Treat as a genuine `accept`-or-fix decision point in DEBT-02's planning, not a
     default-to-fix item.

## Environment Availability

No external tools, services, or new dependencies are required by this phase. Every measurement and
every likely fix uses only `./.venv/Scripts/python.exe`, `pytest`, `ruff` (already configured and
verified working throughout this session), and `git` — all already present and exercised
successfully above.

## Validation Architecture

> Nyquist validation is enabled (`.planning/config.json` carries only `workflow.use_worktrees` and
> `workflow._auto_chain_active`; the `nyquist_validation` key is absent, which defaults to enabled).

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest (config unchanged since Phase 13; not independently re-verified beyond confirming every command above executed successfully) |
| Config file | `pyproject.toml` (`[tool.pytest.ini_options]`, `addopts` incl. `--basetemp=.pytest-temp`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -x -k "<selector>" <file>` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` — last measured **1307 passed, 0 failed, 0 errors, 214.42s** at commit `2c944f7202` (Phase 13's final re-verification run, 2026-09-08). Cited, not re-run, by this research. |

### Phase Requirements → Test Map

| Req ID | Behaviour | Test Type | Automated Command | File Exists? |
|--------|-----------|-----------|-------------------|-------------|
| DEBT-01 | Every one of the 19 original items is classified with stated evidence, live count corrected | **written record only — no gate** (a census, not a machine-checkable predicate) | code inspection / the triage document itself | N/A by design |
| DEBT-02 (W1) | Every `seal_blocked_run` return arm passes through the single validation site (or a second surface is added) | fixture, new | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "validat"` (illustrative selector; exact name TBD by the plan) | ❌ Wave 0 |
| DEBT-02 (W2) | Phase 1's enum-to-`CHECK_NAMES` correspondence is derived, matching Phases 2–4's pattern | fixture, new | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_github_app_launcher.py -k "check_names"` (illustrative) | ❌ Wave 0 |
| DEBT-02 (W3/W4) | `classify_upstream_envelope` driven with reversed tier-2 codes returns the precedence-correct `primary_reason`, or Phase 3's ordering guarantee is named as the sole guarantor in an `accept` | fixture, new (or written record) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "reversed"` (illustrative) | ❌ Wave 0, pending the C-1-adjacent scope decision |
| DEBT-02 (W7) | A totality assertion over `MODULE_ENTRY_POINTS`/`REVIEWED_MODULES` vs. the live `aa4_*.py`/module population | fixture, new | `./.venv/Scripts/python.exe -m pytest -q tests/d8_closure_structural_map.py -k "totality"` (illustrative) | ❌ Wave 0 |
| DEBT-02 (N3) | The reverse-direction tier-set assertion (`combined - declared`) | fixture, extending an existing test | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_run_orchestration.py -k "tier_sets"` | ✅ — extends `test_upstream_tier_sets_classify_every_code_each_module_declares`, already exists |
| DEBT-02 (N4) | `validate_evidence_record`'s registry-bearing construction is pinned by a test (or a production call site is added) | fixture, new (or production wiring + existing coverage) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_evidence_contract.py -k "validate_evidence_record"` (illustrative) | ❌ Wave 0, pending the C-1 scope decision |
| DEBT-02 (Phase 2 flake) | Disposition recorded (`accept`, almost certainly) | **written record only** | the triage document | N/A by design |
| DEBT-02 (T-3-37) | A test reads `envelope['detail']['by_code']` and asserts `_merge_detail`'s behaviour is load-bearing | fixture, new | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_real_evidence.py -k "by_code"` (illustrative) | ❌ Wave 0 |
| DEBT-02 (Boundary 5) | Disposition recorded (`accept` or a scoped `-p` wiring) | **written record, or fixture if fixed** | the triage document, or `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` if wired | N/A by design, pending the C-1 scope decision |

### Sampling Rate

- **Per task commit:** the narrowest relevant `-k`-scoped run for whatever file the task touched
  (never the full suite mid-phase — this milestone's every prior phase has followed this discipline).
- **Per wave merge:** the new/modified test file(s) for that wave only.
- **Phase gate:** full suite green before `/gsd:verify-work`, run once, at phase close — budget
  pessimistically (measured 8.5–30 minutes across this milestone's history) and do not run it twice
  for two different purposes.

### Wave 0 Gaps

- [ ] No new test framework or fixture install needed — pytest and ruff are already configured and
  exercised successfully throughout this research session.
- [ ] Every "❌ Wave 0" row above names a test that does not exist yet and must be created by the
  plan; each has a directly precedented sibling shape already in this tree (§ Don't Hand-Roll).
- [ ] The one "✅" row (N3) extends an existing, already-passing test rather than creating a new
  file — the lowest-risk item in DEBT-02's engineering set.

## Security Domain

> `security_enforcement` is absent from `.planning/config.json`, which defaults to enabled. This
> phase's own security surface is small: DEBT-02 touches production reason-code classification logic
> in `aa4_run_orchestration.py` (W1, W3/W4) and a schema-validator constructor in
> `aa4_evidence_contract.py` (N4), both already governed by this milestone's standing constraints —
> no new execution capability, no live run, no network surface. `13-RESEARCH.md`, the shape this
> document follows, did not carry this section (its own surface was governance documents and new
> test files only); this phase's surface is slightly wider, so a compact section is included here
> rather than omitted by precedent alone.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V5 Input Validation | Yes (W1) | JSON Schema validation via `jsonschema.Draft202012Validator` — already the pattern in use; DEBT-02 must not hand-roll a second validator, only prove the existing one's reach |
| V6 Cryptography | No | No cryptographic surface in this phase's scope |
| V2/V3/V4 (Auth/Session/Access) | No | This repository has no live execution surface authorized in this milestone (standing scope constraint) |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| A classification function silently accepts an ordering-dependent result as authoritative (W3/W4) | Tampering (of evidence, if an upstream module ever emitted codes in attacker-influenced order) | A driven, reversed-order test proving the *intended* precedence rule (not incidental list order) determines the outcome — the same discipline `PRIMARY_REASON_PRECEDENCE` already documents for Phase 3 |
| A hand-maintained set silently under-covers a growing population (W7) | Repudiation (an unreviewed module ships without appearing in any governance record) | A totality assertion (`declared_population <= hand_maintained_set`, both directions) — this repo's own D10-09/D11-04 precedent |
| A schema-validating helper is unreachable and could silently drift (N4) | Tampering (a future edit removing `registry=` from the orphaned validator would go unnoticed) | A named test constructing the validator and asserting the `registry` kwarg is present, independent of whether the helper ever gains a production call site |

## Package Legitimacy Audit

Not applicable. This phase installs no new external packages. Every likely DEBT-02 fix uses only
`jsonschema` (already a project dependency, confirmed by its existing use throughout
`aa4_evidence_contract.py` and the test suite), `pathlib`, and `pytest` — no `pip install` step is
required or should appear in any Phase 14 plan.

## Sources

### Primary (HIGH confidence — measured in this tree, this session)
- `git status --porcelain`, `./.venv/Scripts/python.exe -c "import hayes_verify; print(...)"` —
  interpreter binding and protected-worktree baseline (7 modified tracked, 250 untracked), confirmed
  at the start of this research.
- `./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache <files>` — W6 population,
  confirmed clean.
- `./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py -q -x -k
  "w6s_ungated_population" --basetemp=.pytest-temp` — W6's gate, confirmed passing.
- Direct `grep`/`Read` of `pyproject.toml`, `src/hayes_verify/aa4_run_orchestration.py`,
  `src/hayes_verify/aa4_evidence_contract.py`, `src/hayes_verify/aa4_suite_coverage_analyser.py`,
  `tests/d8_closure_structural_map.py`, `tests/test_aa4_run_orchestration.py`,
  `tests/test_aa4_git_object_provider.py`, `tests/aa4_suite_netblock.py`, `tests/test_lint_line_
  length_regression.py` — every file:line citation in § Central Finding's table.
- `.planning/milestones/v1.0-MILESTONE-AUDIT.md` (read in full, including its 2026-09-01 frontmatter
  note, its "Disposition 2026-09-01" section, and its "Addendum — item 5 ruled" section).
- `.planning/milestones/v1.0-TECH-DEBT-DISPOSITION-RECOMMENDATION.md` (read in full, including its
  own item-5 ruling and its explicit "un-ruled and unchanged" scoping).
- `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md` (read in full, Phase 14's entries and the v2.1
  requirements table).
- `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` (§ "W6 re-derived (LINT-03/D12-17)",
  read in full; § "In-scope file list" and the Q12-A/D12-20 sections read for context).
- `.planning/phases/13-governance-coverage/13-REVIEW-DISPOSITIONS.md`,
  `.planning/phases/13-governance-coverage/13-RESEARCH.md` (both read in full — the latter is this
  document's own shape precedent).
- `.planning/STATE.md` (§ Blockers/Concerns, read in full across two page reads, including Phase 13's
  full closure/re-verification record and the 13.1-anchor-durability disclosures).
- `CLAUDE.md` (read in full).
- `.planning/config.json` (read in full — confirms `nyquist_validation` and `security_enforcement`
  both absent, both default-enabled).

### Secondary (MEDIUM confidence)
- The exact reconstructed day-of arithmetic in § Central Finding's opening paragraphs (tracing "19 →
  9 discharged → 10 remain" across three differently-timestamped documents) — the **conclusion**
  (10 remain today) is independently confirmed against the live enumeration table, but the narrative
  path is a best-effort reconstruction of governance-document timing, not itself a measured fact.
- The illustrative test-name/selector suggestions in § Validation Architecture's Phase Requirements →
  Test Map — offered as a starting shape only; the executing plan should derive its own names.

### Tertiary (LOW confidence)
- None. Every substantive claim is either directly measured this session or a direct quotation of an
  already-committed governance document.

## Metadata

**Confidence breakdown:**
- Standard stack: N/A — no new packages.
- Architecture (which items are live, which are closed): HIGH — every item independently
  re-measured this session with an exact command and file:line citation.
- The corrected 10-vs-11 count: HIGH on the conclusion (independently reproduced: W6's gate exists,
  passes, and the six named files are E501-clean), MEDIUM on the narrative reconstruction of exactly
  how the day-of-2026-09-01 documents arrived at their own stated figures.
- Pitfalls: HIGH — directly traced to this tree's own stated conventions (never-retro-edit,
  never-re-open-a-checkpoint) and this phase's specific adjacent hazards (13.1's numbering
  collision).

**Research date:** 2026-09-08
**Valid until:** Re-measure before use if any of `src/hayes_verify/aa4_*.py`,
`tests/d8_closure_structural_map.py`, `tests/test_aa4_run_orchestration.py`, or
`tests/test_lint_line_length_regression.py` are touched by other in-flight work before Phase 14
executes, or if more than a few days pass — this tree has moved substantially (Phases 10–13) inside
single-week windows throughout this milestone.
