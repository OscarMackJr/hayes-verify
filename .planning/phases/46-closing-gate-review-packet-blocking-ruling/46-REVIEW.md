---
phase: 46-closing-gate-review-packet-blocking-ruling
reviewed: 2026-11-01T00:00:00Z
depth: deep
head: d98053d08a
files_reviewed: 8
files_reviewed_list:
  - tests/v6_closing_gate.py
  - tests/test_v6_closing_gate.py
  - tests/v6_closing_packet.py
  - tests/test_v6_closing_packet.py
  - tests/suite_shards.json
  - tests/suite_estimates.json
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
findings:
  critical: 2
  warning: 7
  info: 6
  total: 15
status: issues_found
---

# Phase 46: Code Review Report

**Reviewed:** 2026-11-01, HEAD d98053d08a
**Depth:** deep (cross-module: the gate helper, the packet module, both test files, the Phase 38 helper `demo3_run_request_gate`, `demo1a_profile_consumption_gate`)
**Files Reviewed:** 8 (suite_shards.json and suite_estimates.json: the Phase 46 rows only)
**Status:** issues_found

## Summary

I reproduced every finding below myself, in memory, with
`./.venv/Scripts/python.exe` and scripts under the session scratchpad
(`review-r1/probe_gate.py`, `review-r1/probe_packet.py`). No file other than this report was
written. The record on disk equals `render_checkpoint_skeleton()` byte for byte. All 31 FIG
commands in the committed packet were run from Git Bash and each reproduced its value.
The two Phase 46 test files pass at HEAD: `59 passed in 159.09s` (one process,
`-p tests.aa4_suite_netblock`, no basetemp). Every finding below is therefore a hole that a green
suite does not see.

The two Criticals are both fail-opens in the gate itself:

1. `gate_problems` returns `[]` on a record that code wrote, with no developer involved.
2. Anything an agent adds to a ruled item, before that item's ruling heading, is invisible to
   every record check.

The Warnings are mostly sweeps with holes a planted line can slip through, plus the
SC3 freeze-commit check, which a recorded K equal to the opening commit makes vacuous.

The executors' disclosed choices that I was asked to judge:

- **46-03 R46-04 input amendment.** `git diff ecd3c09f41 6c97668a78` shows 7 removed lines. Every
  one only changes inputs (it adds the ACCEPT `Do not accept` trigger). No assertion is weakened.
  Acceptable.
- **46-03 substitute disarm leg for `gate_problems`.** The executor's reasoning holds. Removing a
  provenance line always breaks the three-line grammar, so only a *replaced* provenance line can
  isolate `_provenance_problems`. `_unasked_problems` is disarmed too. `_condition_gate_problems`
  is load-bearing through the exact-equality assertion on `do_not_accept_without_reason`. The legs
  are adequate for the checks that exist. CR46-01 is about a check that does not exist.
- **46-05 finding-id shape first.** The order matters. Put the requirement shape first and it
  takes `IN-06` out of `GC43-IN-06`, which leaves the digits `43` behind. The order is pinned by
  `test_each_packet_sweep_is_load_bearing` (the `GC43-IN-06` extra plant). Acceptable, but the
  shape is broad; see WR46-05.
- **46-06 `gate` derived kind, ONE_LINE / PARAGRAPH / through(), QUOTE_COMMITS.** The end modes and
  pinned commits are sound: each quote is still re-sliced at its cited commit and at HEAD. The
  `gate` kind, though, takes the pinned question texts out of every packet sweep, and the gate
  test's own sweeps do not cover assessment words or ruling claims (WR46-03). The recomputation
  for `gate` and `py` is the same function on the same imported object, so it is not independent
  (WR46-06).

## Critical Issues

### CR46-01: `gate_problems` and the committed-record test pass on a record written by code alone, dated with the module's own synthetic date

**File:** `tests/v6_closing_gate.py:1226-1306`, `tests/v6_closing_gate.py:1408-1422`; `tests/test_v6_closing_gate.py:950-970`

**Issue:** R46-02 was ruled on the text "returns [] only on an answered record relayed from your
AskUserQuestion". T-46-23 (46-03-PLAN) claims to mitigate "agent-authored text ... passing the
gate". Neither holds:

- The only provenance discriminator is the fixed sentence `_ORCHESTRATOR_PROVENANCE_RE` with *any*
  calendar date. `rehearse()` emits that exact sentence on every item.
- `rehearse("all_accept")` is generated entirely by code. It has no typed text, so not even the
  `TEST INPUT` tag appears. Its provenance date is `SYNTHETIC_PROVENANCE_DATE` (`2026-01-01`, from
  `demo3_run_request_gate.py:456`). Measured: `record_problems == []` and `gate_problems == []`.
- The provenance dates `1900-01-01` and `2099-12-31` also give `gate_problems == []`.
- `test_the_committed_record_check_holds_over_a_rehearsed_form` is parametrised over exactly these
  forms. If `rehearse("all_accept")` were written to `46-CHECKPOINT-CLOSING-GATE.md`, then
  `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` would pass, the suite would stay
  green, and the record would read PERFORMED.

Failure scenario: an executor or fixer (the project has a history of executors acting past their
remit) "pre-fills" the record with `write_lf(CHECKPOINT_PATH, rehearse("all_accept"))`. Every
committed test stays green. `gate_problems` reads `[]`. The 46-08 post-ruling run then "confirms"
a ruling that was never given (the T-1-07 class CLAUDE.md names).

**Fix:** Keep the rehearsal checkable, and make the real-record predicate refuse what the rehearsal
uses:

```python
def _provenance_problems(text: str, *, rehearsal: bool = False) -> list[str]:
    ...
        date = match.group(1) if match else None
        if (
            match is None
            or not _is_calendar_date(date)
            or (not rehearsal and date == SYNTHETIC_PROVENANCE_DATE)
            or (not rehearsal and not (PHASE_OPENING_DATE <= date <= _today()))
        ):
            problems.append(PROVENANCE_PROBLEM.format(item=item))

def gate_problems(text: str, *, rehearsal: bool = False) -> list[str]:
    return (record_problems(text) + _unasked_problems(text)
            + _condition_gate_problems(text) + _provenance_problems(text, rehearsal=rehearsal))
```

- The rehearsal tests call `gate_problems(form, rehearsal=True)`.
- Add a named negative leg: `gate_problems(rehearse(name)) != []` for every complete form.
- In `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`, assert that no provenance date
  on disk equals `SYNTHETIC_PROVENANCE_DATE` and that no `REHEARSAL_TEXT` occurs in the record.

This does not make agent forgery impossible, since only the process can do that. It closes the
zero-effort path, where the module's own rehearsal output is accepted as a ruling.

### CR46-02: Anything an agent adds to a ruled item before its ruling heading is unchecked: ruling-like prose, extra headings, a second question, a deleted or redirected `Presented in` line

**File:** `tests/v6_closing_gate.py:767-789` (`record_problems` compares only *unruled* blocks to the skeleton), `tests/v6_closing_gate.py:443-452` (`_item_line` reads only the first matching line), `tests/v6_closing_gate.py:336-356` (`agent_authored_checkpoint_text` drops every non-`Presented in` line of an item)

**Issue:** For a ruled item, nothing checks the lines between its `## ITEM` heading and its
`### Developer Ruling` heading, apart from the first question line, the first options line and
the four `_RULING_LINE_PREFIXES` labels. Each of these was measured on `rehearse("all_accept")`
and gave `record_problems == []` and `gate_problems == []`:

| Planted in ACCEPT's block, before its ruling heading | record / gate |
|---|---|
| `The agent recommends and records acceptance.` | [] / [] |
| `**Selected:** Accept as built` (not one of the four prefixes) | [] / [] |
| `## Agent notes` + `Accepted by the agent.` (any non-pinned `## ` heading) | [] / [] |
| the `**Presented in:**` line deleted | [] / [] |
| `**Presented in:** nowhere` | [] / [] |
| a second `**Question as asked:** Do you accept? Say yes.` after the pinned one | [] / [] |

`agent_authored_checkpoint_text(p2)` does not contain the planted line either. So the sweep that
`test_the_skeleton_header_carries_every_pinned_statement` applies to the agent-authored parts
cannot see it.

Failure scenario: after R, a fixer touching the record adds a line under ACCEPT, such as
`Developer confirmed verbally: accept with debt.`. The ruling of record then carries an agent
assertion that reads like a ruling, and every check stays green. This is the exact class of the
CLAUDE.md § Human checkpoints rule: "never satisfied by agent-authored text".

**Fix:** For a ruled item, require the block up to its ruling heading to equal the skeleton's block
with the question and options lines filled in their pinned asked form:

```python
def _asked_block(item: str, skeleton_block: list[str]) -> list[str]:
    out = []
    for line in skeleton_block:
        if _QUESTION_LINE_RE.match(line):
            line = f"**Question as asked:** {QUESTIONS[item]}"
        elif _OPTIONS_LINE_RE.match(line):
            line = f"**Options offered, in order:** {_expected_options_line(item)}"
        out.append(line)
    return out

# in record_problems, for a ruled item:
head = found[item][: next(i for i, l in enumerate(found[item]) if RULING_HEADING_RE.match(l))]
want = _asked_block(item, expected[item])
if head != want[: len(head)] or len(head) != want.index("### Developer Ruling"):
    problems.append(f"{item}: ruled item's asked block differs from the skeleton's")
```

Add a planted leg for each row of the table above, and a disarm leg for the new comparison.

## Warnings

### WR46-01: `write_skeleton` overwrites records that are not the skeleton, including one holding a relayed ruling written as prose

**File:** `tests/v6_closing_gate.py:796-803`

**Issue:** The guard refuses only when `checkpoint_state != NOT_PERFORMED` or
`asked_item_problems(existing)` is non-empty. It does not use `record_problems` or byte equality.
Measured in a scratch directory:

- A record with `Developer said: let stand.` inserted before DEBT_ALL's ruling heading was
  overwritten.
- A record whose header was replaced was overwritten.
- Only trailing prose after the last item was refused.

The docstring promises the opposite ("refusing to overwrite a file that holds anything but the
unruled record"). `test_the_skeleton_writer_refuses_to_overwrite_a_ruling` probes only a
grammar-ruled body and a non-record.

Failure scenario: the orchestrator writes a ruling note in the wrong place, for example as prose
under an item. A later re-run of the skeleton writer silently destroys it.

**Fix:** `if path.exists() and path.read_bytes() != render_checkpoint_skeleton().encode("utf-8"): raise RulingPresentError(...)`.
Add the two planted forms above to the writer test.

### WR46-02: SC3 is vacuous when the recorded freeze commit K is the opening commit, or any early ancestor

**File:** `tests/v6_closing_gate.py:1440-1452`; `tests/test_v6_closing_gate.py:1003-1064`, `1082-1091`

**Issue:** The ledger line accepts any 40-hex. The test requires only that K reaches HEAD and that
`OPENING_COMMIT` is an ancestor of K, inclusively. Measured: with K = `ba327723bc...`,
`_reaches_head` is True, `_claude_problems(K) == []` and the transport `_pin_problems(K) == []`.
The comparison is then the opening blob against itself. Plan 46-08 Task 1 has not yet recorded K,
so this is open now.

Failure scenario: 46-08 records the wrong K, for example a commit copied from the opening
discussion. SC3 ("CLAUDE.md and the allowlist unchanged through the freeze") is reported met
without the frozen tree ever being compared.

**Fix:** Require K to hold the frozen phase surface:

- `_blob_at(K, CHECKPOINT_RELATIVE_PATH) == render_checkpoint_skeleton().encode()`;
- `_blob_at(K, PACKET_RELATIVE_PATH)` equals the committed packet;
- `K != OPENING_COMMIT`.

Add a planted leg with K = `OPENING_COMMIT` that must report.

### WR46-03: The pinned gate texts are never swept for assessment words or ruling claims

**File:** `tests/v6_closing_packet.py:1662-1667`, `1695-1697` (`gate` derived blocks); `tests/test_v6_closing_gate.py:86-107` (`SWEEPS`)

**Issue:** 46-06 renders every question, label and description as a `gate` derived block, so
`scannable_text` drops them. Measured: `'is recorded as let stand.' in scannable_text(packet)` is
False. The gate test's `_text_problems` runs PREFERENCE_RE, AGENT_CONCLUSION_PATTERN,
authorizing_text_problems, BARE_WORD and DISCOVERY_TOKENS. It does not run `ASSESSMENT_WORDS` or
`RULING_CLAIM_RE`. Measured: `_text_problems(["Recorded verbatim; this is low risk and harmless."]) == []`.

The texts are clean today; I ran `ruling_text_problems` and `assessment_problems` over all of
them. The only guard against an assessing edit is `QUESTIONS_DIGEST`, which proves the texts are
*unchanged*, not that they are *neutral*. A digest refresh that ships with a reworded description
would pass every sweep.

**Fix:** In `test_questions_are_pinned_neutral_and_within_tool_limits`, add
`p.assessment_problems(t) == []` and `p.ruling_text_problems(t, claude) == []` for every text in
`_all_texts()`, or add both to `SWEEPS`, with a planted leg for each.

### WR46-04: No test runs `assessment_problems` over the whole committed packet

**File:** `tests/test_v6_closing_packet.py:331-356`, `960-975`

**Issue:** The assessment sweep is asserted only over:

- the Disclosures section;
- the ten DEBT sections;
- `HOW_STATEMENTS` and `PAIR_RULE_DISCLOSURE`.

It is not asserted over the opening, the service, criteria, SHARD-05, forks and already-ruled
sections, the NEXT / NEXT_NONE / ACCEPT / ACCEPT_WHY sections, or the Questions section intro.

Measured: I planted ` Each of these is low risk and harmless.` after `RULED_INTRO` and
` The known failures are minor.` after `SHARD_POSTDATE_STATEMENT`. Both give
`unmeasured_number_problems == []` and `ruling_text_problems == []`. Only `assessment_problems`
fires, and no test calls it on those sections. Because the packet is bound byte for byte to the
renderer, a renderer edit that adds such a sentence passes the whole suite.

**Fix:** Add `assert p.assessment_problems(scanned) == []` to
`test_the_committed_packet_passes_every_sweep` and to
`test_the_packet_carries_no_ruling_and_no_unmeasured_figure`, with a planted leg outside the
covered sections.

### WR46-05: The unmeasured-number sweep has four escape routes a planted figure slips through

**File:** `tests/v6_closing_packet.py:722-755`, `309-312`

**Issue:** Each case below was measured, and each returns `[]`:

1. **Code spans.** Any backticked span containing `/`, `::` or `.md`/`.py`/`.json` anywhere is
   deleted whole. Example: ``The gate holds `13/14` answers and `9 of 14 items.md`.``
2. **Headings.** Every line starting with `#` is skipped. Example:
   `### 13 of 14 debt items are closed`.
3. **Fenced blocks.** Everything between ```` ``` ```` lines is skipped. Example:
   `13 of 14 items let stand` inside a fence.
4. **Derived begin markers.** These are skipped too, and their `(.+)` locator is free text that is
   never checked against a pinned table. A `present:` block with locator
   `13 of 14 items are fixed` and body `>` has no tokens in its source, so its recomputation is
   `[]`. `block_problems == []`, and the number, ruling and assessment sweeps are all `[]`.

The first-position finding-id shape (`ID_SHAPES[0]`) is also broad enough to remove any
`XX99...-N` token. That is acceptable for ids, but it is not anchored to known prefixes.

**Fix:**

- Remove only a code span that is a path or command in full (`^\.?/?[\w./-]+\.(py|json|md)$`,
  `^\./`, `^git `, `^-m `).
- Sweep heading text, after removing the `Phase N`, `Call N` and `§ ITEM` shapes.
- Refuse fenced blocks in the packet; the renderer emits none.
- Give derived blocks a pinned table like `QUOTES` (id -> path, kind, locator). Make
  `block_problems` reject a derived block whose locator is not in it, and reject a derived block
  whose body is empty.

### WR46-06: The `gate` and `py` recomputations are not independent and do not bind the imported module to the cited path

**File:** `tests/v6_closing_packet.py:212-254`, `544-555`, `661-677`; `tests/test_v6_closing_packet.py:192-229`

**Issue:**

- `block_problems` recomputes a `gate` block by calling the same `gate_value` the renderer called,
  on the same imported `g`.
- `py` FIGs and blocks read `getattr` on the same imported module. The test's
  `_independent_value` imports the same module objects (`_import`).
- The only binding to the cited commit is `is_clean(path)`. Nothing checks that
  `PY_MODULES[name].__file__` or `g.__file__` is the cited `src/...` or `tests/...` file in *this*
  repository.

T-1-28 (the sibling `hayes-aa4-runtime-promotion` shadowing `hayes_verify`) is a measured threat
here. Under a shadowed import, a clean working file would vouch for values read from the other
tree. Today every `__file__` resolves under `C:\temp\standars\hayes-verify` (measured), so nothing
is wrong now.

The py FIG `command` (`-I -c "import hayes_verify... as m"`) also reads the installed or working
module, not the cited commit.

**Fix:** In `_py_value` and `gate_value`, assert
`Path(module.__file__).resolve() == (repository_root / path).resolve()`. For an independent
recomputation, have the test parse the constant from the committed blob (`ast.literal_eval` of the
assignment at the cited commit) instead of importing it.

### WR46-07: Quotes of phase-46 agent-authored files give agent prose a sweep exemption

**File:** `tests/v6_closing_packet.py:1243-1276` (`DISC-PRESENT-SET` from `46-RED-OBSERVATIONS.md`, `DISC-D46-08` from `46-CONTEXT.md`); `tests/v6_closing_packet.py:460-491`

**Issue:** Quote bodies are excluded from every sweep, on the premise that they come from a
committed source. But `46-RED-OBSERVATIONS.md` is written by the 46-0x executors themselves, and
the quoted "present tracked-modified set" is an executor's transcription of
`git status --porcelain`; no code computes it. `block_problems` checks only that the body equals
the ledger at its earliest commit and at HEAD. Text the executor writes between the markers is
therefore shown to the developer as quoted, and no sweep reads it.

Failure scenario: an executor writes `These paths are harmless and pre-existing.` inside the ledger
section, before `End of present tracked-modified set.`, in the same commit. The quote reproduces
it, every check is green, and the packet carries an unswept agent assessment.

**Fix:** Run `ruling_text_problems` and `assessment_problems` over the bodies of quotes whose path
is under `_P46`, or mark those quotes as agent-recorded in their begin marker. For
DISC-PRESENT-SET, also check that every body line outside the fence is the pinned heading or
intro text.

## Info

### IN46-01: The Phase 46 estimate rows are stale

**File:** `tests/suite_estimates.json:240-249`

**Issue:** The rows read `5 passed in 0.41s` (gate) and `8 passed in 17.48s` (packet). Collection
at HEAD finds 59 tests in the two files: 45 in the gate file, including the 13 parametrised forms,
and 14 in the packet file. Measured here, the two files took `59 passed in 159.09s` together, almost all of it in the packet file. Shard-6's `seconds: 2923.06`
therefore under-states its load by more than 2.5 minutes. This was disclosed by 46-03 and 46-06,
and 46-07 Task 1 refreshes it.

**Fix:** Refresh both rows in 46-07 as planned, from a measured run.

### IN46-02: Stale and dead text in the gate module

**File:** `tests/v6_closing_gate.py:574-577`, `867`, `516`

**Issue:**

- The comment says "Until plan 46-03 adds the multi-select grammar, a multi-select item accepts
  only the sentinel", and `MULTI_SELECT_BODY_PROBLEM` reads "(its grammar is plan 46-03's)". Both
  are stale: 46-03 has landed.
- `MULTI_SELECT_REFUSAL` is unused (46-03-SUMMARY confirms).
- `_is_ruling_line`'s docstring says "three ruling labels"; there are four.

**Fix:** Update the message and comments, and drop the unused constant (or pin it in a test if it
is kept on purpose).

### IN46-03: Provenance dates are not ordered or bounded in `apply_answers`

**File:** `tests/v6_closing_gate.py:892-898`

**Issue:** `asked_on` accepts any calendar date (future, pre-phase). This is part of the CR46-01
fix surface. It is noted here because `apply_answers` is the orchestrator's own writing path.

**Fix:** Bound `asked_on` to `[phase opening date, today]` outside the rehearsal.

### IN46-04: `_git` is `functools.cache`d, so `is_clean` and HEAD reads are frozen for the process

**File:** `tests/v6_closing_packet.py:62-70`, `107-109`

**Issue:** `is_clean(root, path)` and `blob_at(root, "HEAD", path)` are memoised by argument
strings. A later test in the same process that dirties a file, or moves HEAD, sees the first
answer. No current test does this. A future load-bearing leg of the form "a dirty source is
reported" would pass or fail depending on test order.

**Fix:** Cache only commit-addressed reads (full hex), not `diff --quiet` or symbolic `HEAD`.

### IN46-05: `dirty_lists_equal` cannot match a root-level path on the summary side, and the test copies that rule

**File:** `tests/v6_closing_packet.py:1303-1321`; `tests/test_v6_closing_packet.py:665-672`

**Issue:** `_SUMMARY_PATH_RE` requires a directory component, so `CLAUDE.md` can never appear in
`summary_paths`, though it can in `porcelain_paths`. The "independent" `_summary_paths` in the
test has the same `"/" in w` rule. The current statement ("not equal") is correct: there are 4
paths against 9. But the comparison could never report "equal" for a set that holds a root-level
file.

**Fix:** Accept root-level `name.ext` tokens on both sides, or state the restriction in the
statement.

### IN46-06: FIG `command` fields are never executed by a test

**File:** `tests/test_v6_closing_packet.py:232-240`

**Issue:** `_check_fig` compares `fig.command` with `p.fig_command(...)`, the same generator, so
"the command that reproduces it" is never shown to reproduce anything. I ran all 31 from Git Bash
at HEAD and each printed its FIG value. That holds today, but no test keeps it true.

**Fix:** Optionally, have one test execute a sample of each kind's command and compare the output
with `fig.value`.

---

_Reviewed: 2026-11-01_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
