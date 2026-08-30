# Phase 5: Fixture Test Suite & Static Verification - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-08-29
**Phase:** 05-fixture-test-suite-static-verification
**Areas discussed:** Governed-stop coverage proof; The red ruff gate; What "offline" is proven over;
Credential sweep scope; Criterion 2's human checkpoint; Baseline policy for a phase that starts red;
A written record for Phase 6; Decomposition and plugin placement

**Provenance note.** Sixteen questions were asked, each presented individually with the measurement
behind it stated before the question. The developer selected Claude's recommended option in all
sixteen. This is the 04-CONTEXT provenance shape and is **not** a human ruling on any decision. The
one genuine ruling this phase asks for is D5-13's checkpoint, which has not been performed.

**Corrections made mid-discussion, recorded because the numbers moved:**
- Coverage: an initial "9 codes uncovered" (substring scan) was restated as "18" (naive assert-scoped
  AST scan), then corrected back to "9 hard-red, 18 inflated" once `@pytest.mark.parametrize`
  indirection was found. The true behaviour-coupled figure remains unmeasured.
- Credentials: an initial "18 files hit repository-wide" became "3" once shape-tightened patterns
  were probed.

---

## Governed-stop coverage proof

### Q1 — What surface does the TEST-02 coverage gate derive its expected set from?

| Option | Description | Selected |
|--------|-------------|----------|
| All 75, derived | Gate reads each module's own frozen reason vocabulary; fails red on arrival against a real gap, so non-vacuity is intrinsic | ✓ |
| The ~12 criteria conditions | Exactly criterion 2's words, but the expected set is hand-written (T-2-43) and passes green today | |
| Both, two gates | Narrow gate for the criterion, wide gate for Phase 6 to cite; two mechanisms to keep honest | |

**User's choice:** All 75, derived.
**Notes:** Measured before the question — 75 codes across four modules; 9 with zero reference,
all `ORCH_`, including `ORCH_UNDERLYING_RESULT_UNRESOLVED` (emitted at
`aa4_run_orchestration.py:994`) and `ORCH_SINK_UNAVAILABLE` (no reference at all).

### Q2 — What does the gate accept as proof that a reason code is covered?

| Option | Description | Selected |
|--------|-------------|----------|
| AST: inside an assert | Code must appear in an `assert` in a `test_*` function; docstrings and comments do not count | ✓ |
| Named anywhere in tests/ | Cheapest, number already known, but accepts a code named in a comment saying it is untested | |
| Observed emitted at runtime | Strongest in principle; needs a pytest hook, hence a conftest.py prior phases decided against | |

**User's choice:** AST: inside an assert.
**Notes:** Flagged before the question that the red count would rise above 9 under this rule. It did
— to 18 — and was then found to be inflated (see Q3).

### Q3 — How does the analyser resolve indirection?

| Option | Description | Selected |
|--------|-------------|----------|
| Behaviour-coupled | Naming test must also call a public governed entry point of the owning module | ✓ |
| Lexical: assert + decorator | Fixes the parametrize false-red, smallest analyser, cannot detect the tautology test | |
| Any reference in a test fn | Fewest false reds, accepts fixture-construction-only use and the tautology outright | |

**User's choice:** Behaviour-coupled.
**Notes:** Driven by two findings presented before the question. `EVIDENCE_CLOCK_MALFORMED` is
genuinely covered at `tests/test_aa4_real_evidence.py:301` via `parametrize` and was a false red.
Conversely `tests/test_aa4_real_evidence.py:917-935` defines `_TIER_1_CODES`/`_TIER_2_CODES` consumed
by `test_reason_vocabulary_is_internally_consistent`, whose assertion is `getattr(module, code) == code`
— sixteen codes named inside asserts, no governed stop exercised. A pre-written false green.

### Q4 — Where do the tests closing the red codes get written?

| Option | Description | Selected |
|--------|-------------|----------|
| New Phase-5 files, additive-only | Prior test files pinned byte-unchanged by an extended `git diff --quiet` | ✓ |
| Extend the owner files | Best for a reader; modifies files inside Phases 3/4 surface gates and pinned counts | |
| Report only, close in Phase 6 | Touches nothing prior; ships a gate the phase's own suite fails | |

**User's choice:** New Phase-5 files, additive-only.
**Notes:** This decision later acquired a hard naming constraint — see Decomposition and plugin
placement below.

---

## The red ruff gate

### Q5 — How does Phase 5 close the SIM103 error in `aa4_real_evidence.py:289`?

| Option | Description | Selected |
|--------|-------------|----------|
| Scoped noqa with rationale | No behaviour change to verified code; suppression stated plainly in the record | ✓ |
| Collapse the clause | Genuinely clean; edits a shipped, remediated module and breaks the ladder's uniformity | |
| Restructure the whole ladder | Preserves uniformity without suppression; largest edit to verified code | |
| Leave it, record open | Touches nothing; ships the phase's own criterion red on a one-line style rule | |

**User's choice:** Scoped noqa with rationale.
**Notes:** Presented with the finding that the error entered via `900ecc7b10 fix(03): CR-02 restate
timestamp validation` — a code-review remediation commit — and that scoped per-task lint did not
catch it, which is itself the argument for the suite-wide gate.

### Q6 — How is "the project's existing ruff configuration" made determinate?

| Option | Description | Selected |
|--------|-------------|----------|
| Named command + recorded version | `ruff --version` observed and recorded, then scoped check asserted exit 0; D-01 intact | ✓ |
| Pin ruff in pyproject | Only option that holds for any installer; requires an explicit reversal of locked D-01 | |
| Assert the version in a test | Continuous; puts subprocess/importlib.metadata in the AA4 surface against F-2's posture | |
| Accept version-dependence | Minimal; hands Phase 6 a claim of unstated reproducibility | |

**User's choice:** Named command + recorded version.
**Notes:** `ruff check --isolated` on a fresh file also flags SIM103, proving the rule comes from ruff
0.16.3's defaults (413 rules, preview off) and not from `pyproject.toml`, which contributes only
`line-length = 100`. The dev extra pins `ruff>=0.12,<1`.

### Q7 — What file surface does the ruff gate cover?

| Option | Description | Selected |
|--------|-------------|----------|
| Derived AA4 glob, all of it | src + tests + fixtures, non-empty assertion, count recorded; covers the four impure supports | ✓ |
| Criterion 4's literal eight | Exactly the criterion's words; a hand-written list, and leaves the sink unlinted | |
| Derived, minus violator fixtures | Measured moot — the violators already pass ruff | |

**User's choice:** Derived AA4 glob, all of it.
**Notes:** Measured before the question: the four impure supports, all 20 AA4 test files, and the
nine purity violator fixtures are all ruff-clean. Only SIM103 is red.

---

## What "offline" is proven over

### Q8 — What mechanism carries "no unmocked network call attempted by any test"?

| Option | Description | Selected |
|--------|-------------|----------|
| Both, layered, holes named | Import confinement for the subprocess channel + `-p` socket block for the in-process channel | ✓ |
| Import-graph only, suite-wide | Pure house style; proves nothing about the 74 Wave 2D tests | |
| Runtime block only | Proves the criterion's literal words; leaves the subprocess channel — the one AA4 uses — unproven | |

**User's choice:** Both, layered, holes named.
**Notes:** A throwaway probe measured the runtime block viable — 554 passed under a `-p`-loaded
plugin, no `conftest.py`, no config change. The first probe attempt replaced `socket.socket` itself
and broke collection because `ssl.SSLSocket` subclasses it; the working version patches methods.

### Q9 — Whole 554-test suite, or the 480 AA4 tests?

| Option | Description | Selected |
|--------|-------------|----------|
| Whole suite, 554 | Criterion 1's literal words; measured green; coupling to Wave 2D is not a new class | ✓ |
| AA4 only, 480 asserted | No unrelated change can turn a Phase 5 criterion red; asserts less than the criterion says | |
| Both, Wave 2D half advisory | Full visibility, bounded blast radius; a reporting-only gate is the advisory shape that has not held here | |

**User's choice:** Whole suite, 554.
**Notes:** Noted before the question that D3-30's per-plan policy already makes every AA4 plan hold
the full 554, so the coupling exists regardless.

### Q10 — Named command, or a continuously-running test?

| Option | Description | Selected |
|--------|-------------|----------|
| Named command + unit control | Blocked full-suite run in `verify`; small always-running test proves the block fires | ✓ |
| A test that re-runs the suite | Continuous; adds subprocess to the AA4 surface, doubles wall time, nests pytest in pytest | |
| Named command only | Smallest surface; ships a gate with no control proving it fires | |

**User's choice:** Named command + unit control.

---

## Credential sweep scope

### Q11 — What does the sweep scan, and with what patterns?

| Option | Description | Selected |
|--------|-------------|----------|
| Repo-wide, shape-tightened | 957 paths; prefix + payload, PEM header + matching END; 18 hits become 3 | ✓ |
| Tracked only, shape-tightened | Measured identical today; keeps the surface to what git tracks | |
| Fixtures only, loose patterns | Criterion 3's literal words; measured green over 34 files with zero possible hits | |

**User's choice:** Repo-wide, shape-tightened.
**Notes:** The measurement inverted the area. `tests/fixtures/**` has zero hits, so the criterion read
literally is vacuous. All 18 repo-wide hits are detectors or discussions of detectors.

### Q12 — How are the three detector-control files exempted?

| Option | Description | Selected |
|--------|-------------|----------|
| Bounded, reasoned, guarded list | Exactly three, each asserted to hold only the known control; real-shaped-key temp control mandatory | ✓ |
| Zero exclusions, runtime-assembled controls | Maximally strict; edits two prior-phase test files and cannot fix the third hit | |
| Exempt by declared marker | Fully derived; requires editing a committed governance record to satisfy a scanner | |

**User's choice:** Bounded, reasoned, guarded list.
**Notes:** Argued at the time that enumerating three exceptions to a `git ls-files`-derived surface is
not the T-2-43 shape, which is enumerating the surface itself.

### Q13 — Replace the four per-phase sweeps, or coexist?

| Option | Description | Selected |
|--------|-------------|----------|
| Coexist + prove subsumption | Four sweeps untouched; a test proves Phase 5's surface is a strict superset of their union | ✓ |
| Coexist, no subsumption proof | Smallest change; leaves a reviewer to reconcile five sweeps and two pattern sets by hand | |
| Supersede the four | One source of truth; deletes cited checks, leaving threat rows naming gates that no longer exist | |

**User's choice:** Coexist + prove subsumption.

---

## Criterion 2's human checkpoint

### Q14 — Does Phase 5 carry a blocking human checkpoint, and scoped to what?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, scoped to the vocabulary hole | Rules only on whether the four vocabularies cover every condition the Phase 1–4 criteria name | ✓ |
| Yes, broader scope | Also whether each test exercises the condition its name claims; ~480 tests to read, the Phase 1 shape D3-29 narrowed away from | |
| No checkpoint | Fully machine-checkable; hands Phase 6 two open judgements instead of one | |

**User's choice:** Yes, scoped to the vocabulary hole.
**Notes:** The hole was named before the question: D5-01's gate derives from what the modules *named*,
so a governed-stop condition no module gave a code to is structurally invisible to it. Kept distinct
from Phase 4's D4-15, which is a scope judgement, still `RULING NOT PERFORMED`, due at GATE-02.

---

## Baseline policy for a phase that starts red

### Q15 — How does a designed-to-start-red gate reconcile with "554 is a floor, no absorbed regressions"?

| Option | Description | Selected |
|--------|-------------|----------|
| Red-then-green inside one plan | Gate and its closure in the same plan; the observed red set recorded verbatim as the non-vacuity proof | ✓ |
| Gate lands early, closes later | Red set drives decomposition; needs xfail markers, a suppression with a timer on it | |
| Close gaps first, gate last | Never red at a commit boundary; the gate is never observed failing | |

**User's choice:** Red-then-green inside one plan.

---

## A written record for Phase 6

### Q16 — Does Phase 5 emit a committed record, or only gates?

| Option | Description | Selected |
|--------|-------------|----------|
| Committed map + golden test, volatile counts in SUMMARY | Structural map byte-compared; suite/ruff/sweep counts stay in SUMMARYs so Wave 2D drift cannot break it | ✓ |
| Gates only | Nothing can go stale; the 75-code-to-test correspondence exists only at run time | |
| Record with no golden test | Readable and cheap; a generated file nothing re-checks is exactly WR-04 | |

**User's choice:** Committed map + golden test.

---

## Decomposition and plugin placement

### Q17 — Where does the netblock plugin live?

| Option | Description | Selected |
|--------|-------------|----------|
| tests/, with the surfaces re-measured | Importable under prepend mode, inside the ruff glob; obliges re-measuring prior surface gates | ✓ |
| scripts/ | Outside every AA4 surface; needs PYTHONPATH, and the offline-guarantee module goes unlinted | |
| Its own tests/aa4_support/ package | Unambiguous ownership; adds a package where prior contexts say none exists | |

**User's choice:** tests/, with the surfaces re-measured.
**Notes:** The obligation was then discharged empirically rather than left as advice. Phases 2, 3 and
4 each derive their file surface by walking `("schemas", "src/hayes_verify", "tests")` recursively,
selecting by eleven module-name markers, and asserting set equality. A probe file
`tests/test_aa4_run_orchestration_PROBE_DELETE_ME.py` made
`test_phase_four_file_surface_is_derived_from_the_tree` fail at
`tests/test_aa4_run_orchestration_purity.py:182`; the gate passed again once removed and
`git status --porcelain` returned to baseline. Recorded in CONTEXT.md as D5-16 with the marker table.

---

## Claude's Discretion

- Coverage analyser design within D5-03's behaviour-coupled rule — entry-point identification per
  module, module-vs-inline placement, handling of indirection beyond `parametrize`.
- Exact Phase 5 filenames, subject to D5-16's no-prior-marker constraint.
- Shape-tightened credential regexes and payload-length thresholds.
- The netblock plugin's exact surface and exception type, subject to the measured constraint that
  `socket.socket` itself must not be replaced.
- The committed map's filename, placement, format, and the golden/SUMMARY split.
- Plan and wave decomposition, subject to D5-14's same-plan red-then-green rule.
- The `# noqa` comment's wording.

## Deferred Ideas

- Pinning `ruff` to an exact version — requires an explicit recorded reversal of D-01, never a plan
  side effect.
- Widening `FORBIDDEN_CALLS` to close the D3-18 gap generally — carried unchanged from Phases 3 and 4.
- Making the runtime network block continuous — needs `conftest.py` or `addopts`, which TEST-04
  forbids while it requires the pytest configuration stay unmodified.
- A generated cross-module reason-code index — materially advanced by D5-15's map; Phase 6 judges.
- A live `RunRecordSink` / `AuthorizationProvider` / `EvidenceDispatcher` — out of scope while no run
  is authorized.
- Amending the authorization artifact if a grantee of record is ever produced — a future amendment
  path, not an open question.

## Scope creep

None. The discussion stayed inside TEST-01…04 throughout. Two adjacent items were explicitly pushed
outward rather than absorbed: Phase 4's outstanding D4-15 scope ruling (Phase 6, GATE-02) and the
cross-module reason-code index (Phase 6's review).
