---
phase: 46-closing-gate-review-packet-blocking-ruling
reviewed: 2026-11-02T00:00:00Z
round: 4
depth: deep
head: 89d25d0a2b
files_reviewed: 6
files_reviewed_list:
  - tests/v6_closing_gate.py
  - tests/test_v6_closing_gate.py
  - tests/v6_closing_packet.py
  - tests/test_v6_closing_packet.py
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-08-PLAN.md
findings:
  critical: 1
  warning: 2
  info: 5
  total: 8
status: issues_found
---

# Phase 46: Code Review Report, round 4

**Reviewed:** 2026-11-02, HEAD 89d25d0a2b
**Depth:** deep. I read both helper modules and both test files around every round-3 change. I
traced the round-3 fix commits 82f167b841..0f82b2e73d against 46-08-PLAN.md and 46-01 § Standing
rules. I ran the real 46-08 sequence, including its decline path, in a fresh scratch clone.
**Files Reviewed:** 6
**Status:** issues_found

## Summary

I measured everything below myself with `./.venv/Scripts/python.exe`. I did not edit, stage or
commit anything in the repository. The porcelain count was 268 before this file and 269 after it,
and HEAD is still 89d25d0a2b. An earlier round-4 attempt left a clone under the scratchpad's
`review-r4\`. I removed its venv junction with `rmdir`, deleted it, and started again. Its four
`seq-*.txt` files are kept under `review-r4\old\` and are not used as evidence here.

The probes are in the session scratchpad under `review-r4\`. They are in-memory and read-only on
the repository:

- `probe_frozen.py` and `probe_frozen2.py` test the WR46R3-02 subprocess;
- `probe_sweeps.py`, `probe_sweeps2.py` and `probe_claim_fix.py` test the sweeps;
- `probe_variants.py` tests record variants.

The `sim_*.py` scripts write only into the clone.

**Round-3 fixes.** CR46R3-01 is closed on the ruled path. WR46R3-02 is closed for byte-only code
edits. I tested the subprocess design adversarially and found no fail-open in it (details under
WR46R4-01 and IN46R4-02..04).

**The new Critical.** The rehearsal that closed CR46R3-01 adds a trap on the other compliant
outcome of 46-08. If the developer declines to be asked, 46-08 step 13 commits `46-08-SUMMARY.md`
after L. From that commit on, `test_the_k_and_r_tests_hold_over_a_ruled_head` fails, every time
(CR46R4-01, reproduced). This is the Phase 39 trap again: one answered state was rehearsed, and
another compliant state was not.

## The 46-08 sequence in a scratch clone

**Setup.**

- Clone: `git clone --shared --no-checkout` of this repository into `review-r4\clone`, local only.
- Settings: `core.longpaths true` and `core.autocrlf false`. The `origin` remote was removed, then
  0f82b2e73d's child 89d25d0a2b was checked out.
- The repository's dirty state was mirrored into the clone, so that S13 holds there as it does
  here:
  - the 9 ` M` files, including `CLAUDE.md` (sha256 `0555b210...3ee2`) and
    `tests/demo3_run_request_draft.py`;
  - every untracked file under `src`, `tests` and `schemas` (17 porcelain entries).

- Interpreter: this repository's venv, through a junction that is removed at the end.
  `PYTHONPATH` pointed at the clone's `src`.
- Each full run is 46-08's own command: both Phase 46 files plus the two transport pins, in one
  pytest process with `-p tests.aa4_suite_netblock`.
- Every record is synthetic: written by `apply_answers` from `_base_answers()`. It is a test input
  and exists only in the clone.

| Step | State in the clone | Result (pytest's final line) |
|------|--------------------|------------------------------|
| A | 89d25d0a2b, unchanged (both Phase 46 files only) | `98 passed in 341.96s (0:05:41)` |
| B | Task 1 step 1: the ledger on disk holds `**Freeze commit K:** 89d25d0a2b...`, uncommitted. The amended step 2 prints `EXIT=0` and ` M tests/demo3_run_request_draft.py`. Task 1's verify prints `([], 'NOT_PERFORMED', True, 13, True)` and exits 0. | `100 passed in 266.94s (0:04:26)` |
| C | L 23f5e0198b (the ledger alone, on K). Step 8's three proofs: the ledger path only, `0`, `EXIT=0`. Then R 6b71e3090d: the record alone, on L, every call answered, dated 2026-11-01. Both after-R checks pass: the record holds 0 carriage returns, and `git diff --quiet HEAD -- $REC` and `"$K" HEAD -- src` both print `EXIT=0`. | `100 passed in 261.93s (0:04:21)` |
| D | C, then S 5585a943: a new 45 rulings file, appends to 45-VERIFICATION.md, 45-CONTEXT.md, STATE.md and the ledger, and a new schema. Then T 2f86850a: a comment-only line appended to `run_service_lifecycle.py`. Plus an uncommitted edit of 44-VERIFICATION.md. | `100 passed in 335.57s (0:05:35)` |
| E | D, then V b1c91af1: a later value change, `REFUSAL_CODES + ("SVC_LATER_PLANTED",)` appended to `run_service_request.py`, committed | `3 failed, 97 passed in 263.12s (0:04:23)`: `test_every_figure_traces_to_its_source`, `test_the_service_figures_are_read_at_k_alone` and `test_service_figures_are_derived_by_code` (WR46R4-01) |
| Decline | A branch at L. Step 13 of the decline path: the record stays the skeleton, and `46-08-SUMMARY.md` is committed (f2d863f6). Gate file only. | `1 failed, 60 passed in 27.46s`: CR46R4-01 |
| R dated 2026-01-01 | A branch at L. R holds the same record, dated SYNTHETIC_PROVENANCE_DATE. Gate file only. | `1 failed, 60 passed in 26.22s`: `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` (13 rehearsal problems). Refused, as designed. |
| R agent-authored | A branch at L. R holds the record with one provenance line rewritten to `Relayed by a subagent on 2026-11-01.` Gate file only. | `2 failed, 59 passed in 24.48s`: the on-disk record test (2 record problems), and `test_the_k_and_r_tests_hold_over_a_ruled_head`, which runs it. Refused. |
| R malformed | A branch at L. R holds the record with one agent sentence added inside a ruling body. Gate file only. | `2 failed, 59 passed in 24.69s`: the same two tests (1 record problem). Refused. |

So the ruled sequence holds:

- Step C has the same passed count as step B, as 46-08 Task 2's acceptance requires.
- Later commits and working edits outside the frozen surface move nothing (D). That includes a
  byte change to a cited code module.
- A synthetic, agent-authored or malformed R is refused. In memory (`probe_variants.py`), a
  record dated before the window, after today or on an impossible date is refused too. So is a
  record with a provenance line removed, a heading suffix, the rehearsal tag or a label that was
  not offered. A partial ruling of call 1 passes, as D46-04 allows.

**Lines 120 and 143 of 46-08-PLAN.md.** Run as written:

- In the repository, the amended command prints `EXIT=0` and the status line prints
  ` M tests/demo3_run_request_draft.py`. The old command prints `EXIT=1`.
- In the clone, before and after the K line was written, the same commands print the same two
  lines.
- Line 143's acceptance is satisfied as written.

## Round-3 findings: closure at HEAD

| Id | Round-3 scenario, re-run at HEAD | Verdict |
|----|----------------------------------|---------|
| CR46R3-01 | The record-branch leg now reads K (`_freeze_commit_for_test`). After R, clone step C reads `100 passed`, the same count as step B; in round 3 it was `1 failed`. | **Closed** on the ruled path. The new rehearsal leg fails on the decline path: CR46R4-01. |
| WR46R3-01 | Lines 120 and 143 print `EXIT=0` and ` M tests/demo3_run_request_draft.py` in the repository and in the clone (above). | **Closed** |
| WR46R3-02 | Clone step D commits a comment-only edit to `run_service_lifecycle.py` after R: `100 passed`. In round 3 this gave 4 failures. Adversarial checks of the subprocess are below. | **Closed for byte-only changes.** A later *value* change still turns the packet tests red: WR46R4-01. |
| WR46R3-03 | Both round-3 plants (`::items_13_of_14` and `::items_13_of_14_fixed`) are now reported by `unmeasured_number_problems`. | **Closed** |
| WR46R3-04 | Each round-3 form is now reported by `ruling_text_problems`: `has accepted`, `already approved`, `Accepted by the developer`, `chose`. No pinned text (152 texts), no rehearsed record's agent-authored parts and nothing in the committed packet trips the widened pattern (`probe_sweeps2.py`). The 13-14 `**Option selected` matches in a whole ruled record are expected and harmless, because no test sweeps the record with this pattern. | **Closed for the forms R46-10 named.** `little risk`, `pick` and `agree` were left out because R46-10's question did not name them; I do not re-raise them. Other bypass forms: WR46R4-02. |
| IN46R3-01 | `１３ of １４` is reported. `Thirteen of fourteen` passes, which is the stated limit. | **Closed for decimal digits.** Other numeral forms pass: IN46R4-01. The words limit is stated only in the fix record, not in the packet. |
| IN46R3-02 | `blob_at` uses `git cat-file blob`, and the `rev-parse` calls use `--verify`. The only remaining `git show` (`_commit_files`) names a commit and no path. | **Closed** |
| IN46R3-03 | `test_the_packet_and_record_on_disk_are_their_committed_copies` exists and is green in steps B, C and D, and on the decline branch. | **Closed** |
| IN46R3-04 | The `write_packet` docstring states the order: stage, render, commit. | **Closed as a stated limit.** 46-07's fix-commit rule is not amended: IN46R4-05. |
| IN46R3-05 | Not re-raised, as directed (disclosure only). | n/a |

## The WR46R3-02 design, tested adversarially

| Probe | Result |
|-------|--------|
| Values are K's, not HEAD's | Clone step E: V changes `REFUSAL_CODES` after K. At V, HEAD's `REFUSAL_CODES` has 22 entries. The first assertion of `test_every_figure_traces_to_its_source`, `figure_problems(rendered) == []`, still passes, and so do `test_review_packet_is_the_renderers_output` and `test_the_committed_packet_passes_every_sweep`. So the renderer read 21 from K's tree. Only the test file's independent routes fail (WR46R4-01). |
| Imports from the tree alone | `files` names all 5 modules under the temp tree. 201 modules were loaded, none outside the tree, the venv or the base interpreter. The editable `_editable_impl_hayes_verify.pth` appends this repository's `src` after the tree, so a module missing from K is caught by the `loaded` check rather than silently resolved. |
| Environment | With `PYTHONPATH=<repo>/src` and `PYTHONSTARTUP=<gate module>` set in the parent, `frozen_binding_problems` returns `[]`, because `-I` ignores both. A non-ASCII temp dir (`témp-日本`) and one containing a space and `;` both build. |
| Cache | Keyed by `(root, commit)`, with no leakage between commits. The tests that disarm the binding call `build_frozen_report`, not the cached wrapper, so a disarmed report is never cached. Symbolic revisions are accepted and cached: IN46R4-02. |
| Temp dir | The tree is gone after each build (`exists after: False`), and no `v6-frozen-*` is left behind. Under the scratchpad temp the tree root is 151 characters and the longest of the 564 written paths is 251. With a tree root of 273 characters, the build fails with WinError 267: IN46R4-03. |
| Network and ../ems | No `socket`, `ssl`, `http` or `asyncio` module is loaded; `urllib.parse` is. Nothing at import time reads `../ems`: the EMS paths in `demo0_authority_record.py` are inside functions. The subprocess runs outside the netblock and outside the AA4 confinement gate: IN46R4-04. |
| Representation | 12 constants (frozensets and dicts) raise at K but work before K. The packet cites none of them, and `test_a_later_code_edit_moves_no_k_value` rehearses K-mode rendering before K, so a citation that worked only before K would fail before the freeze. No finding. |

## Critical Issues

### CR46R4-01: After a declined checkpoint, any later commit turns `test_the_k_and_r_tests_hold_over_a_ruled_head` red for good

**File:** `tests/test_v6_closing_gate.py:1742-1743` (`_plant_ruled_sequence` plants R on whatever
HEAD is), with the failure at `:1811` (`assert _sim_failures() == {}`)

**Issue:** `_plant_ruled_sequence` plants a ruled R whenever the record at HEAD is the skeleton,
with `sequence.top` as its parent. That is correct before K, and between K and L, where `top` is K
or the planted L. It is wrong once L exists and other commits follow it while the record stays
unruled. The planted R's parent is then not L, so `_ruling_commit_problems(K)` reports
`RULING_PARENT_PROBLEM`. `test_the_ruling_commit_follows_the_freeze_ledger_commit` fails inside
`_sim_failures`, and so the test fails.

46-08 names that state as compliant twice:

- line 178: "If the developer declined to be asked: there is no R";
- step 13: "The orchestrator writes `46-08-SUMMARY.md`".

D46-04 adds: "the phase may close with an honest record". The plan's third outcome, "the plan
remains halted at this task", reaches the same state at the first commit of any later work.

**Failure scenario (reproduced in the scratch clone):**

1. K = 89d25d0a2b.
2. L 23f5e0198b holds the ledger alone, on K.
3. The developer declines. The record stays the skeleton. The orchestrator commits
   `46-08-SUMMARY.md` (f2d863f6, a synthetic summary, clone only).
4. `pytest tests/test_v6_closing_gate.py` reads `1 failed, 60 passed in 27.46s`:

   ```
   FAILED tests/test_v6_closing_gate.py::test_the_k_and_r_tests_hold_over_a_ruled_head
   {'test_the_ruling_commit_follows_the_freeze_ledger_commit': "assert ['2e2e2e2e2e:... recording K'] == []"}
   ```

Why this matters:

- The red is permanent: it holds at every later commit while the record stays unruled.
- Repairing it means editing a Phase 46 test after K, which is a developer stop (D46-12).
- An honest NOT PERFORMED close of v6.0 would ship a red suite.
- Nothing before K catches it. The rehearsal plants only the ruled sequence, and the 46-07
  rehearsal (`-k "rehears or gate_fails or record_is_the_skeleton"`) never builds a commit after
  L.

**Fix (before K):** Plant R only where R can still follow: on L, or on the planted L. Then add a
decline-path rehearsal, whose RED is the current code.

```python
def _plant_ruled_sequence(monkeypatch, record: bytes) -> _Sequence:
    ...
    holder = _first_holder(ledger, line)
    if holder is None:
        sequence.plant(SIM_LEDGER_COMMIT, {...})
    if _blob_at(head, path) == skeleton and sequence.top in (holder, SIM_LEDGER_COMMIT):
        sequence.plant(SIM_RULING_COMMIT, {path: record})
    ...

def test_the_k_and_r_tests_hold_over_a_ruled_head(monkeypatch) -> None:
    ruled = g.rehearse("all_accept").encode("utf-8")
    sequence = _plant_ruled_sequence(monkeypatch, ruled)
    assert _sim_failures() == {}
    if SIM_RULING_COMMIT not in sequence.parents and _blob_at(_head(), path) == skeleton:
        return  # declined (46-08 step 13): no R can follow L; the unruled tests hold above
    ...

def test_the_k_and_r_tests_hold_after_a_decline(monkeypatch) -> None:
    # plant L (when absent), then SIM_LATER_COMMIT holding a 46-08-SUMMARY.md and no record;
    # route the readers as _plant_ruled_sequence does; assert _sim_failures() == {}
```

`test_the_ruled_head_rehearsal_is_load_bearing` ends with `assert _record_problems(head) != []`.
Give it the same early return, or it fails on the decline path once R is no longer planted there.
Then re-run every test that reads K, R or HEAD over three planted states: the ruled R, a decline
commit after L, and a commit after R.

## Warnings

### WR46R4-01: After K, a later change to a cited run_service *value* still turns the packet tests red for good

**File:** `tests/test_v6_closing_packet.py:938-966` (`_service_expected` reads the imported
modules and the working bytes of `run_service_entry.py`), `205-215` and `236-241`
(`_independent_value` and `_import` for `py` FIGs), `117`, `126`, `912` and `1032` (the `STATES`
legs read `lifecycle.STATES`); `tests/v6_closing_packet.py:35-40` (the module imports the four
run_service modules at import time); the `py` FIG commands (`fig_command`, `:1114-1123`) import
the installed package.

**Issue:**

- WR46R3-02 moved the renderer's own `py` and `gate` values onto K's tree, and that holds.
- The test file's independent routes still read live code. `SERVICE_FIGURES` (21 pinned counts) is
  compared with `_service_expected()`, which reads `len(request.REFUSAL_CODES)` and the like from
  the imported modules. Each `py` FIG is compared with `getattr(_import(...), ...)`.
- So from K on, any change to a cited value makes these tests red, and re-rendering cannot fix
  them, because the packet is frozen at K. Cited values include a lifecycle state, a code, an exit
  code or a `--flag` in the entry module's flag tables. That is the ordinary shape of the next
  milestone's first run_service change.
- Renaming or removing one of the four modules breaks collection of both packet files, because
  `v6_closing_packet` imports them at module level.

The fix record states this residual. R46-10's question named the consequence ("the next
milestone's first src edit forces a Phase 46 test change"), and the developer chose a fix over
debt. The fix closes only the byte-only half of that consequence.

**Failure scenario (reproduced in the scratch clone, step E):** after R, S and T, commit V, which
appends `REFUSAL_CODES = REFUSAL_CODES + ("SVC_LATER_PLANTED",)` to `run_service_request.py`.
The run reads `3 failed, 97 passed in 263.12s (0:04:23)`:

- `test_every_figure_traces_to_its_source` fails in `_check_fig` (line 247) with
  `AssertionError: refusal_codes`.
- `test_the_service_figures_are_read_at_k_alone` (line 1013) and
  `test_service_figures_are_derived_by_code` (line 1024) fail on
  `SERVICE_FIGURES == _service_expected()`.

The renderer's own checks all pass. The red stays at every later commit.

**Fix:** Pick one of two options.

- **Read the independent routes from K's tree too, by a route that does not share
  `FROZEN_PROGRAM`.** For example, the test file can run its own `-I` program over its own export
  of K's `src`. Alternatively, read each constant from K's blob with `ast`: find the module-level
  assignment and count its elements. For `_service_expected`, use the `command_flags` regex over
  `reader.read_blob_bytes` at K instead of over the working file. Keep the before-K path as it is.
  Import the run_service modules lazily, inside the before-K branch.
- **Or carry it as debt.** Record the residual in the 46-08 SUMMARY and at the v6.0 close: "the
  first run_service value change of the next milestone must re-pin `SERVICE_FIGURES` and the `py`
  FIG checks". Only the developer can choose this, because R46-10 chose to fix it.

### WR46R4-02: The ruling-claim sweep still misses a comma, a possessive, three words and a missing article

**File:** `tests/v6_closing_packet.py:1373-1382` (`RULING_VERBS`, `RULING_CLAIM_RE`)

**Issue:** The pattern allows up to two bare words between "the developer" and the verb, and the
passive form only when nothing stands between the verb, "by" and "the developer". Each of these
gives `[]` from `ruling_text_problems`, `assessment_problems` and `unmeasured_number_problems`
(`probe_sweeps.py`):

- `The developer, on review, accepted the service.`
- `The developer has now formally accepted the service.`
- `The developer's ruling is Accept as built.`
- `Developer accepted the service.`
- `Accepted, by the developer, on review.`
- `The developer signed off on the service.` and `The developer opted for Accept as built.`

These are T-1-07 claims that the developer ruled, and this sweep is their named check. Each round
has widened a word list and the next round has found a neighbouring form. The second item above is
the most natural wording an agent would use for a claim.

**Failure scenario:** A renderer edit adds `The developer's ruling is Accept as built.` to the
debt section. `test_the_committed_packet_passes_every_sweep` passes, and the byte binding accepts
the edit.

**Fix:** Make the check sentence-scoped instead of word-counted. The candidate below was measured
with `probe_claim_fix.py`. It catches all six forms above and the four round-3 forms. It gives no
match in the committed packet's scannable text or in any of the 152 pinned texts:

```python
RULING_VERBS = (r"(?:rules|ruled|ruling|accepts|accepted|selects|selected|approves|approved"
                r"|decides|decided|chooses|chose|chosen|picks|picked|agrees|agreed|opts|opted"
                r"|signed off)")
RULING_CLAIM_RE = re.compile(
    rf"\bdeveloper(?:'s)?\b[^.;\n]{{0,60}}?\b{RULING_VERBS}\b"
    rf"|\b{RULING_VERBS}\b[^.;\n]{{0,20}}?\bby\b[^.;\n]{{0,10}}?\bdeveloper\b"
    r"|^\*\*(?:Option selected|Options selected|Selected)",
    re.IGNORECASE | re.MULTILINE,
)
```

`pick`, `agree` and `ruling` widen what R46-10 named. Ask before adding them, or leave them out and
keep the punctuation and possessive forms, which are the same claim shapes R46-10 ruled on. The
skeleton's own header contains "developer's ruling". The pattern is applied only to packet text and
pinned texts, never to the record. Keep it that way, or the header trips it.

## Info

### IN46R4-01: The number sweep passes made-up ids and non-decimal numerals

**File:** `tests/v6_closing_packet.py:1244-1256` (`ID_SHAPES`, `DIGIT_RE`)

**Issue:** `unmeasured_number_problems` gives `[]` for each of these (`probe_sweeps*.py`):

- `Debt closed: FIXED-13 of TOTAL-14.`
- `Items: DONE-13, OPEN-01.`
- `Closed items: T-13-14.`
- `Closed: v13.14 of the debt.`
- `Closed: SHARD-13 of SHARD-14.`
- `Items closed: 13a0000 of 14b0000.`
- `①③ of ①④`
- `¹³ of ¹⁴`
- `Ⅻ of Ⅼ`

The id shapes are removed whether or not the id exists. That is the same gap WR46R3-03 closed for
node ids. `\d` does not match the Unicode `No` and `Nl` numerals.

**Fix:**

- Remove an id-shaped token only when it occurs in a known-id set, the way `References` does for
  node ids. The set can be the ids found in the Phase 40-46 planning files at the evaluation
  commit.
- Add `any(ch.isnumeric() for ch in swept)` beside `DIGIT_RE`.
- Alternatively, state both limits in the packet's opening line, next to the stated words limit.

### IN46R4-02: `frozen_report` and `write_frozen_tree` accept a symbolic revision and cache it forever

**File:** `tests/v6_closing_packet.py:380-383`, `453-456`

**Issue:** The docstring says the report is computed "once per full commit". Nothing enforces that:

- `p.frozen_value(root, "HEAD", ...)` and a 10-hex prefix both return a value (measured: `9`, and
  `CacheInfo(misses=2, currsize=2)`).
- The `ls-tree` call goes through the cross-call `_git` cache.
- So a caller that passes `HEAD` would read a stale tree after HEAD moves.

No caller passes one today: `at` always comes from `freeze_commit` or a full id.

**Fix:** In `write_frozen_tree` and `frozen_report`, add `if not re.fullmatch(r"[0-9a-f]{40}",
commit): raise LocatorError(...)`.

### IN46R4-03: The frozen subprocess fails once the temp path is long

**File:** `tests/v6_closing_packet.py:431-439` (`cwd=tree`)

**Issue:** Measured with `tempfile.tempdir` set two levels below the scratchpad temp, giving a tree
root of 273 characters: the build raised `NotADirectoryError: [WinError 267] The directory name is
invalid`. All the writes succeeded first, because `LongPathsEnabled` is 1 on this machine.

- CreateProcess limits the working directory to MAX_PATH even when `LongPathsEnabled` is 1. So
  `cwd=tree` fails once the tree root reaches about 258 characters.
- Under the scratchpad temp the tree root is 151 characters, and the longest written path is
  already 251.
- So a machine without `LongPathsEnabled` fails on the writes once the temp root is about 9
  characters longer than the scratchpad's.

- It fails closed: every K-mode packet test turns red. It is still a dependence on the
  environment that the tests do not name.

**Fix:**

- Drop `cwd=tree`. `-I` already keeps the working directory off `sys.path`. Alternatively use
  `cwd=root`.
- Create the tree under a short root, `tempfile.mkdtemp(prefix="v6k-", dir=<short>)`.
- Refuse with a clear `LocatorError` when the tree root plus the longest name exceeds 240.

### IN46R4-04: The frozen subprocess runs outside the netblock and outside the AA4 confinement gate

**File:** `tests/v6_closing_packet.py:9-12` (module docstring) and `:316-349` (`FROZEN_PROGRAM`)

**Issue:**

- The module docstring says nothing here is network-capable.
- The subprocess imports 201 modules of K's tree, and `-p tests.aa4_suite_netblock` does not reach
  it.
- `test_aa4_suite_offline.py` confines only `aa4_*` files.
- Measured: no `socket`, `ssl`, `http` or `asyncio` module is loaded. Only `urllib.parse` is.
- So the property holds today only because no module of K's tree does network work at import.
  Nothing tests it.

**Fix:** Start `FROZEN_PROGRAM` with `import aa4_suite_netblock;
aa4_suite_netblock.install_network_block()`, imported from `tree/tests`. Alternatively, have the
report refuse any loaded `socket`, `ssl` or `http` module, and add a planted leg.

### IN46R4-05: The IN46R3-04 staging order is stated only in a docstring

**File:** `.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-07-PLAN.md:53`
(outside the review list; cited because 46-07 is the next plan to touch the packet)

**Issue:** The fix-commit rule reads "re-runs `write_packet()` and commits the packet in the same
commit". It does not say "stage first". A 46-07 fix that adds a file under `schemas` or a cited
`40-45` phase directory, then renders before staging, cites a tree id that no commit holds.
`test_review_packet_is_the_renderers_output` catches this as a red commit, so it fails closed.

**Fix:** Amend the rule, line-neutrally: "stage, then `write_packet()`, then commit".

---

_Reviewed: 2026-11-02_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
_Round: 4_
