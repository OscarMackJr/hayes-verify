# Phase 54: Nyquist Validation of Phases 48-51 - Context

**Gathered:** 2026-11-18
**Status:** Ready for planning

<domain>
## Phase Boundary

KNYQ-01 only. After the Phase 53 code has landed (Phase 53 closed at c95b93889f), each of
`48-VALIDATION.md` to `51-VALIDATION.md` is brought to Nyquist compliance, or each remaining gap is put to
the developer as a residual at a blocking checkpoint. Phase 47 is recorded N/A for Nyquist as records-only
(start ruling Q14). ROADMAP Phase 54 SC1-SC4 govern.

State at the start of the phase (orchestrator measurement, 2026-11-18):

| File | Lines | Rows pending / green | Boxes open / ticked | nyquist_compliant | wave_0_complete | Approval |
|---|---|---|---|---|---|---|
| 48-VALIDATION.md | 84 | 8 / 0 | 2 / 6 | true | false | pending |
| 49-VALIDATION.md | 93 | 16 / 0 | 6 / 0 | true | false | pending |
| 50-VALIDATION.md | 81 | 8 / 0 | 6 / 0 | false | false | pending |
| 51-VALIDATION.md | 108 | 17 / 0 | 11 / 0 | false | false | pending |

(Row columns corrected 2026-11-18 after research: the first count matched only plain `pending` cells and
the "green" count matched the status legend line; every Per-Task row of 48-51 is pending.)

`49-VALIDATION.md:5` says compliant while its own box at `:91` is unticked (SC3). Phase 47 has no
VALIDATION.md.

Not in this phase: any `src/` or `schemas/` change (a gap whose test would need one is a residual for the
developer, never a code change); the Phase 55 gate; the governed six-shard suite.
</domain>

<decisions>
## Implementation Decisions

Asked through the orchestrator's own `AskUserQuestion` on 2026-11-18, one call of four questions; selections
verbatim in `54-DISCUSSION-LOG.md`. Under start ruling Q8 only sub-forks of Q14 were asked.

### Method (KNYQ-01)
- **D54-01:** "Map rows, test the gaps (Recommended)".
  - Each VALIDATION row of 48-51 is mapped to its named test at HEAD, and that test is run (targeted;
    anything over a minute in the background; one test process at a time).
  - A row with no passing test is a gap: it is closed by a new test (D54-02) or put to the developer as a
    residual.
  - No `gsd-nyquist-auditor` / `/gsd-validate-phase`.

### Gap rule
- **D54-02:** "Test what a test can settle (Recommended)".
  - A test is added for every gap a fixture or unit test can close, in an existing file already listed in
    `tests/suite_shards.json` (the partition is unchanged; no new test file).
  - Only gaps no test can settle go to the residual checkpoint.
  - Any test added is named in that phase's VALIDATION row and appears in `tests/suite_shards.json` (SC1).

### Edit style
- **D54-03:** "In place, line-neutral (Recommended)".
  - Status cells, boxes, the two flags and the Approval line change in place; each file keeps its line count
    and every line cited elsewhere (9 citations in `.planning/v6.1-MILESTONE-AUDIT.md`,
    `.planning/milestones/v6.1-ROADMAP.md`, `.planning/v6.2-MILESTONE-START-RULINGS.md`) keeps its text at
    the cited line -- as D50-13 did for 40-46.
  - A flag is set to true only where every row maps to a passing named test (or to a ruled residual for
    SC1's residual branch); the sign-off box `nyquist_compliant: true set in frontmatter` is ticked exactly
    when the flag is true (SC3).

- **D54-05 (sub-fork of D54-03, asked after research found the conflict):** "Change them, record the drift
  (Recommended)".
  - All 9 v6.1 citations of 48-51-VALIDATION.md point at the lines D54-03 changes (`:5`/`:6` flags,
    sign-off boxes, Approval). Those lines change in place; line count and line positions are kept, so each
    citation still points at the same field.
  - A Phase 54 record lists the 9 citations and what each cited line read before and after (as Phase 53
    recorded its 134 drifted citations). This supersedes D54-03's "every cited line kept" for these 9 lines
    only.

### Phase 47
- **D54-04:** "New 47-VALIDATION.md (Recommended)".
  - A short file in `.planning/phases/47-governance-records-debt-closed-by-record/`: frontmatter marks it
    N/A, records-only; the body cites the Phase 47 commits and the empty `src/` / `schemas/` / `tests/`
    diff over the phase (SC2).

### Already ruled, carried here (not re-asked)
- Q14 "Run validation (Recommended)" -- the item fork. Q8 -- only sub-forks at the discuss step.
- ROADMAP SC4: the residual checkpoint is blocking, never auto-approvable, never satisfied by agent text;
  answers recorded verbatim from the orchestrator's own `AskUserQuestion`; a partial ruling closes only the
  residuals it names.
- v6.2 dispatch rule (`.planning/v6.2-DISPATCH-RULE.md`): every plan lists its permitted paths.

### Claude's Discretion
- How the row-to-test map is recorded (a map file plus a committed check, as Phase 50's
  `50-NYQUIST-MAP.md` / `50-NYQUIST-CHECK.py.txt`), the plan split, and the checkpoint packet's layout.
</decisions>

<specifics>
## Specific Ideas

- Phase 50's Nyquist for 40-46 is the template: `50-NYQUIST-MAP.md`, `50-NYQUIST-CHECK.py.txt`,
  `50-CHECKPOINT-NYQ-PACKET.md`, `50-CHECKPOINT-NYQ.md`, `50-CHECKPOINT-NYQ-CHECK.py.txt`. Phase 54 differs
  in one ruled way: gaps a test can settle get a test (D54-02), where D50-13 added none.
- Rows whose command is a scratch script (`$SP/...`, e.g. 49-01-T1) or a record check name no pytest test;
  whether a committed record check counts as the row's automated test, or the row needs a test, is a
  planning question to settle against D54-02 and state in the map.
- Rehearse the checkpoint's check over an answered record before asking (memory: rehearse gate tests over a
  ruled record).
</specifics>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

- `.planning/ROADMAP.md` -- `### Phase 54:` goal and SC1-SC4
- `.planning/REQUIREMENTS.md` -- KNYQ-01
- `.planning/v6.2-MILESTONE-START-RULINGS.md` -- Q8 (fork timing), Q14 (Nyquist)
- `.planning/v6.2-DISPATCH-RULE.md` -- permitted paths per plan
- `.planning/phases/48-entry-seal-path/48-VALIDATION.md`
- `.planning/phases/49-contract-store-terminal-retained-hardening/49-VALIDATION.md`
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-VALIDATION.md`
- `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-VALIDATION.md`
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-CONTEXT.md` -- D50-13 (precedent)
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-NYQUIST-MAP.md`, `50-NYQUIST-CHECK.py.txt`,
  `50-CHECKPOINT-NYQ-PACKET.md`, `50-CHECKPOINT-NYQ.md`, `50-CHECKPOINT-NYQ-CHECK.py.txt`
- `.planning/phases/47-governance-records-debt-closed-by-record/` -- Phase 47's records (for D54-04)
- `tests/suite_shards.json` -- the partition any added test must sit in
- `CLAUDE.md` -- threat-model rule, interpreter binding, protected worktree
</canonical_refs>

<code_context>
## Existing Code Insights

- Tests live in shard-listed files; the partition and AST-floor tests (`tests/test_suite_shard_partition.py`)
  fail on a new unlisted file, so added tests go into existing files.
- The full suite takes hours; only targeted runs are planned in this phase.
</code_context>

<deferred>
## Deferred Ideas

None raised.
</deferred>

---

*Phase: 54-nyquist-validation-of-phases-48-51*
*Context gathered: 2026-11-18*
