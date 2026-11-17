# Phase 52: Records -- Dispatch Rule, Metadata, Phase 50 Round 3 & Phase 48 Line - Context

**Gathered:** 2026-11-17
**Status:** Ready for planning

<domain>
## Phase Boundary

The first phase of v6.2 DEMO-4 Debt Closure (requirements KGOV-01, KMETA-01, KWR-05, KREC-01). Before
any code phase, the records that govern v6.2 are made true. Records only: no `src/`, `schemas/`,
`tests/` or `scripts/` file changes in this phase (`git diff --quiet <phase-start commit> HEAD -- src
schemas tests scripts pyproject.toml .gitignore` exits 0).

- **KGOV-01 -- the v6.2 dispatch rule.** `.planning/v6.2-DISPATCH-RULE.md` records start rulings Q6 and
  Q7: every v6.2 plan names its permitted `src/`, `schemas/`, `tests/` and `scripts/` paths (scripts/
  named explicitly) and the dispatch prompt carries that list; a ruled fork pre-authorizes only the
  codes, counts and assertions its option names, and anything else is a developer stop. Modelled on
  `.planning/v6.1-DISPATCH-RULE.md`, which says it applies to v6.1 only.
- **KMETA-01 -- SUMMARY metadata back-fill** for the 27 v6.1 ids missing from `requirements-completed`
  (start ruling Q15), placed and keyed as D52-01 and D52-02 below.
- **KWR-05 -- Phase 50 round-3 re-verification** (start ruling Q13): a fresh goal-backward
  re-verification to a new file, covering 418bf1eaee (50-16, landed after round 2);
  `50-VERIFICATION.md` (round 2, 8bedd97216) stays byte-unchanged so its 9 line citations hold. Findings
  per D52-03.
- **KREC-01 -- the Phase 48 plans line** closes by a written record in this phase (start ruling Q23
  "Close by record in 52"): ROADMAP.md's Phase 48 `**Plans**` line already reads "4 plans (3 planned +
  gap plan 48-04 from the code review), waves 1-4 strictly sequential", made true by bb268b7457 (the
  Phase 48 completion commit), after `48-VERIFICATION.md:118` flagged the old "3 plans". No ROADMAP edit.

Under CLAUDE.md § Scope (unamended; start ruling Q2 "Fixture-only"): no run is prepared or started, no run
request is drafted, nothing is appended to CLAUDE.md, and `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md`
exits 0.
</domain>

<decisions>
## Implementation Decisions

All item-level forks were ruled at the milestone start (`.planning/v6.2-MILESTONE-START-RULINGS.md`,
Q1-Q23); under Q8 only sub-forks are asked here. The three below were asked through the orchestrator's
own AskUserQuestion in the main session on 2026-11-17, in one call; each selection was the option marked
"(Recommended)" by the orchestrator. Verbatim questions and options are in `52-DISCUSSION-LOG.md`.

### SUMMARY metadata (KMETA-01)
- **D52-01:** "The earning SUMMARY (Recommended)". As D47-05 (v6.0's HGOV-03 back-fill): each of the 27
  missing v6.1 ids goes into the `requirements-completed` frontmatter of the one SUMMARY that its
  REQUIREMENTS.md traceability row (archived at `.planning/milestones/v6.1-REQUIREMENTS.md`) and its
  phase VERIFICATION name as completing it (usually the phase's last plan). Insert-only, by hand, never
  through `requirements.mark-complete`; where a SUMMARY already has `requirements-completed: []`, the list
  is filled in place. A scratch check proves all 31 v6.1 ids covered (the HGOV-03 precedent:
  `47-METADATA-CHECK.py.txt` covered=31 PROBLEMS 0).
- **D52-02:** "Add beside (Recommended)". In `47-01-SUMMARY.md` (`requirements: [HGOV-01, HGOV-02]`) and
  `47-02-SUMMARY.md` (`requirements: [HGOV-03]`), a `requirements-completed: [...]` line is inserted next
  to the existing `requirements:` line; nothing is removed.

### Phase 50 round 3 (KWR-05)
- **D52-03:** "Record, carry to gate (Recommended)". Any finding of the round-3 re-verification is
  recorded in the round-3 file and carried to the Phase 55 gate as an item; Phase 52 changes no code.

### Already ruled, carried here (not re-asked)
- Q6 "Each phase lists paths (Recommended)", Q7 "Ruled forks pre-authorize (Recommended)" -> KGOV-01.
- Q13 "Round-3 re-verification (Recommended)" -> KWR-05 (new file, round-2 file unedited).
- Q15 "Hand back-fill (Recommended)" -> KMETA-01.
- Q23 "Close by record in 52" -> KREC-01.

### Claude's Discretion
- The round-3 file name (e.g. `50-VERIFICATION-R3.md`) and that it is written by gsd-verifier under a
  prompt naming 418bf1eaee, D52-03 and the human items settled later (HTST-04 under D51-03; T-50-114/115/122
  ruled at the v6.1 gate as R50_30).
- The KREC-01 record's location (a SUMMARY or a short record file) and the KMETA-01 check script's form
  (scratchpad or committed `.py.txt`, as 47 did).
- Number of plans and whether executed by a gsd-executor or by the orchestrator by hand.
</decisions>

<specifics>
## Specific Ideas

- The v6.1 packet test (`tests/test_v61_closing_packet.py`) reads quoted sources at HEAD. Its quotes from
  `50-14/15/16-SUMMARY.md` are sliced by start/end markers, and line numbers are checked only at the
  cited commit (`tests/v61_closing_packet.py:124-147`), so a frontmatter insert into those SUMMARYs leaves
  the quotes valid -- provided no quoted body line changes. Run `tests/test_v61_closing_packet.py` after
  the back-fill to prove it.
- Phase 52 is records-only, so freeze-F concerns do not arise here; F is set in Phase 55 after the last
  `src`/`tests`/`scripts` commit (Phase 53/54).
</specifics>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and requirements
- `.planning/v6.2-MILESTONE-START-RULINGS.md` -- Q1-Q23, the developer's verbatim rulings for v6.2
- `.planning/REQUIREMENTS.md` -- KGOV-01, KMETA-01, KWR-05, KREC-01
- `.planning/ROADMAP.md` § Phase 52 -- goal and success criteria

### Precedents
- `.planning/v6.1-DISPATCH-RULE.md` -- the v6.1 dispatch rule (v6.1 only) that KGOV-01 re-adopts for v6.2
- `.planning/phases/47-governance-records-debt-closed-by-record/47-CONTEXT.md` § SUMMARY metadata (D47-05) -- the back-fill method
- `.planning/phases/47-governance-records-debt-closed-by-record/` -- `47-METADATA-CHECK.py.txt` and its SUMMARY (the coverage check precedent)

### Sources for the items
- `.planning/milestones/v6.1-REQUIREMENTS.md` -- v6.1 traceability rows (which phase/plan completed each id)
- `.planning/v6.1-MILESTONE-AUDIT.md` § Part A section 2 -- the 3-source matrix naming the 27 partial ids
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-VERIFICATION.md` -- round 2 (8bedd97216), not to be edited
- `.planning/phases/48-entry-seal-path/48-VERIFICATION.md:118` -- the flagged Phase 48 plans line
- `.planning/v6.1-CLOSE-RULINGS.md` C5 -- the carried debt this phase closes
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `tests/v61_closing_packet.py` `quote_block` / `_quote_problems` (:109-147) -- marker-based quotes, so
  SUMMARY frontmatter inserts are safe.
- `47-METADATA-CHECK.py.txt` -- a coverage check to copy for the 31 v6.1 ids.

### Established Patterns
- Hand tracking: no gsd-sdk state/roadmap/phase/requirements helper; line endings checked on raw bytes
  (ROADMAP.md is CRLF with 2 bare CRs; STATE.md and REQUIREMENTS.md are LF).
- Records committed with explicit paths; insert-only edits verified by byte comparison.

### Integration Points
- KGOV-01's rule file is cited by every later v6.2 dispatch prompt (Phases 53-55).
- D52-03 findings feed the Phase 55 gate's item list.
</code_context>

<deferred>
## Deferred Ideas

None -- discussion stayed within phase scope.
</deferred>

---

*Phase: 52-records-dispatch-rule-metadata-phase-50-round-3-phase-48-line*
*Context gathered: 2026-11-17*
