# Phase 46: Closing Gate -- Review Packet & Blocking Ruling - Research

**Researched:** 2026-11-01
**Domain:** governance closing gate (agent-prepared review packet, blocking `checkpoint:human-verify`, verbatim developer record), built on the Phase 38 (GATE-02) code. No product code.
**Confidence:** HIGH on precedents, pins and traps (read from the tree). MEDIUM on the debt list (built from the records; the final cut is a planner/orchestrator call). LOW on two AskUserQuestion tool limits (not verifiable here, see A1, A2).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
Copied from `46-CONTEXT.md` `## Implementation Decisions` (the developer's selections of 2026-11-01 at the orchestrator's own AskUserQuestion; the rationale lines paraphrase the options and are not the developer's words):

- **D46-01 The core item is a multi-select of next steps.** Options: "request a new run authorization in a later milestone"; "take up the Scope amendment in a later milestone"; "open DEMO-5 next"; "fix carried debt first"; "None now -- close v6.0 only". Each selection is recorded verbatim. None of them starts, prepares or appends anything in v6.0.
- **D46-02 A separate acceptance item for the service as built.** Options: "Accept as built"; "Accept with the carried debt stated"; "Do not accept", with free text why; "Not ruling now". A non-acceptance is recorded and spawns no gap plan in v6.0, as D38-15 did.
- **D46-03 Intent only; no run particulars.** The gate does not collect a target, SHA, owner approval or scope. Those belong to the next milestone's opening under CLAUDE.md § Scope. This keeps SGATE-02's "no answer starts a run" true by construction.
- **D46-04 The phase closes honestly, with unruled items carried.** As D27-02, D27-03 and D38-15: once the gate is reached and every answer is recorded verbatim, Phase 46 and v6.0 may close. An item answered "Not ruling now" stays NOT YET RULED and carries forward.
- **D46-05 Only unruled fail-open and measurement-caveat items are asked one by one.** Options for each item: let stand, fix in the next milestone, or "Not ruling now". The researcher builds the exact list from the Phase 40-45 records (review files, rulings, threat rows marked accept, VERIFICATION carried-debt sections). Candidates from Phase 45: CR45-W2 (the package file left beside a FAILED record, T-45-31 and T-45-61) and T-45-62 (a non-GET retained response still verifies). Similar unruled items from Phases 40-44 are added. All other debt is listed in the packet under one overall "debt as listed" question. A ruling covers only what its question named.
- **D46-06 Ruled items are cited, not re-asked.** E.g. R45-07 (CR45R3-W1 carried) and R45-08 (the SHARD-05 dirty-tree disclosure accepted). The packet quotes each such ruling with its commit. The developer may reopen one only with free text on the overall debt question.
- **D46-07 Debt is quoted from its source, with no assessment.** As D38-16: each item is quoted from its source record (review file, ruling or threat row) with its commit and file:line. The agent adds no severity judgement and no recommendation.
- **D46-08 SC3 is checked over committed trees.** `git diff --quiet ba327723bc HEAD -- CLAUDE.md`, where `ba327723bc` is the v6.0 opening commit that recorded start rulings Q1-Q8. The developer's prepared swap is applied in the working tree but uncommitted, and the packet discloses it (9477 -> 8091 bytes; sha256 `615e609a...` -> `0555b210...`; the matching `CLAUDE_PREFIX_*` re-pin in `tests/demo3_run_request_draft.py` is also uncommitted). The developer commits the swap themselves after the v6.0 gate. No agent edits, stages, commits or reverts CLAUDE.md or that re-pin in this phase.
- **D46-09 The packet quotes the committed copy.** CLAUDE.md is quoted from `git show HEAD:CLAUDE.md`, and the packet notes the swap touches only the removed entry, not § Scope or the threat-model rule.
- **D46-10 Every figure cites a record.** Each number sits in a structured line that names its source (record file plus commit, or a command). The SC1 test re-reads each source and fails on any number it cannot trace, or on one that differs. The no-ruling check reuses the existing sweeps (`AUTHORIZING_TERMS`, `AGENT_CONCLUSION_PATTERN`, `PREFERENCE_RE` and the bare-word sweep). Each part of the test has a planted-violation leg that is disarmed and restored in memory.
- **D46-11 The packet shows the service as built:** the `-m` command and its 8 flags; the request, manifest and terminal schemas; the lifecycle states; the refusal, terminal and finding codes with their counts; the retained-replay path; for each success criterion of Phases 41-45, the test names that prove it. All quoted or derived by code.
- **D46-12 Unattended up to the gate.** Stops only at: the blocking checkpoint; any forced change to an existing assertion; any edit to a pinned or certified file; any Critical review finding (gap-closed before close). Before asking the developer anything, the gate tests are rehearsed over in-memory answered records: all accept, all decline, partial, and an Other with free text. Code review and fix rounds finish before the gate's freeze commit.
- **D46-13 No new full suite; Phase 45's SHARD-05 record stands.** Phase 46 adds only packet and gate files and their tests, verified by targeted runs. Every run-service file and every `tests/test_demo0_*.py` stays in the phase gate. The packet cites `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` at `34b8330f96` and states that the gate files postdate it.

### Claude's Discretion
- File names and layout of the packet, the checkpoint record and the gate tests. Follow the Phase 38 precedent (`38-REVIEW-PACKET.md`, `38-CHECKPOINT-RUN-REQUEST-GATE.md`, `tests/demo3_run_request_gate.py`, `tests/demo3_run_request_packet.py`) unless research finds a reason not to.
- The exact wording of each question and option. It must pass the phase's own sweeps before it is pinned (gate-plan trap 1).
- The plan breakdown and its waves. Plans run serially, one pytest process at a time.

### Deferred Ideas (OUT OF SCOPE)
- Committing the developer's CLAUDE.md swap and the `tests/demo3_run_request_draft.py` re-pin. The developer's act, at the next milestone's opening (D46-08).
- Acting on any gate answer: a run authorization request, the Scope amendment, DEMO-5, or debt fixes. Each belongs to a later milestone.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| SGATE-01 | A review packet is prepared for the developer: the service as built, every measured figure with the command that measured it, the forks ruled in each phase, and the debt carried. Labelled agent-prepared, holds no ruling. | Phase 38 packet/renderer pattern (`tests/demo3_run_request_packet.py`: quote blocks, `scannable_text`, `figure_problems`); sweep constants in `tests/demo3_run_request_builder.py:123` and `tests/demo3_design_gate.py:238-253`; derivation-by-code counts (Section "Service as built"); debt list (Section "Debt enumeration"). |
| SGATE-02 | The blocking checkpoint is performed by the developer and its record is committed alone. No answer starts a run, edits CLAUDE.md or changes the transport allowlist. | Phase 38 record grammar and `apply_answers` (`tests/demo3_run_request_gate.py`); K -> R ordering (38-10-PLAN.md); CLAUDE.md and transport pins (Section "SC3 pins"); the multi-select and 5-option surfaces that are new (Section "New surfaces"). |
</phase_requirements>

## Summary

This is the fifth closing gate of the same shape (27, 34, 36, 38, 39 each ran one; 38 is the most recent full-size one). Everything Phase 46 needs already exists as a pattern in Phase 38's two helper modules and its two test files; the plan should **copy the structure into new modules** and **import the sweep constants**, not edit the Phase 38 files (they are pinned by `tests/test_demo3_run_request_hygiene.py`, `tests/test_demo3_debt_closure_allowlist.py` and `tests/test_demo3_debt_*`). The renderer is `apply_answers` (pure, refuses before writing, never overwrites a ruled item); the typed-text encoding is `BACKSLASH_ESCAPED_V1` (`encode_notes`/`decode_notes`) which refuses non-ASCII edge whitespace at record time (CR38R2-C1).

Three things are genuinely new and carry the risk. (1) **No gate recorder has ever handled a multi-select item**: every gate module pins `multiSelect false` and a single `**Option selected (verbatim):**` line. Multi-select answers exist only as prose in ad hoc rulings (`R43-21`, `R45-06`: `**Selected:** "A", "B"`). (2) **D46-01 lists five options, but the Phase 38 tool-limit test pins 2-4 labels per question** (`tests/test_demo3_run_request_gate.py:325`); this needs a developer-visible resolution before the gate text is pinned. (3) **SC2 says the gate test "fails while the checkpoint is unperformed"**; every prior gate passes over the skeleton and reports `NOT_PERFORMED`. A permanently red committed test would break D46-04's honest-close path, so the plan must pin an interpretation (recommended below).

Also new to this gate: SC3 `git diff --quiet ba327723bc HEAD -- CLAUDE.md` is **only true until the developer commits the swap**; the committed test must bind to the recorded freeze commit K, not to a moving HEAD, or the developer's own post-gate commit turns it red. And every new `tests/test_*.py` file needs rows in `tests/suite_shards.json` and `tests/suite_estimates.json` (Phase 45 did this for each new test file).

**Primary recommendation:** Copy Phase 38's gate/packet module pair into two new `tests/` helpers plus two test files; import (do not copy) `PREFERENCE_RE`, `AGENT_CONCLUSION_PATTERN`, `AUTHORIZING_TERMS`/`authorizing_text_problems`, `approval_text_problems`, `BARE_WORD`/`DISCOVERY_TOKENS`, `hygiene_problems`; add NO `src/` module; build the multi-select grammar as an additive, separately tested layer; resolve the 5-option limit and the SC2 reading with the developer before execution begins.

## Architectural Responsibility Map

This phase has no runtime tiers. It is governance tooling in `tests/` plus planning documents.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Review packet text | `.planning/phases/46-*/46-REVIEW-PACKET.md` (rendered by a `tests/` helper) | -- | Phase 38: packet is rendered by code from committed records and compared byte-for-byte by a test. |
| Question/option pins, record grammar, `apply_answers` | `tests/` helper module (not `src/`) | -- | Phase 38 and 39 kept all gate code in `tests/`; a `src/` module would trip the `run_service_*` pins and the module-scope tripwire (Pitfall 7). |
| Figure and no-ruling sweeps | `tests/` test files | -- | D46-10. |
| Ruling record | `.planning/phases/46-*/46-CHECKPOINT-*.md` | -- | Written only by the orchestrator, verbatim, committed alone (R). |
| SC3 pins (CLAUDE.md, transport) | `tests/` (git subprocess + sha256 + existing pin tests) | -- | Existing transport pins live in two test files; reuse by citation. |
| Developer's answers | Orchestrator main session (AskUserQuestion) | -- | CLAUDE.md § Human checkpoints; never an agent or subagent. |

## Standard Stack

No external packages. No install step. Everything is the existing repository tooling.

### Core
| Library / module | Version | Purpose | Why standard |
|---|---|---|---|
| Python (venv) | 3.12 (`.venv`, `pyc` files are cpython-312) [VERIFIED: tests/__pycache__ names] | tests and helpers | CLAUDE.md: always `./.venv/Scripts/python.exe`. |
| pytest | 8.4.2 [VERIFIED: tests/__pycache__ `pytest-8.4.2.pyc`] | test runner, with `-p tests.aa4_suite_netblock` | The repository's command; `config.json` `test_command` shows it. |
| stdlib only (`re`, `json`, `hashlib`, `subprocess` for `git`, `pathlib`, `ast`) | -- | helpers | The Phase 38 builders' import closures are allowlisted to stdlib + `jsonschema`/`referencing`/`yaml` (`tests/test_demo3_debt_closure_allowlist.py`). A Phase 46 helper must stay inside the same posture: no network-capable import (`socket`, `ssl`, `http`, `urllib*`, `requests`, ...); `subprocess` is already used by tests for `git`, but note `tests/test_demo2_layer_confinement.py` sweeps `src/` (not `tests/`) for it. |

### Reused from the tree (import, do not copy)
| Name | Where | Use |
|---|---|---|
| `PREFERENCE_RE`, `AGENT_CONCLUSION_PATTERN` | `tests/demo3_design_gate.py:238-253` (re-exported by `tests/demo3_run_request_gate.py:226-227`) | the no-agent-conclusion/no-preference sweeps |
| `AUTHORIZING_TERMS` (11 terms), `authorizing_text_problems`, `APPROVAL_RE`, `approval_text_problems` | `tests/demo3_run_request_builder.py:123-135, 656-675` | the no-authorization sweep and the v4.1-approval-sentence sweep |
| `BARE_WORD`, `DISCOVERY_TOKENS` | `tests/test_demo2_layer_confinement.py:55-62` | the bare-word "supported" sweep and the Phase 15 tokens |
| `hygiene_problems`, `SYNTHETIC_PREFIX` | `tests/demo3_fixture_run_hygiene.py:12-24` | applied by the Phase 38 packet test to the scannable text |
| `NOT_YET_RULED_SENTINEL`, `RULING_SECTION_HEADING_PATTERN` | `hayes_verify.demo1a_profile_consumption_gate` | record sentinel and ruling heading |
| `encode_notes`/`decode_notes`/`NotesNotRepresentableError` | `tests/demo3_run_request_gate.py:378-425` | typed-answer encoding; **import, so a bug fixed in one place is fixed in both** |

Importing `tests/demo3_run_request_gate.py` is safe: it builds its `QUESTIONS` from the committed request JSON at import (`:347`), nothing network-capable. Do **not** edit it.

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|---|---|---|
| New standalone gate module copying Phase 38's grammar | Extend `demo3_run_request_gate.py` in place | Rejected: that module is pinned by hygiene, closure-allowlist and `QUESTIONS_DIGEST` tests; editing it is a "pinned file" stop (D46-12). |
| Phase 39 style (`record_answer` + follow-up block, in a test file) | Phase 38 style (`apply_answers`, module) | Phase 39's recorder lives in `tests/test_demo3_debt_checkpoint.py` (2751 lines, a test module, not importable cleanly) and its grammar is `Accept` / `Not ruling now` / `Other` plus fenced follow-ups. Use it only as the model for an Other-with-follow-up leg. |
| A JSON "ruling record" built from the blob at R (Phase 38 plan 38-11, `docs/demo3/RUN_REQUEST_RULING_RECORD.json`) | none | **Omit.** D46 defers acting on any answer; no consumer exists in v6.0. The trap-3 protection it gave (validate the would-be record against a schema before the gate) is replaced by an in-memory grammar check at record time (see Pitfall 3). |

**Installation:** none. `npm`/`pip` not involved.

## Package Legitimacy Audit

No external packages are installed or recommended by this phase. slopcheck not run (nothing to check).

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| (none) | -- | -- | -- | -- | -- | -- |

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Prior closing gates (the precedent, exact names)

[VERIFIED: file listing and reads, this session]

| Gate | Packet | Checkpoint record | Code / tests |
|---|---|---|---|
| Ph 21 | `21-REVIEW-PACKET.md` | `21-CHECKPOINT-CONTRACTS-REVIEW.md` | -- |
| Ph 23 | `23-REVIEW-PACKET.md` | `23-CHECKPOINT-PROFILE-REVIEW.md` | `tests/test_demo1a_profile_checkpoint_record.py`, `test_demo1a_profile_approval_gate.py` |
| Ph 27 (v4.1 DEMO-1B) | `27-REVIEW-PACKET.md` | `27-CHECKPOINT-DEMO1B-GATE.md` | `tests/test_demo1b_review_gate_record.py` |
| Ph 28 / 29 / 31 / 32 | `28-`, `29-`, `32-ACCEPTANCE-REVIEW-PACKET.md` | `28-CHECKPOINT-W1-GATE.md`, `29-CHECKPOINT-CONTRACTS-GATE.md`, `31-CHECKPOINT-GO-NO-GO-GATE.md`, `32-CHECKPOINT-ACCEPTANCE-GATE.md` | `test_demo1a_w1_gate_record.py`, `test_demo1b_go_no_go_gate_record.py`, `test_demo1b_acceptance_gate_record.py`, `test_demo1b_acceptance_packet.py` |
| Ph 34 (design) | `34-REVIEW-PACKET.md` | `34-CHECKPOINT-DESIGN-GATE.md` | `tests/demo3_design_gate.py`, `tests/test_demo3_design_gate.py` |
| Ph 36 (criteria) | `36-REVIEW-PACKET.md` | `36-CHECKPOINT-CRITERIA-GATE.md` | `tests/demo3_criteria_gate.py` (1617 lines), `tests/test_demo3_criteria_gate.py` |
| **Ph 38 (GATE-02) -- the template** | `38-REVIEW-PACKET.md` | `38-CHECKPOINT-RUN-REQUEST-GATE.md` | `tests/demo3_run_request_gate.py` (1105 lines), `tests/demo3_run_request_packet.py` (726), `tests/test_demo3_run_request_gate.py` (955), `tests/test_demo3_run_request_packet.py` (523), `tests/test_demo3_run_request_ruling_builder.py`, `_ruling_record.py` |
| Ph 39 (debt) | -- | `39-CHECKPOINT-DEBT-ACCEPTANCE.md` | `tests/test_demo3_debt_checkpoint.py` (2751): `record_answer`, `add_follow_up`, `ANSWER_FORMS`, `BLINDED_RULES`, `LIMB_LEGS` |
| Ph 40 | -- | `40-CHECKPOINT-SHARD-EDITS.md` | not a closing gate |

### Phase 38 gate module: what it fixes (read from source)

- **Items and calls:** `ITEM_IDS` (11), `ASK_CALLS` = 3 calls of (4,4,3), `FREE_TEXT_ITEMS`, `ITEM_HEADERS` (<= 12 chars, asserted at `test_demo3_run_request_gate.py:324`), `ITEM_TITLES`, `OFFERED_OPTIONS` (last label always `NOT_RULING_NOW = "Not ruling now"`), `LABEL_TO_VALUE`, `OPTION_DESCRIPTIONS`, `QUESTIONS` (built from committed data at import), `TAIL_FREE`/`TAIL_REQUEST` suffixes ("No option carries a preference. ...").
- **Ruled values:** `FREE_TEXT_RECORDED`, `NOT_RULED`; `selection_kind` returns one of seven kinds: `NOT_ASKED`, `ASKED_UNANSWERED`, `OFFERED_OPTION`, `NOT_RULING_NOW`, `OTHER_FREE_TEXT`, `OTHER_NOT_RULED`, `OTHER_NOT_REPRESENTABLE`. Typed text is never mapped onto an option.
- **Record grammar (per item):** heading `## {ITEM} {EM_DASH} {title}` (whole-line match); `**Presented in:** 38-REVIEW-PACKET.md {SECTION} {ITEM}`; `**Question as asked:** ...`; `**Options offered, in order:** \`A\`; \`B\``; `### Developer Ruling`; then either `NOT_YET_RULED_SENTINEL` or exactly three lines: `**Option selected (verbatim):** "<label>"`, `**Free-text notes (verbatim):** "<escaped>"|none|NOT REPRESENTABLE`, `**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on <YYYY-MM-DD>; not relayed through any subagent.`
- **States:** `checkpoint_state` -> `MALFORMED` | `NOT_PERFORMED` (every ruling body equals the sentinel) | `PERFORMED`. `record_problems(text)` holds over the skeleton **and** over any ruled form (only unruled items must equal their skeleton block).
- **Renderer:** `apply_answers(text, answers, *, asked_on, not_representable=frozenset())`: pure; validates date, refuses unknown item, duplicate/missing heading, already-ruled item, label neither offered nor Other, text beside an offered label, Other without text; routes through `encode_notes` (refuses empty, control chars, U+007F/0085/2028/2029, and **non-ASCII edge whitespace**); returns new text; the orchestrator then requires `record_problems(new) == []` and writes with `write_lf` (LF-only bytes).
- **Skeleton:** `render_checkpoint_skeleton()`; `write_skeleton` refuses to overwrite a file that holds a ruling (`RulingPresentError`).
- **Sweeps on pinned text:** `test_questions_are_pinned_neutral_and_within_tool_limits` (`test_demo3_run_request_gate.py:307`) asserts per item: header <= 12; 2 <= labels <= 4; last label "Not ruling now"; unique labels; descriptions cover labels; no "(Recommended)"; `PREFERENCE_RE` and `AGENT_CONCLUSION_PATTERN` do not match any question/label/description; `builder.authorizing_text_problems(text) == []`; a planted old sentence ("approval is given") proves the sweep fires; a sha256 digest of all pinned text (`QUESTIONS_DIGEST`). `LABEL_PROMISE_WORDS = ("other","type","edit","specify","enter","write","adopt with edits")` bars labels that promise typed text.
- **Load-bearing tests:** `monkeypatch.setattr(sys.modules[__name__], "<CONST>", ...)` disarm legs, then `monkeypatch.undo()`.

### Phase 38 packet module: what it fixes

- Quotes are fenced by marker lines (`QUOTE_BEGIN_RE`, `QUOTE_END_RE`) and sliced from committed sources by start/end markers that must each occur exactly once (`slice_quote`, `QuoteMarkerError`; CR in a source is refused). `scannable_text` removes quote-block bodies (keeps markers) = "agent-authored text"; every wording sweep reads only that.
- Packet opens with a pinned sentence (`PACKET_OPENING = "Prepared by an agent. It rules on nothing."`) plus builder statements (`NO_RUN_STATEMENT`, `GATE_SCOPE_STATEMENT`, ...); the test requires them in the head before the first `\n## `.
- Figures: the renderer reads them from committed records; `figure_problems(packet_text, repository_root)` re-reads the sources with `json.loads` (not by calling the renderer) and requires each exact line `- name: value`, each count-pair row, each sha256 line. Test `test_the_packet_carries_the_phase_37_figures_unchanged` plants a drift per field and requires `figure_problems` to name it.
- Whole-packet equality: `test_review_packet_is_the_renderers_output` compares committed bytes with `render_review_packet(...)`.
- Wording sweep test: `test_the_packet_passes_the_wording_sweeps` writes the scannable text to `tmp_path`, runs `hygiene.hygiene_problems`, `BARE_WORD`, `DISCOVERY_TOKENS`, `SYNTHETIC_PREFIX`, and plants four needles.

### How each prior gate ordered the work (Phase 38 plan 38-10, the controlling text)

1. Plans 1..N-1 executed; **every review and fix round finished; every SUMMARY and hand tracking write for them committed**. "Nothing is deferred until after R."
2. **K** = HEAD when the gate plan's Task 1 starts. **PS** (reviewed pathspec) = `src tests docs/demo3 <packet>` plus the record up to the first answer.
3. Task 1 (auto): ledger-only commit (an observation log); records preconditions (`git diff --quiet -- PS`, tracking last-touch vs K, targeted pytest summary line, no ruling record exists). Only commit allowed between K and R.
4. Task 2 (`checkpoint:human-verify gate="blocking"`, plan `autonomous: false`): an executor reaching it **only returns `## CHECKPOINT REACHED`**; the orchestrator prints the pinned questions from code, tells the developer the structure, asks call by call, and after each call writes answers by code (answers JSON in scratchpad via Write tool -> script calls `g.apply_answers` -> requires `record_problems == []` -> `write_lf` -> prints `decoded_notes` for compare).
5. **K-to-R proof immediately before R:** `git log --format= --name-only "$K..HEAD" | sort -u` prints exactly the ledger path; `git rev-list --count "$K..$T"` prints 0 (T = last commit touching STATE/ROADMAP/REQUIREMENTS); `git diff --quiet "$K" HEAD -- <PS minus record>` exits 0.
6. **Commit R alone** (`git add -- <record>` with explicit path; `git show --name-status --format= HEAD` lists exactly one file).
7. **Only then** tracking by hand and the gate plan's SUMMARY; verify run after R (38-10 ran verify before R and got `1 failed`; passed after R).
8. If the developer declines to be asked: no R; the record stays skeleton = "not performed"; SUMMARY says `NOT PERFORMED`.

Phase 39's addition (rehearsal): the code-fixer ran the record tests over an answered in-memory form and got 19 failed of 40; fixed at `550500a924` by starting every planted case from an in-memory unruled form (never from the on-disk record).

## Architecture Patterns

### System Architecture Diagram

```
 committed records                         code (tests/ helpers, stdlib only)                 outputs
 ---------------------------------        -----------------------------------------        ---------------------------
 .planning/phases/40-45/*  ----+
   VERIFICATION, REVIEW*, RULING*          packet_helper
   SECURITY, CONTEXT                  +--> slice_quote()  (marker exactly-once)  --+
 SUITE-MEASURE-PHASE-45.json @34b8330f96   derive counts by IMPORT of src consts   |--> render_review_packet() --> 46-REVIEW-PACKET.md
 git show HEAD:CLAUDE.md (quote)       |   FIG lines: value | source | commit/cmd   |       (LF, agent-prepared, no ruling)
 src/hayes_verify/run_service_* consts +                                          --+
                                                                                          |
 test_packet: re-read each source, recompute each FIG, compare; scannable_text -> sweeps  |
   (AUTHORIZING_TERMS, AGENT_CONCLUSION, PREFERENCE_RE, BARE_WORD)  + planted legs        v
                                                                                   developer reads packet
 gate_helper                                                                              |
  ITEMS / QUESTIONS / OPTIONS (pinned, swept)                                             v
  render_skeleton() --> 46-CHECKPOINT-*.md (all NOT YET ASKED / RULED) --committed at K
                                   |                                                       
   orchestrator AskUserQuestion (main session only, N calls) -- answers --> answers.json (scratchpad)
                                   |                                                       
   apply_answers()  [multi-select layer = NEW]  -> record_problems()==[] (in memory, rehearsed first)
                                   |                                                       
                          write_lf --> K-to-R proof --> commit R alone --> verify --> hand tracking
```

### Recommended Project Structure (names avoid every pinned glob)
```
.planning/phases/46-closing-gate-review-packet-blocking-ruling/
  46-REVIEW-PACKET.md                     # rendered by code; "Prepared by an agent. It rules on nothing."
  46-CHECKPOINT-CLOSING-GATE.md           # skeleton at K; ruled form committed alone as R
  46-RED-OBSERVATIONS.md                  # ledger (observation log; allowed between K and R)
tests/
  v6_closing_gate.py                      # items, pinned text, grammar, apply_answers (+ multi-select layer)
  v6_closing_packet.py                    # quote table, FIG renderer, figure_problems, sweeps
  test_v6_closing_gate.py                 # SC2 + SC3 + rehearsal + load-bearing legs
  test_v6_closing_packet.py               # SC1
tests/suite_shards.json, tests/suite_estimates.json   # one row each per new test_*.py (Pitfall 6)
```
Rationale for names: not `demo3_*`/`aa4_*` (Phase 37 discovery globs are matched on `FIXTURE_RUN` and `aa4`+request names, `test_demo3_run_request_hygiene.py:215-235`), no `request` token, not `run_service_*` (the `run_service_*` pins glob `src/` only, but the name invites confusion). Keep every line <= 100 columns (ruff `line-length = 100`, `pyproject.toml:30`; `tests/test_lint_line_length_regression.py` pins the E501 carve-out set, so a long string literal is "ruff-clean" yet red in the full suite).

### Pattern 1: Quote block + scannable text
**What:** Anything quoted from a source (debt, CLAUDE.md, rulings) sits between `**Quote ...**`/`**End of quote ...**` marker lines, sliced by code; wording sweeps read `scannable_text(packet)` only.
**When:** every quotation. CLAUDE.md § Scope contains "Permitted, exactly once" (an `AUTHORIZING_TERMS` entry) and the v4.1 approval sentence; they may appear **only** inside a quote block.
**Source:** `tests/demo3_run_request_packet.py:172-300`.

### Pattern 2: FIG line (new, D46-10)
Recommended structured line, one number per line, all numbers in the packet live on such lines or in a quote block:
```
- FIG <id>: <value> | source: <repo-relative path>@<commit> | locate: <json key path | regex with one group | python expr over module consts> | command: <the command that produced it, if any>
```
The packet test (a) re-reads each `source` at `commit` (`git show <commit>:<path>` through a subprocess, or the working file when the commit is HEAD-reachable and the path is unchanged), (b) recomputes `<value>` with `locate`, (c) fails on mismatch, and (d) runs an **unmeasured-number sweep**: strip quote blocks, FIG lines, headings, fenced command blocks, and identifier tokens (`R\d\d-\d+`, `D\d\d-\d+`, `[A-Z]{1,6}\d*-\d+[a-z]?`, `Phase \d+`, `\b[0-9a-f]{7,40}\b`, ISO dates, `\d+\.\d+` file:line refs inside backticks), and require **no digit remains**. Planted leg: append "The service has 12 modes." to the scannable text and require the sweep to report it. This reduces D46-10's "unmeasured figure" to a mechanical check; the allowlist of stripped identifier shapes must itself be pinned and have a planted leg (a number dressed as an id).
**Counts derivable by code now** (measured this session by importing the src modules, interpreter `./.venv/Scripts/python.exe -I`, `hayes_verify` resolved to this repository):

| Figure | Value | Derivation |
|---|---|---|
| lifecycle states | 9 (`RECEIVED, VALIDATED, AUTHORIZED, CONSUMED, ACQUIRING, EVALUATING, SEALED, BLOCKED, FAILED`) | `len(run_service_lifecycle.STATES)` |
| BLOCKED / FAILED / STOP codes | 6 / 5 / 11 | `len(run_service_terminal.BLOCKED_CODES)`, `FAILED_CODES`, `STOP_CODES` |
| terminal validator / seal finding codes | 6 / 13 | `VALIDATOR_FINDING_CODES`, `SEAL_FINDING_CODES` |
| replay finding codes | 13 | `run_service_entry.REPLAY_FINDING_CODES` |
| applicability-file codes | 3 | `APPLICABILITY_FILE_CODES` |
| request-side refusal codes (total / request / profile / authorization) | 21 / 12 / 3 / 6 | `run_service_request.REFUSAL_CODES`, `REQUEST_REFUSAL_CODES`, `PROFILE_REFUSAL_CODES`, `AUTHORIZATION_REFUSAL_CODES` |
| `-m` command flags | 8 = 5 required path flags (`request, authorization, fixture_dir, store_root, repository_root`: `_PATH_FLAGS`, `run_service_entry.py:240`) + `now` + `hayes_commit` + 1 optional `retained_set` (`_OPTIONAL_PATH_FLAGS`, `:248`) | `parsed` keys read in `main` (`:1894`); **confirm the flag spelling from the argument parser, not from this table** |
| exit codes | 0, 30..35 (`EXIT_RUN_SEALED` 0, BLOCKED 30, FAILED 31, REQUEST_JOURNALED 32, STORE_REFUSED 33, APPLICABILITY_FILE_REFUSED 34, ARGUMENTS_REFUSED 35) | `run_service_entry.py:179-185` |
| schemas | `schemas/run_service_{request,manifest,terminal_record,event,journal_entry,consumption_record,authorization}.schema.json` | `ls schemas` |

Doc-only counts that the memory notes call out (`CR40R8-02` etc.) must be quoted, not re-derived.

### Pattern 3: Record grammar for a multi-select item (NEW; no precedent in any gate module)
Prior ad hoc multi-select rulings are recorded as prose: `**Selections (verbatim):** "GC43-WR-01 window", "GC43-WR-02 sites", ...` (`43-RULINGS-REVIEW.md:121+`, R43-21) and `**Selected:** "A", "B", "C"` (`45-RULINGS-EXECUTE.md:88+`, R45-06). They are not machine-parsed. R43-21 also shows the failure mode: the developer returned **contradictory** selections ("None: accept, verify" together with the others); the orchestrator did not infer and asked again (R43-23).
Recommended additive grammar (keeps Phase 38's single-select lines byte-identical for the other items):
```
**Options selected (verbatim):** "request a new run authorization in a later milestone"; "open DEMO-5 next"
**Free-text notes (verbatim):** none
**Provenance:** ... (same line as Phase 38)
```
Parse as an ordered list of quoted labels separated by `; `; every label must be in `OFFERED_OPTIONS[item]` (an `Other` entry carries its text in the notes line, as in Phase 38); refuse duplicates; ruled value = the sorted tuple of mapped values; a `None now` label together with any other label reads `CONTRADICTORY` and the item is **recorded verbatim and counted NOT_RULED**, never resolved by inference (CLAUDE.md § Human checkpoints: do not infer the remainder). Plan a rehearsal row for each: single, several, all four, none+one (contradictory), Other-with-text, nothing selected.

### Anti-Patterns to Avoid
- **Editing Phase 38 files** to add multi-select or new items (pinned; D46-12 stop).
- **Comparing the record on disk with its blob at HEAD before R** (trap 2).
- **Reading CLAUDE.md from the working tree** in any new test: it holds the uncommitted swap. Use `git show <commit>:CLAUDE.md` (D46-09).
- **Letting a test depend on a moving HEAD for SC3** (Pitfall 5).
- **Using the word "recommend/suggest/prefer" or "(Recommended)" in pinned gate text** (the discussion used "(Recommended)" labels; the gate must not).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| Typed-answer encoding | a new escaper | `encode_notes`/`decode_notes` (`BACKSLASH_ESCAPED_V1`) imported from `demo3_run_request_gate` | CR38R2-C1: non-ASCII edge whitespace was recorded cleanly and failed after the ruling commit; this encoder already refuses it. |
| Authorizing-term, approval-sentence, preference, agent-conclusion, bare-word sweeps | new regexes | the imported constants above | D46-10 says reuse; new regexes drift from the certified set. |
| Quote slicing with exactly-once markers | `str.find` / line numbers | the `slice_quote` shape (copy the 20 lines) | memory: "Plan tasks hardcode line numbers" -- markers survive edits, line numbers do not. |
| Row-level threat audit | whole-text scan | parse the **last** `<threat_model>` block of each plan and **exclude the block itself** | memory: first-match audit printed "rows 0, PROBLEMS 0"; whole-plan scan lets a row satisfy itself. Assert the row count is non-zero. |
| Writing answers into the record | hand-typed escapes / Edit tool | `apply_answers` + `write_lf` via a scratchpad script, answers passed by file | Edit normalises LF in mixed files; shell heredoc/inline typed text is unsafe; memory: 2 of 5 long heredocs failed to parse. |
| Ruling provenance | agent text | the orchestrator's own AskUserQuestion result | CLAUDE.md § Human checkpoints. |

**Key insight:** every defect in the recording path must be found before the developer is asked, because the record may never be edited after R. Everything that can be checked in memory must be checked in memory first.

## Runtime State Inventory

Not a rename/refactor/migration phase -- omitted. (Nothing stores a renamed string. The one runtime-adjacent fact is the uncommitted working tree; see SC3 section.)

## Debt enumeration for D46-05 / D46-06 / D46-07

Method: read the `*-VERIFICATION.md` Disclosures / Carried-debt / Deferred / Open sections of Phases 40-45, the R-numbered rulings files, the SECURITY registers (accept rows), and the review files' headings. Classification: **RULED** = a developer's own AskUserQuestion selection exists (cite, do not ask; D46-06). **UNRULED** = accept row authored by a planner/orchestrator, orchestrator selection under delegation, or "carried, not individually re-adjudicated". "Fail-open / measurement-caveat" is my reading of D46-05's phrase; the final cut is for the planner/orchestrator (A3). Source locations below are for D46-07 quotation (verify the line numbers at quote time; the packet must slice by marker, not by these numbers).

### A. Candidates to ask one by one (UNRULED, fail-open or measurement caveat)

| # | Item | Phase | Why it fits | Source (quote from) |
|---|---|---|---|---|
| 1 | **CR45-W2 / T-45-31 / T-45-61**: `_run_opened` publishes the package before the D45-03 check; an inner document is left on disk beside a FAILED record; run is then permanently `STORE_LOG_NOT_INTACT` and its authorization spent | 45 | CONTEXT names it. R45-06's selected options did **not** include W2 (`45-RULINGS-EXECUTE.md` "Scope": "CR45-W2 and CR45-W6 stay carried"); T-45-31 is a planner `accept` row (`45-04-PLAN.md:277`); `45-08-PLAN.md:521` says T-45-61 "R45-06 carries it" but the ruling selected only W3+W4, W5, W1. | `45-REVIEW.md:235-253`; `45-VERIFICATION.md:62`; `45-04-PLAN.md:277`; `45-08-PLAN.md:521`; `45-RULINGS-EXECUTE.md` § R45-06 Scope |
| 2 | **T-45-62**: a retained response with `method: POST` still verifies | 45 | CONTEXT names it; `45-08-PLAN.md:522` states "not ruled (R45-06's question named status/error only)". | `45-08-PLAN.md:522`; `45-VERIFICATION.md:64`; `45-REVIEW-2.md:52` |
| 3 | **T-43-63 / GC43-IN-06**: a SEALED run's `package.json` replaced with other bytes; the SC1 checker `seal_problems` binds package presence only (replay sees it, the checker does not) | 43 | measurement/verification blind spot, accept row, "Deferred findings, all UNRULED" | `43-08-PLAN.md:467`; `43-REVIEW-GAPCLOSURE.md:243`; `43-VERIFICATION.md` Disclosures |
| 4 | **T-43-64**: `store.publish_package` still accepts a package for an already-terminal run | 43 | accept row, "Not selected in R43-16 (the store is not named)" | `43-08-PLAN.md:468` |
| 5 | **CR43-07**: coded FAILED seals sit inside `except Exception`, so a builder refusal is re-coded `RAISED_UNEXPECTEDLY` and a second failure escapes `main` without an envelope (Info) | 43 | `43-VERIFICATION.md` Anti-patterns: "it also re-codes coded FAILED seals is CR43-07, which is unruled" | `43-REVIEW.md:293`; `43-VERIFICATION.md` Anti-patterns |
| 6 | **T-44-119 / R44-102**: frame and traceback introspection by a spelling outside the listed set is an open-ended class (a gate bypass) | 44 | "ORCHESTRATOR SELECTION under R44-95, not a developer ruling" | `44-SECURITY.md:356, 422`; `44-VERIFICATION.md:409` |
| 7 | **T-44-120 / Z5 / R44-101**: a CRLF-only change on disk to a src file committed LF is invisible to the HEAD-blob test | 44 | measurement blind spot; orchestrator selection | `44-SECURITY.md:357, 423`; `44-VERIFICATION.md:407` |
| 8 | **T-44-118 / PR44-03 / R44-98**: on CPython 3.13+ the crash-matrix enumeration label-set check is skipped (docstring still says "nine") | 44 | measurement caveat; orchestrator selection. The repository interpreter is 3.12, so the skip does not fire here. | `44-SECURITY.md:355, 421`; `44-VERIFICATION.md:404` |
| 9 | **T-44-136 / R44-118**: the RAISED residue is reachable only through a planted fault; no real fault source is exercised | 44 | orchestrator selection (R44-118 is on the R44-95 list) | `44-SECURITY.md:384, 426`; `44-VERIFICATION.md:293-296, 416` |

R44-104 (QR44-01/04 recorded as spellings inside the R44-102/R44-82 classes) is covered by item 6; ask once.
`44-VERIFICATION.md:293-296` is the record's own list of orchestrator (non-developer) selections: R44-96..R44-105, R44-113..R44-115, R44-118, R44-119. Everything on that list not named above is a documentation/record correction (e.g. R44-104) rather than a fail-open.

### B. RULED -- cite with commit, do not ask (D46-06)

| Item | Ruling | Where |
|---|---|---|
| CR45R3-W1 look-alike alias spellings | R45-07 "Carry as disclosed debt (Recommended)" | `45-RULINGS-EXECUTE.md` § R45-07; commit `1fd7dc40a7` |
| SHARD-05 dirty-tree disclosure | R45-08 "Accept with disclosure (Recommended)" | same file; `1fd7dc40a7` |
| Phase 45 corpus is the Phase 30 synthetic one | R45-03 | `45-RULINGS-PLAN.md` § R45-03 (header "D45-06") |
| CR45-C1/C2, W1, W3, W4, W5 fixed | R45-05, R45-06 | `45-RULINGS-EXECUTE.md`; `870ed5d4cd` |
| Four crash-matrix pin additions | R45-04 | same file |
| WR44-03 (FAILED interrupted beside a possibly valid package) | **R44-29 "Defer to tech debt (Recommended)"**: a ruled deferral, "not an acceptance"; "No later v6.0 phase names it" | `44-VERIFICATION.md` Deferred items; `44-SECURITY.md:251, 413` |
| WR44-06 | R44-32 accept with rationale | `44-VERIFICATION.md:332-349` |
| R44-120, R44-82, R44-88, R44-110, R44-121, R44-49 (GR44-03..06) etc. | listed under "Developer rulings" in `44-VERIFICATION.md:330-399` | same |
| WR41-01..04 | ruled; WR41-02 deferred to Phase 44, WR41-04 accepted as EXPIRED | `41-RULINGS-WR.md` (`c78276808f`) |
| 42 SC3(d) tempfile/pathlib/io route class | re-verification Q1/Q2 ("Allowlist, test-only"; "Plan + rule f; accept O-2"), round-6 ruling | `42-RULINGS-VERIFICATION.md` (`92b8338aa8`, `385fcbe3b5`), `42-RULINGS-REVIEW-6.md` (`fb4650e40b`) |
| T-40-69 / CR40R3-01 supersession residual | developer: "Keep, state residual (Recommended)" | `40-VERIFICATION.md` Disclosures |
| D40-02, D1/B1 stated limits; fifth-pass EMS stash ("Launch with EMS as is") | decision-level rulings | `40-VERIFICATION.md` Disclosures |
| R43-30 (T-43-95) | "Accept + pin test (Recommended)" | `43-VERIFICATION.md` Disclosures |

The `(Recommended)` suffix inside **quoted** rulings is original text and stays inside quote blocks (it is swept out of scannable text by design).

### C. "Debt as listed" (one overall question; list, quote nothing new)

All remaining items, listed by id with the source file named, no assessment:
- Phase 45: CR45-I1..I5, CR45R2-I1..I3, CR45R3-I1 (`RecursionError` outside the W3 conversion), CR45R3-I2; CR45R2-W2/W3 (orchestrator selections, fixed); process disclosures in `45-VERIFICATION.md` § "Carried debt" (amended commit `79dcbc58ff` -> `7de4ee0494`, the 45-07 judge waives three Phase 40 binding messages, the 13 known failing ids).
- Phase 44: R44-95 delegated orchestrator selections other than items 6-9; GR44-03..06; IN44-02/03, GC44-02/03; helper limits at `:802-806`; UR44-01..07 Info (R44-121).
- Phase 43: the 16 `accept` rows listed in `43-VERIFICATION.md` Disclosures (T-43-12, 13, 14, 31, 34, 38, 50, 52, 54, 57, 68, 72, 77, 84, 86, 89) and 18 Info findings (CR43-08..11, GC43-IN-05..08, GC43B-IN-01/02, GC43C-IN-01..03, GC43D-IN-01..04).
- Phase 42: R2-IN42-02 (directory at `manifest.json` reads RUN_ABSENT, writes RECORD_EXISTS; fails closed), R5-IN42-01..03.
- Phase 41: IN41-01..07 (IN41-04, IN41-07 are contracts that Phases 42/44 honour).
- Phase 40: CR40-04, 05, 06, 09, 14 and Info; CR40R4-08..17; CR40R5-03, 04, 06..10; CR40R7-02..04; CR40R8-01..04; `eleven` holds 13 (CR40R8-02); the shard-4 headroom (3586.83 s, 13.17 s under the ceiling) is a **Phase 40** figure, superseded by SHARD-05.
- The 13 expected failing ids (`SUITE-MEASURE-PHASE-45.json` `known_failed_ids`; 41/43 reports say 4 of them fail in the affected sweeps).

### D. Disclosures the packet must carry (CONTEXT `<specifics>`)

1. Working-tree CLAUDE.md swap and its re-pin (D46-08). Current tracked-modified set at this session start (from `git status`): `CLAUDE.md`, `examples/pilot_request.json`, three `generated/wave2d/evaluator-expansion/priority2_remaining_*.json`, three `scripts/*Wave2D*/Protect*/build_priority2*`, `tests/demo3_run_request_draft.py`. **Discrepancy to disclose, not resolve:** R45-08's question and `45-07-SUMMARY.md:48` name four dirty files (the draft test and three scripts, porcelain 268). The present tracked-modified set also holds `examples/pilot_request.json` and three `generated/wave2d/...` files (and `CLAUDE.md`). Whether those were already dirty during SHARD-05 is not recorded; quote both lists as written and state only that they differ (A4).
2. Phase 45 corpus is synthetic (R45-03; `45-VERIFICATION.md` "Scope").
3. SHARD-05 dirty-tree condition (R45-08).

## SC3 pins: CLAUDE.md and the transport allowlist

[VERIFIED: commands run this session]
- `git rev-list HEAD | grep -cx ba327723bc...` prints `1`; `git rev-parse ba327723bc` = `ba327723bc234c68ba6e935f6d896cd445424098`, subject "docs: record the developer's v6.0 start rulings Q1-Q8 before any milestone write". HEAD at research time = `66168978af3ed1f3b70b1b28c7849061229f51d1`.
- `git diff --quiet ba327723bc HEAD -- CLAUDE.md` exits **0** (committed trees equal). `git diff --quiet ba327723bc -- CLAUDE.md` (working tree) exits **1**. `git show HEAD:CLAUDE.md` = 9477 bytes, sha256 `615e609ad7988ff8...`; working `CLAUDE.md` = 8091 bytes, sha256 `0555b210993a59cb...`. This matches CONTEXT D46-08.
- Transport allowlist: `src/hayes_verify/demo1b_github_transport.py`, sha256 `47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0` (matches both pins); `git diff --quiet ba327723bc HEAD -- src/hayes_verify/demo1b_github_transport.py` exits 0. **Pins already exist and need not be re-written:**
  - `tests/test_run_service_retained_gates.py:266` `test_the_transport_is_byte_unchanged` (sha256, no CR, equals HEAD blob, `ALLOWED_HTTP_METHODS == {"GET"}`, 4 `RULED_URL_PATTERNS`, 4 `TRANSPORT_REFUSAL_CODES`).
  - `tests/test_demo3_run_request_endpoints.py:158` `test_the_transport_digest_is_bound` (List A binds the same digest and HEAD blob).
  The SGATE-02 clause "a pin on the transport allowlist passes" is therefore satisfied by **citing and running these two**; add a small Phase 46 test only to assert that no recorded answer maps to any allowlist change (see Pitfall 9) and that `git diff --quiet ba327723bc <K> -- <transport path>` holds.
- **CLAUDE.md test must bind to K, not HEAD (Pitfall 5).** After the developer commits the swap (their act, next milestone opening), `git diff --quiet ba327723bc HEAD -- CLAUDE.md` exits 1 forever. Recommended: the committed test reads K from the committed record (the record's header carries "Freeze commit K: <sha>", written at the skeleton commit... K cannot name itself, so write it in the R commit's record header or in the ledger), asserts `git diff --quiet ba327723bc K -- CLAUDE.md`, and asserts `sha256(git show K:CLAUDE.md) == 615e609a...` in full. Before R exists (skeleton), the test uses the sha256 of `git show HEAD:CLAUDE.md` equality with the `ba327723bc` blob instead. Flag K-in-record as a design point for the planner (Open Question 3).
- D46-08 "No agent edits, stages, commits or reverts CLAUDE.md": the guard hook does **not** deny `Edit`/`Write` on `CLAUDE.md` (its `DENY_PATHS` are `.git/logs`, `pyproject.toml`, `ems`, `hayes-aa4-runtime-promotion`). The ban is a plan rule; add a verify command to every plan: `git diff --quiet ba327723bc HEAD -- CLAUDE.md` AND `sha256sum CLAUDE.md` equals `0555b210...` (the working swap untouched) AND `git status --porcelain -- tests/demo3_run_request_draft.py` still ` M`.

## Hook deny list (scripts/claude_hooks/guard.py) -- what the plan must avoid

[VERIFIED: read in full]
Bash/PowerShell commands are denied if (after `scrub()` removes `-m "..."` commit messages and heredoc bodies) they match:
- bare `python`/`python3`/`python.exe` token (also at line end, after quote/paren/`&`) -- **my own `python3 -c` probe was denied this session**; always `./.venv/Scripts/python.exe`.
- bare `pytest` not preceded by `-m `.
- `git (clean|reset|stash|push|merge)\b` -- note `\bmerge\b` also matches `merge-base` (memory: ancestry via `git rev-list HEAD | grep -cx <sha>`).
- `git (checkout|restore) --`.
- `ruff check ... --fix`.
- `--basetemp` (pyproject owns `--basetemp=.pytest-temp`).
- `../ems` or `standars/ems`.
- `(gsd-tools|gsd-sdk|gsd-core|get-shit-done|gsd)` followed anywhere by `state.|roadmap.|requirements.|phase.` or any `phase.complete` -- all tracking helpers (the regex is greedy: even a prose mention in a non-commit-message command trips it).
- `-m pytest` while any python.exe command line contains `pytest` (one pytest at a time; fails closed on a 8 s timeout).
Edit/Write paths denied: `.git/logs`, `pyproject.toml`, `standars/ems/`, `hayes-aa4-runtime-promotion`.
Not covered by the hook but by CLAUDE.md/plan rules: repo-wide `ruff check src tests`, `git clean`-like manual deletions, editing `CLAUDE.md` (see above), editing `.gitignore` (pinned population path at blob `131669fb`; memory: a `.gitignore` edit fails only in the full suite).

## Common Pitfalls

### Pitfall 1: pinned gate text trips the phase's own sweeps (trap 1)
**What goes wrong:** a description such as "no owner approval is given" hits `AUTHORIZING_TERMS` "approval is given"; a quoted heading carries the bare word "supported" outside a quote block.
**Specific to this phase's labels:** none of D46-01/02's labels contain an `AUTHORIZING_TERMS` entry (`is hereby`, `is authorized`, `are authorized`, `is permitted`, `are permitted`, `hereby authoriz`, `Permitted, exactly once`, `is approved`, `approval is given`, `may start`, `may proceed`), but descriptions are the risk: "... is accepted" matches `AGENT_CONCLUSION_PATTERN` (`\b(is|are) (therefore |thus |fully |clearly )?(met|satisfied|accepted|acceptable|accounted for|traceable)\b`), and `\bshould\b`, `recommend`, `prefer`, `suggest`, `advis` all match. "The service is recorded as accepted" is safe; "The service is accepted" is not. Labels must not contain `LABEL_PROMISE_WORDS` ("other", "type", "edit", "specify", "enter", "write").
**How to avoid:** a task whose action is "run every pinned string through all five sweeps" **before** the pin digest is committed; put the sweeps in the same test that pins the text.

### Pitfall 2: verify-before-R ordering (trap 2)
Order: write answers -> `record_problems == []` in memory -> K-to-R proof -> commit R alone -> verify run. A verify that compares record-on-disk with the blob at HEAD fails between writing and R (38-10 got `1 failed`).

### Pitfall 3: typed answers the grammar cannot carry (trap 3)
Refuse at record time (`apply_answers` -> `encode_notes`), never after R. Replace Phase 38's "build the ruling record in memory and validate against its schema" with: `new = apply_answers(...)`; `assert record_problems(new) == []`; `assert decoded_notes(new, item) == typed` for every typed answer, **and** `new.encode("utf-8")` round-trips with no `\r`. For the multi-select layer add: every selected label is in the offered list, no duplicates, parse -> re-render is the identity. Include a rehearsal row for a non-ASCII edge-space typed text expecting `NOT REPRESENTABLE` and the item staying not ruled (D46-04).

### Pitfall 4: freeze commit K must already hold review + fix rounds (trap 4)
Phase 27 took 4 review rounds (5 -> 1 -> 1 -> 0 Criticals), Phase 39 three (7, 2, 0). Each new Critical sat in the previous fix. Plan: gate code written -> review -> fix (additive only) -> review -> ... -> `0 Critical` -> hand tracking -> K -> Task 1 ledger -> blocking Task 2. Forced assertion changes go to the developer (D46-12).

### Pitfall 5: SC3 test bound to a moving HEAD
See SC3 section. The developer's own later commit of the swap must not turn a committed Phase 46 test red. (Same family as the "DEMO-0 provenance reads live EMS HEAD" recurring failure.)

### Pitfall 6: new test files need shard-manifest and estimate rows
**What goes wrong:** `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` (`:338`) and the collection check fail for an unassigned `tests/test_*.py`. Phase 45 added rows for each new test file in the same commit (`894ff8cf0d`: `tests/suite_shards.json` +3 lines, `tests/suite_estimates.json` +entries with `summary_line` from the file's own single-file run, D40-09/D40-12). Rule: the shard with the lowest recorded seconds that has room, lowest index on a tie ("Next lightest", `SUITE-SHARD-PROCEDURE.md` § A new test file between measurements).
**Why this matters for D46-13:** adding rows to `tests/suite_shards.json` is an edit to a Phase 40 certified/pinned-looking file. Phases 41-45 did it without a stop (`tests/test_suite_shard_completeness.py` judges manifest rows `rows` kind only against the **opening commit** `409ceff8a2`, not HEAD, `:651-691`). Treat as established practice, name it in the plan so it is not discovered mid-execution, and note that SHARD-05's recorded counts will not include the Phase 46 files (the packet states it, D46-13). The helper modules (`tests/v6_*.py`, no `test_` prefix) need no row.

### Pitfall 7: name-list / tripwire pins
- **Crash matrix** (`tests/test_run_service_crash_matrix.py:8023-8062`): four lists pin `src/hayes_verify/run_service_*.py` by name. **Phase 46 adds no `src/` module, so none of the four lists is touched.** Do not add any (memory: Ph 45 R45-04 cost a developer stop). If the planner decides a `src/` module is needed, stop: it also bumps the module-scope figure in `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` (59 -> 60 at Phase 45) and the `run_service_*` network sweeps.
- **`.gitignore`**: do not edit (population path pin, fails in the full suite only).
- **Phase 15 discovery tokens** (`applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`) and the bare word `supported` must not appear in any new `src/` module -- and the Phase 38 packet test applies the same sweeps to the packet's scannable text, so reuse them for the Phase 46 packet. Build tokens from fragments in test sources (`"sup" + "ported"`).
- **v4.1 consumption-record sweep**: `with ... as monkeypatch:` anywhere in a test file fails a sweep that only the full suite runs (memory, Ph 37). Use the `monkeypatch` fixture parameter, not a context-manager rebinding.
- **Phase 38 hygiene/closure pins** (`tests/test_demo3_run_request_hygiene.py`, `tests/test_demo3_debt_closure_allowlist.py`) enumerate their own file lists; a new importer of `demo3_run_request_gate` does not change those closures.
- **In-repo basetemp**: do not create files in the repo tree from tests; use `tmp_path` (pyproject sets `--basetemp=.pytest-temp`; guard denies passing your own).

### Pitfall 8: a test that "fails while unperformed" is red at K and at an honest close (SC2)
No prior gate has a committed test that is red in the skeleton state; they pass over the skeleton and report `NOT_PERFORMED`. Making the committed-record test red would (a) leave the suite red from K to R and (b) force D46-04's "close honestly when unperformed/declined" path to ship a permanently failing test. Recommended reading (A5 / Open Question 1): `gate_problems(text)` is a pure function that **returns problems on the skeleton and on any malformed form, and `[]` only on a PERFORMED, verbatim-provenance record**; the named gate test `test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` asserts that function in memory (skeleton -> non-empty; every rehearsed answered form -> `[]`; an answered form with the provenance line removed or with agent-authored text in a ruling field -> non-empty). The committed-record test asserts `record_problems(committed) == []` and `checkpoint_state(committed) in {"NOT_PERFORMED","PERFORMED"}` and, if PERFORMED, `gate_problems(committed) == []`. This satisfies "fails while unperformed" for the gate predicate without a red suite; the literal reading would need a developer ruling to accept a red test, so put the chosen reading in the plan's must_haves.

### Pitfall 9: "no answer starts a run" must be mechanical
D46-03 removes particulars; also assert in a test that no pinned option/description/label maps to a value outside the intent vocabulary and that the packet and record contain no `AUTHORIZING_TERMS`, no v4.1 approval sentence (`approval_text_problems`) outside quote blocks, and that no new field name in the record matches run particulars (`target`, `sha`, `owner`). Planted legs for each. This turns the roadmap's "no answer is recorded as starting a run" into a named test.

### Pitfall 10: 5 labels in one question vs the tool limit
See Open Question 2. Phase 38 asserts `2 <= len(labels) <= 4` and `len(header) <= 12` for every item, and its ask calls hold at most 4 questions each. D46-01 as locked has 5 labels.

### Pitfall 11: `Other` + "free text why" for "Do not accept"
D46-02 says "Do not accept, with free text why". Phase 38 forbids labels that promise typed text and never maps typed text onto an option (`FREE_TEXT_RECORDED`). A single AskUserQuestion answer is either an offered label or `Other`+text, not both. So "Do not accept" is recorded as the bare label, and any "why" arrives only as a separate `Other` answer (then recorded as free text, **not** as "Do not accept"). Options: (i) the label's description says "To state why, use a later question"; add a follow-up free-text item that is asked only after "Do not accept" and is optional (Phase 39 `add_follow_up` is the model); or (ii) accept that "why" is available via the overall debt question's free text. Decide in the plan; do not let the grammar infer a rejection from `Other`.

### Pitfall 12: tool/long-run hazards for executors
Executor watchdog kills a foreground command silent for 600 s; background every pytest expected over 1 minute (`run_in_background`, output to a scratchpad file, read pass/fail from pytest's own final line, never a piped exit code); one pytest at a time; check `ps -W | grep -i venv | grep -ic "pytho[n]"` is 0 before launching. An executor may end its turn with 0 commits and say "completed": check commits. A killed mutation/disarm run can leave a silenced rule in a tracked test: do disarm legs **in memory** (`monkeypatch.setattr`), never on disk (classifier denies on-disk disarm edits as "Security Test Removal", memory).

## Code Examples

### Rehearsal over in-memory answered forms (D46-12, SC2)
```python
# Source: pattern from tests/demo3_run_request_gate.py (apply_answers/record_problems) and
# the Phase 39 fix 550500a924 (start every planted case from an in-memory unruled form).
import sys; sys.path.insert(0, "tests")
import v6_closing_gate as g                      # new module (this phase)

SKELETON = g.render_checkpoint_skeleton()        # never read the on-disk record in a rehearsal
FORMS = {
    "all_accept":  g.rehearsal_answers(accept=True),
    "all_decline": g.rehearsal_answers(accept=False),
    "partial":     g.rehearsal_answers(only=("NEXT", "ACCEPT")),
    "other_text":  g.rehearsal_answers(other_text="typed words with a trailing space "),
    "not_ruling":  g.rehearsal_answers(not_ruling=True),
    "multi_contradictory": g.rehearsal_answers(multi=("None now -- close v6.0 only",
                                                      "open DEMO-5 next")),
}
for name, answers in FORMS.items():
    text = g.apply_answers(SKELETON, answers, asked_on="2026-01-01")   # synthetic date
    assert g.record_problems(text) == [], name
    assert (g.gate_problems(text) == []) == (g.checkpoint_state(text) == "PERFORMED"), name
assert g.gate_problems(SKELETON) != []           # the gate fails while unperformed
```
(`rehearsal_answers`, `gate_problems` are to-be-written names; `SYNTHETIC_PROVENANCE_DATE = "2026-01-01"` exists in Phase 38's module for this purpose.)

### CLAUDE.md pin over committed trees
```python
# Source: this phase's SC3; commands verified in this session.
import hashlib, subprocess
OPENING = "ba327723bc234c68ba6e935f6d896cd445424098"
def committed_claude_unchanged(freeze: str, root) -> bool:
    quiet = subprocess.run(["git", "diff", "--quiet", OPENING, freeze, "--", "CLAUDE.md"],
                           cwd=root, check=False).returncode == 0
    blob = subprocess.run(["git", "show", f"{freeze}:CLAUDE.md"], cwd=root,
                          capture_output=True, check=True).stdout
    return quiet and hashlib.sha256(blob).hexdigest().startswith("615e609ad7988ff8")
```
(`freeze` = K read from the record, or `HEAD` while unperformed; compare the **full** 64-hex digest in the real test -- the 16-hex prefix above is what was measured here.)

## State of the Art

| Old approach | Current approach | When changed | Impact |
|---|---|---|---|
| Single-select items only (Ph 27-38) | multi-select appears in ad hoc rulings (R43-21, R45-06) | v6.0 Phases 43/45 | recorder grammar for multi-select does not exist; Phase 46 builds it |
| Ruling record JSON built from the blob at R (Ph 38-11) | omitted for Ph 46 | D46 defers acting on answers | one fewer builder, schema and test file |
| Packet figures re-derived by `figure_problems` against pre-registrations (Ph 38) | FIG lines with source+command and an unmeasured-number sweep (D46-10) | D46-10 | new sweep; needs its own planted legs |

**Deprecated/outdated:** Phase 38's `ASK_CALLS` of (4,4,3) with 11 items; Phase 46 has fewer fixed items but a variable debt list.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | AskUserQuestion allows 2-4 options per question, headers <= 12 chars, at most 4 questions per call. Evidence is only Phase 38's own pinned test (`test_demo3_run_request_gate.py:324-326`) and its 4/4/3 call shape; I could not inspect the tool schema. | Pitfall 10, Open Question 2 | If 5 options are allowed, D46-01 stands verbatim and no split is needed; if the limit is lower, more splitting. |
| A2 | A multi-select AskUserQuestion can be answered with zero selections, and "Other" is auto-added to every question. | Pattern 3, Open Question 2 | If zero selections is impossible, "Not ruling now" cannot be expressed in the multi-select item without a label. |
| A3 | The D46-05 "fail-open or measurement-caveat" cut (items 1-9 in Section A) matches what the developer meant. This is my classification of text in the records; the records contain no such label. | Debt enumeration | Too few/many questions; the planner/orchestrator should confirm the list before pinning questions. |
| A4 | The extra tracked-modified paths (`examples/pilot_request.json`, three `generated/wave2d/...` files) were dirty before or during SHARD-05; unknown. | Debt enumeration D.1 | The R45-08 acceptance named four files; if others were dirty then, the disclosure the developer accepted was incomplete. Disclose both lists, assess nothing. |
| A5 | Reading SC2's "gate test fails while unperformed" as "the gate predicate returns problems on the unperformed form" (not "a committed test is red") is acceptable. | Pitfall 8 | If the developer meant a red committed test, the suite is red from K to R and at any declined close; needs an explicit ruling. |
| A6 | The affected-sweep/phase-gate runtime is about 1.5-2 h backgrounded (Ph 41: 4605 s; Ph 43: 5215-6942 s per plan, 4 expected failures). Not measured here. | Validation Architecture | Wrong scheduling only. |
| A7 | Adding rows to `tests/suite_shards.json`/`suite_estimates.json` for new test files is not a "pinned or certified file" stop under D46-12 (Phases 41-45 did it routinely). | Pitfall 6 | A surprise developer stop mid-execution. State it in the plan's first task. |

## Open Questions (RESOLVED)

1. **SC2 reading.** RESOLVED by R46-02 (predicate reading). What is "a gate test fails while the checkpoint is unperformed"?
   - Known: all prior gates pass over the skeleton and return `NOT_PERFORMED`; D46-04 lets the phase close honestly unperformed/partly performed.
   - Unclear: whether the developer wants a committed test that is red until answered.
   - Recommendation: the predicate reading (Pitfall 8); put it in must_haves and have the plan-checker confirm. Raise to the developer only if the orchestrator disagrees.
2. **D46-01 has five labels; tooling limits (A1, A2).** RESOLVED by R46-01 (two items, NEXT and NEXT_NONE); limits confirmed from the orchestrator's tool schema.
   - Known: Phase 38 pins 2-4 labels/question; D46-01 is locked verbatim; "any departure is a new stop".
   - Unclear: the true tool limit and whether the empty selection is expressible.
   - Recommendation: before pinning text, ask the orchestrator to check the AskUserQuestion schema. If 4 is the limit, the least-departure fix keeps all five labels verbatim and splits into two items: `NEXT` (multi-select of the four step labels) and `NEXT_NONE` (single-select: "None now -- close v6.0 only" / "Not ruling now"), with `None now` plus any step recorded as `CONTRADICTORY` and left NOT_RULED (R43-21/R43-23 precedent). This is a structural change to a locked decision; get a one-line developer confirmation (a new stop under D46-12) rather than assuming it is discretion.
3. **Where K is recorded** (RESOLVED: the `**Freeze commit K:**` ledger line, 46-08 Task 1) so the SC3 test can bind to it (skeleton commit cannot name its own hash). Options: the ledger commit, the R commit's record header line, or a constant committed with the verify task after R (a second post-R commit, allowed only if it touches no record). Planner to choose and test.
4. **Debt-question count.** RESOLVED by R46-03 (the nine, each asked alone, no merging). Section A has nine candidates; with NEXT (1-2), ACCEPT (1), nine debt items and one overall question the gate is 12-13 questions = 4 calls. Planner may merge A.3+A.4 (both Phase 43 SEALED-package class) and A.6 (+R44-104) to keep calls <= 3; a merged question must name each id it covers and "a ruling covers only what its question named" (record each id separately or ask separately).
5. **Phase 46 gate test run in the phase gate.** RESOLVED: a final targeted backgrounded pass, 46-07 Task 2. D46-13 keeps "every run-service file and every `tests/test_demo0_*.py`" in the phase gate. Confirm with the orchestrator whether that is a final targeted pass (Validation Architecture proposes one, expected 4 known failures) or only a citation of SHARD-05.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | all commands | yes | 3.12 | -- (bare `python` is denied by the hook) |
| git | K-to-R proof, pins | yes | -- | -- (`git rev-list HEAD \| grep -cx <sha>` for ancestry; `merge-base` is denied) |
| pytest 8.4.2 with `-p tests.aa4_suite_netblock` | tests | yes (per `.pyc` names and `config.json`) | 8.4.2 | -- |
| AskUserQuestion (orchestrator only) | the blocking checkpoint | not visible to this agent | -- | none; an executor reaching Task 2 returns `## CHECKPOINT REACHED` |
| Network / GitHub / target repository | -- | not needed, not authorized | -- | -- (CLAUDE.md § Scope) |
| `slopcheck`, `ctx7`, Context7 MCP | -- | not needed (no external packages) | -- | -- |

**Missing dependencies with no fallback:** none for planning. **Git Bash intermittent start-up crash** (memory: exit 5 with `add_item`): confirm the output file after each background launch, relaunch, or use PowerShell.

## Validation Architecture

`.planning/config.json` has no `workflow.nyquist_validation` key (it holds `use_worktrees`, `_auto_chain_active`, `test_command`, `build_command`, `test_gate_timeout`), so this section is included. `test_command` in config uses `-p tests.aa4_suite_netblock`, which every command below keeps.

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2, `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>` |
| Config file | `pyproject.toml` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`); never pass `--basetemp` (hook denies) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py` |
| Full suite command | **Do not run.** Six serial shards, about 5.5 h (D46-13). |

### Phase Requirements -> Test Map
| Req / SC | Behavior | Test type | Automated command | File exists? |
|--------|----------|-----------|-------------------|-------------|
| SGATE-01 / SC1a | packet opens "Prepared by an agent. It rules on nothing."; equals the renderer's output | unit | `... tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output` | Wave 0 |
| SGATE-01 / SC1b | every FIG line recomputes from its source; planted drift per field is reported | unit | `... ::test_every_figure_traces_to_its_source` | Wave 0 |
| SGATE-01 / SC1c | planted unmeasured number reported; planted ruling sentence (each `AUTHORIZING_TERMS`, `AGENT_CONCLUSION_PATTERN`, `PREFERENCE_RE`, `BARE_WORD`, v4.1 approval sentence) reported; quote blocks excluded | unit | `... ::test_the_packet_carries_no_ruling_and_no_unmeasured_figure` | Wave 0 |
| SGATE-01 / SC1d | each quote equals an independent slice of its source; markers occur exactly once | unit | `... ::test_every_quote_block_equals_its_source` | Wave 0 |
| SGATE-01 | debt section: ruled items cited with commit (R45-07, R45-08 ...), unruled items asked, rest listed; no assessment sweep | unit | `... ::test_the_debt_section_separates_ruled_asked_and_listed` | Wave 0 |
| SGATE-01 | service view figures (states 9, codes 6/5/11, 13, 13, 21, flags 8) equal imports of `run_service_*` | unit | `... ::test_service_figures_are_derived_by_code` | Wave 0 |
| SGATE-02 / SC2a | pinned questions/labels/descriptions pass all sweeps; digest pinned; headers <= 12; labels within tool limit | unit | `... tests/test_v6_closing_gate.py::test_questions_are_pinned_neutral_and_within_tool_limits` | Wave 0 |
| SGATE-02 / SC2b | gate predicate fails on skeleton, passes only on a relayed answered form (rehearsed forms: all-accept, all-decline, partial, Other+text, Not ruling now, multi-select incl. contradictory) | unit | `... ::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` | Wave 0 |
| SGATE-02 | committed record is skeleton or a ruled form; state consistent | unit | `... ::test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` | Wave 0 |
| SGATE-02 | typed text not representable is refused at record time; ruled item never overwritten | unit | `... ::test_apply_answers_refuses_what_it_cannot_store` | Wave 0 |
| SGATE-02 | each rule is load-bearing (in-memory disarm via `monkeypatch.setattr`, then `undo`) | unit | `... -k load_bearing` | Wave 0 |
| SGATE-02 / SC3a | `git diff --quiet ba327723bc <K> -- CLAUDE.md` exits 0 and the blob sha256 is `615e609a...` | unit (git subprocess) | `... ::test_claude_md_is_unchanged_over_committed_trees` | Wave 0 |
| SGATE-02 / SC3b | transport allowlist unchanged | existing | `... tests/test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged tests/test_demo3_run_request_endpoints.py::test_the_transport_digest_is_bound` | exists |
| SGATE-02 / SC3c | no answer maps to a run, a CLAUDE.md edit or an allowlist change | unit | `... ::test_no_answer_value_starts_a_run` | Wave 0 |
| SGATE-02 | shard manifest assigns the new test files | existing | `... tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` | exists (will fail until rows added) |

### Sampling Rate
- **Per task commit:** the two new test files (expected well under 60 s each; both are pure-Python, no DEMO-0 import; the Phase 38 equivalents were `38 passed` in about 43 s with the judge files). Run in the background if a collection includes anything beyond them.
- **Per wave merge:** new files + `tests/test_demo3_run_request_gate.py tests/test_demo3_run_request_packet.py tests/test_demo3_run_request_hygiene.py tests/test_demo3_debt_closure_allowlist.py tests/test_suite_shard_partition.py tests/test_lint_line_length_regression.py` (lint contract) + the two transport pin tests. Do lint **only** on files this task edits: `./.venv/Scripts/ruff.exe check <file>` form is not documented here; use the repository's own invocation for single files and never `--fix` or repo-wide.
- **Phase gate (before K):** the targeted run above, plus (D46-13) every `tests/test_run_service_*.py` and every `tests/test_demo0_*.py` as one backgrounded pass. Expected failures are exactly the thirteen `known_failed_ids` of `SUITE-MEASURE-PHASE-45.json`, of which the affected sweeps of Phases 41/43 showed four (two `test_demo0_summary`, two `test_demo0_terminal_determinism`); the checker prints `UNEXPECTED []` / `ERRORS []`. Prior runs: 4605 s (Ph 41), 5215-6942 s (Ph 43). Treat as 1.5-2 h (A6). One pytest process at a time. Also run `tests/test_demo0_summary.py` first (memory: it fails in every run once EMS HEAD moves; do not mistake it for a Phase 46 regression).
- **After R:** the same two new files + the pin tests (verify only after R, trap 2).

### Wave 0 Gaps
- [ ] `tests/v6_closing_gate.py`, `tests/v6_closing_packet.py` (helpers, not tests)
- [ ] `tests/test_v6_closing_gate.py`, `tests/test_v6_closing_packet.py` and their rows in `tests/suite_shards.json` / `tests/suite_estimates.json`
- [ ] `46-REVIEW-PACKET.md` (rendered), `46-CHECKPOINT-CLOSING-GATE.md` (skeleton, written by code, committed at K), `46-RED-OBSERVATIONS.md` (ledger)
- [ ] Framework install: none

## Security Domain

`security_enforcement` is absent from config, so included. Scope is governance tooling; no service, auth or crypto code.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | -- |
| V3 Session Management | no | -- |
| V4 Access Control | partly | only the orchestrator writes ruling fields; enforced by named tests on provenance and header text, plus the plan's `autonomous: false` structure |
| V5 Input Validation | yes | `encode_notes`/`decode_notes` (refusal of non-representable typed text at record time); `apply_answers` refusals |
| V6 Cryptography | no (sha256 digests only, `hashlib`) | never hand-roll; `hashlib.sha256` |

### Known Threat Patterns for this phase
| Pattern | STRIDE | Standard Mitigation (name the enforcing check, per CLAUDE.md) |
|---------|--------|---------------------|
| Agent-authored text recorded as a ruling | Spoofing / Repudiation | `test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` (provenance line required, removed-provenance planted leg); `checkpoint:human-verify` Task 2 `autonomous: false`; CLAUDE.md forbids auto-approval |
| Pinned text carrying a preference or an authorization | Tampering | `test_questions_are_pinned_neutral_and_within_tool_limits` (all five sweeps + digest) |
| Packet contains a ruling or an unmeasured figure | Tampering | `test_the_packet_carries_no_ruling_and_no_unmeasured_figure` with planted legs |
| Record edited after R | Tampering | verification after R compares record bytes with the blob at R (`git show R:<record>`); add `test_the_record_equals_its_blob_at_the_ruling_commit` (reads R from the ledger/summary; skip-free once R exists) |
| CLAUDE.md or transport allowlist changed by this phase | Tampering | `test_claude_md_is_unchanged_over_committed_trees`; the two existing transport pin tests; plan verify `sha256sum CLAUDE.md == 0555b210...` for the untouched working swap |
| Typed answer unrepresentable, recorded after R | Tampering | in-memory `record_problems(apply_answers(...)) == []` plus `decoded_notes` equality before write (Pitfall 3) |
| A `mitigate` threat row with no enforcing check | -- (CLAUDE.md rule) | every plan's threat_model row names a test function, a command with assertion, or is `accept` with rationale; the checker should parse the **last** `<threat_model>` block, exclude it from the scanned text, and assert row count > 0 (memory: plan-checker samples rows) |

## Sources

### Primary (HIGH confidence) -- read in this session
- `.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CONTEXT.md`, `46-DISCUSSION-LOG.md`; `.planning/ROADMAP.md` Phase 46 (`:2053+`); `.planning/REQUIREMENTS.md` SGATE-01/02 (`:128-136`); `./CLAUDE.md` (working copy as loaded; committed copy via `git show HEAD:CLAUDE.md` for hashes only).
- `tests/demo3_run_request_gate.py`, `tests/demo3_run_request_packet.py`, `tests/test_demo3_run_request_gate.py`, `tests/test_demo3_run_request_packet.py`, `tests/demo3_run_request_builder.py` (`AUTHORIZING_TERMS`, `authorizing_text_problems`, `approval_text_problems`), `tests/demo3_design_gate.py:238-253` (`PREFERENCE_RE`, `AGENT_CONCLUSION_PATTERN`), `tests/test_demo2_layer_confinement.py:55-62` (`BARE_WORD`, `DISCOVERY_TOKENS`), `tests/test_demo3_debt_checkpoint.py` (function index), `tests/test_demo3_debt_closure_allowlist.py`, `tests/test_demo3_run_request_hygiene.py`.
- `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-10-PLAN.md` (K/R ordering, how-to-verify), plan list 38-01..38-11.
- `scripts/claude_hooks/guard.py` (full), `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` § A new test file, `tests/suite_shards.json` commit `894ff8cf0d`, `tests/test_suite_shard_completeness.py:250-262, 651-691`.
- `tests/test_run_service_retained_gates.py:211, 266-280`, `tests/test_demo3_run_request_endpoints.py:28, 158-166`, `tests/test_run_service_crash_matrix.py:8023-8062`.
- `.planning/phases/40..45/*-VERIFICATION.md`, `45-RULINGS-EXECUTE.md`, `43-RULINGS-REVIEW.md`, `43-08-PLAN.md:467-468`, `45-REVIEW.md:235-253`, `45-08-PLAN.md:521-522`, `44-SECURITY.md:355-357, 384, 413-438`, `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` (keys, `collected_total 8586`, `run_commit 34b8330f96a5...`).
- Commands run: `git rev-list HEAD | grep -cx`, `git rev-parse ba327723bc`, `git diff --quiet ... -- CLAUDE.md` (committed 0, working tree 1), `sha256sum` of the transport (matches both pins), `./.venv/Scripts/python.exe -I` import of the five `run_service_*` constants (counts above).
- Project memory notes cited inline (gate-plan traps, rehearsal, crash-matrix pins, `.gitignore` pin, executor watchdog, threat-audit parsing, relayed rulings).

### Secondary (MEDIUM confidence)
- Counts of ruling headings per file (regex varies by phase; not used as figures).

### Tertiary (LOW confidence)
- AskUserQuestion limits (A1, A2): inferred from Phase 38's pinned test only.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH -- no packages; all reuse points were opened and read.
- Architecture: HIGH for the Phase 38 transplant; MEDIUM for the multi-select layer and FIG sweep (no precedent code).
- Pitfalls: HIGH -- each cites a file, a commit or a memory note with its originating phase.
- Debt list: MEDIUM -- built from 6 phases of records; the "fail-open" cut is judgement (A3).

**Research date:** 2026-11-01
**Valid until:** until HEAD moves under the cited files; re-run the Section "SC3 pins" commands and re-check `tests/suite_shards.json` row format at planning time (7 days).
