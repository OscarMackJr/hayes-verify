# Phase 10: Envelope Boundary Agreement - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-03
**Phase:** 10-envelope-boundary-agreement
**Areas discussed:** Divergence direction, Where the predicate lives, Check-4 arm (BOUNDARY-02),
Non-vacuity control, Phase 9 ripple and acceptance criteria

---

## Area selection

| Option | Description | Selected |
|--------|-------------|----------|
| Divergence direction | Which module moves for each of the four fields | ✓ |
| Where the predicate lives | Duplicate / shared module / test-tier only | ✓ |
| Check-4 arm (BOUNDARY-02) | Reachable, or unreachability enforced | ✓ |
| Non-vacuity control | One-shot RED vs. shipped synthetic offender | ✓ |

**User's choice:** all four.

---

## Divergence direction

### Q1 — Overall shape of the fix

| Option | Description | Selected |
|--------|-------------|----------|
| Strict union (Recommended) | Every field either module reads gets checked by both. Satisfies BOUNDARY-01 literally; each module stays independently callable. Cost: the gate reads two fields its B.1 decision never uses | ✓ |
| Narrow to the intersection | Both check only the three dimensions the gate needs; matrix stops refusing on identity/citations but must emit a degraded cell, changing the matrix schema | |
| Hoist to the composition root | `read_all_streams` validates once; both modules keep thinner checks. Doesn't satisfy BOUNDARY-01 on the direct-call path, and widens Phase 11's surface | |
| You decide | Claude picks per field during planning | |

**User's choice:** Strict union.
**Notes:** Grounded on a measured constraint stated before the question — the matrix cannot simply
drop its `identity` check, because `_build_column:170` raises `KeyError` on a short identity list.

### Q2 — Reason code for the gate's new checks

| Option | Description | Selected |
|--------|-------------|----------|
| Reuse ENVELOPE_MALFORMED (Recommended) | Fold into check 1's existing code. No vocabulary growth, no outcome-schema enum edit, no version bump; the five-code negative control keeps its premise. How CR-01/02/03 were all fixed | ✓ |
| Add a sixth reason code | More diagnostic, but grows D9-10's pinned vocabulary, edits the schema enum, bumps OUTCOME_SCHEMA_VERSION, rewrites the negative control | |
| You decide | | |

**User's choice:** Reuse `CERTIFICATION_ENVELOPE_MALFORMED`.

### Q3 — Sweep field scope

| Option | Description | Selected |
|--------|-------------|----------|
| The 8 read fields (Recommended) | BOUNDARY-01's literal scope; the other four named and explicitly excluded in writing | ✓ |
| All 12 required fields | Stronger, but means Phase 10 starts reading `cross_stream_assertions` — GAP-2's field and Phase 11 CONTROL-02's decision | |
| You decide | | |

**User's choice:** The 8 read fields.

### Q4 — Mutation kinds per field

| Option | Description | Selected |
|--------|-------------|----------|
| Five kinds (Recommended) | Absent, empty, wrong-typed, None, whitespace-only. Superset of the criterion's three; the last two target the D-11 conflation shape found three times in this repo | ✓ |
| The three named kinds | Exactly what the criterion names; 48 cases instead of 80 | |
| You decide | | |

**User's choice:** Five kinds.

---

## Where the predicate lives

### Q1 — Where the shared boundary definition lives

| Option | Description | Selected |
|--------|-------------|----------|
| Duplicate + cross-check test (Recommended) | Each module keeps its own predicate; one test drives both through the same table and asserts agreement case-for-case. Both purity pins untouched | ✓ |
| A shared pure module | One definition, drift structurally impossible — but adds `hayes_verify` to both closures and forces both exact-set pins to be relaxed | |
| Test-tier shared table only | Cheapest; proves nothing about a field added later | |
| You decide | | |

**User's choice:** Duplicate + cross-check test.

### Q2 — A structural drift gate?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes — AST field-set gate (Recommended) | Walks each module's AST, asserts the two envelope-key sets are equal with a commented allowlist. Copies 09-03's `_ArithmeticVisitor`. Needs its own non-vacuity control | ✓ |
| Table only | Smaller phase; the first asymmetric field added reopens GAP-1 silently | |
| Defer to Phase 11 | CONTROL-03's scope is module-level constants, not field reads — this would fall between the phases | |
| You decide | | |

**User's choice:** Yes — AST field-set gate.

### Q3 — Test file location

| Option | Description | Selected |
|--------|-------------|----------|
| One new file (Recommended) | `tests/test_portfolio_envelope_boundary_agreement.py`; no Phase 9 file touched, phase-surface isolation stays clean | ✓ |
| Extend the Phase 9 files | Better locality; blurs the copy-and-scope convention across three files | |
| Split by kind | Best locality per kind; two-file surface, one shared with Phase 9 | |
| You decide | | |

**User's choice:** One new file.

### Q4 — Stale docstring prose

| Option | Description | Selected |
|--------|-------------|----------|
| Rewrite to cite tests (Recommended) | Replace enumerated check lists with enforcing test names, per CLAUDE.md's name-the-executable-check rule. Same move `portfolio_certification_gate.py:244-248` already made | ✓ |
| Update in place, carefully | Preserves the self-documenting character; leaves the staleness surface that produced three findings | |
| Update plus a staleness gate | Also asserts every cited test name resolves; doesn't catch prose drifting while still citing a real test | |
| You decide | | |

**User's choice:** Rewrite to cite tests.

---

## Check-4 arm (BOUNDARY-02)

Preceded by a measured statement: D9-05's sweep scans `src/hayes_verify/portfolio_*.py` as raw text
with no docstring exclusion, plus `schemas/portfolio_*.json`, case-sensitively; ruby's real recorded
status token is `CERTIFIED`. D9-07 already exempts transcribed *values* — only source text is swept.

### Q1 — Direction

| Option | Description | Selected |
|--------|-------------|----------|
| Enforce unreachability (Recommended) | Keep the empty tuples; prove by test that check 4 can never fire for ruby/cpp3, plus the criterion-2 regression pin. Sweep untouched | ✓ |
| Reachable via assembled fragments | Imports a test-only technique into production source to carry the very token the sweep exists to exclude | |
| Move the table out of the swept surface | Moves the gate's own judgement out of the gate; escaping a sweep by relocation | |
| You decide | | |

**User's choice:** Enforce unreachability.

### Q2 — Proof shape

| Option | Description | Selected |
|--------|-------------|----------|
| Both legs (Recommended) | Structural leg carries the for-all-inputs claim; driven leg (aa4 / `expired` DOES refuse) is its non-vacuity companion | ✓ |
| Driven enumeration only | Every case actually driven, but finite — proves nothing about an unlisted token | |
| Structural only | Logically complete and cheap, but is the "two `==` pins and a comment" shape W-2 already calls inadequate | |
| You decide | | |

**User's choice:** Both legs.

### Q3 — What the sweep-regression test pins

| Option | Description | Selected |
|--------|-------------|----------|
| Tokens + surface + firing (Recommended) | Fragment tuples by `==`, the file-surface derivation, and a synthetic offender proving it still fires. Only the surface leg catches weakening-by-scope-narrowing | ✓ |
| Tuple values only | Literally what criterion 2 names; satisfiable while narrowing the file glob | |
| You decide | | |

**User's choice:** Tokens + surface + firing.

### Q4 — Where the written record lives

| Option | Description | Selected |
|--------|-------------|----------|
| A dedicated phase document (Recommended) | `10-BOUNDARY-DECISIONS.md`: one row per divergence with direction, why, and enforcing test. Survives plan archival | ✓ |
| In the module docstrings | Code and choice can't drift — but pushes against the just-made decision to shorten docstrings to test citations | |
| In CONTEXT.md and the SUMMARYs | No new artifact; the audit trail becomes a reconstruction rather than a document | |
| You decide | | |

**User's choice:** A dedicated phase document.

---

## Non-vacuity control (BOUNDARY-03)

### Q1 — Form of the non-vacuity proof

| Option | Description | Selected |
|--------|-------------|----------|
| Shipped synthetic-offender gate (Recommended) | Permanently collected; the D9-05 / 07-10 shape Phase 9's verification called "real and enforced, not decorative." Survives a future hollowing refactor | ✓ |
| Pre-fix RED replay, recorded | Cheaper, uses the real defect — but the proof is a transcript, not a test, and doesn't survive into the suite | |
| Both | Replay for the four real divergences plus shipped gates for the AST gate and the unreachability proof | |
| You decide | | |

**User's choice:** Shipped synthetic-offender gate.

### Q2 — Does the gate replace the pre-fix RED observation?

| Option | Description | Selected |
|--------|-------------|----------|
| Alongside — gate is the evidence (Recommended) | The gate discharges criterion 3; the RED observation still happens as standing discipline and is recorded in the SUMMARY as supporting evidence | ✓ |
| Gate only | Faster; drops a standing project discipline for this phase | |

**User's choice:** Alongside — gate is the evidence.
**Notes:** Asked as a follow-up because Q1's answer left it genuinely ambiguous whether the standing
"observed failing against the pre-fix defect" rule still applied.

### Q3 — Offender construction

| Option | Description | Selected |
|--------|-------------|----------|
| In-memory synthetic modules (Recommended) | Source strings through `ast.parse`; relaxed predicate copies defined in the test. Fully in-process, as Phase 9's four absence gates were driven | ✓ |
| `tmp_path` offender files | Closer to how the real gates walk a file surface — but `--basetemp=.pytest-temp` is pinned and two runs in one tree delete each other's live tmp_path | |
| Neutralise-and-restore | Strongest fidelity (03-07 used nine such demos), but mutates tracked source in a protected worktree | |
| You decide | | |

**User's choice:** In-memory synthetic modules.

### Q4 — May Phase 10 edit the portfolio schemas?

| Option | Description | Selected |
|--------|-------------|----------|
| No schema edits (Recommended) | File surface is the two modules, one test file, one document. If planning finds an edit is forced, it stops and says so | ✓ |
| Schema edits allowed if needed | Would let the boundary become structural — but touches Phase 9's shipped artifacts and every negative control pinned to them | |
| You decide | | |

**User's choice:** No schema edits.
**Notes:** Question carried the reading it was testing: the strict-union tightening changes no output
shape, so no schema edit is forced.

---

## Phase 9 ripple and acceptance criteria

Opened after the user chose "Explore more gray areas." Grounded first by reading
`tests/test_portfolio_certification_gate.py:643-659` and confirming `_clean_envelope` carries no
`identity` and no `citations` — so the ripple is measured, not speculative.

### Q1 — Handling the broken `_clean_envelope` fixture

| Option | Description | Selected |
|--------|-------------|----------|
| Repair the helper in place (Recommended) | A fixture builder, not a gate; one function edit repairs every dependent test. Named explicitly in the SUMMARY as a Phase 9 file touched | ✓ |
| Repair and hoist to a shared fixture module | One definition of "clean" — larger diff across a verified Phase 9 file | |
| Update each dependent test's expectation | Honest but much larger, and converts passing boundary controls into refusal assertions | |
| You decide | | |

**User's choice:** Repair the helper in place.

### Q2 — Stating this phase's own `-k` acceptance counts

| Option | Description | Selected |
|--------|-------------|----------|
| Counts, verified by running (Recommended) | Every count obtained by running the selection at plan-write time; selectors chosen to be non-substrings, which is what produced both W-3 over-collections | ✓ |
| Name node ids, no counts | Immune to the W-3 class by construction; departs from the idiom GOV-02 corrects rather than replaces | |
| You decide | | |

**User's choice:** Counts, verified by running.

---

## Claude's Discretion

None. Every question was answered with an explicit selection; "You decide" was offered on eleven of
the fifteen questions and taken on none.

---

## Deferred Ideas

- **A shared `portfolio_envelope_boundary.py` both modules import** — rejected here because it breaks
  both exact `{__future__, typing}` closure pins. Remains the structurally strongest answer to drift;
  `PROJECT.md` already flags the exact-closure decision ⚠️ Revisit. Most plausibly revisited alongside
  Phase 11's CONTROL-02, which the same pin constrains.
- **`cross_stream_assertions`, `reasons`, `primary_reason`, `detail`** — the four required envelope
  fields neither module reads, excluded from the sweep. `cross_stream_assertions` is GAP-2's field and
  belongs to Phase 11's CONTROL-02.
- **Making check 4 reachable for ruby and cpp3** — not deferred but *declined*, recorded so a future
  reader sees it was considered and why.
