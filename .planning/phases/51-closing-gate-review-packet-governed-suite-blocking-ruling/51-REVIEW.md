---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-07T00:00:00Z
round: 1
head: e12d5a3479
depth: deep
files_reviewed: 13
files_reviewed_list:
  - tests/test_run_service_store_gates.py (region after line 2495 of 2fba8776f0 only)
  - tests/v61_closing_gate.py
  - tests/test_v61_closing_gate.py
  - tests/v61_closing_packet.py
  - tests/test_v61_closing_packet.py
  - tests/suite_shards.json (Phase 51 additions only)
  - tests/suite_estimates.json (Phase 51 additions only)
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-ITEMS-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-CHECKPOINT-CLOSING-GATE.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md
  - (context, compared for regressions) tests/v6_closing_gate.py, tests/test_v6_closing_gate.py
findings:
  critical: 3
  warning: 5
  info: 6
  total: 14
status: issues_found
---

# Phase 51: Code Review Report (round 1)

**Reviewed:** 2026-11-07, at HEAD e12d5a3479
**Depth:** deep (cross-module: the allowlist was run against `record_mutation_problems`,
`closure_problems`, `environment_reads` and the crash matrix's `_dynamic_name_access`; the gate
was compared with its Phase 46 source)
**Files Reviewed:** 13
**Status:** issues_found

All probes ran in memory or on scratch copies under the session scratchpad (`p51-rv1-*`), through
`./.venv/Scripts/python.exe`. No repository file was edited. No full pytest file was run, because
every finding below is shown directly by a probe.

## Summary

There are three Critical findings. Each one is a gate that fails open.

1. **CR51-C1.** The 51-01 allowlist admits a seventh namespace-escape family: it reaches
   `globals()` through a builtins mapping without ever writing the name `globals`. Appended to
   the real store, the plant calls `os.system`. The allowlist, `record_mutation_problems`, the
   closure gate, the environment gate and the crash matrix all return `[]` on it. The packet
   still calls R50-27 "fixed".
2. **CR51-C2.** The test of the checkpoint record on disk accepts a rehearsal. Phase 46's CR46-01
   fix (`rehearsal_problems` in the committed-record check) was dropped in the copy-adaptation.
   The test file now pins the opposite: a rehearsed form must pass. A record written by an agent
   with the synthetic date 2026-01-01, or with the rehearsal tag, is green in the suite.
3. **CR51-C3.** The ruling-commit chain checks only the first commit after F that touches the
   record. A later commit may rewrite the ruled record alongside tracking files, or alongside
   CLAUDE.md, and no test fails. A test even pins that this passes. Phase 46 used the last commit
   touching the record, so this is a regression.

The packet machinery is strict where it binds bytes: quotes match their sources, derived blocks
match the gate module at HEAD, and the packet matches its renderer. Its weak points are what the
renderer is allowed to claim. Pinned outcome lines that claim a developer ruling skip the
ruling-claim sweep. The freeze facts are loosely verified. The working-tree inputs are bound
only to the working tree.

## Critical Issues

### CR51-C1: The allowlist admits a namespace reached through a builtins mapping (a seventh family)

**File:** `tests/test_run_service_store_gates.py:2519` (`NAMESPACE_ATTRIBUTE_NAMES`), `:2717-2726`
(R1, R1b), `:2668` (`namespace_allowlist_problems`)

**Issue.** R1 refuses the *name* `globals`/`vars`/`locals` when it is not a callee. R1b refuses
attributes named `globals`, `vars`, `locals`, `__dict__` and `modules`. R2 and R3 judge only
`ast.Call` nodes whose `func` is that bare name. So a module namespace reached by any route that
never writes one of those names produces no problem and no inventory row. Because the inventory
is unchanged, the R4 pin (`test_the_store_uses_exactly_the_pinned_namespace_shapes`) stays green
too. This is the open-ended frame and builtins class that R44-102 described, and it gets past
the allowlist exactly as the earlier families got past the denylist.

**Failure scenario (probe `p51-rv1-crossgate3.py`).** Input: the real store source, with this
appended:

```python
def _gen():
    yield 1
def _later(command):
    _gen().gi_frame.f_builtins['glob' + 'als']()['o' + 's'].sys""tem(command)
```

Output, with every store gate run on a scratch copy:

```
record_mutation []
allowlist []
closure []
env [] clock []
crash_new []
```

Executed in an isolated module, the same expression yields the real `os` module
(`reaches_os=True`, probe `p51-rv1-crossgate2.py`). Other members of the same family were also
admitted by the allowlist (probe `p51-rv1-allowlist.py`, each with `reaches_os=True`):

- `f.__globals__['os']` and `(lambda: 0).__globals__['os']`;
- `sys._getframe(0).f_globals['os']` and `inspect.currentframe().f_globals['os']`;
- `from builtins import globals as g; g()['os']`;
- `eval('glob' + 'als()')['os']`;
- `_first_refusal.__builtins__['glob' + 'als']()['os']`.

For the real store, those other members are caught today only by gates outside the allowlist:
the crash matrix `NAMESPACE_ATTRIBUTES` / `members` kinds, or `closure_problems` for the new
import. The `f_builtins` route is caught by none of them.

This bears on the packet. Row R50-27 is rendered "fixed -- fixed in Phase 51 (51-01)"
(`tests/v61_closing_packet.py:1055`). D51-01 requires that the store "may use a namespace only in
the exact shapes it uses today, and anything else fails". That is not yet true.

**Fix (additive).** Add a rule R1c behind its own `*_ARMED` flag, with an in-memory
`test_<rule>_is_load_bearing` leg. Each plant below is a new
`NAMESPACE_FRAME_BUILTINS_PLANTS` entry with `import os` prepended. Option (a) is still a node
rule, not scope resolution:

```python
NAMESPACE_REACH_ATTRIBUTES: Final[frozenset[str]] = frozenset(
    {"__globals__", "__builtins__", "f_globals", "f_locals", "f_builtins", "f_back",
     "gi_frame", "cr_frame", "ag_frame", "tb_frame", "__closure__", "__code__"}
)
# R1c: no attribute in NAMESPACE_REACH_ATTRIBUTES, no Name `__builtins__`, `eval`, `exec`,
# `compile` or `__import__`, and no `alias` (import) whose name is in NAMESPACE_CALLS.
```

As a stronger, allowlist-shaped option, (b): every `ast.Call` whose `func` is an `ast.Subscript`
must be an inventoried `call-subscript` or `name-subscript` site, so a call through an unpinned
subscript fails whatever produced the mapping. Keep the family-count assertion at
`:2810-2811` unchanged and add the new family as its own tuple.

### CR51-C2: The committed-record test accepts an agent-written rehearsal as the record (CR46-01 regression)

**File:** `tests/test_v61_closing_gate.py:1025-1062` (`_record_check_problems`,
`test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`,
`test_the_committed_record_check_holds_over_a_rehearsed_form`)

**Issue.** The only test that reads the real record checks `record_problems` and the pinned
question and options lines. It never checks provenance date, relay or the `REHEARSAL_TEXT` tag.
Phase 46's twin (`tests/test_v6_closing_gate.py:1235-1263`) adds
`assert g.rehearsal_problems(text) == []` when it reads the real record, and it asserts that a
rehearsed form is refused (CR46-01). Phase 51 kept those marks in `gate_problems`, but no test
applies `gate_problems` (or any equivalent) to the record on disk. The Phase 51 test also pins
the opposite of CR46-01: `_record_check_problems(rehearse(name)) == []` for every form. CLAUDE.md
§ Human checkpoints says such a gate "is never satisfied by agent-authored text".

**Failure scenario (probe `p51-rv1-record.py`).** Input: `g.rehearse(name)` for each of the five
forms, read as the record would be read. Every form dates every item `2026-01-01`, the synthetic
date, and `other-free-text` also holds `TEST INPUT -- not a developer statement`. Output:

```
all-accept     record_check= []  state= PERFORMED  gate_real_n= 25
all-decline    record_check= []  state= PERFORMED  gate_real_n= 25
all-not-ruling record_check= []  state= PERFORMED  gate_real_n= 25
partial        record_check= []  state= PERFORMED  gate_real_n= 25
other-free-text record_check= [] state= PERFORMED  gate_real_n= 26  has_tag= True
```

So if `rehearse("all-accept")` is written to `51-CHECKPOINT-CLOSING-GATE.md`, the suite is
green. `gate_problems` would report 25 problems, but nothing in the suite runs it on the record.
The test also reads the working-tree file (`g.CHECKPOINT_PATH.read_bytes()`), not the blob at
HEAD.

**Fix (additive).** Port CR46-01. Add `rehearsal_problems(text)` to `v61_closing_gate.py`: every
answered item dated `SYNTHETIC_PROVENANCE_DATE` or outside the ruling window, plus the
`REHEARSAL_TEXT` tag. In `_record_check_problems`, append it unless `rehearsal=True`. Then:

```python
def test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it() -> None:
    data = packet.blob_at(g.REPO_ROOT, "HEAD", g.CHECKPOINT_RELATIVE_PATH)   # HEAD, not disk
    assert data == g.CHECKPOINT_PATH.read_bytes()
    text = data.decode("utf-8")
    assert _record_check_problems(text) == []          # now includes rehearsal_problems
    if g.checkpoint_state(text) == "PERFORMED":
        assert g._relay_problems(text, rehearsal=False) == []

def test_the_committed_record_check_holds_over_a_rehearsed_form() -> None:
    for name in g.REHEARSAL_FORMS:
        form = g.rehearse(name)
        assert _record_check_problems(form, rehearsal=True) == [], name
        assert _record_check_problems(form) != [], name      # CR46-01
```

Changing the existing `== []` assertion at `:1057` is a forced assertion change, so it goes to
the developer (governance-test hardening rule). The additive alternative is to leave `:1057`
alone and add a new test that applies `rehearsal_problems` to the real record.

### CR51-C3: A commit after R may rewrite the ruled record, and the chain check passes

**File:** `tests/v61_closing_gate.py:1685-1728` (`ruling_commit_problems`, R = the *first*
commit after F touching the record, "commits after R ... are not examined"),
`tests/test_v61_closing_gate.py:997-999`

**Issue.** R is chosen with `next(... if record in row[2])`, so only the first touch of the record
is held to "the record alone, one parent, the records commit". Any later commit that changes the
record is never examined, whatever else it changes. The record at HEAD is therefore not bound to
the bytes R committed. With CR51-C2 also in place, the content of the ruled record at HEAD is
bound to nothing a developer gave. Phase 46 (`tests/test_v6_closing_gate.py:1553-1585`) used
`_last_touch` (the last commit touching the record), so any later edit became R itself and failed
the "alone, on the ledger commit" rule.

**Failure scenario (in-memory probe).** Input: the simulated valid chain followed by
`('e5'*20, ('f6'*20,), {record, '.planning/STATE.md'})`, a tracking commit that also rewrites the
record. A second input puts `CLAUDE.md` in place of `STATE.md`. Output:

```
rewrite after R: []
rewrite with CLAUDE.md after R: []
```

The existing test asserts the second case is `[]` (`:998-999`). Separately,
`committed_ruling_problems` returns `[]` whenever the record at HEAD is the skeleton again, so a
committed ruling that is later reverted to the skeleton also passes silently.

**Fix (additive).** In `committed_ruling_problems`, add two checks:

- the record's blob at HEAD must equal its blob at R:
  `_committed_blob(head, record) == _committed_blob(R, record)`;
- once any commit after F has touched the record, a skeleton at HEAD is a problem.

Equivalently, add a check that no commit after R touches the record:

```python
later = [row for row in after[ruling + 1:] if record in row[2]]
problems += [f"{row[0][:10]}: changes the record after R" for row in later]
```

The old assertion at `:999` conflicts with this. That is a forced assertion change, so it goes
to the developer. Until it is ruled, add the blob-equality check as a new test.

## Warnings

### CR51-W1: Two allowlist sub-rules are not proven by any plant

**File:** `tests/test_run_service_store_gates.py:2789-2792` (binder binds `namespace` more than
once), `:2766-2767` (attribute named `namespace`), `:2817-2838`

**Issue.** None of the 33 family plants, the 2 attribute plants or the 12 extra-shape plants is
refused by the "binds namespace N times" rule. Measured: `plants refused by the binds-twice rule:
[]`. The rule does fire on a direct plant:
`def _first_refusal(c):\n    namespace = globals()\n    namespace = globals()\n    return
namespace['_first_refusal'](c)` gives `['_first_refusal binds namespace 2 times']`. But deleting
the rule would turn no test red. The same holds for "attribute named namespace". The only disarm
of the whole function is `NAMESPACE_ALLOWLIST_RULE_ARMED`, which returns before any sub-rule
runs, so it cannot show that a particular sub-rule is needed.

**Fix.** Add a plant for each sub-rule, chosen so that the sub-rule alone refuses it, and an
in-memory leg per sub-rule. For example, add a `NAMESPACE_DOUBLE_BIND_RULE_ARMED` flag, assert
the plant is `[]` when the flag is cleared, and assert it is refused again after `undo()`.

### CR51-W2: Pinned outcome lines claim a developer ruling, skip the ruling-claim sweep, and no test checks the claim

**File:** `tests/v61_closing_packet.py:1237-1255` (`PINNED_FORMS_ARMED`, `pinned_form_lines`,
`blank_pinned_forms`), `:689-695`, `:703-721`

**Issue.** The pinned set is the full cross product of 3 outcome words and 40 qualifiers: 120
outcome lines. The packet uses 33 of them. Lines that claim a ruling, such as `developer-accepted
-- accepted by developer ruling`, `carried open by developer ruling` and `open, carried by
developer ruling R50-30`, are blanked before `RULING_CLAIM_RE`. That sweep exists to stop
agent-authored claims that the developer ruled.

Measured with probe `p51-rv1-outcomes.py`: 45 rows use those qualifiers. In 26 of them, the
quoted source holds no `**Option selected (verbatim):**` line. They quote SUMMARYs or
dispositions, for example: CR49-W1..I3, CR50-I1..I5, R50-17, R50-18, CR50R2-W1, CR50R3-*, T-50-114/115/122,
`R50-25 developer-accepted -- accepted by developer ruling` (quoted from 50-15-SUMMARY.md), and
`The 13 known failing ids ... developer-accepted`. Such a claim may be true, but no test binds it
to a developer selection.

The 87 unused combinations include contradictions such as
`developer-accepted -- agent reading, not confirmed by the developer`. A future change to
`OUTCOME_ROWS` could emit one, and `test_each_item_states_one_outcome_per_id` checks only that the
word and the qualifier are each in their list, not that they belong together.

**Fix (additive).**

1. Build `pinned_form_lines` from the rows actually used:
   `{outcome_line(r[1], r[2]) for r in ID_OUTCOMES}`.
2. Add `QUALIFIER_WORDS: dict[str, frozenset[str]]`, which pins the outcome word each qualifier
   allows, and a test for it.
3. Add a test that every row whose qualifier names a developer ruling either has a quote, or an
   `OUT-` quote, from a `*-RULINGS-*.md` or checkpoint record whose body holds an `Option
   selected (verbatim)` line, or names the ruling id it relies on (for example `R49-0n` or
   `R50-nn`) and quotes that ruling block.

### CR51-W3: The packet and its inputs are bound only to the working tree; nothing binds the committed packet (named target 3)

**File:** `tests/v61_closing_packet.py:1623-1735` (`_disk_text`, `ledger_text`, `suite_inputs`),
`tests/test_v61_closing_packet.py:742-807` (`_packet_bytes` reads `PACKET_PATH`), `:854-861`
(`fig_source_problems` accepts the blob "at HEAD or on disk")

**Issue.** `test_review_packet_is_the_renderers_output` compares the packet file on disk with a
render built from the ledger, measurement, mismatch and EMS files on disk. No test reads the
packet blob at HEAD. Scenario: 51-08 writes the two freeze lines to the ledger, runs
`write_packet()`, the tests pass, and only the packet is committed. This tree is never cleaned
(T-1-11), so the uncommitted ledger lines remain and every later run, including the F suite,
stays green. Yet the committed packet's FIG lines name facts that the committed ledger does not
hold. The F freeze stops edits *during* the shards; it does not make the inputs committed. Only
the plans' porcelain-count steps (S7, N0) bound this, and those are process steps, not tests.

**Fix (additive).** Add a test that reads HEAD only, so it holds at every commit and before any
pending commit:

```python
def test_the_committed_packet_is_the_render_of_the_committed_inputs() -> None:
    head = lambda path: g._committed_blob("HEAD", path)
    packet_blob = head(p.PACKET_RELATIVE_PATH)
    rendered = p.render_packet_from(  # same renderer, inputs from HEAD blobs
        ledger=head(p.LEDGER_RELATIVE_PATH), measure=head(g.MEASURE_RELATIVE_PATH),
        mismatch=head(g.MISMATCH_RELATIVE_PATH), ems=head(g.EMS_RECORD_RELATIVE_PATH) or b"")
    assert packet_blob == rendered.encode("utf-8")
```

Here `render_packet_from` is a thin parameterisation of `render_packet` (inputs injected). In
`fig_source_problems`, accept a blob on disk only when HEAD has no blob for the path.

### CR51-W4: The freeze facts are loosely verified, and the packet may stay Pending at F and at the gate

**File:** `tests/v61_closing_packet.py:1615` (`_REVIEW_NAME_RE`), `:1655-1693`
(`freeze_fact_problems`), `tests/test_v61_closing_packet.py:956-962`

**Issue.**

- (a) The "newest review round" is any `51-*.md` file committed at HEAD with one `  critical: 0`
  line in its frontmatter. The check does not verify that it is a REVIEW file, that it is the
  newest round, or that it has no non-zero `blocker:` line (the workflow treats `blocker:` as a
  synonym of Critical). Scenario: naming `51-REVIEW-R2.md` (0 Critical) while `51-REVIEW-R3.md`
  (1 Critical) is committed passes.
- (b) `git show --format= <tick>` succeeds for any object in the store, including a commit not
  reachable from HEAD, and nothing checks that the tick follows the newest review.
- (c) `test_the_freeze_facts_are_pending_or_verified` accepts the Pending state at any time. No
  test fails if F, the records commit and the gate all happen while the packet still reads
  `Pending: recorded in 51-08 ...`. D51-03 requires that the packet quote the tick commit.

**Fix (additive).**

- Require `51-REVIEW(-R[0-9]+)?\.md`.
- Require the named file to be the highest-numbered review committed in the phase directory.
- Refuse any `critical:`/`blocker:` frontmatter line whose value is not 0.
- Require `git merge-base --is-ancestor` equivalence: `rev-list HEAD | grep -x tick`, which the
  guard permits.
- Require the tick commit to come after the commit that added the review file.
- Add a test: once `g.freeze_commit()` is not None, `freeze_facts()` must hold one tick and one
  round.

### CR51-W5: The SELFKEY outcome "fixed" is rendered whatever review finds

**File:** `tests/v61_closing_packet.py:1055`, `tests/test_v61_closing_packet.py:666-670`

**Issue.** R50-27 is hard-coded as `fixed -- fixed in Phase 51 (51-01)`. The only check is that
the earliest commit holding `def namespace_allowlist_problems` has a `test(51-01): ` subject. The
claim is therefore not tied to the freeze facts. CR51-C1 shows the allowlist does not refuse
every escape, so at HEAD the packet states as fixed an item that review shows is open. That is
an agent conclusion, labelled an agent-prepared reading, but it still reaches the gate.

**Fix.** Render the SELFKEY row as `fixed` only when `freeze_fact_problems()` is `[]` and both
facts are recorded. Otherwise render it with an open qualifier, for example
`open, carried to this gate by its source record`, and add a test for both states.

## Info

### CR51-I1: The Phase 51 estimate rows are stale

**File:** `tests/suite_estimates.json` (rows `tests/test_v61_closing_gate.py` 2.7 s / "6
passed", `tests/test_v61_closing_packet.py` 1.29 s / "4 passed")

**Issue.** The packet file now takes about 170 s and the gate file has well over 6 tests. The
shard-3 placement still fits (3074.73 + about 170 is under 3600). The refresh is deferred to 51-08
by R51-19 (10) and R51-21 (8). This is recorded here so that 51-08 does not drop it.

**Fix.** Re-measure both rows in 51-08, as planned.

### CR51-I2: The dynamic namespace site does not check where its key comes from

**File:** `tests/test_run_service_store_gates.py:2516-2521`, `:2700-2705` (`pinned_key`)

**Issue.** The comment says "the one dynamic key is the bare name of the loop target". The code
accepts any `Name` called `predicate_name` inside `_first_refusal`: a parameter, an assignment
or a loop target. Probe: `def _first_refusal(predicate_name): namespace = globals(); return
namespace[predicate_name]()` gives allowlist `[]`, and the inventory equals the pinned shape
row. Today `literal_lookup_problems` catches it ("non-literal lookup key: predicate_name"), so
this is not an escape. But the allowlist's own text overstates what it checks.

**Fix.** Either require that `predicate_name` be bound only as the target of a `for` whose
iterator is a parameter of the binder, or reword the comment to say the data flow is left to
`literal_lookup_problems`.

### CR51-I3: The no-action word list is narrow

**File:** `tests/v61_closing_gate.py:1570-1607`

**Issue.** `RUN_ACTION_WORDS` lacks `propose`, `draft`, `request`, `launch`, `execute`,
`trigger` and `schedule`. `no_action_problems` sweeps labels and descriptions, but not
`QUESTIONS`. The pinned texts pass today. The rule is only as wide as its list.

**Fix.** Add the missing words and their inflections, then sweep `QUESTIONS` outside their spans
as well.

### CR51-I4: Two readers of F can disagree

**File:** `tests/v61_closing_gate.py:1643` (`runs[-1]["run_commit"]`), `tests/v61_closing_packet.py:515-526`
(`measured_pass`)

**Issue.** `suite_shard_tools` writes `measured_pass = built[-1]["pass"]`, so the two readers
agree today. Nothing pins that agreement.

**Fix.** Read `measured_pass` in both places, or assert the two are equal in one test.

### CR51-I5: The EMS record counts every porcelain line, not "exact untracked counts"

**File:** `51-EMS-RECORD.md:18`, `51-EMS-CHECK.py.txt:37-43`

**Issue.** `status --porcelain | wc -l` mixes modified, staged and untracked paths into one
number, while D51-05's wording names untracked counts. The command was adopted verbatim under
R51-14, so this is a disclosure, not a defect. A padded `wc -l` output, as some shells print it,
would make the record MALFORMED, which is a developer stop.

**Fix.** Disclose this in the packet's EMS section, or record the untracked count separately in
a later milestone.

### CR51-I6: `closed_ids` counts Reopen and Fix-later as closed

**File:** `tests/v61_closing_gate.py:613-617`, `:1244-1253`

**Issue.** Under D51-10, a Reopen answer leaves the item open and carries it forward. In this
code, "closed" means "ruled on". The name invites a downstream reader (a tracking tick or a
SUMMARY) to treat reopened ids as done.

**Fix.** Rename the function to `ruled_ids`, or add `open_after_ruling(text)` returning the
REOPENED and FIX_LATER ids, and quote both in 51-11.

## Named targets

### 1. `PINNED_FORMS_ARMED` / `blank_pinned_forms` (R51-18): no syntactic escape, but a semantic one (CR51-W2)

The match is exact: a whole line must equal one member of a frozenset built from fixed strings,
and the forms have no free slot. An agent conclusion, a ruling sentence or a number that is not
exactly one of those strings is never blanked. The `loose` control at
`tests/test_v61_closing_packet.py:685-702` shows that one appended word is swept again.

There are two real weaknesses. First, the set is the full cross product: 120 outcome lines, of
which 87 are unused, including contradictory ones. Second, the forms that are blanked are
themselves ruling claims ("accepted by developer ruling", "carried open by developer ruling").
For 26 of the 45 rows that use them, the quoted source holds no developer selection line. The
blanking is therefore safe as a text match, but it lets the renderer state a developer ruling
that no test binds to a ruling record. **Verdict: the blanking holds as a match; the claims it
admits are not checked. Fix per CR51-W2.**

### 2. `PACKET_PINNED_LINES` and the reworded pending line (R51-20): no escape; the dropped condition is now enforced only in part (CR51-W4)

`## Q11` and `Pending: recorded in 51-08 after review closes (D51-03).` are exact lines with no
free slot. Planted variants (`+ " Again."`, `+ "A"`) are swept again
(`test_the_committed_packet_passes_every_sweep`), so no text can be shaped to escape.

The rewording removes the "at 0 Critical" condition from what the packet says in the Pending
state. `FREEZE_INTRO` does not state it either. The condition lives only in code
(`freeze_fact_problems` requires `  critical: 0`) and in the FIG name
`newest_review_round_critical`, both after the facts are recorded. That code check can be
satisfied by a non-newest or non-REVIEW file, and the packet may legitimately stay Pending through
F and the gate. **Verdict: no escape. The rewording loses a condition the packet should state
while Pending, and the code that replaces it is weaker than D51-03. Fix per CR51-W4. Also
restore the condition in a non-numeric form, for example "...after review closes with no
Critical finding (D51-03).", which avoids the number sweep.**

### 3. Working-tree reads (R51-21): yes, a test can pass on bytes that are never committed (CR51-W3)

The byte-for-byte binding compares the packet file on disk with a render of the ledger and the
records on disk. Neither side is read from HEAD. The derived blocks are the exception: they
require the gate module on disk to equal HEAD. The F freeze stops edits during the shards, but
in this permanently dirty tree an uncommitted ledger or record line survives into F, and the F
suite then passes on it. The committed packet can differ from what a clean checkout of the same
commit would render. Only the plans' porcelain-count process steps bound this. **Verdict: not
bounded by any test. Fix per CR51-W3 with a test that reads HEAD only.**

## Probes (session scratchpad, not committed)

- `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\p51-rv1-allowlist.py`
- `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\p51-rv1-crossgate.py`
- `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\p51-rv1-crossgate2.py`
- `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\p51-rv1-crossgate3.py`
- `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\p51-rv1-record.py`
- `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\p51-rv1-outcomes.py`

Under R50-30, a scratchpad script does not count for a `mitigate` row. If a fix relies on one,
commit it as a `.py.txt` in the phase directory.

Baseline checks at HEAD, in memory:

- the checkpoint record is the skeleton byte for byte and equals its HEAD blob, reads
  `NOT_PERFORMED`, and `gate_problems` gives 25;
- `claude_md_problems(OPENING_COMMIT, "HEAD")` is `[]`;
- `freeze_commit()` is None and `committed_ruling_problems()` is `[]`;
- the store gives allowlist `[]` with its pinned inventory.

---

_Reviewed: 2026-11-07_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
