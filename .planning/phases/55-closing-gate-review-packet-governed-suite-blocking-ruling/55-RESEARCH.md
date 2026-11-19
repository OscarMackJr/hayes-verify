# Phase 55: Closing Gate -- Review Packet, Governed Suite & Blocking Ruling - Research

**Researched:** 2026-11-18 (HEAD `0ca2a1c070521605ff92aee3c9241d378556cd86`)
**Domain:** test-governance records: a code-rendered review packet, a carried-id guard, a governed six-shard
pytest run at a frozen commit, a blocking developer checkpoint (Python 3.12 / pytest, repository-internal)
**Confidence:** HIGH for everything measured at HEAD; MEDIUM for the item count (two readings of D55-05 noted)

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Asked through the orchestrator's own `AskUserQuestion` on 2026-11-18 in two calls (four questions, then one);
selections verbatim in `55-DISCUSSION-LOG.md`. Under start ruling Q8 only sub-forks were asked.

#### T-50-98 (KROUTE-01 sub-fork, Q16)
- **D55-01:** "Add the fail-closed case (Recommended)".
  - One committed test case in the existing rule-(c) test file (shard-listed; no src change) asserting that a
    namespace call assigned under a `global`/`nonlocal` declaration on the store side is reported "bound more than
    once". T-50-98 itself is still put to the developer at the gate (its "accept" was an agent reading).

#### Expected-set wiring (R53-01 form)
- **D55-02:** "--expected v62 option (Recommended)".
  - `scripts/suite_shard_tools.py` union-check and measure-record gain `--expected {v61,v62}`; V61 stays the default,
    so v6.1 records and the v6.1 packet are unaffected; the v6.2 gate passes `--expected v62`. A named scripts/
    change, pinned by tests, landed before F (the R53-01 hazard sites recorded in 53-XF-RECORD.md).

#### Timeout risk at F
- **D55-03:** "Run as is, report (Recommended)".
  - No timeout change before F. If #10/#11 time out in the governed run, the failed set differs from the nine and
    is reported to the developer at the gate as measured -- never adjusted, never re-run to match.

#### Keeping the machine awake
- **D55-04:** "Keep-awake helper (Recommended)".
  - The orchestrator runs a small keep-awake process outside the repository (Windows SetThreadExecutionState) only
    for the governed run's duration. It does not stop a lid-close or power-button sleep; Kernel-Power 506/507 events
    are still read per shard and any standby is reported with that shard's result.

#### Gate shape
- **D55-05:** "One question per item (Recommended)".
  - Every carried item is its own gate question with fixed options, so a partial ruling closes exactly the items it
    names. The CR5129* findings stay one grouped question (start ruling Q16 "CR5129* grouped"); T-50-98 and
    NEXT/NEXT_NONE are single questions (Q16, Q19).

#### Already ruled, carried here (not re-asked)
- Q4 (blocking gate at the end), Q11 "FIG lines in v6.2 packet (Recommended)", Q16 "Gate items (Recommended)",
  Q17 (KCARRY guard), Q19 extras (NEXT/NEXT_NONE again), R53-01 "Wire it in Phase 55 (Recommended)", R53-08 the
  nine ids, KXF-01's nine-id expected set = `V62_EXPECTED_FAILED_IDS`.
- The v6.2 dispatch rule (`.planning/v6.2-DISPATCH-RULE.md`): every plan lists its permitted paths.

#### Carried items the packet must quote (each with source record and outcome) -- non-exhaustive, the planner re-derives the full list from every v6.2 record carrying `**Carried to the packet:**` and the phase SUMMARYs
- V50R3-01 (50-SC5-RECONFIRM-CHECK PROBLEMS 321 at HEAD) and W52-01 / R52-03 (Phase 52).
- EMS Records 1/2/3 all differ (53-EMS-RECORD.md; rulings "Disclose and continue", "Take Record 3 now
  (Recommended)", "Disclose, close Phase 53").
- #11 timeout headroom (560 s of 780 s in 53 shard-3 run 3).
- Phase 54 verification warnings W1/W2 (substitute lists for 49:48 / 49:59 narrower than their behaviour cells;
  stale scratch commands) and W4 (54-VALIDATION.md nyquist_compliant false); the seven Phase 54 residuals already
  ruled (fe62f369bf) are quoted with their outcome, not re-asked.
- R52-*, R53-*, R54-* picks marked `**Carried to the packet:** yes`.
- CR5129* (41, grouped), T-50-98 (singly), NEXT/NEXT_NONE (v6.0 gate).

### Claude's Discretion
- Module split of `tests/v62_*`, the packet layout, the freeze point F (after the last tests/scripts change), plan
  split and wave order.

### Deferred Ideas (OUT OF SCOPE)
None raised.

### Phase boundary (verbatim from CONTEXT `<domain>`)
Not in this phase: any live run, run preparation, push, merge, binding activation (CLAUDE.md § Scope); editing
CLAUDE.md (`git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` must exit 0); editing `tests/v61_closing_gate.py` (its
v6.1 packet carries 102 blob citations); `tests/v61_closing_packet.py` beyond the KWR-04 comment line already made.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description (REQUIREMENTS.md :67-81) | Research Support |
|----|-------------|------------------|
| KGATE-01 | Agent-prepared v6.2 packet built by new `tests/v62_*` modules importing the v6.1 primitives; quotes every carried item with source and outcome; every figure names its command, incl. FIG lines for the 14 seal codes and the exit set incl. 36, computed at F | § v6.1 primitives (what imports cleanly, what must be copy-adapted); § FIG lines (measured 14 and `0,30,31,32,33,34,35,36`); § Carried items (28 items, sources, outcomes) |
| KCARRY-01 | Every id on a `**Carried to the packet:**` line in a v6.2 ruling record appears in the packet; packet test with both controls in memory | § KCARRY guard: 20 ids measured, two line forms (id list, and `yes` under an `## R54-NN --` heading) |
| KROUTE-01 | 41 CR5129* findings (one group) and T-50-98 (singly) are gate items; T-50-98 fail-closed test is the D55-01 sub-fork | § CR5129* count (41 confirmed); § D55-01 test (fixture verified in memory) |
| KGATE-02 | Governed six-shard suite at frozen F; failed ids equal the KXF-01 ruled set | § D55-02 wiring; § Governed run at F; nine ids mapped to shards |
| KGATE-03 | Blocking developer checkpoint on each carried item, NEXT/NEXT_NONE again; never auto-approved; verbatim; committed alone | § The gate (record grammar, state-tolerant on-disk test, rehearsal), § CLAUDE.md check |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- Every `<threat_model>` row with disposition `mitigate` must name an executable check (test name, schema
  constraint, or command with its assertion) that exists or is created by a task in the same plan; otherwise
  `accept` with rationale. A `checkpoint:human-verify` is never satisfied by agent text, never auto-approvable, and a
  partial ruling closes only what it names.
- Interpreter: always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28). The guard hook denies bare
  `python`, bare `pytest`, `--basetemp`, concurrent pytest, banned git verbs.
- Protected worktree (T-1-11): never `git clean/reset/stash/checkout --` (also `restore`, `merge-base` per guard);
  never `ruff check --fix` or repo-wide `ruff check src tests`; lint only the files a task edits.
- Scope: no live run, evidence acquisition, persistence, GitHub App use, dispatch, push, merge, binding
  activation. The v4.1 DEMO-1B amendment is consumed/expired and does not apply to v6.2. Every SC must be checkable
  by fixture test, code inspection or written record.
- Anti-patterns: substitute bare `python -m` from any workflow default; scope code-review explicitly with
  `--files`; use absolute paths in verification commands.
- v6.2 dispatch rule: each PLAN.md has `## Permitted paths (v6.2 dispatch rule)` naming exact `src/`, `schemas/`,
  `tests/`, `scripts/` paths (or `none`); a needed unlisted path is a stop. Agent reading (correctable): never
  `pyproject.toml`, `.gitignore`, any `conftest.py`, `tests/__init__.py`, `generated/`, `contracts/`, `../ems`.
- Q7: a ruled option pre-authorizes only the codes, counts and assertions it names; anything else is a developer
  stop.

## Summary

Phase 55 is the v6.1 Phase 51 gate again, smaller in scope but with three new mechanical pieces: an
`--expected {v61,v62}` option in `scripts/suite_shard_tools.py` (D55-02), a `**Carried to the packet:**` guard
(KCARRY-01), and two FIG lines computed from `src/` at F (Q11). Everything else -- FIG grammar, quote blocks,
no-ruling sweeps, checkpoint grammar, `apply_answers`, rehearsal, the CLAUDE.md pin -- exists in
`tests/v61_closing_packet.py` / `tests/v61_closing_gate.py`. **Most of the v6.1 gate module cannot be imported
as-is**: 60 of its 84 top-level functions read v6.1-bound globals (`ITEM_IDS`, `ASK_CALLS`, `COVERS`, Phase 51
paths, `PHASE_OPENING_DATE`). The v6.1 precedent (v61 importing v6.0) is the pattern to follow: import the pure
primitives by identity, copy-adapt the bound ones, and list each copy with its reason in a `COPY_ADAPTED` table.

The measured figures: `SEAL_FINDING_CODES` has 14 entries including `TERMINAL_PACKAGE_CONTENT_MISMATCH`
(`src/hayes_verify/run_service_terminal.py@575c90f043`); the exit constants are `0,30,31,32,33,34,35,36`, eight
names, 36 = `EXIT_COMMAND_RAISED` returned for reason `SVC_COMMAND_RAISED_UNEXPECTEDLY`
(`src/hayes_verify/run_service_entry.py@25030a9006`). The KCARRY scan of every committed v6.2 phase record finds
20 ids. The CR5129* count is 41 (distinct ids named in the R51-114..209 headings). The T-50-98 shape is reported
"namespace name bound more than once: namespace" at HEAD (measured in memory, three variants). `git diff --quiet
1e84ed5e89 HEAD -- CLAUDE.md` exits 0 (both blobs `9626182ab3`); the working-tree CLAUDE.md differs (developer's
uncommitted swap), so every CLAUDE.md check must read committed blobs only.

**Primary recommendation:** Build `tests/v62_closing_gate.py` + `tests/v62_closing_packet.py` (support modules,
not collected) and `tests/test_v62_closing_gate.py` + `tests/test_v62_closing_packet.py` (both placed in
**shard-3** under the D5 rule, with estimate rows), land D55-01 (one function in
`tests/test_run_service_store_gates.py`, shard-6 headroom 3 -> 2) and D55-02 (scripts + tests in
`tests/test_suite_shard_six_tools.py`) before F, run the six shards at F with `--expected v62` and **without
`--write-manifest`**, and ask 28 items in 7 calls.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Packet render + sweeps (KGATE-01) | `tests/v62_closing_packet.py` (support module) | `tests/test_v62_closing_packet.py` | Rendered by code; the `.md` is an output, checked equal to the render of committed inputs |
| Gate items, questions, record grammar (KGATE-03) | `tests/v62_closing_gate.py` | `tests/test_v62_closing_gate.py` | Pure functions over text; on-disk test must be state-tolerant |
| KCARRY guard | `tests/v62_closing_packet.py` | its test file | Reads committed v6.2 records at HEAD via git, never the working tree |
| FIG seal/exit figures | `src/` blobs at F (read-only) | packet module | Value computed from code at F; source cites the src blob |
| Expected-set selection (D55-02) | `scripts/suite_shard_tools.py` | `tests/test_suite_shard_six_tools.py` | The only scripts/ change; V61 default kept |
| T-50-98 fail-closed case (D55-01) | `tests/test_run_service_store_gates.py` | -- | No src change |
| Governed run, records | orchestrator in main session | `.planning/suite-runtime/SUITE-MEASURE-PHASE-55.json`, phase records | D40-16: never an executor |
| Ruling | developer via orchestrator's own AskUserQuestion | checkpoint record | Never an agent |

## Standard Stack

No package is installed in this phase. The stack is the repository's own:

| Component | Version (measured) | Purpose |
|-----------|-------------------|---------|
| `./.venv/Scripts/python.exe` | Python 3.12.10 | every command; imports this repo's `src` (`hayes_verify.__file__` = `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`) |
| pytest (venv) | as installed | `-p tests.aa4_suite_netblock`; `addopts = --basetemp=.pytest-temp` (pyproject) |
| git | 2.54.0.windows.1 | committed-blob reads (`git show`, `git rev-parse`) |
| Windows PowerShell | 5.1.26100.9711 | keep-awake helper; `Get-WinEvent` Kernel-Power 506/507 (works: 21 events in the last 24 h) |

## Package Legitimacy Audit

Not applicable: Phase 55 installs no external package. slopcheck was not run.

## Architecture Patterns

### System Architecture Diagram

```
 committed v6.2 records (52/53/54 RULINGS-PLAN, 52-03-SUMMARY, VERIFICATIONs, 53-EMS/XF/SHARD3, 54-CHECKPOINT-NYQ)
        |  git show HEAD:<path>
        v
 [KCARRY scan] --ids--> [item table in v62_closing_gate: ITEM_IDS / COVERS / QUESTIONS / OPTIONS]
        |                                   |
        v                                   v
 [v62_closing_packet.render_packet()] <-- src blobs at F (SEAL_FINDING_CODES, EXIT_*) --> FIG lines
        |   imports v6.1 pure primitives (FIG grammar, quote/blob blocks, sweeps)
        v
 55-REVIEW-PACKET.md (agent-prepared) ---- test: packet == render(committed inputs); sweeps == []
        |
 F (freeze commit) -> six shards serially (orchestrator, keep-awake helper running, 506/507 read per shard)
        |
        v
 union-check --expected v62 ----PROBLEMS 0----> measure-record --expected v62 --phase 55 (no --write-manifest)
        |                    \---problems---> 55-SUITE-MISMATCH.md (measured, reported, D55-03)
        v
 packet re-rendered (suite section MEASURED or MISMATCH) -> records commit
        |
        v
 skeleton 55-CHECKPOINT-CLOSING-GATE.md -> orchestrator AskUserQuestion x7 calls -> apply_answers (verbatim)
        -> record committed alone (R) -> gate_problems(record) == [] ; claude_md_problems(1e84ed5e89, HEAD) == []
```

### Recommended file layout

```
tests/v62_closing_gate.py         # items, questions, options, record grammar (copy-adapted), rehearsal
tests/v62_closing_packet.py       # render, KCARRY scan, FIG seal/exit, suite section (copy-adapted), sweeps
tests/test_v62_closing_gate.py    # shard-3 (D5); estimate row
tests/test_v62_closing_packet.py  # shard-3 (D5); estimate row
.planning/phases/55-.../55-REVIEW-PACKET.md, 55-CHECKPOINT-CLOSING-GATE.md, 55-SUITE-MISMATCH.md (only if mismatch)
.planning/suite-runtime/SUITE-MEASURE-PHASE-55.json (only if union PROBLEMS 0)
```

Do not name any new src module `run_service_*` (four crash-matrix name lists, R45-04). No src module is needed.

### Pattern 1: import pure v6.1 primitives by identity; copy-adapt the bound ones

v6.1 did exactly this against v6.0 (`tests/v61_closing_packet.py:43-75`, `IMPORTED_PRIMITIVES`,
`COPY_ADAPTED`, and `test_the_packet_primitives_are_imported_not_copied` asserting identity). Measured
(`$SP/p55/bind_probe.py`, AST closure over module-level names, plus a `g.<NAME>` attribute pass):

**Packet module -- importable unchanged** (read no v6.1-bound global): `FIG_PREFIX`, `FIG_LINE_RE`,
`FIG_SEGMENT_KEYS`, `Fig`, `fig_lines`, `fig_problems`, `_malformed_fig_problems`, `preference_problems`,
`conclusion_problems`, `authorizing_problems`, `bare_word_problems`, `whole_file_quote`, `blob_quote_lines`,
`_decoded`, `quote_block`, `_quote_problems`, `_blob_quote_problems`, `SuiteStateError`, `suite_state`,
`_token`, `ems_section_state`, `_section_problems`, `_path_commits`, `_text_at`, `_first_commit_holding`,
`references`, `quote_id`, `_frontmatter`, `_review_round`, `_git_lines`. Re-exported v6.0 primitives are also
available as `packet46.slice_quote`, `find_quote_blocks`, `scannable_text`, `assessment_problems`,
`unmeasured_number_problems`, `blob_at`, `earliest_commit_holding`, `blob_id`, `short`, `quote_lines`,
`derived_lines`, `unquote`, `start_line`, `packet_section`.

**Packet module -- bound, copy-adapt:** `number_problems` and `no_ruling_problems` (call `blank_pinned_forms`,
which reads `g.ITEM_IDS` and v6.1 outcome qualifiers); `packet_problems` (module flags, `QUOTES`,
`opening_claude_text`); `measure_command` (`g.MEASURE_RELATIVE_PATH`, and it omits `--expected v62`);
`_measured_run` (`SUITE_PHASE = "51"`); `_measured_figs`, `render_suite_section`, `suite_figure_problems`
(Phase 51 paths); `suite_inputs`; `block_problems` / `derived_problems` / `gate_items` (v6.1 gate module and its
blob); `render_*`, `head_inputs`, `disk_inputs`. `opening_claude_text` reads `g.OPENING_COMMIT` =
`1e84ed5e89`, which is also the v6.2 SC5 base, so it is usable as-is for the no-ruling sweep.

**Gate module -- importable unchanged:** `quote_spans`, `outside_spans`, `_normalise`, `checkpoint_header`,
`_ruling_body`, `_body_lines`, `_is_ruling_line`, `provenance_date`, `_head`, `RulingPresentError`,
`AnswerRefusedError`, `_today`, `_ruled_body`, `_is_unruled`, **`claude_md_problems(opening, later)`** (pins
sha256 `615e609a...` and 9477 bytes, which HEAD's CLAUDE.md blob matches), `_action_word_hits`,
`no_action_problems(options, descriptions, values)`, `_run_commit_of`, `freeze_commit_from`, `_committed_blob`,
`reverted_record_problems`; constants `NOT_RULING_NOW`, `OTHER_LABEL`, `NOT_YET_RULED`, `NOT_YET_ASKED`,
`SYNTHETIC_PROVENANCE_DATE`, `EM_DASH`, `NOTES_ENCODING`, `NOT_REPRESENTABLE`, `RUN_ACTION_WORDS`,
`MORE_RUN_ACTION_WORDS`, `REHEARSAL_TEXT`, `OPENING_COMMIT`.

**Gate module -- bound (60 of 84 defs), copy-adapt:** `checkpoint_state`, `record_problems`, `apply_answers`,
`gate_problems`, `selection_kind`, `closed_ids`, `asked_item_problems`, `render_checkpoint_skeleton`,
`rehearse`, `rehearsal_answers`, `in_ruling_window` (`PHASE_OPENING_DATE = "2026-11-07"`),
`committed_ruling_problems`, `ruling_commit_problems`, the freeze/record-blob/revert rules, and every function
reading `ITEM_IDS`/`ASK_CALLS`/`COVERS`/`OFFERED_OPTIONS`/`QUESTIONS`/`CHECKPOINT_PATH`.

Importing either v6.1 module changes no tracked blob: imports write only `__pycache__/` (ignored,
`.gitignore:2`). `tests/v61_closing_gate.py` HEAD blob is `ec4ed8f081...`, the blob all 102 derived blocks of
`51-REVIEW-PACKET.md` cite; `derived_problems` (`v61_closing_packet.py:1229-1235`) also fails if the working copy
differs from HEAD or the imported module is not that file -- so the gate file must not be edited, and nothing
else is at risk from import. `git diff --quiet 8e8c6c0773 HEAD -- tests/v61_closing_gate.py` exits 0 (verified).

### Pattern 2: FIG lines in the v6.1 grammar, computed from src at F

v6.1 grammar (`v61_closing_packet.py:238-240`):
`FIG <name> = <single token> | source: <path>@<7-40 hex> | command: <command>`. A Phase 46 FIG line is refused
by `fig_problems`; a duplicate name is refused; a bare number outside a FIG line or quote block is a `numbers`
problem. Recommended lines (values measured at HEAD):

```
FIG seal_finding_code_count = 14 | source: src/hayes_verify/run_service_terminal.py@575c90f043 | command: ./.venv/Scripts/python.exe -c "import hayes_verify.run_service_terminal as t; print(len(t.SEAL_FINDING_CODES))"
FIG seal_has_terminal_package_content_mismatch = True | source: src/hayes_verify/run_service_terminal.py@575c90f043 | command: ./.venv/Scripts/python.exe -c "import hayes_verify.run_service_terminal as t; print('TERMINAL_PACKAGE_CONTENT_MISMATCH' in t.SEAL_FINDING_CODES)"
FIG exit_codes = 0,30,31,32,33,34,35,36 | source: src/hayes_verify/run_service_entry.py@25030a9006 | command: ./.venv/Scripts/python.exe -c "import hayes_verify.run_service_entry as e; print(','.join(str(v) for v in sorted(getattr(e, n) for n in dir(e) if n.startswith('EXIT_'))))"
FIG exit_code_count = 8 | source: src/hayes_verify/run_service_entry.py@25030a9006 | command: (same, len)
```

The test computes each value two ways at HEAD and compares with the FIG token: (a) by import (proved
interpreter-bound: `hayes_verify.__file__` is this repo's `src`), and (b) by AST over `git show HEAD:<path>`
(`SEAL_FINDING_CODES` AnnAssign tuple elements; exit names by the v6.0 `EXIT_NAME_PATTERN`
`^(EXIT_[A-Z_]+): Final\[int\] = [0-9]+$`). The source id is the short blob id at HEAD; since F is after the last
code commit and no `src/` change happens in Phase 55, HEAD blob == F blob, and the test can assert it against
`git rev-parse F:<path>` once F is recorded. Note the v6.0 packet's `EXIT_NAMES` lists seven names (no 36) --
the v6.2 list must be derived, not copied. Exit 36's constant is `EXIT_COMMAND_RAISED`
(`run_service_entry.py:201`); `SVC_COMMAND_RAISED_UNEXPECTEDLY` is its reason code (`:209`, mapped at `:1851-1852`).

### Pattern 3: KCARRY guard (two line forms)

Scan every committed `.md` under `.planning/phases/52-*`, `53-*`, `54-*`, `55-*` and `.planning/v6.2-*.md` at HEAD
for lines matching `^\*\*Carried to the packet:\*\* (.+)$` (anchored at line start: `54-05-PLAN.md:85` holds the
phrase in backticks mid-line and must not count). Value `yes` -> the id of the nearest preceding `## <ID> --`
heading; otherwise a comma list of ids. Measured at HEAD, 20 ids:

| Id(s) | Source line |
|-------|-------------|
| V50R3-01 | `52-03-SUMMARY.md:51` |
| R52-01, R52-02 | `52-RULINGS-PLAN.md:49` |
| W52-01, R52-03 | `52-RULINGS-PLAN.md:69` |
| R53-01, R53-04 | `53-RULINGS-PLAN.md:58` |
| R53-05, R53-06, R53-07 | `53-RULINGS-PLAN.md:84` |
| R54-01 .. R54-10 (`yes`) | `54-RULINGS-PLAN.md:36, 51, 66, 80, 92, 104, 122, 138, 159, 173` |

Positive control (in memory): the real packet text gives `[]`. Negative control (in memory): the packet text
with one id's occurrences removed (or a planted record line naming `R99-99`) gives exactly one problem. Both
legs plus a disarm leg (`CARRY_ARMED` flag, monkeypatched) -- never an on-disk plant (classifier denies on-disk
disarm legs). The guard must also see Phase 55's own future `55-RULINGS-PLAN.md` lines: scan by glob at HEAD,
not a fixed file list. It "cannot see free prose" (Q17 option text) -- state that limit in the packet.

### Pattern 4: state-tolerant on-disk gate test + pure gate predicate

SC5 says "a gate test fails while the checkpoint is unperformed". The governed suite runs **at F, before the
ruling**, so an on-disk test that fails on the skeleton would add a tenth failure and break KGATE-02. v6.1's
solution (51-RESEARCH :93): `gate_problems(text)` is pure and is asserted non-empty on the skeleton and `[]` on
every rehearsed answered form (`rehearsal=True`, synthetic date); the on-disk test
(`test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`, `test_v61_closing_gate.py:1046`) accepts either
state. The "fails until performed" evidence for SC5 is then a committed check run after R
(`gate_problems(real record) == []`, provenance date in the v6.2 window), plus the pure-function legs.

### Anti-Patterns to Avoid

- **Editing a v6.1 module "just to parameterise it":** breaks the 102 derived-block citations and SC1.
- **Quoting `.planning/ROADMAP.md` through v6.1 `quote_block`:** `_decoded` raises on any CR; ROADMAP.md at HEAD
  holds 2613 CR bytes over 2611 lines (two stray CRs). All other sources measured are LF-only. Quote ROADMAP only
  through a copy-adapted reader that is explicit about CR handling, or not at all.
- **Bare numbers in packet prose** ("560 s of 780 s", "41 findings"): the number sweep flags them; put each in a
  FIG line or inside a quote block.
- **Adding a row to an existing plant table for D55-01:** `test_every_plant_text_is_pinned`
  (`test_run_service_store_gates.py:3832`) pins digests and counts (e.g. `NAMESPACE_ALLOWLIST_PLANTS` 33); a row is
  an unruled count change (Q7 stop).
- **Passing `--write-manifest` at the record step:** rewrites existing manifest rows after F (pinned file, CR40R4-17;
  Phase 51 A4 did not). Not named by D55-02 -> developer stop.

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| FIG grammar / malformed detection | a new regex | `v61_closing_packet.FIG_LINE_RE`, `fig_lines`, `fig_problems` | already rejects Phase 46 form, duplicates, multi-token values |
| Quote slicing at earliest commit | own git walking | `quote_block` / `_first_commit_holding` / `packet46.earliest_commit_holding` | marker-sliced, line-checked at cited commit, checked equal at HEAD |
| Whole-file mismatch quote | own fence writer | `blob_quote_lines` / `whole_file_quote` | cites blob id, refuses CR |
| Wording sweeps | new word lists | `preference_problems`, `conclusion_problems`, `authorizing_problems`, `bare_word_problems`, `builder.approval_text_problems`, `packet46.RULING_CLAIM_RE`, `RECOMMENDED_MARK` | same problem texts as v6.1 |
| CLAUDE.md check | `git diff` subprocess in a test | `v61_closing_gate.claude_md_problems(OPENING_COMMIT, "HEAD")` | committed blobs only, sha/bytes pinned |
| Option/description run-word sweep | new list | `no_action_problems`, `RUN_ACTION_WORDS`, `MORE_RUN_ACTION_WORDS` | v6.1 pinned exceptions pattern (`QUESTION_ACTION_HITS`) |
| Union / failed-set comparison | a v62 comparer | `union_problems(..., V62_EXPECTED_FAILED_IDS)` via `--expected v62` | D55-02 |
| Keep-awake | registry/powercfg edits | `SetThreadExecutionState(ES_CONTINUOUS|ES_SYSTEM_REQUIRED)` in a scratch PowerShell process | D55-04; no power-setting change |

## Carried items: complete list and the gate count

Each row: id, source path:line, current outcome (agent reading of the record, to be quoted from source).

| # | Item (proposed gate id) | Source | Current outcome |
|---|---|---|---|
| 1 | V50R3-01 | `52-03-SUMMARY.md:44-51`; `50-VERIFICATION-R3.md:223` | open; `50-SC5-RECONFIRM-CHECK.py.txt` prints PROBLEMS 321 at HEAD (all p6 vs store_gates), 0 when rebound to eb5d857f8d; no ruling names it |
| 2 | W52-01 | `52-VERIFICATION.md:149` (§1), `:100-101` | `52-RECORDS-CHECK` PROBLEMS 1 at HEAD (K4 whole-file ROADMAP leg); passed at 8eddc654d6 |
| 3 | R52-03 | `52-RULINGS-PLAN.md:51-69` | agent pick: judged at 8eddc654d6, nothing changed; carried |
| 4 | R52-01 | `52-RULINGS-PLAN.md:10-31` | agent pick (mapping readings) |
| 5 | R52-02 | `52-RULINGS-PLAN.md:34-43` | agent pick: 13 one-line drifts disclosed, not edited |
| 6 | R53-01 | `53-RULINGS-PLAN.md:11-22` | developer ruling "Wire it in Phase 55 (Recommended)"; carried out by D55-02 in this phase |
| 7 | R53-04 | `53-RULINGS-PLAN.md:52-56` | orchestrator pick (research first) |
| 8 | R53-05 | `53-RULINGS-PLAN.md:64-68` | orchestrator pick (one new name) |
| 9 | R53-06 | `53-RULINGS-PLAN.md:70-75` | orchestrator pick (EMS Record 1 moved) |
| 10 | R53-07 | `53-RULINGS-PLAN.md:77-82` | orchestrator pick (differing EMS bracket is a stop) |
| 11-20 | R54-01 .. R54-10 | `54-RULINGS-PLAN.md:22-173` | agent/orchestrator picks, each `**Carried to the packet:** yes` |
| 21 | EMS bracket (Records 1/2/3) | `53-EMS-RECORD.md:21-132`; `53-VERIFICATION.md:8-9,117` | three records differ in the commit line (c04763d97e -> 7ffec8e19e -> 6f4ba80a85), branch and 118 equal; developer rulings "Disclose and continue" (:69), "Take Record 3 now (Recommended)" (:87), "Disclose, close Phase 53" (:128) |
| 22 | #11 timeout headroom | `53-VERIFICATION.md:103`; `53-SHARD3-MEASURE.md:180,187-196` | warning: run 3 `560.42s call` vs T = 780 (72%); numbering swap disclosed (#11 = two-seeded-builds test) |
| 23 | Phase 54 W1 | `54-VERIFICATION.md:123-125` | warning: 49:59 / 49:48 ref lists narrower than behaviour cells; covered by sibling rows |
| 24 | Phase 54 W2 | `54-VERIFICATION.md:126-129` | warning: S-row command cells name deleted scratch scripts |
| 25 | Phase 54 W4 | `54-VERIFICATION.md:131-132` | warning: `54-VALIDATION.md` `nyquist_compliant: false` |
| 26 | CR5129* (grouped) | `51-RULINGS-EXECUTE.md:2750-4846` (R51-114..209) | 41 W/I findings, each already developer-ruled; never routed to the v6.1 gate |
| 27 | T-50-98 | `50-13-PLAN.md:428`; `50-13-SUMMARY.md:17,230,266` | plan disposition `accept`, labelled "Agent reading, not a ruling"; D55-01 adds the fail-closed test |
| 28 | NEXT / NEXT_NONE | `46-CHECKPOINT-CLOSING-GATE.md:17-43` | v6.0: NEXT "request a new run authorization in a later milestone" and NEXT_NONE "None now -- close v6.0 only" both selected -> contradictory pair, both NOT YET RULED |

Quoted with outcome, **not asked**: the seven Phase 54 residuals (`54-CHECKPOINT-NYQ.md` NYQ 48:46, 48:49, 49:51,
49:56, 49:62, 50:48, 51:61, each "Accept as ruled residual", committed fe62f369bf); R53-08 "Confirm the nine"
(the expected set); Phase 54 W3 (verifier: "a disclosure; it is not a new judgement request").

**Gate question count under D55-05: 28**, asked in **7 calls** of 4 (AskUserQuestion holds at most four
questions per call; v6.1 used 7 calls for 25). Two readings change the count and should be fixed by the planner
and recorded as a pick, or asked: (a) W52-01 and R52-03 merged into one question (finding + its pick): 27;
(b) NEXT and NEXT_NONE as two questions as in v6.0: 29 (8 calls). D55-05 says "NEXT/NEXT_NONE are single
questions", read here as one question for the pair.

**CR5129* count (measured, `$SP/p55/cr5129_probe.py`):** 96 headings `## R51-114` .. `## R51-209`, none
missing; 70 of them name a CR5129* id; **41 distinct ids**: CR5129-W1,W2,I1..I6 (8); CR5129R2-W1,I1..I9 (10);
CR5129R3-W1,I1..I6 (7); CR5129R4-W1,I1..I6 (7); CR5129R5-W1,W2,I1..I4 (6); CR5129R6-W1,I1,I2 (3). The other 26
headings are procedural rulings (how plans fit, self-test cases). Repo-wide grep also finds `CR5129R10-C1`,
`CR5129R21-C1`, `CR5129R2-C10`, `CR5129R2-CR1` text tokens; none is in an R51-114..209 heading, so the group's
Covers line is the 41 above (the planner should cite this derivation, not a grep).

**NEXT/NEXT_NONE question hazard:** the v6.0 labels contain "run" and "authorization"; `no_action_problems`
sweeps options for `RUN_ACTION_WORDS`. v6.1 handled a similar case with a pinned exception
(`QUESTION_ACTION_HITS = {"G_P47": ("dispatch",)}`, `v61_closing_gate.py:1919`). The v6.2 item must quote the
v6.0 labels inside a quote span or carry an explicit pinned exception; its offered options must not themselves
prepare or start a run (CLAUDE.md § Scope; start ruling Q2 "Fixture-only").

## D55-02 design: `--expected {v61,v62}`

Sites at HEAD (equal to the 53-XF-RECORD hazard list): `union_problems` default `:459`;
`measurement_record` `"known_failed_ids": sorted(V61_EXPECTED_FAILED_IDS)` `:597`; `_cmd_union_check`
`union_problems(whole, texts)` `:702`; measure-record `union_problems(whole, texts)` `:787`, refusal `:789`;
prior-record `"the failed ids"` check `:895-899`; parsers `:955-958` (union-check), `:959-971` (measure-record).

Minimal change (keeps every existing pin green):

```python
# main(): one argument on each of the two subparsers
p_uni.add_argument("--expected", choices=("v61", "v62"), default="v61")
p_rec.add_argument("--expected", choices=("v61", "v62"), default="v61")

# _cmd_union_check
if args.expected == "v62":
    problems = union_problems(whole, texts, V62_EXPECTED_FAILED_IDS)
else:
    problems = union_problems(whole, texts)          # keeps the __defaults__ monkeypatch route

# measurement_record(..., phase="40", expected_failed=None)
known = sorted(V61_EXPECTED_FAILED_IDS) if expected_failed is None else sorted(expected_failed)
#   ... "known_failed_ids": known,                   # source still contains sorted(V61_EXPECTED_FAILED_IDS)

# _cmd_measure_record
v62 = args.expected == "v62"
problems = union_problems(whole, texts, V62_EXPECTED_FAILED_IDS) if v62 else union_problems(whole, texts)
wanted = V62_EXPECTED_FAILED_IDS if v62 else V61_EXPECTED_FAILED_IDS   # global read at call time
#   "the failed ids": one["failed_ids"] == sorted(wanted) == old["known_failed_ids"]
#                     and sum(row["failed"] for row in old_rows) == len(wanted),
record = measurement_record(prior + [run], listed, args.measured_on, procedure, under_counted,
                            phase=args.phase, expected_failed=V62_EXPECTED_FAILED_IDS if v62 else None)
```

No new module-level name (and never `V62_FIXED_IDS`, which `test_the_v62_expected_ids_are_the_nine_ruled_under_d53`
asserts absent). No new record key (the prior-record check requires the exact 12-key set, `:836-842`): the record
shows which set applied through `known_failed_ids` itself. `compare` is untouched (KWR-01). Lines <= 100 columns.

**Tests that pin current behaviour and must stay green unchanged** (`tests/test_suite_shard_six_tools.py`):
`test_the_v61_expected_ids_are_the_thirteen_kept_in_order` (:550: `union_problems` default `is` V61; source of
`measurement_record` contains `sorted(V61_EXPECTED_FAILED_IDS)`), `test_the_v61_default_reports_a_fixed_id_that_fails_again`
(:559: patches `union_problems.__defaults__`, runs `union-check` with no flag), `test_measure_record_rechecks_a_prior_record_under_a_reduced_live_list`
(:1343: patches the module global `V61_EXPECTED_FAILED_IDS` and `__defaults__`), `test_the_v62_expected_ids_are_the_nine_ruled_under_d53`
(:1521), `test_the_compare_default_is_the_v61_expected_ids` (:1509), `test_the_measure_record_command_builds_a_canonical_record_from_the_outputs`
(:845, `known_failed_ids == sorted(EXPECTED_FAILED_IDS)`), `test_measure_record_phase_flag_defaults_to_40`
(:893), the prior-record refusal tests (:1175, :1272), the non-UTF-8 tests (:1396, :1446),
`test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen` (:1585) and its load-bearing leg
(:1607); plus `tests/test_suite_shard_completeness.py` removed-tests check (:722-732: no test may be removed or
renamed in `tests/` or `scripts/`) and `tests/test_suite_shard_partition.py`.

**Tests to add** (names illustrative; all in `tests/test_suite_shard_six_tools.py`, shard-2, AST-floor headroom
710):
1. `test_union_check_under_expected_v62_passes_the_nine_and_v61_reports_the_four` -- plant with #8-#11 passing
   and the nine failing: `--expected v62` -> exit 0 `PROBLEMS 0`; no flag -> exit 1, `absent [<four>]`.
2. `test_measure_record_under_expected_v62_records_the_nine_and_rechecks_pass_two` -- record's
   `known_failed_ids == sorted(V62)`; pass 2 with `--prior-record` under v62 accepted; a v61 prior under
   `--expected v62` refused ("the failed ids").
3. `test_the_expected_option_defaults_to_v61_and_refuses_other_values` -- `main([... "--expected", "v63"])` raises
   `SystemExit` 2 for both subcommands; default output identical to today's.
Follow the plant pattern of `:1343-1375` (`_record_plant`, `_timed_run`, `_record_argv`). Use the `monkeypatch`
fixture, never `with ... as monkeypatch:` (full-suite-only consumption-record sweep).

R53-01/D55-02 pre-authorize this scripts change and the new tests; no existing assertion changes. The
procedure doc (`SUITE-SHARD-PROCEDURE.md:171`, "the thirteen ids of the tool's EXPECTED_FAILED_IDS") is read by
four tests and is a signed file (`test_suite_shard_signed_list.py:239`); do not edit it -- disclose in the packet
that the governed run used `--expected v62`.

## D55-01: the T-50-98 test

- File/function: `tests/test_run_service_store_gates.py`, `namespace_binding_problems(tree, parents)` (:675-729),
  parents via `_parents(tree)` (:193). `_bindings_of` counts `ast.Global`/`ast.Nonlocal` names as bindings
  (:646-647), so a declaration plus the assignment is 2 in the binding scope.
- Fixtures (verified in memory at HEAD with `$SP/p55/t5098_probe.py`, nothing written):

```python
GLOBAL_STORE_SIDE = 'def g():\n    global namespace\n    namespace = globals()\n    return namespace["x"]\n'
NONLOCAL_STORE_SIDE = (
    "def f():\n    namespace = None\n    def g():\n        nonlocal namespace\n"
    '        namespace = globals()\n        return namespace["x"]\n    return g\n'
)
# results at HEAD:
#   GLOBAL_STORE_SIDE   -> ['namespace name bound more than once: namespace']
#   NONLOCAL_STORE_SIDE -> ['namespace name bound more than once: namespace']
#   module-level "global namespace\nnamespace = globals()\n..." -> same message
#   control without the declaration -> []
#   NAMESPACE_BINDING_RULE_ARMED = False (in memory) -> []
```

- Existing `c1_global` / `c1_nonlocal` plants (:1949-1979) are the **load** side (declaration in an inner scope,
  call at outer scope); none covers the store side, which is T-50-98's shape.
- One new `def test_...` with the control and an in-memory disarm leg inline (monkeypatch the module flag via the
  fixture). Do not add rows to existing plant tables (digest/count pins, Q7).
- Shard: `tests/test_run_service_store_gates.py` is in **shard-6**; recorded 1735, AST floor 1732, **headroom 3**
  -> 2 after one function. A separate `_is_load_bearing` companion would leave 1; two more functions would
  exhaust it. D55-01 authorizes "One committed test case": one function.

## New `tests/v62_*` modules vs the shard manifest

- Phase 51 precedent: `a83ffb5c62` (51-02) and `eeb8e88b7e` (51-05) added `tests/test_v61_closing_gate.py` (shard-6)
  and `tests/test_v61_closing_packet.py` (shard-3) to `tests/suite_shards.json` **by hand at the sorted
  position**, with an estimate row in `tests/suite_estimates.json` (`{"path", "seconds", "summary_line"}` from the
  file's own single-file run), in the same commit as the file. No `--write-manifest`. Support modules
  (`tests/v61_*.py`, not `test_*`) are not listed.
- Rule (`SUITE-SHARD-PROCEDURE.md:98-109`, D5 "Next lightest"): lowest recorded seconds among shards whose
  recorded count stays >= AST floor.
- Measured now (`$SP/p55/floor_probe.py`):

| Shard | Recorded collected | AST floor | Headroom | Recorded seconds |
|---|---|---|---|---|
| shard-1 | 46 | 19 | 27 | 2992.53 |
| shard-2 | 1493 | 783 | 710 | 3296.49 |
| shard-3 | 1151 | 792 | 359 | 3074.73 |
| shard-4 | 1497 | 897 | 600 | 3586.83 |
| shard-5 | 1305 | 806 | 499 | 3241.42 |
| shard-6 | 1735 | 1732 | **3** | 2923.06 (lightest) |

  Sum 7227 = `unsharded_collected` (Phase 45 figures; never re-recorded since). After D55-01 shard-6 has 2;
  shard-1 takes a file of <= 27 test functions; otherwise shard-3. Each v6.1 test file has 38/41 functions, so
  both v6.2 test files go to **shard-3** (359 -> about 280). Place them in sorted position inside shard-3's list
  (the partition test checks each shard list is sorted).
- Partition tests that a new file must satisfy: `test_every_test_file_is_assigned_to_exactly_one_shard` (disk
  discovery of `tests/**/test_*.py`; every on-disk file listed exactly once -- the 13 untracked Wave 2D test files
  are already listed, e.g. `tests/test_evaluator_registry.py` in SUITE-MEASURE-PHASE-51), sorted lists,
  `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`, `test_every_measured_shard_is_under_the_sixty_minute_ceiling`
  (judged on recorded seconds, unchanged), and the estimates-file test in six_tools (:263).
- Ruled-stop risk: adding rows for new files is precedent (not an existing-row edit). Re-recording counts with
  `measure-record --write-manifest` would edit existing rows -> not named by any v6.2 ruling -> developer stop.
  CONTEXT's code_context sentence ("trips partition/floor tests unless the manifest is re-recorded") is not true for
  shard-3: the floor fits without a re-record.

## Governed run at F

**Procedure** (`SUITE-SHARD-PROCEDURE.md`; Phase 51's 51-09/51-10 plans are the worked example):
1. Preconditions before every collection/shard: `ps -W | grep -i venv | grep -ic "pytho[n]"` -> 0; porcelain
   count == N0 (measured now: 268 short / 292 with `-uall`; Phase 51 recorded 292 `-uall`); `git diff --quiet --
   pyproject.toml src schemas contracts .gitignore` -> 0; no conftest/`tests/__init__.py`; `.pytest-temp` holds no
   dangling link. HEAD == F.
2. Pre-register before F: the whole-tree collected count (collect-only at the last pre-F commit) and the run
   order (shard-1..shard-6).
3. Whole collect: `./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock >
   "$SP/pass-1/collect-whole.txt" 2>&1`; six per-shard collects; `collect-check` PROBLEMS 0.
4. Each shard alone, background, 7200000 ms timeout:
   `./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$SP/pass-1/shard-N.xml"
   -p tests.aa4_suite_netblock <FILES> > "$SP/pass-1/shard-N.txt" 2>&1`. No `-k/-m/--lf/-x/--deselect/--basetemp`.
   Judge only the final summary line in the file. No repo write/commit between first launch and last shard.
   After each shard: `Get-WinEvent` Kernel-Power 506/507 since that shard's start (D55-04).
5. `union-check --expected v62 --whole ... --run x6`. PROBLEMS 0 -> step 6; otherwise write
   `55-SUITE-MISMATCH.md` from saved outputs (union-check + six `summarize`), no re-run, reported at the gate (D55-03).
6. Records commit after F: `git show F:tests/suite_shards.json > "$SP/manifest-pass-1.json"`, then
   `measure-record --expected v62 --manifest "$SP/manifest-pass-1.json" --whole ... --run x6 --run-commit <F>
   --run-order "shard-1,...,shard-6" --measured-on <date> --pass-number 1 --phase 55 --write-record
   .planning/suite-runtime/SUITE-MEASURE-PHASE-55.json` -- **no `--write-manifest`**. A shard >= 3600 s prints
   `CEILING` and exits 1 with the record written: reported as measured (SC4), and the re-sharding rule (pass 2) is a
   developer question, not automatic, in this phase (planner: say so).

**Phase 51 measured pass (`SUITE-MEASURE-PHASE-51.json`, F efbbf7884c, 2026-11-15)**: collected 8929;
shard-1 57 / 271.98 s; shard-2 1527 / 739.67 s (2 failed); shard-3 1192 / 1358.29 s (6 failed); shard-4 1497 /
1336.76 s (2); shard-5 1305 / 1061.29 s (1); shard-6 3351 / 2088.71 s (2 failed, 1 skipped); total about 1.9 h.
Since then shard-3 grew: Phase 53 run 3 took 2000.29 s (4 failed, 1188 passed) because #10/#11 now run their full
builds (`560.42s` and `273.85s` calls). Expect roughly 2.2-2.5 h at F plus standby risk. Phase 51's pass-1 shard-1
took 10815 s under Modern Standby; the machine logged 21 Kernel-Power 506/507 events in the 24 h before this
research.

**Expected failed set at F = `V62_EXPECTED_FAILED_IDS` (nine), by shard** (manifest lookup at HEAD):

| V61 # | Id | Shard |
|---|---|---|
| 1 | `test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | shard-3 |
| 2 | `test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | shard-6 |
| 3 | `test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | shard-6 |
| 4-6 | `test_demo1a_readonly_proof.py::` three reflog/layers/identity tests | shard-3 |
| 7 | `test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | shard-5 |
| 12, 13 | `test_demo0_summary.py::` two provenance tests | shard-2 |

Per shard: shard-1 0, shard-2 2, shard-3 4, shard-4 0, shard-5 1, shard-6 2. Fixed (must pass): #8, #9 (shard-4),
#10, #11 (shard-3). #12/#13 fail only while EMS HEAD differs from the committed summary's `ems_commit`; #11 failed
in Phase 53 run 1 because EMS moved mid-run (`ems_commit` in the diff). Ask the developer to keep the EMS tree
still during shard-3; an EMS before/after record (v6.1 D51-05 pattern) is optional and not in CONTEXT -- see Open
Questions.

**Measurement record format** (`measurement_record`, `:552-603`): keys `record_kind` "suite-shard-measurement",
`schema_version` 1, `phase`, `measured_on`, `procedure`, `ceiling_seconds` 3600, `known_failed_ids`,
`under_counted_files`, `runs` [{`pass`, `run_commit`, `run_order`, `collect_only` {source, collected,
output_sha256}, `shards` [{name, files, collected, passed, failed, skipped, seconds, summary_line,
output_sha256}], `failed_ids`, `collected_total`, `shards_at_or_over_ceiling`}], `measured_pass`,
`unsharded_collected`, `statements`. The v6.2 packet's suite FIG lines copy-adapt `_measured_figs` with phase
"55", the Phase 55 record path and a `measure_command` that includes `--expected v62`.

**D55-04 keep-awake helper.** PowerShell, not Python (a Python process with `pytest` in its command line would
make the guard deny every launch; any venv Python would break the `ps -W | grep -i venv` precondition). Written
with the Write tool to the session scratchpad, run with the Bash tool's `run_in_background`, cwd outside the repo:

```powershell
# $SP\keepawake.ps1 -- touches no file; holds ES_CONTINUOUS|ES_SYSTEM_REQUIRED until stopped or the deadline
param([double]$Hours = 6)
$sig = '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint esFlags);'
$k = Add-Type -MemberDefinition $sig -Name KeepAwake -Namespace P55 -PassThru
$deadline = (Get-Date).AddHours($Hours)
"PID $PID start $(Get-Date -Format s) deadline $($deadline.ToString('s'))"
while ((Get-Date) -lt $deadline) { [void]$k::SetThreadExecutionState([uint32]2147483649); Start-Sleep -Seconds 60 }
[void]$k::SetThreadExecutionState([uint32]2147483648)   # ES_CONTINUOUS alone: clear
```

Start: `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "<SP>\keepawake.ps1" -Hours 6` (background);
record its PID line. Stop after shard 6: `powershell.exe -NoProfile -Command "Stop-Process -Id <PID>"`; the
thread state ends with the process. 0x80000001 = 2147483649 (`ES_CONTINUOUS` 0x80000000 | `ES_SYSTEM_REQUIRED`
0x1) [CITED: learn.microsoft.com SetThreadExecutionState]. Microsoft documents that it "cannot be used to prevent
the user from putting the computer to sleep" (lid, power button) -- matching D55-04. Repo-untouched proof: porcelain
count and `git diff` sha256 equal before and after (the Phase 53 run-3 pattern). Whether it also holds off
Modern Standby's idle entry on this machine is [ASSUMED]; the per-shard 506/507 read is the check.

## The gate

**Record format** (v6.1, `51-CHECKPOINT-CLOSING-GATE.md`): title; header paragraphs (what it is; written by an
agent, holds no ruling; only the orchestrator writes ruling fields verbatim from its own AskUserQuestion; committed
alone; a partial ruling closes only the ids its answered questions name; never auto-approvable; where the material
lives). Per item: `## <ID> — <title>`, `**Presented in:** <packet> § <ID>`, `**Covers ids:** ...`, `**Question as
asked:** ...`, `**Options offered, in order:** \`a\`; \`b\`; \`Not ruling now\``, `### Developer Ruling`, then
either `NOT YET RULED` or the three lines `**Option selected (verbatim):** "..."`, `**Free-text notes
(verbatim):** none|"..."` (BACKSLASH_ESCAPED_V1), `**Provenance:** Asked by the orchestrator's own AskUserQuestion
in the main session on YYYY-MM-DD; not relayed through any subagent.` v6.1 labels: items `Accept the outcome as
recorded` / `Fix in a later milestone` / `Not ruling now`; picks `Ratify` / `Reopen` / `Not ruling now`.

**Gate test behaviour (v6.1):** `gate_problems(text)` = `record_problems` + `<item>: not asked` / `asked, not
answered` + `provenance not relayed` + rehearsal-tag problem; non-empty on the skeleton and any partial record;
`[]` only when every item has a relayed answer; `Not ruling now` answers give `[]` but close nothing
(`closed_ids`). `checkpoint_state` is NOT_PERFORMED until a ruling exists. Rehearsal forms: all-accept,
all-decline, all-not-ruling, partial (first two calls), other-free-text; applied through `apply_answers` call by
call with `SYNTHETIC_PROVENANCE_DATE`, read with `rehearsal=True`. The v6.2 copy needs its own ruling window start
(`PHASE_OPENING_DATE`, e.g. 2026-11-18) and its own item tables; header length <= 12 characters per AskUserQuestion
(v6.0 pin); 2-4 options per question.

**CLAUDE.md check:** `1e84ed5e898910dccc3bcb19511db861d0011ad7` exists (commit); `git rev-parse
1e84ed5e89:CLAUDE.md` = `HEAD:CLAUDE.md` = `9626182ab33e670505f1718323b568e2c736b043`; `git diff --quiet 1e84ed5e89
HEAD -- CLAUDE.md` -> EXIT=0; working tree `git diff --quiet -- CLAUDE.md` -> 1 (the developer's uncommitted swap,
memory "Pending CLAUDE.md checkpoint-entry removal"). Committed blob: 9477 bytes, sha256 `615e609a...` = the
`claude_md_problems` pins. Never read `REPO_ROOT / "CLAUDE.md"`.

**SC1 wording vs history (surprise):** `git diff 8e8c6c0773 HEAD -- tests/v61_closing_packet.py` (and from
`13529b2646` = tag v6.1) changes **two** comment lines, `:690` (KWR-04, Q12) and `:725` (R53-03 "Fix it too,
line-neutral (Recommended)"), both in `a25cadc197`; line count 2309 unchanged. SC1 says "only by the KWR-04 comment
line". The SC1 test should assert exactly those two lines and cite R53-03, and the packet should disclose the
wording gap. The v6.2 opening commit is not named anywhere; `8e8c6c0773` (first v6.2 commit) and `13529b2646`
(v6.1 close) give the identical diff -- pick one and record it.

## Common Pitfalls

### Pitfall 1: a v6.2 on-disk gate test that fails before the ruling
**What goes wrong:** the governed suite at F collects it; failed set becomes ten. **Avoid:** Pattern 4.
**Warning sign:** any test reading the real checkpoint path asserting `gate_problems(...) == []`.

### Pitfall 2: gate tests green only on the skeleton
Phase 39: 19 of 40 failed once answered (memory). Every on-disk-shape test must pass over every rehearsed
answered form in memory before the gate is asked; planted cases start from an in-memory skeleton.

### Pitfall 3: CRLF sources
`ROADMAP.md` is CRLF (2613 CR / 2611 lines). v6.1 `_decoded` refuses CR. Git Bash `grep -c $'\r'` misreports CR
counts (it printed line counts for LF files here); measure in Python on `git show` bytes.

### Pitfall 4: `git show` text decoding
`subprocess.run(..., text=True)` decodes cp1252 on this machine; read bytes and decode UTF-8 (or `PYTHONUTF8=1`).
Records hold em dashes (`—` in gate headings) and `✅`.

### Pitfall 5: pinned/forbidden paths
`.gitignore` is a pinned population path (DEMO-1A reconciliation; full-suite-only failure). `tests/suite_shards.json`
and `tests/suite_estimates.json` must be listed in the plan's permitted paths; only new rows. Never `pyproject.toml`,
conftest, `tests/__init__.py`.

### Pitfall 6: full-suite-only failures
Consumption-record sweep refuses `with ... as monkeypatch:`; line-length regression gate
(`tests/test_lint_line_length_regression.py`) pins the E501 single-token carve-out set -- run it after ruff on each
edited file, join gate and commit with `&&`; DEMO-0 provenance reads live EMS; in-repo basetemp leftovers break
whole-repo walkers.

### Pitfall 7: concurrent pytest / basetemp collisions
Another session's EMS pytest held the guard twice during this research (system Python312 processes with `pytest`
in the command line). The fixed `--basetemp=.pytest-temp` collides across sessions. Wait for 0 processes; never
pass `--basetemp`.

### Pitfall 8: mutation harness and the disarm rules
Shard-4 holds `test_the_mutation_harness_is_not_vacuous_and_restores_every_module` (#9, now expected to pass). A
shard killed mid-run may leave a mutant: compare sha256 of the tracked modules it edits against HEAD before any
further run (procedure :158). Disarm legs must be in-memory (`test_<rule>_is_load_bearing` style).

### Pitfall 9: timeout headroom (#11) and EMS movement
D55-03: a timeout or EMS-driven failure is reported as measured. Do not raise the timeout, do not re-run to match.

### Pitfall 10: tracking helpers
Memory: `phase.complete`, `roadmap.update-plan-progress`, `requirements.mark-complete`, state SDK helpers misbehave;
`gsd commit` with empty `--files` stages all of `.planning/`. Track by hand; always explicit paths.

## Code Examples

### KCARRY scan (shape)
```python
# Source: this research's measurement script; reads committed blobs only
_CARRY_RE = re.compile(r"^\*\*Carried to the packet:\*\* (.+)$")
_HEADING_RE = re.compile(r"^## (\S+) --")

def carried_ids(texts: dict[str, str]) -> list[tuple[str, str, int]]:
    out = []
    for path, text in sorted(texts.items()):
        heading = None
        for number, line in enumerate(text.split("\n"), 1):
            if (m := _HEADING_RE.match(line)):
                heading = m.group(1)
            if (m := _CARRY_RE.match(line)):
                value = m.group(1).strip()
                ids = [heading] if value == "yes" else [v.strip() for v in value.split(",")]
                out += [(ident, path, number) for ident in ids]
    return out
```
(Raise if `yes` has no heading or an id is empty -- fail closed.)

### Seal-code figure by AST at a commit
```python
tree = ast.parse(blob_at(REPO_ROOT, commit, "src/hayes_verify/run_service_terminal.py").decode("utf-8"))
codes = next(n.value for n in tree.body if isinstance(n, ast.AnnAssign)
             and getattr(n.target, "id", "") == "SEAL_FINDING_CODES")
assert len(codes.elts) == 14   # measured at 0ca2a1c070
```

## State of the Art

| Old | Current | When | Impact |
|-----|---------|------|--------|
| v6.0 packet: 13 seal codes / 7 exits | 14 seal codes / 8 exits incl. 36 | Phases 48, 49 | FIG lines derived from code, not copied from v6.0 `EXIT_NAMES` |
| union-check/measure-record hard-wired to V61 (13) | `--expected v62` (9) | this phase (D55-02) | V61 default kept for v6.1 records |
| v6.1 gate ITEM_IDS fixed | v6.2 needs own tables; copy-adapt | this phase | `COPY_ADAPTED` table with reasons |

## Assumptions Log

| # | Claim | Section | Risk if wrong |
|---|-------|---------|---------------|
| A1 | Keep-awake via `ES_SYSTEM_REQUIRED` holds off idle Modern Standby on this machine | Governed run | a shard stalls; still reported via 506/507 reads (D55-04) |
| A2 | Suite at F takes about 2.2-2.5 h | Governed run | scheduling only |
| A3 | NEXT/NEXT_NONE is one question (D55-05 reading) | Gate count | count 29 / 8 calls instead of 28 / 7 |
| A4 | W52-01 and R52-03 are two questions | Gate count | 27 instead of 28 |
| A5 | Each v6.2 test file has more than 27 test functions (so shard-3, not shard-1) | Manifest | re-place by D5 with the measured floor |
| A6 | PowerShell `Add-Type` runs under `-ExecutionPolicy Bypass` on this machine (not tried this session) | Keep-awake | helper fails to start; ask the developer, change no power setting |

## Open Questions (RESOLVED -- D55-06, R55-01, R55-02, R55-03)

1. **EMS bracket around the governed run.** v6.1 had EMS records 1/2 (D51-05); CONTEXT does not ask for them in
   Phase 55. #12/#13 and #11 depend on EMS. Recommendation: record as an orchestrator pick (R55-xx) either way and
   carry it to the packet; if taken, the developer runs the EMS `!` command (no agent holds anything).
2. **Gate count readings (A3, A4).** Fix in the planning picks and list them with `**Carried to the packet:**`.
3. **R53-01 as a question.** It is a developer ruling carried by its own record's carry line; asking "accept the
   outcome as recorded" does not re-rule it. Recommend asking it like the others (D55-05 "every carried item").
4. **CEILING at F.** If a shard is >= 3600 s, the procedure's automatic re-sharding pass 2 would change
   `tests/suite_shards.json`. Not named by any v6.2 ruling: treat as a developer stop and report as measured.
5. **Opening commit for SC1** (`8e8c6c0773` vs `13529b2646`): identical diff; pick and record.

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| venv Python | all | yes | 3.12.10 | -- |
| git | committed-blob reads | yes | 2.54.0.windows.1 | -- |
| Windows PowerShell | keep-awake, 506/507 | yes | 5.1.26100.9711 | -- |
| Git Bash | Bash tool | intermittent | exit 5 `add_item ... errno 1` at start-up (hit 8 times in this session; nothing ran) | re-run |
| Sibling EMS tree | #12/#13 behaviour | yes (other session active) | moving | report as measured |

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (venv), plugin `-p tests.aa4_suite_netblock` |
| Config | `pyproject.toml` `[tool.pytest.ini_options]` testpaths tests, `--basetemp=.pytest-temp` (never override) |
| Quick run | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>::<test>` |
| Full suite | Phase 55 governed six shards at F only (orchestrator) |

### Phase Requirements -> Test Map
| Req | Behaviour | Type | Command | Exists? |
|-----|-----------|------|---------|---------|
| KGATE-01 | packet == render of committed inputs; every sweep `[]`; agent-prepared opening; v61 gate unchanged, v61 packet only :690/:725 | unit | `pytest -q -p tests.aa4_suite_netblock tests/test_v62_closing_packet.py` (background; v6.1 packet tests took 167 s) | ❌ Wave 0 |
| KGATE-01 (Q11) | FIG seal 14 and exits `0,30,...,36` equal import and AST values at HEAD; source blob ids | unit | same file `-k` not allowed in governed run; targeted node id | ❌ |
| KCARRY-01 | every carried id in packet; positive, negative, disarm legs in memory | unit | `tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet...` | ❌ |
| KROUTE-01 | CR5129* Covers = the 41; T-50-98 its own item; D55-01 fail-closed | unit | `tests/test_v62_closing_gate.py::...`; `tests/test_run_service_store_gates.py::<new test>` | ❌ |
| KGATE-02 | `--expected v62` union/record; v61 default pins green | unit | `tests/test_suite_shard_six_tools.py` (three new + the pinned ones) | partial |
| KGATE-02 | governed run failed ids == nine | record | `union-check --expected v62 ...` PROBLEMS 0, or mismatch record | n/a (run) |
| KGATE-03 | gate_problems fails on skeleton, `[]` on rehearsed forms; partial closes only named; record committed alone; CLAUDE.md pins | unit + record | `tests/test_v62_closing_gate.py`; after R a committed `55-GATE-CHECK.py.txt` | ❌ |

### Sampling Rate
- Per task commit: the task's own new tests + `tests/test_lint_line_length_regression.py` + `tests/test_suite_shard_partition.py`
  (fast) after any manifest edit.
- Per wave: `tests/test_v61_closing_gate.py`, `tests/test_v61_closing_packet.py` (background) to prove v6.1 unaffected;
  `tests/test_suite_shard_completeness.py`.
- Phase gate: the governed six shards at F, then the gate check after R.

### Wave 0 Gaps
- [ ] `tests/v62_closing_gate.py`, `tests/v62_closing_packet.py` (support modules)
- [ ] `tests/test_v62_closing_gate.py`, `tests/test_v62_closing_packet.py` + shard-3 rows + estimate rows
- [ ] D55-02 tests in `tests/test_suite_shard_six_tools.py`; D55-01 test in `tests/test_run_service_store_gates.py`
- [ ] Pre-registration record: whole-tree collected count at the last pre-F commit, run order, N0

## Security Domain

ASVS largely not applicable (no auth, sessions, crypto, network; netblock plugin loaded). V5 (input validation)
applies to argparse `choices` and to record parsing.

| Threat | STRIDE | Mitigation (named check) |
|--------|--------|--------------------------|
| Agent writes or infers a ruling | Spoofing/Repudiation | `gate_problems` provenance leg + `rehearsal_problems`; record committed alone (`committed_ruling_problems`-style test); checkpoint `autonomous: false` |
| Gate auto-approved | Elevation | blocking `checkpoint:human-verify`; on-disk test only accepts skeleton or ruled form |
| Carried id silently dropped | Tampering | KCARRY test with in-memory positive/negative/disarm legs |
| Figure without command / stale figure | Tampering | `fig_problems` + FIG value recomputed by import and AST at HEAD |
| Wrong interpreter analyses sibling worktree (T-1-28) | Tampering | FIG import test asserts `hayes_verify.__file__` under this repo's `src` |
| Expected set swapped / v6.1 records reinterpreted | Tampering | the pinned six_tools tests above + the three new D55-02 tests |
| CLAUDE.md edited | Tampering | `claude_md_problems(OPENING_COMMIT, "HEAD") == []`; `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` exit 0 |
| A question or option prepares a run | Elevation (Scope) | `no_action_problems` over v6.2 options/descriptions with pinned exceptions only for quoted v6.0 labels |
| Destructive git in protected tree (T-1-11) | Tampering | guard hook; porcelain N0 before/after each task |

## Sources

### Primary (HIGH, measured this session at HEAD 0ca2a1c070)
- `tests/v61_closing_packet.py`, `tests/v61_closing_gate.py`, `tests/v6_closing_packet.py:1589-1797`
- `scripts/suite_shard_tools.py:57-118, 244, 459-603, 698-971`; `tests/test_suite_shard_six_tools.py:405-1620`
- `tests/test_run_service_store_gates.py:193, 624-729, 1907-1980, 3832-3866`; `tests/test_suite_shard_partition.py:63-196, 338-348`
- `src/hayes_verify/run_service_terminal.py:199-229`, `src/hayes_verify/run_service_entry.py:194-209, 1829-1853`
- Records: 52/53/54 RULINGS-PLAN, 52-03-SUMMARY, 52/53/54-VERIFICATION, 53-EMS-RECORD, 53-XF-RECORD, 53-SHARD3-MEASURE,
  54-CHECKPOINT-NYQ, 51-RULINGS-EXECUTE, 51-CHECKPOINT-CLOSING-GATE, 46-CHECKPOINT-CLOSING-GATE, 50-13-PLAN/SUMMARY,
  SUITE-SHARD-PROCEDURE.md, SUITE-MEASURE-PHASE-51.json, tests/suite_shards.json, tests/suite_estimates.json
- Scratch probes (not enforcing checks): `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\aebcb55f-1d47-4d35-9d92-7672144cb4d3\scratchpad\p55\` `floor_probe.py`, `fig_probe.py`, `t5098_probe.py`, `cr5129_probe.py`, `bind_probe.py`

### Secondary
- [CITED: https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-setthreadexecutionstate] flag values, ES_CONTINUOUS semantics, "cannot be used to prevent the user from putting the computer to sleep"

## Metadata

**Confidence breakdown:** figures and pins HIGH (measured); import/copy classification HIGH for listed names
(AST-closure heuristic plus `g.*` pass; re-confirm any borderline name by identity test); gate count MEDIUM (A3/A4);
runtime estimate MEDIUM.
**Research date:** 2026-11-18. **Valid until:** the next commit touching `scripts/suite_shard_tools.py`,
`tests/suite_shards.json`, `tests/test_run_service_store_gates.py`, or any 52-55 record carrying a carry line.
