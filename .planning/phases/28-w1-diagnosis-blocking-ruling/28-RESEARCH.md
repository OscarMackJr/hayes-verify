# Phase 28: W1 Diagnosis & Blocking Ruling - Research

**Researched:** 2026-09-27
**Domain:** Internal governance/diagnosis of an existing, fully-shipped EMS-applicability resolver
and profile-fallback pipeline (no new library, no new transport, no new UI). The phase is almost
entirely new tests and written records against code that already exists and already works as
built.
**Confidence:** HIGH throughout. Every load-bearing claim below was either measured in-process
against the real `../ems` pin during this research session (marked `[VERIFIED: measured]`) or read
directly from shipped source/tests/records (marked `[CITED: <path>]`). No `[ASSUMED]` claims remain
uncorrected in the Assumptions Log; the two genuinely open forks are recorded as Open Questions, not
smoothed over.

## Summary

Phase 28 asks four things (DIAG-01..04), and for three of them the honest finding is: **the
mechanism already exists, is already correct, and this phase's job is to write tests that assert it
and a record that states it — not to build anything new.** `resolve_control_applicability` /
`resolve_every_control` (`src/hayes_verify/demo1a_applicability_resolution.py`) and
`outcome_when_authority_absent` (`src/hayes_verify/demo1a_profile_approval_gate.py`) were shipped in
Phases 22/23 and have not changed since. Running them in-process against the real EMS pin
`62a8955dc28d9458cd1167fad314926e057c31fc` for all 21 approved controls, with
`target_classification=None`, measured (this session, `[VERIFIED: measured]`) that **every one of
the 21 refuses with the identical code `EMS_NOT_APPLICABLE_RULE_ABSENT`, at `_entry_refusal`'s own
internal position 4, mapping through `outcome_when_authority_absent` to `UNSUPPORTED` for all 21**.
Two in-memory counterfactual legs (D28-02), run against a `copy.deepcopy`'d document that was never
written back anywhere, confirmed the causal claim precisely: supplying all eight classification
facts as `KNOWN_TRUE` moves nothing (Leg 1: all 21 still refuse at position 4), while injecting the
Hayes-declared hypothetical rule shape into one control's in-memory entry moves it past position 4
to a resolved state (Leg 2). A third counterfactual (mutating `default_applicability_result`
directly, Path B) refuses one position earlier, at position 3
(`EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`) — confirming D28-05's correction that Path B is
not a viable deeper version of Path A, it is refused on its own account.

The one genuinely new fact this research surfaces, not previously written down anywhere in this
tree: **a "successful," fully-sealed run of the existing pipeline against 21/21 `UNSUPPORTED`
control results reports `run_status: "NO_CONTROL_RESOLVED"` and `exit_code: EXIT_OK (0)`
simultaneously** — the same `run_status` token a fully *refused* run (bad target, bad profile)
reports, because `demo1a_control_evaluators.RESOLVED_OUTCOME_TOKENS` is `("PASS", "FAIL",
"NOT_APPLICABLE")` and does not include `UNSUPPORTED`. This is measured directly from a committed
golden fixture (`tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json`) and
reconfirmed by re-running the existing, currently-green
`tests/test_demo1a_run_entrypoint.py::test_a_fixture_run_seals_a_schema_valid_package`
`[VERIFIED: measured]`. It is exactly the kind of fact the go/no-go and acceptance packets (Phases
28, 31, 32) must state in their first paragraph, unsoftened: **exit code 0 and a sealed package are
not evidence of anything resolved.**

**Primary recommendation:** Build DIAG-01/02/03 as new tests and new written/JSON records only — no
new `src/hayes_verify/*.py` module is structurally required, because every function this diagnosis
needs already ships. Adding one is optional (see § Don't Hand-Roll and § Declared-Paths below) and,
if chosen, has one concrete, mechanical cost: it bumps `test_demo1a_phase_governance.py`'s pinned
module count (currently 19) — plan for that edit explicitly rather than being surprised by it.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|---|---|---|---|
| Resolve applicability at the EMS pin | Existing library (`demo1a_applicability_resolution`) | — | Already shipped, pure, git-read-only; this phase calls it, never edits it |
| Map an authority-absent code to an outcome | Existing library (`demo1a_profile_approval_gate`) | — | `outcome_when_authority_absent` already shipped; called as-is |
| Classify a candidate applicability-resolution path | Written record (new, this phase) | — | A table in a doc, not code; DIAG-02 |
| Pre-register a per-control prediction | Written record + fixture test (new) | Digest pin (new, test-level) | JSON + prose, committed once, never edited (D28-07/08/10) |
| Prove no write reaches `../ems` | Test / AST inspection (new) | — | Mirrors `tests/test_aa4_launcher_purity.py`'s `assert_pure` shape |
| Prove commit ordering (prediction before transport) | Test / git ancestry (new, composed from existing reader) | — | Reuses `demo1a_git_reader`'s four-verb allowlist and `demo1a_checkpoint_ancestry`'s generic walker |
| Record the blocking developer ruling | Checkpoint record (new doc) + orchestrator's own `AskUserQuestion` | — | Mirrors `27-CHECKPOINT-DEMO1B-GATE.md`; never agent-authored |

## User Constraints (from CONTEXT.md)

### Locked Decisions

- **D28-01 (Resolver + fallback):** The offline diagnosis test resolves each of the 21 profiled
  controls at the EMS pin with `target_classification=None`. It does not run the entry point (an
  entry-point run with the ruled SHA is impossible offline).
- **D28-02 (Both legs):** Two in-memory counterfactual legs, neither writing any EMS file. Leg 1:
  all eight classification facts known — every control still refuses at position 4 (proves Path C
  alone moves nothing). Leg 2: an in-memory `HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1` rule moves
  a control past position 4 (proves Path A is the lever; a Hayes hypothetical, never EMS data, and
  the record must say so).
- **D28-03 (Pin + recorded HEAD note):** Tests assert only at `CONFIRMED_EMS_PIN`. The record also
  carries a dated, one-time, non-test observation of whether local `../ems` HEAD differs from the
  pin and whether any `not_applicable_rule` is non-null there.
- **D28-04 (No change, proven):** The EMS request register stays byte-stable; a new named test
  asserts each of the 21 profiled controls has an `EMSREQ-APPLIC-RULES` row; the record states "no
  new or changed request" with its reason.
- **D28-05 (Classify + mark non-viable):** Path B (EMS republishes `default_applicability_result`)
  is "EMS governance," refused at position 3 under
  `not_applicable_semantics.requires_explicit_controlled_rule`, proven by a counterfactual. Not
  requested of EMS.
- **D28-06 (Named AST/no-write test):** A named test inspects the phase's new test and source files
  for any write-capable call reaching the EMS root: open-for-write, `write_text`/`write_bytes`,
  subprocess git write verbs. Counterfactual legs mutate only in-memory copies (T-22-23 style).
- **D28-07 (Per-control + run-level):** The prediction: per-control terminal state/reason
  code/refusal position for each of 21; `per_state_counts` and expected exit code for the run; a
  stated falsification list.
- **D28-08 (JSON + prose, digest-pinned):** Machine-readable JSON plus short dated prose; a named
  test pins the JSON's sha256.
- **D28-09 (Named commit-order test):** A named test asserts the prediction-introducing commit is an
  ancestor of every commit touching a transport/live module path; holds vacuously now, enforced
  through Phases 29-31; the prediction is committed alone.
- **D28-10 (Before the checkpoint):** Prediction committed and digest-pinned before the gate. A
  later changed prediction is a new, separately committed record; the original is never edited.
- **D28-11 (Measured options, no label):** Concrete alternatives with measured consequences for each
  gate item; no option carries a recommendation label.
- **D28-12 (Independent):** The two gate items are asked and recorded separately; a partial ruling
  closes only its own item.
- **D28-13 (Phase 21/23/27 pattern):** Agent-written packet ("prepared by an agent, rules on
  nothing") + skeleton record (NOT YET ASKED / NOT YET RULED). Orchestrator alone asks and records,
  commits the record alone before any tracking write. Never auto-approved by any workflow flag.
- **D28-14 (Yes, stop only at the gate):** Runs unattended through plan → execute → review/gap-close;
  gap-closes any Critical; stops at the blocking checkpoint.

### Claude's Discretion

- Module, test and record file names, and where the diagnosis record lives (phase dir vs
  `docs/demo1b/`), consistent with existing DEMO-1A naming.
- The JSON shape of the prediction record, subject to D28-07/D28-08.
- The exact option labels and consequence text for each gate item, subject to D28-11 (no
  recommendation labels) and a test pinning the labels (Phase 23's `OFFERED_OPTIONS` pattern).
- How the AST no-write test identifies "the phase's new files" (explicit list vs. a declared set).

### Deferred Ideas (OUT OF SCOPE)

None recorded for this phase. Per-control evidence design, seams for the four seamless classes, and
any target-contract amendment (Path C) are recorded in `REQUIREMENTS.md` § Future and must not be
reopened here. Any live network action, transport code, EMS-value setting/inference, or writing
anything under `../ems` is out of scope (Phases 29-31; `AUTHORITY.md`).

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|---|---|---|
| DIAG-01 | Fixture-only diagnosis traces, for each of the 21 controls, the refusal chain (file:function, code) a live run would hit | § Chain-Position Numbering and § Measured 21-Control Table below give the exact codes, functions and positions, measured against the real pin |
| DIAG-02 | Every candidate applicability path classified EMS-governance vs. Hayes code; register records any new/changed request; nothing writes `../ems` | § Candidate-Path Classification (Paths A-D) and § AST No-Write Test Precedent; register coverage measured at 21/21 |
| DIAG-03 | Predicted per-control outcome committed before any Phase 29/30 transport code exists | § Prediction Record Shape and § Commit-Order Test Precedent |
| DIAG-04 | Blocking checkpoint; two independent developer rulings; never auto-approved, never agent-authored | § Checkpoint-Record Machinery Precedent |
</phase_requirements>

## Chain-Position Numbering (defined once, precisely)

This is the single most important precision fix this research makes: the roadmap and
`.planning/research/v4.1/ARCHITECTURE.md` both say "position 4," and this must be stated
unambiguously so a new test can assert the *code*, not just the number (CLAUDE.md § Threat models:
"cite the test, not the absence").

**"Position N" indexes `_entry_refusal`'s own internal walk** (`src/hayes_verify/
demo1a_applicability_resolution.py:814-856`) — the checks that run only once an `entry` (a specific
control's dict) is already in hand. It does **not** include the checks that run before an entry is
even looked up. Read top to bottom, `[CITED: src/hayes_verify/demo1a_applicability_resolution.py]`:

**Before `_entry_refusal` is ever reached** (not numbered "position N" by this research or by
ARCHITECTURE.md):
1. `EMS_SOURCE_REFUSED_AS_AUTHORITY` — decided in `resolve_control_applicability`, before
   `applicability_refusal` is even called (classifier-level: is the source trusted at all).
2. `_document_refusal` (`applicability_refusal`'s first half, lines 802-811): `EMS_SOURCE_DOCUMENT_
   UNREADABLE`, then the first of three semantics-recognition checks
   (`EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED`, `EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED`,
   `EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED`), first match wins.
3. Entry-presence: `EMS_CONTROL_ENTRY_ABSENT` (the requested id matched no entry at all).

**`_entry_refusal`'s own nine sequential checks, for an entry already in hand** — this is what
"position N" means:

| Position | Predicate | Code on failure |
|---|---|---|
| 1 | `_control_entry_well_formed` | `EMS_CONTROL_ENTRY_MALFORMED` |
| 2 | `_control_id_shared` | `EMS_CONTROL_ENTRY_AMBIGUOUS` |
| 3 | `_control_default_applicability_recognised` | `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED` |
| **4** | `_not_applicable_rule_present` | **`EMS_NOT_APPLICABLE_RULE_ABSENT`** |
| 5 | `_recognised_rule_when` returns `None` | `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED` |
| 6 | `_rule_fields_declared` | `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED` (same code, second sub-check) |
| 7 | `_not_applicable_authority_present` | `EMS_NOT_APPLICABLE_AUTHORITY_ABSENT` |
| 8 | `_not_applicable_authority_recognised` | `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED` |
| 9 | per-field loop (target_classification is consulted here, first time) | `TARGET_CLASSIFICATION_UNKNOWN` |
| (else) | — | returns `None` (resolved; caller distinguishes `RESOLVED_NOT_APPLICABLE`/`RESOLVED_APPLICABLE`) |

Position 4 is where every real control terminates, because EMS's own schema pins
`not_applicable_rule` to `type: null` for the whole population — the check at position 4 never
passes for real data, and `target_classification` (consulted only at position 9) is never even
reached. This matches ARCHITECTURE.md's own citation and is corroborated by a pre-existing Phase 22
measurement, `[CITED: .planning/phases/22-ems-classification-applicability-resolution/
22-RED-OBSERVATIONS.md:17]`, which already recorded `EMS_NOT_APPLICABLE_RULE_ABSENT` as the real
pinned commit's code for at least the first control.

**The new fixture-only test for DIAG-01 must assert the code (`record["code"] ==
r.EMS_NOT_APPLICABLE_RULE_ABSENT`), not merely a position number**, per CLAUDE.md's rule that a
mitigation/measurement names the executable check, not a paraphrase of it.

## Measured 21-Control Table `[VERIFIED: measured]`

Measured this session by importing `hayes_verify.demo1a_applicability_resolution` and
`hayes_verify.demo1a_profile_approval_gate` directly (never a bare `python`; never a write to
`../ems`) and calling `resolve_control_applicability(control_id, ems_commit=CONFIRMED_EMS_PIN,
ems_repository_root=EMS_ROOT, target_classification=None)` for each of the 21 controls in
`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, then
`outcome_when_authority_absent(control, code)`:

| Control | Code | Applicability | `_entry_refusal` position | `outcome_when_authority_absent` |
|---|---|---|---|---|
| EMS-CTRL-009, 010, 011, 012, 013, 014, 015, 017, 018, 019, 020, 021, 022, 030, 033, 039, 042, 052, 062, 075, 079 (all 21) | `EMS_NOT_APPLICABLE_RULE_ABSENT` | `APPLICABILITY_UNRESOLVED` | 4 | `UNSUPPORTED` |

**`per_state_counts` for the 21 (measured, matching the profile's declared `when_authority_absent`
for every control): `PASS: 0, FAIL: 0, NOT_APPLICABLE: 0, UNSUPPORTED: 21, HUMAN_REVIEW_REQUIRED: 0,
AUTHORITY_GAP: 0`.** Distinct codes across all 21: exactly one, `EMS_NOT_APPLICABLE_RULE_ABSENT`.

**Leg 1 (all eight classification facts known, `KNOWN_TRUE`):** re-measured with `target_
classification={f: CLASSIFICATION_KNOWN_TRUE for f in <the 8 EMSREQ-APPLIC-RULES fields>}` for all
21 — every control still returns `EMS_NOT_APPLICABLE_RULE_ABSENT`. **Confirms Path C alone moves
nothing.**

**Leg 2 (in-memory hypothetical rule):** read the real admitted document via
`_read_admitted_authority` (read-only), `copy.deepcopy`'d it (the copy is never written anywhere),
injected into the copy's `EMS-CTRL-009` entry a `not_applicable_rule = {"rule_kind":
"HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1", "when": {"production": "KNOWN_TRUE"}}` and a matching
`not_applicable_authority`, then called the pure `applicability_refusal(entry, document=...,
target_classification=...)` directly (the same T-22-23 in-memory-neutralisation shape already used
by `tests/test_demo1a_applicability_resolution.py::_load_bearing_pair`):
- Same entry, unmutated, `target_classification=None` → `EMS_NOT_APPLICABLE_RULE_ABSENT` (matches
  the real measurement above).
- Mutated entry, `target_classification=None` → `TARGET_CLASSIFICATION_UNKNOWN` (position 9 — the
  rule now exists, but no fact is supplied).
- Mutated entry, `target_classification={"production": "KNOWN_TRUE"}` → resolves (`applicability_
  refusal` returns `None`; the match is exact, so the terminal state is `RESOLVED_NOT_APPLICABLE`).

**Confirms Path A is the lever: an EMS-published rule (here, a Hayes-declared hypothetical
stand-in), not a classification-fact supply, is what moves a control past position 4.**

**Path B counterfactual:** mutated `EMS-CTRL-009`'s `default_applicability_result` directly to
`"NOT_APPLICABLE"` (no rule added) → `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`, position 3.
**Confirms D28-05: Path B refuses on its own account, one position earlier than Path A/C would even
reach; it is not a deeper version of Path A.**

**The run-level fields (DIAG-03), measured via existing shipped evidence, not derived:**
`tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json` — a committed golden
fixture already sealing the real 21-control approved profile against the real EMS pin — records
`"run_status": "NO_CONTROL_RESOLVED"` and `"per_state_counts": {"UNSUPPORTED": 21, ...all others
0...}`. Re-running the existing test that produces this exact shape,
`tests/test_demo1a_run_entrypoint.py::test_a_fixture_run_seals_a_schema_valid_package`, passed
(`1 passed`) this session, confirming `exit_code == entrypoint.EXIT_OK (0)`. **The counter-intuitive
fact the go/no-go and acceptance packets must state plainly: exit code 0 and `sealed: true` occur
*together with* `run_status: "NO_CONTROL_RESOLVED"`** — because `demo1a_control_evaluators.
RESOLVED_OUTCOME_TOKENS = ("PASS", "FAIL", "NOT_APPLICABLE")` does not include `UNSUPPORTED`
(`[CITED: src/hayes_verify/demo1a_control_evaluators.py:145-150,817-833]`), so a run where every
control resolves cleanly to `UNSUPPORTED` reports the *same* `run_status` token as a run that was
refused outright before evaluation ever started. This is not something the live target's identity
changes: applicability resolution and evaluation both key off the EMS pin and the approved profile,
neither of which differs between the fixture-target golden run and the ruled live-target run.

## Candidate-Path Classification (Paths A-D)

Already fully worked out in `.planning/research/v4.1/ARCHITECTURE.md` Part 1 and now measured, not
merely argued:

| Path | What it requires | Classification | Measured status |
|---|---|---|---|
| A | EMS publishes a real `not_applicable_rule` + `not_applicable_authority` for one or more of the 21, in the recognised shape | **EMS governance** | Leg 2 proves reachability once published; today it exists only as a Hayes-declared hypothetical (D22-08), never real EMS data |
| B | EMS republishes `default_applicability_result` as something other than the schema-pinned const | **EMS governance** | Refused at position 3 (`EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`), measured; not a viable deeper version of A (D28-05 correction of ARCHITECTURE.md:79) |
| C | Hayes amends `demo1a_target_contract.schema.json` to carry the eight classification fields | **Hayes code**, but produces nothing alone | Leg 1 proves supplying all eight facts moves nothing while position 4 still refuses |
| D | Do nothing; run as built | Already selected (D22-07) | Measured: 21/21 `UNSUPPORTED`, `per_state_counts` and `run_status` as above |

**Register status (DIAG-02, D28-04):** measured this session — `docs/demo1a/
DEMO_1A_EMS_AUTHORITY_REQUESTS.md` § EMSREQ-APPLIC-RULES already carries a row for **all 21** of the
profiled controls (it carries all 80 real EMS controls; the 21 are a subset). Reproduced via
`hayes_verify.demo1a_profile_conditions.ems_authority_request_rows(committed_map, candidate)`:
176 total register rows, 80 with `request_id == "EMSREQ-APPLIC-RULES"`, and the 21 profiled control
ids are a proper subset of the 80 (`missing: set()`). **No new or changed EMS request is needed for
DIAG-02** — D28-04's new test only needs to assert this coverage (a positive containment check),
never regenerate or edit the register. Model the new test on
`tests/test_demo1a_profile_records.py::test_every_ems_owned_gap_of_every_control_has_a_request_row`
(same loaders: `_load_record(MAP_PATH)`, `_load_record(CANDIDATE_PATH)`,
`conditions.ems_authority_request_rows`), and place it beside that test per the CONTEXT note. Each
register row uses the key `"control"` (not `"control_id"`) for the control identifier — verified by
inspection, worth getting right on the first try.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| Resolving a control's applicability at the pin | A new resolver, a re-implementation of the precedence walk | `demo1a_applicability_resolution.resolve_control_applicability` / `resolve_every_control`, called as-is | Already correct, already tested exhaustively (Phase 22, ~1000 test cases); this phase only *calls* it |
| Mapping a refusal code to an outcome | A new fallback table | `demo1a_profile_approval_gate.outcome_when_authority_absent` | Already the one place this decision is made (D23-22); re-deriving it risks silently diverging from the shipped rule |
| Neutralising one check to prove reachability | Writing to a throwaway git repo (heavier than needed for D28-02) | The pure `applicability_refusal(entry, document=..., target_classification=...)` call directly on an in-memory `copy.deepcopy`'d document (T-22-23 shape) | Genuinely in-memory, matching D28-02's own "neither writes any EMS file" wording more literally than the throwaway-git-repo pattern `test_a_synthetic_rule_reaches_not_applicable` uses (that pattern writes to a `tmp_path` repo, which is not `../ems` but is still a write) |
| Detecting a write-capable call to `../ems` | A bespoke regex/grep gate (CLAUDE.md's own named failure mode: a "grep gate" that was described but never built, T-1-19) | The `ast.walk`/`ast.Call` shape already proven in `tests/test_aa4_launcher_purity.py` (`import_closure`, `assert_pure`, `FORBIDDEN_CALLS`) | Same mechanism this repo already trusts for "this module is pure"; a regex-only gate is exactly the failure class CLAUDE.md warns against |
| Proving commit order (prediction before transport) | A new git-walking function from scratch | `demo1a_git_reader`'s four-verb allowlist plus `demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits`, which already takes `ruling_commit`, `base_commit`, `head_commit`, `pinned_paths` as **caller-supplied** arguments — it is generic infrastructure, not Phase-21-specific | Calling it with `ruling_commit=<the prediction's own commit>` and a new, Phase-28-owned `pinned_paths` set is composition, exactly the precedent `demo1a_profile_ancestry.py`'s own docstring argues for ("composition, not a new walker") |
| Recording the checkpoint | A bespoke Q&A format | The Phase 21/23/27 skeleton-record pattern (`NOT YET ASKED`/`NOT YET RULED`, pinned `OFFERED_OPTIONS`, "prepared by an agent, rules on nothing") | Directly named by D28-13; three prior phases' worth of hardening already went into this shape |

**Key insight:** this phase's biggest risk is not missing functionality — it is **re-deriving
something that already exists**, or writing a claim in prose where CLAUDE.md requires a named test.
Every "Don't Hand-Roll" row above exists because a prior phase in this exact repository already
built the precedent and a shortcut would either duplicate it or (for the AST/no-write case)
literally repeat the failure pattern CLAUDE.md's own governing incident describes.

## Declared-Paths and Module-Count Mechanics (a concrete "gotcha," measured)

**Do not extend `demo1a_profile_ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`.** This
constant is a closed, historical record proving no v4.0 Phase-24-27 artifact predates the Phase 23
profile ruling commit (`3c8e899f0cc489028e50396e6c0dd38f7355289a`), and it is guarded by raise-based
cardinality pins (`_require_cardinality`, currently 4/15/71/34) that would need bumping for an
unrelated reason if widened, and its own name would then misdescribe its membership `[CITED:
src/hayes_verify/demo1a_profile_ancestry.py:1-93]`. Two separate findings settle the CONTEXT.md's
open question here:

1. **A new Phase 28 module needs no declaration in that set to be *seen*.** `is_phase_twenty_four_
   to_twenty_seven_path`'s second shape matches any `demo1a_`-namespaced path not already in the
   Phase 20-23 pinned union — a regex/glob match, not an enumeration. Any new file Phase 28 adds
   that keeps the `demo1a_` naming convention (as `Claude's Discretion` already recommends) is
   automatically inside `is_demo1a_artifact_path`'s reach. The declared-path set exists only for the
   six *non*-`demo1a_`-prefixed "escaping shapes" this repository has actually measured (e.g.
   `registry/controls.json`); Phase 28 has no reason to produce one of those.
2. **Even if seen, the ancestry check for that set is about a different ruling entirely** (D23-18(b):
   nothing predates the *profile* ruling) and would pass vacuously for any Phase 28 commit, which
   necessarily post-dates it by construction. **D28-09's commit-order property is a different,
   unrelated ancestry question** (nothing predates the *prediction* commit, scoped to
   transport/live paths) and needs its own small, explicitly-named path-pattern constant — see
   § Commit-Order Test Precedent below — not a slot in the Phase-24-27 set.

**A real, separate, mechanical cost that *will* trigger if a new `src/hayes_verify/demo1a_*.py`
module is added:** `tests/test_demo1a_phase_governance.py` globs `src/hayes_verify/demo1a_*.py` and
pins the count: `assert len(module_paths) == 19` — measured this session, currently exactly 19,
matching the pin. Any new module in that directory bumps this to 20 and the assertion must be
updated in the same commit, or the whole suite goes red on an unrelated-looking line. This is a
known, expected, mechanical cost in this codebase (it happened at least twice already — Phase 23-01
and 23-04, per `.planning/STATE.md`'s "module pin 8 -> 9" / "9 -> 10" notes) — not a defect, but
easy to miss if the planner assumes a new test-only file is free. **Recommendation given the
`[Don't Hand-Roll]` finding above (no new module is structurally required): prefer zero new
`src/hayes_verify/*.py` modules for DIAG-01/02/03/04, keeping this pin at 19 and avoiding the
question entirely.** If the commit-order test's path-pattern constant genuinely needs a stable,
importable home shared with Phases 29-30 (a legitimate reason), that is the one case worth paying
this cost for — but do it deliberately, with the pin bump named as its own verification step.

Also check, after any new module or test file: `tests/test_demo1a_profile_boundaries.py`'s
consumer-sweep and module-scope-figure pins (`assert len(outside) == 35`,
`_OUTSIDE_GLOB_ROUTING_EXEMPTIONS == 8`, `test_no_demo1a_module_consumes_a_profile_except_through_
the_phase_23_gate`) — these glob-scan the same directory tree and are cheap to run; treat a failure
there as informative, not as a blocker to design around in advance.

## Commit-Order Test Precedent (D28-09)

`demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits` (`src/hayes_verify/
demo1a_checkpoint_ancestry.py:202-`) is **generic**: `repository_root`, `base_commit`,
`ruling_commit`, `head_commit` and `pinned_paths` are all caller-supplied. It raises
`AncestryPreconditionError` unless `base_commit` is an ancestor of `ruling_commit` and
`ruling_commit` is an ancestor of `head_commit`, then walks first-parent history reporting every
commit that is **not** a descendant of `ruling_commit` and whose diff touches a path the predicate
accepts. `demo1a_profile_ancestry.py` composes this exact function with `ruling_commit` bound to the
Phase 23 profile ruling; nothing stops Phase 28 from composing it again with `ruling_commit` bound
instead to **the prediction's own commit**, and a **new**, explicitly named path-pattern set scoped
to "transport/live module path" (e.g. `src/hayes_verify/demo1a_live_*.py`,
`tests/test_demo1a_live_*.py`, and the two schemas ARCHITECTURE.md already names for widening:
`schemas/demo1a_assessment_package.schema.json`, `schemas/demo1a_target_contract.schema.json`) —
composition, not a new walker, exactly the precedent `demo1a_profile_ancestry.py`'s own docstring
argues for.

**Positive/negative control pair to mirror** (`tests/test_demo1a_profile_ancestry.py:133-160`):
`test_a_phase_24_directory_commit_before_the_profile_ruling_is_reported` (positive: a throwaway git
repo with a matching-path commit before the ruling *is* reported) paired with
`test_commits_after_the_profile_ruling_are_not_reported` (negative: matching-path commits after the
ruling are *not* reported). D28-09's own test needs the same pair, with "the prediction's commit"
standing in for "the profile ruling," and "a transport/live module path" standing in for "a Phase
24-27 path." This directly answers the CONTEXT's ask for "a negative control mechanism."

**Naming for Phase 29/30 to match, or widen under review:** name the pattern set explicitly (e.g.
`TRANSPORT_LIVE_MODULE_PATH_PATTERNS`) in whichever module hosts it, and record in the written
diagnosis that Phases 29-30 must either name their new modules to match it or widen it as a
reviewed change — this is already flagged in CONTEXT.md's "Derived consequences" and this research
confirms the mechanism to implement it with.

## AST No-Write Test Precedent (D28-06)

`tests/test_aa4_launcher_purity.py` already ships exactly the mechanism D28-06 asks for, one level
more general than needed (it enforces a *pure* import closure, not just "no write"):
`import_closure(source, module_name)` parses a file with `ast.parse`, walks it with `ast.walk`,
and for every `ast.Call` node checks `getattr(node.func, "id", None) or getattr(node.func, "attr",
None)` against a `FORBIDDEN_CALLS` frozenset (currently `__import__`, `import_module`, `eval`,
`exec`, `compile`, and more) `[CITED: tests/test_aa4_launcher_purity.py:50-151]`. `assert_pure`
raises on any disallowed import or forbidden call. This is the same AST-walk shape D28-06's own new
test should use, with its own forbidden-call set: `open` (when used with a write-capable mode is the
target, though the simplest safe rule is to forbid `open` entirely and require reads through
`demo1a_git_reader`), `write_text`, `write_bytes`, and any `subprocess.run`/`subprocess.Popen`-shaped
call whose argv contains a git verb outside `demo1a_git_reader.ALLOWED_GIT_VERBS`'s read-only set —
mirroring `demo1a_git_reader.py`'s own verb-allowlist discipline `[CITED: src/hayes_verify/
demo1a_git_reader.py:56-102]`. Scope the scan to "the phase's new test and source files" via an
explicit, declared frozenset of paths (following this repository's own consistent preference for
declared sets over implicit glob conventions, e.g. `demo1a_profile_ancestry`'s own declared-path
sets) — Claude's Discretion, but declared-set is the pattern this codebase always reaches for when
the same choice has come up before (Phase 20's `_MODULE_GLOB`, Phase 23-24's declared paths).

## Checkpoint-Record Machinery Precedent (D28-13)

`27-CHECKPOINT-DEMO1B-GATE.md` is the closest and most recent precedent, and its shape is directly
reusable `[CITED: .planning/phases/27-certification-the-closing-review-gate/
27-CHECKPOINT-DEMO1B-GATE.md:1-70]`:

- Opens with an explicit disclaimer: "Written by an agent; every unasked or unruled field is
  unruled on purpose," quoting CLAUDE.md § Human checkpoints directly.
- Per item: `## <ITEM> — <title>`, `**Presented in:** <packet path> § <section>`, `**Question as
  asked:**` (verbatim, or `NOT YET ASKED`), `**Options offered, in order:**` (verbatim, or `NOT YET
  ASKED`), then a `### Developer Ruling` sub-section with `**Option selected (verbatim):**`,
  `**Free-text notes (verbatim):**`, `**Provenance:**` (naming the orchestrator's own
  `AskUserQuestion`, explicitly "not relayed through any subagent").
- Named, explicit statement: "A partial ruling closes only what it covers," and a second,
  explicit statement: "Never auto-approvable... whatever `workflow.auto_advance`,
  `workflow._auto_chain_active` or `workflow.human_review_mode` says."
- "Committed alone, before any tracking write" — the same discipline D28-13 names.

The structural tests to mirror live in `tests/test_demo1a_certification_gate_record.py` and
`tests/test_demo1a_profile_checkpoint_record.py`: pinned-skeleton assertions
(`test_the_phase_twenty_one_parser_reads_exactly_the_unruled_items_as_not_yet_ruled`), a
no-recommendation-label sweep (`test_no_option_label_carries_a_recommendation`), a header-length
cap (`test_every_header_is_at_most_twelve_characters`), and a packet-fidelity check comparing the
gate record's items against the packet's own text
(`test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row`). D28-13's two items (transport
go/no-go, per-control-pass-criterion authority) should get the same shape: a skeleton record with
both items `NOT YET ASKED`/`NOT YET RULED`, a packet naming measured consequences for each option
with no label, and the same structural test family scoped to Phase 28's two new items instead of
Phase 27's thirteen.

## Common Pitfalls

### Pitfall 1: Treating "position 4" as sufficient without pinning the code

**What goes wrong:** a test or record states "refuses at position 4" without asserting
`EMS_NOT_APPLICABLE_RULE_ABSENT` by name.
**Why it happens:** the roadmap and ARCHITECTURE.md both use the shorthand "position 4," which is
convenient prose but not itself checkable.
**How to avoid:** assert the code directly in every new test (`record["code"] ==
r.EMS_NOT_APPLICABLE_RULE_ABSENT`); use "position 4" only as human-readable annotation alongside it.
**Warning signs:** a plan task whose `verify` step greps for "position 4" in a doc rather than
running a test against the real module.

### Pitfall 2: Reading `run_status: NO_CONTROL_RESOLVED` + `exit_code: 0` as "the run failed to do
anything," or the opposite, as "the run succeeded"

**What goes wrong:** either framing hides the real, disclosure-worthy fact: the pipeline completed
correctly, sealed a schema-valid package, and every one of 21 controls resolved to the single
governed `UNSUPPORTED` outcome that RESOLVED_OUTCOME_TOKENS never counts.
**Why it happens:** `run_status`'s vocabulary was designed around "did evaluation reach a
PASS/FAIL/NOT_APPLICABLE conclusion," not around "did the pipeline run cleanly" — the two questions
happen to collapse to the same token for both a refused run and a 21-`UNSUPPORTED` run.
**How to avoid:** the packet must present `per_state_counts` (which does distinguish "21 completed,
all UNSUPPORTED" from "0 collected") beside `run_status`, never `run_status` alone.
**Warning signs:** a reviewer who reads only `"sealed": true` and `"exit_code": 0` and concludes
anything was certified.

### Pitfall 3: Widening `demo1a_profile_ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
for Phase 28

**What goes wrong:** an executor, seeing "Declared-paths widening" language in the CONTEXT record,
adds a Phase 28 path to that set to "be safe."
**Why it happens:** the name and precedent look generic; the cardinality pins are easy to miss until
the tests that guard them fail.
**How to avoid:** see § Declared-Paths and Module-Count Mechanics above — don't; the set is closed
and historically scoped, and a `demo1a_`-prefixed new module needs no declaration there at all.
**Warning signs:** a diff touching `demo1a_profile_ancestry.py`'s literal cardinality constants (4,
15, 71, 34) for a Phase-28-only reason.

### Pitfall 4: An in-memory counterfactual leg that accidentally touches `../ems`

**What goes wrong:** a "Leg 2"-shaped test calls `resolve_control_applicability` (which reads git)
with a mutated *argument* but forgets the mutation needs to happen on a document that never reaches
a git read — or worse, writes a scratch fixture file under `../ems` "just for the test."
**Why it happens:** the existing `test_a_synthetic_rule_reaches_not_applicable` precedent *does*
write, to a `tmp_path` throwaway git repo (never `../ems`, but still a write) — a shape D28-02's
"neither writes any EMS file" wording is stricter than.
**How to avoid:** use the pure `applicability_refusal(entry, document=..., target_classification=
...)` call directly on an in-memory `copy.deepcopy`, exactly as measured in this research and as
`_load_bearing_pair` already does in `tests/test_demo1a_applicability_resolution.py`. Never call
`resolve_control_applicability`/`resolve_every_control` (which always reads git) for the mutated leg.
**Warning signs:** `guard.py`'s deny list firing on a test run naming `../ems` in a command string,
or (more insidious) a scratch file appearing anywhere under `../ems`'s working tree.

### Pitfall 5: Auto-approving or partially-answering the checkpoint

**What goes wrong:** the standing "run unattended" ruling (2026-09-17) or D28-14 is read as
extending to the checkpoint itself.
**Why it happens:** D28-14 says the phase runs unattended "through plan → execute →
review/gap-close" and stops "at the blocking checkpoint" — easy to misread the boundary.
**How to avoid:** the checkpoint task itself must halt and return without calling `AskUserQuestion`
or writing to the record, exactly as `27-CHECKPOINT-DEMO1B-GATE.md`'s own text states for its
analogous gate. Two items, asked and recorded independently (D28-12); no default inferred from one
answer for the other.
**Warning signs:** any commit that fills in a `### Developer Ruling` section without a preceding,
attributable `AskUserQuestion` call in the main session.

## Code Examples

### In-memory counterfactual leg (T-22-23 shape), verified working this session

```python
# Source: measured against src/hayes_verify/demo1a_applicability_resolution.py, this session
import copy
from hayes_verify import demo1a_applicability_resolution as r

admitted = r._read_admitted_authority(
    ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT
)
document, citation = admitted
mutated_document = copy.deepcopy(document)  # never written back anywhere
entry = next(e for e in mutated_document["controls"] if e.get("control_id") == "EMS-CTRL-009")
entry["not_applicable_rule"] = {
    "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
    "when": {"production": r.CLASSIFICATION_KNOWN_TRUE},
}
entry["not_applicable_authority"] = {
    "authority_kind": r.RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND,
    "authority_ref": "HAYES_HYPOTHETICAL_LEG2_PROBE",
}
code = r.applicability_refusal(
    entry, document=mutated_document,
    target_classification={"production": r.CLASSIFICATION_KNOWN_TRUE},
)
assert code is None  # resolved -- moved past position 4
```

### Register-coverage assertion (D28-04), model for the new test

```python
# Source: measured this session, reusing tests/test_demo1a_profile_records.py's own loaders
from hayes_verify import demo1a_profile_conditions as conditions

committed_map = _load_record(MAP_PATH)       # existing helper, same test module
candidate = _load_record(CANDIDATE_PATH)     # existing helper, same test module
rows = list(conditions.ems_authority_request_rows(committed_map, candidate))
applic_ids = {row["control"] for row in rows if row["request_id"] == "EMSREQ-APPLIC-RULES"}
profiled_ids = {c["control_id"] for c in _approved_profile()["controls"]}
assert profiled_ids <= applic_ids  # measured true: missing == set()
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|---|---|---|---|
| ARCHITECTURE.md's Path B framing ("EMS republishes `default_applicability_result`... same
governance action, deeper") | Path B is refused on its own account at position 3, never reaching
position 4 at all | D28-05, this phase's own ruling, 2026-09-27 | The candidate-path table Phase 28
writes must state the corrected framing, not repeat ARCHITECTURE.md:79 verbatim |
| "The run resolves 21/21 UNSUPPORTED" stated without its `run_status` companion | `run_status:
NO_CONTROL_RESOLVED` is now a measured, citable companion fact to `per_state_counts.UNSUPPORTED:
21` | This research session, 2026-09-27 | Every later gate packet (28, 31, 32) should state both
together, not `per_state_counts` alone |

**Deprecated/outdated:** none — this is a diagnosis of already-shipped, already-current code; there
is no library version drift to track.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|---|---|---|
| A1 | The eight classification fields used for Leg 1/Leg 2 (`production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification`) are the complete and correct set | § Measured 21-Control Table | Low — these are read directly from `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md`'s own `archive_classification_prerequisites` measurement and independently confirmed by re-reading `classification_vocabulary.fields` from the live document during this session (`['production', 'internet_exposed', 'contains_customer_data', 'ai_enabled', 'owner', 'tier', 'service_criticality', 'data_classification']`) — effectively `[VERIFIED: measured]`, listed here only because it is a specific enumerated list a future EMS commit could change |

**This table is nearly empty on purpose.** Every other load-bearing claim above was either measured
in-process this session or read directly from shipped source/tests/records, and is tagged
accordingly inline. No package-name or third-party-library claims exist in this research — the
phase installs nothing.

## Open Questions (RESOLVED as routing only; neither is answered here: Q1 goes to the DIAG-04 checkpoint, Q2 to Phase 31)

1. **Whether a per-control pass criterion is within Hayes's own authority to declare.**
   - What we know: no per-control pass criterion exists anywhere in this codebase today
     (`demo1a_control_evaluators.py`'s own docstring: "No per-control pass criterion is declared
     anywhere in this milestone's source artifacts"); inventing one may itself be an act of EMS
     authority Hayes's own ruling record says it may not take.
   - What's unclear: whether Hayes may ever propose (not decide) such a criterion, or whether even a
     proposal needs an EMS request first.
   - Recommendation: this is exactly DIAG-04's second gate item — present it as a genuine either/or
     with measured consequences for each answer, never resolve it in the diagnosis record itself.

2. **What "started" means for the single-use transport authorization** (carried from
   `.planning/research/v4.1/SUMMARY.md`, not this phase's to resolve, but the diagnosis record
   should not imply an answer).
   - What we know: the authorization is consumed by the first run started under it, whatever its
     outcome (CLAUDE.md § Scope amendment).
   - What's unclear: whether an authenticated-but-metadata-only preflight call counts as "started."
   - Recommendation: Phase 28's packet should name this as a question Phase 31 must ask explicitly,
     not answer it by omission or by a phrasing choice in this phase's own record.

## Validation Architecture

### Test Framework

| Property | Value |
|---|---|
| Framework | pytest (installed in `.venv`; version resolvable via `./.venv/Scripts/python.exe -m pytest --version`) |
| Config file | `pyproject.toml` (project-root `[tool.pytest]`/`[tool.ruff]` sections; no separate `pytest.ini`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/<new_test_file>.py` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock` (the project's own `workflow.test_command`; takes 1-8 hours per project memory — always background it) |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|---|---|---|---|---|
| DIAG-01 | Resolver+fallback reach: all 21 controls refuse `EMS_NOT_APPLICABLE_RULE_ABSENT` at position 4, mapping to `UNSUPPORTED` | fixture (in-process, real EMS pin) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_w1_diagnosis.py -k reach` | ❌ Wave 0 (new file) |
| DIAG-01 (legs) | Leg 1 (all facts known, still refuses); Leg 2 (in-memory rule resolves) | fixture (pure walk, in-memory document) | same file, `-k legs` | ❌ Wave 0 |
| DIAG-01 (Path B) | Counterfactual: mutated default refuses at position 3 | fixture (pure walk, in-memory document) | same file, `-k path_b` | ❌ Wave 0 |
| DIAG-02 | Register coverage: all 21 have an `EMSREQ-APPLIC-RULES` row | fixture (existing loaders) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_records.py -k applic_rules_row` | ❌ Wave 0 (new test in existing file) |
| DIAG-02 | No write to `../ems`: AST/no-write sweep | fixture (AST inspection, no fixtures needed) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase28_governance.py -k no_write` | ❌ Wave 0 (new file) |
| DIAG-03 | Prediction JSON sha256 pinned | fixture (digest comparison) | same governance file, `-k prediction_digest` | ❌ Wave 0 |
| DIAG-03 | Commit-order: prediction commit is ancestor of every transport/live-path-touching commit | fixture (throwaway git repos, positive+negative pair) | same governance file, `-k commit_order` | ❌ Wave 0 |
| DIAG-04 | Checkpoint skeleton: both items `NOT YET ASKED`/`NOT YET RULED`; no recommendation label; never auto-approved | fixture (text-structure assertions on the committed record) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase28_governance.py -k checkpoint` | ❌ Wave 0 |
| DIAG-04 | Checkpoint fully ruled: two verbatim rulings recorded, independent | fixture (post-checkpoint structural test) | same file, `-k checkpoint_ruled` | ❌ Wave 0 (written after the ruling exists) |

### Sampling Rate

- **Per task commit:** the targeted new test file(s) via the quick-run command above.
- **Per wave merge:** `tests/test_demo1a_phase_governance.py`, `tests/test_demo1a_profile_ancestry.py`,
  `tests/test_demo1a_profile_boundaries.py` (the mechanical count/consumer-sweep pins this phase's
  new files can trip — see § Declared-Paths above), plus `tests/test_lint_line_length_regression.py`
  for any new `.py` file over 100 columns.
- **Phase gate:** full suite green before `/gsd-verify-work` — background it; do not judge pass/fail
  from a piped command's exit code (project memory: piped pytest exit code is `tail`'s, not
  pytest's).

### Wave 0 Gaps

- [ ] `tests/test_demo1a_w1_diagnosis.py` (or equivalent single name) — the resolver+fallback reach
  test, both counterfactual legs, and the Path B counterfactual (DIAG-01).
- [ ] A new test in `tests/test_demo1a_profile_records.py` — register-coverage assertion (DIAG-02).
- [ ] `tests/test_demo1a_phase28_governance.py` (or equivalent) — AST/no-write sweep, prediction
  digest pin, commit-order test, checkpoint structural tests (DIAG-02/03/04).
- [ ] `docs/demo1a/DEMO_1A_W1_DIAGNOSIS.md` (or `docs/demo1b/`, per naming discretion) — the written
  path-table and chain-position record (DIAG-01/02).
- [ ] A prediction JSON + short prose record, committed alone, before any Phase 29/30 file (DIAG-03).
- [ ] `28-REVIEW-PACKET.md` and `28-CHECKPOINT-W1-GATE.md` (naming discretion) — the packet and
  skeleton record (DIAG-04), mirroring `27-REVIEW-PACKET.md`/`27-CHECKPOINT-DEMO1B-GATE.md`.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---|---|---|
| V2 Authentication | No | No credential exists in this phase (fixture-only; the credential appears first in Phase 30) |
| V3 Session Management | No | N/A |
| V4 Access Control | Partial | The blocking checkpoint is this phase's access-control boundary: only the orchestrator's own `AskUserQuestion` may write a ruling |
| V5 Input Validation | Yes | The resolver's own precedence walk (already shipped) is the input-validation control this phase measures, not builds |
| V6 Cryptography | Partial | The prediction JSON's sha256 pin (a digest, not a cryptographic secret) |

### Known Threat Patterns for this Phase

| Pattern | STRIDE | Standard Mitigation |
|---|---|---|
| A write reaches `../ems` from a new test or source file | Tampering | Named AST/no-write test (D28-06), modeled on `tests/test_aa4_launcher_purity.py::assert_pure` |
| The EMS request register silently drifts from 21/21 coverage in a later edit | Tampering | New named coverage test (D28-04) run every merge, beside `test_the_ems_request_register_equals_its_regeneration` |
| The pre-registered prediction is edited after commit, undermining the "before any transport code" claim | Tampering, Repudiation | Digest-pinned test (D28-08) asserting the JSON's sha256 |
| A later Phase 29/30 commit touching a transport/live path predates the prediction commit | Tampering, Repudiation | Named commit-order test (D28-09), composed from `demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits`, with a positive/negative control pair |
| The checkpoint is auto-approved, partially answered and treated as fully closed, or an agent authors a ruling | Spoofing, Repudiation, Elevation of Privilege | The Phase 21/23/27 skeleton-record pattern (D28-13): `NOT YET ASKED`/`NOT YET RULED` defaults, orchestrator-only `AskUserQuestion`, structural tests mirroring `tests/test_demo1a_certification_gate_record.py` |
| A new prose claim ("refuses at position 4," "the design makes X impossible") is asserted without a named enforcing test | Repudiation | Every claim in the written diagnosis record must cite the specific test that asserts it (CLAUDE.md § Threat models) — this research's own § Chain-Position Numbering models the required precision |
| A reviewer reads `exit_code: 0` / `sealed: true` and infers acceptance | Repudiation (of the actual, disclosed limitation) | The packet must foreground `run_status` and `per_state_counts` together, per Pitfall 2 above — not this phase's own control to build, but its own record must model the discipline for Phases 31/32 to inherit |

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|---|---|---|---|---|
| `./.venv/Scripts/python.exe` | Every command this phase runs | ✓ | 3.12.10 | Never fall back to bare `python` (T-1-28; guard.py denies it) |
| `pytest` (via `.venv`) | All new tests | ✓ | resolvable via `-m pytest --version`; already the project's pinned test runner | — |
| `git` | `demo1a_git_reader`'s four-verb allowlist; ancestry tests' throwaway repos | ✓ (already used throughout this tree) | — | — |
| `../ems` (sibling repository, read-only) | Every resolver call this phase measures against | ✓ (confirmed present; pin `62a8955dc28d9458cd1167fad314926e057c31fc` reachable this session) | — | Never write; read-only per D28-03 |

**Missing dependencies with no fallback:** none.
**Missing dependencies with fallback:** none — this phase adds no new external dependency at all
(no package install, no new stdlib usage beyond what shipped modules already import).

## Package Legitimacy Audit

**N/A for this phase.** No `pip install`, no new third-party or first-party package, no new
`pyproject.toml` dependency. Every module this phase calls (`demo1a_applicability_resolution`,
`demo1a_profile_approval_gate`, `demo1a_git_reader`, `demo1a_checkpoint_ancestry`,
`demo1a_profile_conditions`) already ships in this repository. The Package Legitimacy Gate protocol
is not applicable; skip it rather than fabricate a table with nothing to audit.

## Sources

### Primary (HIGH confidence — read directly, or measured in-process this session)

- `src/hayes_verify/demo1a_applicability_resolution.py` — full read of the module docstring, `RESOLUTION_CODES`, `applicability_refusal`, `_document_refusal`, `_entry_refusal`, `resolve_control_applicability`, `resolve_every_control`, `_read_admitted_authority`. Measured in-process against the real EMS pin, all 21 controls, both counterfactual legs, and the Path B counterfactual (this session, scratch script, never committed).
- `src/hayes_verify/demo1a_profile_approval_gate.py` — `outcome_when_authority_absent`, `AUTHORITY_ABSENT_REASONS`, `AUTHORITY_PRESENT_REASONS`, `OFFERED_OPTIONS`, `APPROVING_OPTIONS`.
- `src/hayes_verify/demo1a_control_evaluators.py` — `RESOLVED_OUTCOME_TOKENS`, `run_status_of`, `STOP_OUTCOME`, `EVALUATION_CRITERION_UNDECLARED` docstring passage.
- `src/hayes_verify/demo1a_run_entrypoint.py` — exit-code constants and `_run_pipeline` docstring (lines 600-802).
- `src/hayes_verify/demo1a_profile_ancestry.py` and `src/hayes_verify/demo1a_checkpoint_ancestry.py` — full docstrings, `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`, `is_demo1a_artifact_path`, `pre_ruling_phase_artifact_commits`.
- `src/hayes_verify/demo1a_git_reader.py` — `ALLOWED_GIT_VERBS`.
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` — all 21 controls read directly.
- `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` — § EMSREQ-APPLIC-RULES, § "Hayes-side contract fact"; register coverage measured in-process this session (176 total rows, 80 EMSREQ-APPLIC-RULES rows, 21/21 profiled controls covered).
- `tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json` — `run_status`, `per_state_counts` read directly.
- `tests/test_demo1a_run_entrypoint.py::test_a_fixture_run_seals_a_schema_valid_package` — re-run this session, `1 passed, 60 deselected in 8.46s`.
- `tests/test_aa4_launcher_purity.py` — `import_closure`, `assert_pure`, `FORBIDDEN_CALLS`, `ALLOWED_IMPORTS`.
- `tests/test_demo1a_applicability_resolution.py` — `EMS_ROOT` pattern, `_load_bearing_pair` (T-22-23 shape).
- `tests/test_demo1a_profile_records.py` — `_load_record`, `MAP_PATH`, `CANDIDATE_PATH`, `test_the_ems_request_register_equals_its_regeneration`, `test_every_ems_owned_gap_of_every_control_has_a_request_row`. Register-coverage helper (`ems_authority_request_rows`) re-run this session.
- `tests/test_demo1a_phase_governance.py` — `_MODULE_GLOB`, module-count pin (`assert len(module_paths) == 19`, re-measured this session and matching).
- `tests/test_demo1a_profile_ancestry.py` — positive/negative ancestry-control pair (`test_a_phase_24_directory_commit_before_the_profile_ruling_is_reported`, `test_commits_after_the_profile_ruling_are_not_reported`).
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` and `27-REVIEW-PACKET.md` — full checkpoint-record shape.
- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-CONTEXT.md` — all locked decisions D28-01..14.
- `.planning/research/v4.1/ARCHITECTURE.md`, `.planning/research/v4.1/SUMMARY.md` — Path A-D table, build-order rationale (both dated 2026-09-27, this milestone's own prior research).
- `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md` § Phase 28, `.planning/STATE.md` (module-pin history at Phase 23-01/23-04), `./CLAUDE.md`.
- `.planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md:17` — prior Phase 22 measurement of `EMS_NOT_APPLICABLE_RULE_ABSENT` against the real pin, corroborating this session's 21-control measurement.

### Secondary / Tertiary

None used. Every claim in this research traces to a primary source read directly or measured
in-process this session; no web search was needed or performed (this phase is entirely internal to
the repository and its sibling `../ems` read-only mirror).

## Metadata

**Confidence breakdown:**
- Standard stack: N/A — no new library; every function this phase calls already ships.
- Architecture: HIGH — read directly from shipped source and measured in-process.
- Pitfalls: HIGH — each pitfall is either a measured fact (run_status/exit_code coupling) or a
  named historical incident already recorded in CLAUDE.md/project memory.

**Research date:** 2026-09-27
**Valid until:** Tied to `CONFIRMED_EMS_PIN` and the shipped resolver/gate modules, neither of which
this phase may edit — effectively stable for the duration of v4.1. Re-verify only if `../ems` HEAD
moves past the pin (a possibility D28-03's own HEAD-note observation already anticipates) or if a
later Phase 28 gap-closure round edits `demo1a_applicability_resolution.py` or
`demo1a_profile_approval_gate.py` (neither is expected; both are frozen inputs to this diagnosis).

---
*Research for: Phase 28 (28-w1-diagnosis-blocking-ruling), hayes-verify v4.1 DEMO-1B*
*Researched: 2026-09-27*
