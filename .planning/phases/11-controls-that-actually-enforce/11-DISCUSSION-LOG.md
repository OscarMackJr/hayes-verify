# Phase 11: Controls That Actually Enforce - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-04
**Phase:** 11-controls-that-actually-enforce
**Areas discussed:** Prefix cross-check basis, IDENT-03 wiring direction, CONTROL-03 detection
basis, Gate packaging & offender

---

## Prefix cross-check basis (CONTROL-01)

### Q1 — What should `_REASON_PREFIX_BY_STREAM` be cross-checked against?

| Option | Description | Selected |
|--------|-------------|----------|
| Derive from `PRIMARY_REASON_PRECEDENCE` | Compute each stream's prefix from its adapter's own code tuple and assert equality with the reader's table. No shipped module edited; mutating any `PORT_*` constant moves the derived value. Caveat: common-prefix derivation is unambiguous only while a stream has ≥2 codes diverging after the prefix | ✓ |
| Add `REASON_PREFIX` to each adapter | Explicit constant per adapter, reader's table pinned `==`. Most literal reading, but edits three shipped pure adapters and creates a fourth declared copy needing its own cross-check | |
| Pin to `stream_identity_authority`'s table | Reuses an already-cross-checked table, zero new copies. But that check is startswith + disjointness, so an adapter mutation is caught one hop away in a different test | |

**User's choice:** Derive from `PRIMARY_REASON_PRECEDENCE`
**Notes:** Directly satisfies the success criterion's *"observed to fail when an adapter's prefix
constant is mutated"* inside the new test rather than at one remove.

### Q2 — How much should the gate guard its own derivation?

| Option | Description | Selected |
|--------|-------------|----------|
| Two independent derivations, pinned `==` | Common prefix plus a structural `^(PORT_[A-Z0-9]+_)` extraction all codes must agree on; assert the two agree, then assert both equal the table. Matches 10-06's independent-oracle pattern; a degenerate single-code stream fails loudly | ✓ |
| One derivation + a non-degeneracy precondition | Assert ≥2 codes diverge after the prefix. Less machinery, but the precondition is a claim about the data rather than a second measurement of it | |
| Common prefix alone | Cheapest; accepts the fragility unguarded. A mitigation with no enforcing check — the pattern this phase exists to close | |

**User's choice:** Two independent derivations, pinned `==`

### Q3 — How far does CONTROL-01 reach across the other copies of the same fact?

| Option | Description | Selected |
|--------|-------------|----------|
| All three, pinned to one derivation | Reader's table + comment; the three hard-coded literals at `tests/test_stream_portfolio_reader.py:221-223`; and `test_the_stream_tables_match_the_adapters` strengthened from startswith to equality | ✓ |
| Reader + the cited test | Fix the table and the test the false comment named; leave Phase 8's startswith check as shipped | |
| Reader's table only | Exactly CONTROL-01's text and nothing more; leaves two weaker copies that CONTROL-03 will likely surface anyway | |

**User's choice:** All three, pinned to one derivation

---

## IDENT-03 wiring direction (CONTROL-02)

### Q1 — Which single direction resolves CONTROL-02?

| Option | Description | Selected |
|--------|-------------|----------|
| Record test-tier-only as deliberate | State it once and name the production protection that runs instead (`_verify_envelope_provenance`'s two legs, plus the gate's own checks). No behaviour change to a shipped fail-closed layer, no manufactured caller. GAP-2 closes as documented-not-fixed | ✓ |
| Wire into `stream_portfolio_reader` | Measured as possible — the reader already imports first-party, so GAP-2's purity objection does not apply there — but requires manufacturing a `Claim` and lands a new refusal path in a layer whose recorded `BLOCKED` outcome is load-bearing | |
| Wire into the certification gate | Most faithful to D8-10's intent, but breaks the gate's exact `{__future__, typing}` closure pin, a shipped passing test that would need deliberate re-disposition | |

**User's choice:** Record test-tier-only as deliberate
**Notes:** A contrived production caller would be a worse control than an honest note.

### Q2 — Where does the single statement live, and how do the two Phase 9 passages stop contradicting?

| Option | Description | Selected |
|--------|-------------|----------|
| Docstring canonical, passages rewritten | `stream_identity_authority.py`'s module docstring carries the statement; both Phase 9 passages rewritten in place; edits disclosed in a Phase 11 decision record. Phase 10's precedent exactly | ✓ |
| Docstring canonical, passages annotated | Original prose kept, dated correction notes added. Phase 6's never-edit-the-record precedent; resolves by supersession, but a reader needs two documents for one answer | |
| New decision record is canonical | `11-IDENT-03-DECISION.md` as the single home, cited from the docstring and both passages. Keeps the statement one hop from the code — which is how GAP-2 became invisible | |

**User's choice:** Docstring canonical, passages rewritten

### Q3 — Should the deliberate test-tier-only design carry an enforcing check?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes — pin the absence | A named test asserts no production module imports or calls `stream_identity_authority`, so a later caller turns the suite red and forces the statement to be updated with it | ✓ |
| Yes, but as a soft pin | Enforce "statement and reality agree" rather than "no caller may ever exist"; more machinery, does not entrench a decision `PROJECT.md` marks ⚠️ Revisit | |
| No — the statement stands alone | Let CONTROL-03's general gate be the only continuous check. Leaves a prose claim with no named check — the pattern CLAUDE.md forbids | |

**User's choice:** Yes — pin the absence

---

## CONTROL-03 detection basis

### Q1 — How should the gate decide a constant *claims* to be enforced?

| Option | Description | Selected |
|--------|-------------|----------|
| Marker convention + phrase ban | `# enforced-by: tests/...::test_name` markers resolved by the gate, **plus** a ban on claim-phrases near an unmarked module-level constant. The ban is what stops an unmarked false claim being invisible | ✓ |
| Phrase detector only | Literally what the ROADMAP criterion describes and needs no source edits, but silent false negatives from unanticipated phrasing — the failure mode the gate exists to prevent | |
| All constants, no claim detection | Every module-level constant must be read or asserted, with a derived allowlist. No fuzzy matching, and catches the read-by-no-code-path class too — but much wider, and the allowlist becomes the new soft spot | |

**User's choice:** Marker convention + phrase ban

### Q2 — What must a marker's named test satisfy?

| Option | Description | Selected |
|--------|-------------|----------|
| Resolves AND references the constant | Resolves to a real collected test (10-08's resolver) and its source, including helpers it calls (10-06's call-graph closure), references the constant by name. What WARNING-1 needed and did not have | ✓ |
| Resolves, references, and is mutation-driven | Strongest reading, but likely intractable across eight modules, and a gate later weakened to become tractable is worse than a narrower honest one | |
| Resolves to a real collected test | Cheapest; precisely the check that would have passed WARNING-1 unchanged | |

**User's choice:** Resolves AND references the constant
**Notes:** `PROJECT.md` records the same lesson twice — existence is not sufficiency.

### Q3 — Which modules does the gate sweep?

| Option | Description | Selected |
|--------|-------------|----------|
| The eight `portfolio_*`/`stream_*` modules | Exactly CONTROL-03's text — the v2.0 surface where both instances were found. Bounded, knowable retrofit cost | ✓ |
| All `src/hayes_verify` modules | Includes the `aa4_*` surface where v1.0 found the same class, but widens beyond the requirement with unknown blast radius | |
| The eight, plus their test files | Test docstrings get the same treatment, but carry far more prose and many more hits to triage | |

**User's choice:** The eight `portfolio_*`/`stream_*` modules

---

## Gate packaging & offender

### Q1 — Where does the gate live, under which stem?

| Option | Description | Selected |
|--------|-------------|----------|
| New file, `portfolio_` stem | Keeps a cross-cutting gate out of the 2,739-line Phase 10 file and the two phase-scoped governance files; the stem means Phase 9's existing sweeps already reach it | ✓ |
| New file, neutral stem | Honest about being cross-cutting, but no existing sweep reaches it — the late-discovered gap Phase 8 hit | |
| Extend the Phase 10 boundary file | Helpers callable directly, but pushes a 2,739-line file further and mixes a general gate into a requirement-specific one | |

**User's choice:** New file, `portfolio_` stem
**Notes:** Name must be checked against Phase 9's
`test_no_phase_nine_file_name_collides_with_a_prior_phase_marker` before it is fixed.

### Q2 — How is the synthetic false-claim offender materialized?

| Option | Description | Selected |
|--------|-------------|----------|
| In-test source string | Parsed by the gate's own analyser; the idiom four existing governance tests already use. No file written, protected worktree untouched. Does not exercise discovery | ✓ |
| Temp module under `tmp_path` | Exercises discovery and analysis together, but pytest's fixed `--basetemp=.pytest-temp` collides across concurrent runs in this tree | |
| Neutralise-and-restore a real module | Proves the gate fires against genuine production source, but mutates tracked files in a protected worktree; a crashed run leaves the tree dirty (T-1-11) | |

**User's choice:** In-test source string

### Q3 — How is the discovery path pinned?

| Option | Description | Selected |
|--------|-------------|----------|
| Derived oracle, pinned `==` | Glob-derived expected module set asserted equal to the gate's discovered set, plus a non-vacuity leg. 10-08's pattern | ✓ |
| Floor count plus named-member superset | 10-09's shape; survives a legitimate ninth module, but a narrowing that still leaves the eight present goes unnoticed | |
| Leave discovery unpinned | Cheapest; a gate whose swept surface can silently shrink to zero and still pass green | |

**User's choice:** Derived oracle, pinned `==`

---

## Claude's Discretion

- Exact marker spelling and whether it accepts a list of tests.
- The claim-phrase vocabulary the ban matches, and how it is derived rather than hand-listed.
- Whether each phrase-ban hit is resolved by adding a marker or by rewording — decided per hit, with
  the choice recorded.
- Test naming, plan decomposition, wave ordering.
- Whether D11-07's disclosure lives in a standalone `11-*-DECISIONS.md` or a SUMMARY section.
- The corrected CONTROL-01 comment cites by symbol rather than by line (10-10 convention; that gate
  does not reach `src/`, so this is convention, not enforcement).

## Deferred Ideas

- Extend the CONTROL-03 sweep to the eight `aa4_*` modules — same defect class demonstrably present
  there (v1.0's `aa4_run_orchestration.py:318`), out of CONTROL-03's text; natural home is Phase 14.
- The read-by-no-code-path class (`MODULE_NAME_BY_STREAM`): a constant that makes no claim and is
  never read is invisible to D11-09's claim-scoped detection. Closing it is a strictly larger phase.
- Retrofit blast radius as a first-class measured question, with its own findings record, rather than
  a step inside a fix task.
- A documented spelling rule for the `# enforced-by:` marker so it survives future authors.
