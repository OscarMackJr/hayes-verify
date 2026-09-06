# Phase 12: Lint Enforcement - Context

**Gathered:** 2026-09-05
**Status:** Ready for planning

<domain>
## Phase Boundary

Make `ruff` actually enforce the `line-length = 100` this project has declared but never selected
(LINT-01); correct the over-length lines that flip surfaces, within a scope this milestone can
defend and fully enumerate (LINT-02); and re-derive v1.0's W6 against the live tree rather than
quoting the un-retro-edited v1.0 audit, then discharge or re-disposition it honestly (LINT-03).

Closes the v2.0-audit WR-07 and v1.0's W6.

**Not in this phase:** any live run, evidence acquisition, result persistence, GitHub App use,
workflow dispatch, push, merge, or binding activation (the standing milestone constraint); any
repo-wide lint or format; any touch of the 24 untracked Wave 2D `.py` paths under `src/` and
`tests/`; any widening of a shipped Phase 5/6/7/8 gate.

**Naming hazard — resolve before reading any review file.** "WR-07" is ambiguous across registers.
This phase means **only** the v2.0-audit / `09-REVIEW.md` WR-07 (*"ruff check has never enforced the
declared line-length = 100"*). Unrelated findings also numbered WR-07 exist in `01-REVIEW.md`,
`02-REVIEW.md`, `04-REVIEW.md`, `05-REVIEW.md` and `10-REVIEW.md` — the last of these was closed by
plan `10-09` and has nothing to do with lint.

</domain>

<decisions>
## Implementation Decisions

### LINT-01 — proving E501 is live

- **D12-01: A static configuration pin plus a written before/after measurement record.** The pin is
  an executable test asserting E501 is selected; the record is the verbatim output of the documented
  command run once before the config change (reporting zero) and once after (reporting N), which is
  what makes the setting demonstrably *live* rather than merely declared.
  *Rejected — an in-suite subprocess `ruff` gate:* `tests/aa4_suite_structural_map.py:88-92` lists
  `ruff_version` among `VOLATILE_KEY_MARKERS` and deliberately excludes it from the frozen map
  precisely because ruff's output moves with its version; putting a ruff subprocess in the suite
  reintroduces that dependency. It would also stay red for the whole phase, since D12-05 flips
  before it fixes.
  *Rejected — a written record with no test:* satisfies LINT-01's literal *"a test or documented
  command"*, but leaves nothing that fails if someone later removes E501 from the config. CLAUDE.md's
  rule is that a mitigation must name the check that enforces it.

- **D12-02: `E501` is selected via `extend-select`, in a new `[tool.ruff.lint]` table.**
  `pyproject.toml:29-30` currently holds `[tool.ruff]` with `line-length = 100` and nothing else —
  there is no `[tool.ruff.lint]` table at all.
  **Trap the planner must not fall into:** a bare `select = ["E501"]` *replaces* ruff's default
  `E4`/`E7`/`E9`/`F` set, silently ending enforcement of `F` (undefined names, unused imports) that
  every phase's ruff acceptance criterion has been relying on for nine phases. `extend-select` is
  additive and is **not** in `_RUFF_TOP_LEVEL_SUPPRESSION_KEYS` or
  `_RUFF_LINT_TABLE_SUPPRESSION_KEYS` (`tests/test_aa4_suite_lint.py:234-240`), so
  `test_ruff_configuration_carries_no_repository_wide_suppression_key` stays green.
  *Rejected — an explicit full `select` list:* it would make the whole rule vocabulary pinnable and
  drift-proof across ruff versions, which suits this repository's habits, but it freezes the rule set
  and is a larger change to a shipped config than LINT-01 needs.

- **D12-03: The pin carries a mandatory synthetic non-vacuity control.** The house pattern, present
  in the very test this one sits beside (`tests/test_aa4_suite_lint.py:274-277` feeds a synthetic
  config dict and asserts the predicate flags it) and reaffirmed by D10-04 and D11-02. Without it the
  pin can pass vacuously.

- **D12-04: The pin and its control live in `tests/test_aa4_suite_lint.py`, beside
  `test_ruff_configuration_carries_no_repository_wide_suppression_key` (`:257`).** That test already
  loads `pyproject.toml` and asserts `line-length == 100`; the E501 selection is the same fact
  family, and the file is already inside `_derive_aa4_lint_surface()`.
  *Rejected — a dedicated `test_aa4_lint_e501.py`:* cleaner phase attribution, but it splits the
  ruff-configuration pins across two files. (Note: a new file would **not** break the structural map
  — `tests/test_aa4_suite_structural_map.py:244-253` asserts `lint_surface` is non-empty and names
  two specific members, not that it equals a frozen set.)

- **D12-05: Flip first, then fix.** Turn E501 on, capture the before/after record immediately while
  the 0→N transition is observable, then correct lines. The documented command therefore reports
  violations for the duration of the phase — which is honest, and is how ROADMAP SC1 is written
  (*"now reports violations where selecting it before reported none"*).
  *Rejected — fix first, then flip:* a cleaner end state, but it destroys the observable transition
  that is the entire evidence for liveness.

- **D12-06: `12-LINT-MEASUREMENT.md` is the home for the written record.** It carries the verbatim
  before/after command output, the observed ruff version, the exact in-scope file list, and the
  T-1-11 confirmation that no repo-wide `--fix` ran and no Wave 2D path was touched. ROADMAP SC2
  requires *"a written record naming exactly which files were in scope"*; a standalone, citable
  document serves that better than prose inside a plan SUMMARY.

### LINT-02 — the fix blast radius

- **D12-07: In scope is every over-length line in a tracked `.py` file under `src/` and `tests/` —
  254 lines across 55 files.** Enumerated by group in § Measured Baseline below. This is bounded and
  Wave-2D-free by construction (all 24 Wave 2D `.py` files under those directories are untracked),
  and it leaves no silent uncovered remainder for the new enforcement to step around. It also
  dissolves W6's debt half as a side effect.
  *Rejected — AA4 surface + Phase 9 only (185 lines / 34 files):* ROADMAP SC2's literal reading, but
  it leaves 69 lines across 21 files needing an explicit `accept` that nothing forces anyone to write.
  *Rejected — AA4 lint surface only (138 lines / 26 files):* smallest diff and it makes the shipped
  documented command genuinely green, but it leaves 116 lines across 29 files uncorrected.

- **D12-08: Lines that resist reflow are restructured, never suppressed.** No new `# noqa: E501`
  anywhere. `test_the_only_ruff_suppression_is_the_documented_one` (D5-05, T-5-35/36/122) asserts the
  *only* ruff suppression in the tree is the one documented one; a second would turn that shipped
  Phase 5 gate red. Restructure instead — hoist a long URL to a module constant, split a string across
  lines, rename a local.
  *Rejected — extending D5-05's documented-suppression allowlist:* honest about lines that genuinely
  cannot be split, but it widens a shipped Phase 5 gate, which REQUIREMENTS.md § Non-goals prohibits
  (*"copy-and-scope rather than widen"*).

- **D12-09: The full suite runs once per group, plus a final run — five runs.** Four groups means a
  breakage is attributable to the group that caused it. **Budget pessimistically:** this suite has
  been measured between 8.5 and 30 minutes in this same tree on the same day.
  *Rejected — targeted tests per file with one final full run:* much faster, but a cross-file
  breakage (a structural map, a coverage gate, a citation resolver) surfaces late and is hard to
  attribute.

- **D12-10: Hand edits only. No formatter at any scope.** No `ruff format`, no `--fix`, not even on
  an explicitly named single file. Most of the 254 lines are docstring and comment prose that a
  formatter does not reflow anyway, and this repository's docstrings carry governance meaning a
  reformat would scramble. It also keeps the T-1-11 confirmation in `12-LINT-MEASUREMENT.md`
  unambiguous: no formatter ran, at all.

### The documented command

- **D12-11: The documented command is driven by `git ls-files`.** Shape:
  `git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --select E501`
  (exact invocation is the planner's to settle, including PowerShell portability). Wave 2D exclusion
  becomes a property of the command's *construction* rather than a promise about how it is used —
  the derive-don't-enumerate shape D10-01 and D11-02 established. It also spans all four groups
  D12-07 puts in scope.
  *Rejected — extending the four shipped globs:* a hand-written enumeration that drifts the moment a
  new module lands, which is the exact failure `_derive_aa4_lint_surface` exists to prevent.
  *Rejected — two separate commands (AA4 scoped, plus the rest):* copy-and-scope taken literally, but
  it leaves two commands to keep consistent for no gain over a derived one.

- **D12-12: ROADMAP SC1's parenthetical is satisfied through its own qualifier; no planning document
  is edited.** SC1 reads *"(`ruff check --select E501 src tests`, scoped per the protected-worktree
  rule)"* — the scoping qualifier is already in the criterion, so a scoped command satisfies it as
  written. `12-LINT-MEASUREMENT.md` records why the parenthetical is not run verbatim, naming the two
  untracked Wave 2D paths under `src/` that make it unsafe (see § Measured Baseline).
  *Rejected — correcting SC1 in place and disclosing it* (the D11-07 /
  `10-BOUNDARY-DECISIONS.md` §6 precedent): available, but reserved for prose that is *false*, and
  SC1 is not false — it is under-specified, and its own qualifier resolves it.
  *Rejected — appending a dated correction note:* resolves by supersession and leaves a reader
  needing two passages.

- **D12-13: The new command is additive; the shipped AA4 command is untouched.**
  `tests/test_aa4_suite_lint.py`'s module docstring keeps naming the four-glob AA4 command, and
  `test_the_lint_command_reaches_every_derived_aa4_file` (`:175`) keeps pinning
  `_LINT_COMMAND_PATTERNS` against `_derive_aa4_lint_surface()`. Both stay green. Phase 12's wider
  E501 command is documented alongside them.
  *Rejected — superseding it:* one answer for a reader, but it rewrites a shipped Phase 5 record and
  puts an existing passing gate's premise out of step with the prose above it.

### LINT-03 — W6

- **D12-14: Gate the whole ungated tracked set — 52 files — not the six W6 names.** A new
  copy-and-scope gate whose surface is every tracked `.py` under `src/hayes_verify` and `tests`,
  derived rather than enumerated. `_derive_aa4_lint_surface()` and its shipped gate are **not**
  widened; the new gate is a sibling.
  *Rejected — gating only W6's six `d8_*` files:* literal W6 closure, but it leaves 46 tracked files
  ungated and effectively rewrites W6 as a smaller item than the tree says it is.
  *Rejected — accepting the gate half:* cheap and honest, but it leaves the regression door open in
  the one phase whose entire purpose is to close it.

- **D12-15: A pure-Python in-suite line-length check is the regression guard.** It reads every file
  in the derived surface and asserts no line exceeds 100, with a synthetic non-vacuity control. No
  ruff subprocess, so D12-01's version-dependence objection does not apply; it enforces the same
  invariant E501 does, by a second independent route — the shape D11-02 established (two derivations
  pinned to each other).

- **D12-16: That surface is derived by shelling out to `git ls-files`.** This is the one point where
  a subprocess is accepted, and **it is not a reversal of D12-01.** D12-01 rejected a *ruff*
  subprocess because ruff's diagnostics and rule set move between versions; `git ls-files` returns a
  deterministic file list. It also means the gate and the documented command share one definition of
  the surface, so they cannot drift apart.
  *Rejected — walking the tree and excluding Wave 2D by rule:* no subprocess at all, matching
  `_derive_aa4_lint_surface`'s pure-filesystem shape, but any such rule is a hand-written enumeration,
  and a new Wave 2D file named `test_something.py` would silently enter the surface and redden the
  suite.
  *Rejected — walking the tree and failing closed on anything unclassified:* loudest about drift, but
  it makes unrelated Wave 2D work break this suite, which REQUIREMENTS.md § Non-goals exists to
  prevent.

- **D12-17: W6's re-measurement and disposition are recorded in `12-LINT-MEASUREMENT.md`.** One
  artifact carries every measurement this phase makes. It must state the corrected 52-file count and
  say plainly that the audit's *"six"* understated the ungated set by 8.7×, and that W6's
  *"no debt, only no gate"* clause **stopped being true the moment E501 was selected** — those six
  files carry 28 over-length lines, so LINT-01 created debt inside W6's own population before LINT-02
  discharged it. No shipped governance record is edited.
  *Rejected — updating the v1.0 audit's W6 entry in place:* corrects it where a reader of v1.0 debt
  actually lands, but edits a shipped, closed milestone audit, which Phase 6's never-edit-the-record
  precedent cuts against.

### Claude's Discretion

- **D12-18: Exact invocation form of the `git ls-files` command is the planner's.** Cross-shell
  portability (Git Bash `xargs` vs PowerShell) and argument-length limits on Windows are
  implementation concerns, not decisions the user needs to make. The *property* that is locked is
  D12-16's: the surface is derived from tracked files, never from a filesystem walk.
- **Symbol-form citations, not line numbers,** in any comment or docstring this phase writes.
  Convention inherited from D11-04 / plan `10-10`; that phase's AST gate scopes to the Phase 10 test
  file, so this is convention rather than enforcement here.

### Decided at plan time — 2026-09-05, after research

Two questions `12-RESEARCH.md` surfaced but deliberately did not resolve (§"What I could not
determine") were put to the developer during `/gsd:plan-phase 12` and ruled on. Both are locked.

- **D12-19: The D12-14/15/16 line-length gate lives in a new file whose name does NOT start with
  `aa4_` / `test_aa4_`** — e.g. `tests/test_lint_line_length_regression.py` (exact name the
  planner's). Rationale: `_derive_aa4_suite_surface()` (`tests/test_aa4_suite_offline.py:521-553`)
  keys membership on exactly that filename prefix, so a differently-named file is never discovered
  and `test_suite_wide_network_capable_imports_are_confined` is **structurally** unaffected by the
  new `subprocess` import. No shipped Phase 5 file is edited at all — the strictest reading of
  copy-and-scope-never-widen. **This overrides any reading of D12-04 that would place the
  `subprocess`-using gate in `tests/test_aa4_suite_lint.py`.** D12-04 still stands for the
  LINT-01 E501 config pin, which uses `tomllib` only and imports no `subprocess` — that pin stays
  in `tests/test_aa4_suite_lint.py` beside `:257` exactly as D12-04 says.
  *Rejected — keeping the gate in `tests/test_aa4_suite_lint.py` and widening
  `_SANCTIONED_NETWORK_CAPABLE_IMPORTS["tests/test_aa4_suite_lint.py"]` from `frozenset({"importlib"})`
  to `frozenset({"importlib", "subprocess"})` (`tests/test_aa4_suite_offline.py:435-456`):*
  precedent-consistent — that file's own 90-line comment block (`:326-434`) documents five prior
  rounds of measure-and-widen and calls it required practice, and it touches shipped *data* rather
  than shipped *logic*. Rejected because the alternative requires touching nothing shipped at all.
  Cost accepted: Phase 12's lint gates live in two files rather than one.
  **Consequence the plan must carry:** no task widens `_SANCTIONED_NETWORK_CAPABLE_IMPORTS`, and the
  new gate file's name must be asserted somewhere to not begin with those prefixes, or the exemption
  is a fact nothing protects. Closes research threat T-12-7 by route (a).

- **D12-20: The three irreducible lines are dispositioned `accept`, with the measured rationale
  recorded in `12-LINT-MEASUREMENT.md`.** They are
  `tests/test_portfolio_envelope_boundary_agreement.py:343`, `:791`, `:1350` — zero-parameter test
  functions already using the return-type-continuation trick, whose bare `def <name>():` form
  measures 107 / 105 / 104 characters from the identifier alone. No reflow technique reaches them;
  D12-08's "restructure, never suppress" has no path here, and this is a gap between that locked
  decision and measured reality rather than an oversight. The record must name all three lines, give
  this rationale, and state plainly that ROADMAP SC2's *"every E501 violation ... is corrected"* has
  exactly three named, argued exceptions — not an unexplained shortfall. **`accept` here means a
  written disposition, not a `# noqa: E501`** — D12-08's no-new-suppression rule is untouched and
  `test_the_only_ruff_suppression_is_the_documented_one` stays green.
  *Rejected — renaming the three functions:* satisfies SC2 with zero exceptions, but each name is
  cited across multiple shipped, closed governance records (`10-BOUNDARY-DECISIONS.md`,
  `10-09-SUMMARY.md`, `10-10-SUMMARY.md`, `11-RESEARCH.md`, `11-PATTERNS.md`) and is resolved as an
  exact string by the citation gate at `test_portfolio_envelope_boundary_agreement.py:2421-2539`.
  A rename is a larger governance action, requiring D11-07 disclosure, than three lines warrant.
  *Rejected — deferring the three to Phase 14:* leaves SC2 visibly unmet at phase close with the
  resolution owned by a phase CONTEXT.md § Deferred Ideas says not to pre-empt.
  Closes research threat T-12-8.

### Q12-A — RULING PERFORMED, 2026-09-05

**This checkpoint was genuinely performed. Do not re-open it, do not re-rule it, and do not treat
this record as suspect.** CLAUDE.md § "Never re-open a genuinely-performed checkpoint" governs.

**Where and how.** Plan `12-01` Task 3 is a `checkpoint:decision` with `gate="blocking-human"`.
The question was surfaced to the developer during the `/gsd:plan-phase 12` orchestration session on
2026-09-05, *before* `/gsd:execute-phase 12`, with all four options and the planner's prepared
recommendation presented in full. The developer selected:

> accept-nine

**That is the entire ruling as given.** The developer selected the option; they did not supply
separate prose. No rationale beyond the selection itself was stated, and none is attributed to them
below.

**Consequences of the ruling** — *these are the plan's own pre-computed arithmetic, not developer
statements:*
- All nine `# enforced-by:` CONTROL-03 marker lines are dispositioned `accept`, in writing, in
  `12-LINT-MEASUREMENT.md`. As with D12-20, `accept` means a **written disposition, never a
  `# noqa: E501`** — D12-08's no-new-suppression rule is untouched and
  `test_the_only_ruff_suppression_is_the_documented_one` stays green.
- Three of the nine belong to plan `12-06` (Phase 9 portfolio group), six to plan `12-07`
  (Phases 7–8 streams group).
- Branch-selected residual arithmetic, per plan `12-01`'s `<on-resume>` block: portfolio corrects
  37 of 43 (running total 104 → 67); streams corrects 30 of 36 (67 → 37); the `d8_*` group corrects
  25 (37 → 12). **Phase-final residual: 12** — D12-20's three plus these nine.
- ROADMAP SC2's *"every E501 violation ... is corrected"* therefore closes with **twelve** named,
  argued exceptions. `12-LINT-MEASUREMENT.md` must state that count plainly rather than leaving a
  reader to discover it.

**What plan `12-01` Task 3 must now do.** Transcribe the verbatim ruling above into
`12-LINT-MEASUREMENT.md` § Q12-A, replacing the `RULING NOT PERFORMED` placeholder, together with
the date and the residual arithmetic. **Do not re-ask the developer** — the checkpoint is
discharged. Label every inference in that section as an agent inference, per the task's own
acceptance criteria. The `accept-nine` recommendation the planner prepared was a recommendation;
the ruling is the developer's selection recorded verbatim above, and the two must not be conflated
in the written record.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Governing constraints — read first
- `CLAUDE.md` — the threat-model rule (a mitigation must name its enforcing check), the two
  environment invariants (interpreter binding T-1-28; protected worktree T-1-11), the milestone scope
  constraint, and the critical anti-patterns. **Append-only** if it is ever edited: it is
  line-number-cited from `03-RESEARCH.md`.
- `.planning/REQUIREMENTS.md` §"Lint Enforcement" (LINT-01..03) and §"Non-goals" — the latter names
  repo-wide lint, gate-widening, and Wave 2D evaluator work as out of scope.
- `.planning/ROADMAP.md` §"Phase 12: Lint Enforcement" — the goal and three success criteria. Note
  D12-12 on SC1's parenthetical command.

### The findings being closed
- `.planning/milestones/v2.0-MILESTONE-AUDIT.md` §"Tech Debt" — WR-07's statement, including its
  *"18 over-length lines"* figure, which § Measured Baseline below supersedes.
- `.planning/milestones/v1.0-MILESTONE-AUDIT.md` — W6's entry (the `NOT DISCHARGED, AND IT GREW`
  clause and the 2026-09-01 re-measurement) and §"What did not close, and why".
- `.planning/milestones/v1.0-TECH-DEBT-DISPOSITION-RECOMMENDATION.md` — W6 in the context of the 11
  remaining items. Phase 14 triages the rest; do not pre-empt it.

### The code surface
- `pyproject.toml:29-30` — `[tool.ruff]`, `line-length = 100`, no `lint` table. D12-02's target.
- `tests/test_aa4_suite_lint.py` — the file this phase extends. Key symbols:
  `_LINT_SEARCH_DIRS`/`_IGNORED_DIRS` (`:93-94`), `_LINT_COMMAND_PATTERNS` (`:100-105`),
  `_derive_aa4_lint_surface` (`:123`), `test_the_lint_command_reaches_every_derived_aa4_file`
  (`:175`), `_RUFF_TOP_LEVEL_SUPPRESSION_KEYS`/`_RUFF_LINT_TABLE_SUPPRESSION_KEYS` (`:234-240`),
  `test_ruff_configuration_carries_no_repository_wide_suppression_key` (`:257`, with its synthetic
  control at `:274-277`), and `test_the_only_ruff_suppression_is_the_documented_one` (D5-05).
- `tests/aa4_suite_structural_map.py:88-107` — `VOLATILE_KEY_MARKERS`, which lists `ruff_version`.
  The stated reason D12-01 rejects an in-suite ruff subprocess.
- `tests/test_aa4_suite_structural_map.py:244-253` — how `lint_surface` is actually asserted
  (non-empty plus two named members), which is why a new test file would not break the map.

### Precedent for the patterns this phase reuses
- `.planning/phases/10-envelope-boundary-agreement/10-CONTEXT.md` — D10-01 (derived oracle pinned
  `==` to the declared value), D10-04 (mandatory non-vacuity), D10-05 (duplicate + cross-check rather
  than a shared module that breaks import-closure pins).
- `.planning/phases/11-controls-that-actually-enforce/11-CONTEXT.md` — D11-02 (two independent
  derivations pinned to each other), D11-04 (symbol-form citations), D11-07 (editing shipped planning
  prose is governance-sensitive and must be disclosed).
- `.planning/phases/05-fixture-test-suite-static-verification/05-08-PLAN.md` — how a measured finding
  is written up before it is fixed.

</canonical_refs>

<code_context>
## Existing Code Insights

### Measured Baseline (measured 2026-09-05; re-measure at plan time before relying on it)

**Method caveat, and it matters.** Every count below comes from a scoped
`awk 'length>100'` over files enumerated by `git ls-files`, not from ruff. It is a proxy for E501,
not E501. Ruff measures line *width* and may differ on tabs, wide/combining Unicode, and its
`pycodestyle` settings. **The researcher's first job is to obtain the real ruff numbers** once
D12-02's config change is in place. The order of magnitude is not in doubt; the exact figures are.

**Over-length lines, tracked files only:**

| Group | Lines | Files |
|---|---|---|
| AA4 lint surface (`aa4_*`, `test_aa4_*`, `tests/fixtures/aa4_*/`) | 138 | 26 |
| Phase 9 portfolio (`portfolio_*`) | 47 | 8 |
| Phases 7–8 streams (`stream_*`) | 41 | 15 |
| Phase 6 closure (`*d8_*`) — W6's population | 28 | 6 |
| **Total in scope (D12-07)** | **254** | **55** |

Every *other* tracked `.py` file under `src/` and `tests/` is already compliant — `cli.py`,
`collectors.py`, `contracts.py`, `evaluators.py`, `orchestration.py`, `provenance.py`, `pilots/*`
and the v1.0-era test files all report zero. The over-length surface is exactly these four groups.

**WR-07's figure is stale by ~14×.** The v2.0 audit records *"18 over-length lines project-wide"*.
The tracked count is 254. LINT-02's blast radius is not *"one line in `pyproject.toml`, plus whatever
it surfaces"*.

**Wave 2D lives inside `src/` and `tests/` — this is why SC1's literal command is unsafe:**
- `src/hayes_verify/evaluator_families/` (untracked, 10 modules) and
  `src/hayes_verify/evaluator_registry.py` (untracked)
- ~10 untracked `tests/test_*_family.py` / `test_evaluator_registry.py` files
- 24 untracked `.py` files in total under those two directories

`ruff check --select E501 src tests` would reach all of them. This is not a hypothetical reading of
T-1-11; it is measured.

**W6, re-derived (LINT-03's required re-measurement):**

| Fact | v1.0 audit, 2026-09-01 | Live tree, 2026-09-05 |
|---|---|---|
| `_derive_aa4_lint_surface()` size | 47 files | **47 files** — unchanged |
| Phase 6 `d8_*` files outside it | 6 | **6** — unchanged |
| *All tracked* files outside it | not stated | **52** |
| Untracked (Wave 2D) files outside it | not stated | 24 |
| Total `.py` under `src/hayes_verify` + `tests` | not stated | 123 |

The six `d8_*` files: `tests/d8_closure_structural_map.py`,
`tests/test_d8_closure_checkpoint_d4_15.py`, `tests/test_d8_closure_checkpoint_d5_13.py`,
`tests/test_d8_closure_interpreter_binding.py`, `tests/test_d8_closure_records.py`,
`tests/test_d8_closure_structural_map.py`.

The other 46 are every `stream_*` (Phases 7–8), every `portfolio_*` (Phase 9), the v1.0-era legacy
modules and tests (`cli.py`, `collectors.py`, `contracts.py`, `evaluators.py`, `orchestration.py`,
`provenance.py`, `pilots/*`, `test_contracts.py`, `test_evaluation.py`, `test_pilot_*`,
`test_branch_rationale_consistency.py`, `test_default_branch_discovery.py`,
`test_github_api_invocation.py`), and `src/hayes_verify/__init__.py`.

### Reusable Assets
- **`tests/test_aa4_suite_lint.py`** — the whole shape this phase extends: a tree-walking surface
  derivation, a glob-coverage cross-check with a mandatory synthetic non-vacuity control, and a
  `tomllib`-based `pyproject.toml` pin. D12-04 puts the new pin here; D12-14's new gate copies this
  shape rather than widening it.
- **`_glob_segment_match` (`:144`)** — a hand-rolled recursive `**` matcher written because
  `fnmatch`/`PurePath.match` cannot express it on Python 3.12. Reuse it rather than rediscovering
  that limitation.
- **The `_ruff_config_offenders` predicate + synthetic-control pairing (`:243-277`)** — the exact
  template for D12-03.

### Established Patterns
- **A mitigation must name its enforcing check** (CLAUDE.md). Every threat row this phase writes
  either names a test/command or carries `accept` with a rationale.
- **Derive, never enumerate** (D10-01, D11-02, `_derive_aa4_lint_surface`). D12-11 and D12-16 both
  follow it; D12-16 is what makes Wave 2D exclusion structural.
- **Copy-and-scope, never widen** (REQUIREMENTS § Non-goals; how Phase 9 proceeded). D12-13 and
  D12-14 both obey it — the shipped Phase 5 gate is left exactly as it is.
- **Mandatory synthetic non-vacuity control** on any predicate a gate depends on (D10-04, D11-02).
- **Interpreter binding**: `./.venv/Scripts/python.exe`, never bare `python` (T-1-28). Substitute it
  into any `python -m ...` command a workflow step hands you.

### Integration Points
- `pyproject.toml` `[tool.ruff]` → a new `[tool.ruff.lint]` table (D12-02). Watch the
  `line-length == 100` assertion at `test_aa4_suite_lint.py:267`, which must keep passing.
- The new line-length gate → `git ls-files`, via `subprocess`. **Open question for the researcher:**
  confirm that a test importing `subprocess` trips none of the existing import-closure purity pins
  (`tests/test_portfolio_purity.py`, `tests/test_stream_adapters_purity.py`,
  `tests/test_aa4_launcher_purity.py`, `tests/test_aa4_run_orchestration_purity.py`). Those pins are
  believed to scope to named `src/` modules rather than to arbitrary test files, but that has not
  been verified and D12-15/D12-16 depend on it.
- Editing 55 files, many of them shipped and reviewed, touches surfaces read by
  `aa4_suite_structural_map.py`, `aa4_suite_coverage_analyser.py` and the citation resolver from
  plan `10-08`. D12-09's per-group full-suite runs exist for exactly this.

</code_context>

<specifics>
## Specific Ideas

- **The 0→N transition is the evidence.** The whole point of D12-05's ordering is that a command
  which reported zero violations before the config change and N after is proof the setting is live.
  Capture it verbatim — output and exit status both — the way `05-04-SUMMARY.md` captured ruff output.
- **Say plainly what is manual.** The regression guard chosen (D12-15) runs in the suite, so E501
  regressions are caught automatically. But the *ruff* command itself is still run by a human. Where
  `12-LINT-MEASUREMENT.md` or a threat register describes it, it must say so rather than implying a
  gate that does not exist — that is the exact failure shape CLAUDE.md's threat-model rule was
  written for.
- **W6 must not be quoted; it must be re-derived.** LINT-03 says so, and the re-derivation already
  found the audit's characterisation understated by 8.7×. Write the new numbers down; do not carry
  the old ones forward.

</specifics>

<deferred>
## Deferred Ideas

- **Gating the 24 untracked Wave 2D `.py` files under `src/` and `tests/`.** They are ungated and
  will stay ungated. Wave 2D evaluator registry work is named in REQUIREMENTS.md § Non-goals as an
  unrelated pre-existing workstream; D12-16 deliberately makes the surface tracked-only so this
  phase's gates can never reach them.
- **Pinning ruff's full rule vocabulary** (the rejected half of D12-02). An explicit `select` list
  would make the enforced rule set drift-proof across ruff versions. Real value, but it is a config
  policy decision wider than LINT-01, and belongs to whoever next revisits the toolchain.
- **The remaining 10 v1.0 `tech_debt` items.** W6 is the only one this phase touches. Phase 14 is the
  triage pass — do not pre-empt its dispositions.
- **`--fix`-based bulk remediation as a general practice.** Permanently out; T-1-11 governs the
  worktree for as long as the Wave 2D paths live in it.

</deferred>

---

*Phase: 12-Lint Enforcement*
*Context gathered: 2026-09-05*
