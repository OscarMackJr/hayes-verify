---
phase: 46-closing-gate-review-packet-blocking-ruling
reviewed: 2026-11-03T05:30:00Z
round: 6
depth: deep
head: 7238d064a9
files_reviewed: 7
files_reviewed_list:
  - tests/v6_closing_gate.py
  - tests/test_v6_closing_gate.py
  - tests/v6_closing_packet.py
  - tests/test_v6_closing_packet.py
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-07-PLAN.md
  - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-08-PLAN.md
findings:
  critical: 0
  warning: 2
  info: 2
  total: 4
status: issues_found
---

# Phase 46: Code Review Report, round 6

**Reviewed:** 2026-11-03, HEAD 7238d064a9
**Depth:** deep. I read the round-5 fix diff (`git diff f40e92a821 7238d064a9`) and every function
it calls in both helper modules and both test files. I traced the new code against 46-07-PLAN.md,
46-08-PLAN.md and 46-01 § Standing rules. I then ran the real 46-07 sequence and the 46-08
sequence, both outcomes, in a fresh scratch clone.
**Files Reviewed:** 7
**Status:** issues_found

## Summary

I measured every figure below myself with `./.venv/Scripts/python.exe`. I did not edit, stage or
commit anything in the repository. The porcelain count was 268 before this file, and HEAD is still
7238d064a9. The scratch outputs are in the session scratchpad under `review-r6\`: `summary.txt`,
`seq-*.txt`, `probe_r6.txt` and `probe_nonascii_temp.txt`.

**No Critical.** No 46-07 or 46-08 step fails, and nothing lets a wrong, stale or agent-authored
record or packet pass. Specifically:

- every Phase 46 test reads 0 failed in every state the brief names, including the real 46-07
  sequence before K and both decline rows;
- every refused R stays refused;
- the packet on disk equals its blob at HEAD and the renderer's output (sha256 `290fa945...dc8f`,
  0 CR).

**What is left.** Both Warnings belong to the class of WR46R5-01: a Phase 46 test that turns red
for good after an ordinary later code change, and can only be repaired by editing a Phase 46 test
after K.

- **WR46R6-01.** This is the fixer's stated limit, E3. It is wider than stated: a later rename or
  removal of *any* of the 18 cited names outside `lifecycle` breaks
  `test_a_later_code_edit_moves_no_k_value`, not just `STOP_CODES`. I tested a 3-line renderer fix
  in memory, and it turns E3 green.
- **WR46R6-02.** IN46R5-02's by-inspection claim, measured. A later rename of `STATES` turns
  `test_py_and_gate_values_are_bound_to_this_repository` red for good (row E4). IN46R5-02's own
  scenario still reproduces (row F).

The round-5 code itself (`_later_shadow`, the wider claim pattern, `-X utf8`,
`NUMBER_SWEEP_LIMITS` and the CJK clause) introduced no new red in any state. The two Info items
are limits of the two sweeps, measured in memory.

## Round-5 findings: closure at HEAD

| Id | Round-5 scenario, re-run at HEAD | Verdict |
|----|----------------------------------|---------|
| WR46R5-01 | **E2** (a later removal of one refusal code, committed after R): `110 passed in 280.01s (0:04:40)`, where round 5 read `1 failed`. **E** (each value +1): `110 passed`. **E3** (a later rename of `STOP_CODES`): both tests WR46R5-01 names pass. The rename leg with `raising=False` passes in E3, where the name is really gone. In the other states it deletes the live name in memory and restores it on `undo()`. The plant reads only `_code_value` (K's value from K on) and `dir(real)`, so a later commit cannot make it equal K's value. | **Closed.** E3 still reads `1 failed` in a third test, the fixer's stated limit. It is wider than stated: WR46R6-01. |
| WR46R5-02 | The ten `CLAIM_FORM_PLANTS_R5` forms are each caught, `_narrowed_plants()` is `[]`, and `test_every_round_four_claim_form_is_caught` asserts 0 matches over the five text sets (green in every state). In memory, the pattern gives 0 matches over the packet's scannable text (`probe_r6.txt`). The lookbehind is fixed-width and case-insensitive under `re.IGNORECASE`. It keeps out `` `NOT YET RULED` `` and only that. | **Closed for the named forms.** Other forms still pass (noun forms, the plural, a soft hyphen): IN46R6-01. |
| IN46R5-01 | `probe_nonascii_temp.py` re-run at HEAD: under `t\u00e9mp` and `t\u00e9mp-\u65e5\u672c`, all three routes print `OK` (renderer report 201 loaded, test-file report 160, command `True`), and nothing is left behind. The new test's roots sit in `%TEMP%` inside a `TemporaryDirectory`. The context manager removes them even when an assertion fails. After the whole clone sequence (22 pytest runs), `%TEMP%` held no `v6t-*` and no `v6-frozen-*` entry. `-I` ignores `PYTHONUTF8`; `-X utf8` is a command-line option and takes effect. | **Closed** |
| IN46R5-02 | **F** (V's four appends left uncommitted after R): `1 failed, 109 passed in 281.51s (0:04:41)`, `FIG planted_py: src/hayes_verify/run_service_lifecycle.py differs from HEAD`. | **Stated, still present, as ruled.** The by-inspection limit beside it is now measured: WR46R6-02. |
| IN46R5-03 | `--collect-only` with 46-07's amended `-k "rehears or gate_fails or record_is_the_skeleton or k_and_r"` gives `23/63 tests collected (40 deselected)`. Among them are the two K/R hold rehearsals and `test_every_record_check_holds_over_every_rehearsed_form`. The committed-record twin `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` is also selected, as T-46-61 says. | **Closed** |
| IN46R5-04 | `NUMBER_SWEEP_LIMITS` is a line of the packet before its first `## ` section. Neither the number, claim nor assessment sweep fires on it. Over the five text sets below, category-Lo letters with a numeric value: 0. In Python 3.12 (Unicode 15.0.0) there are 81 such characters, all CJK ideographs. So no Latin, Cyrillic or other ordinary text can trip the clause. | **Closed.** What the statement says is vague: IN46R6-02. |

The five text sets, with the characters outside ASCII each holds:

- the whole packet: `U+00A7 U+00D7 U+0430 U+2026`;
- its scannable text: `U+00A7`;
- the 152 pinned texts: `U+00A7`;
- the skeleton: `U+00A7 U+2014`;
- the 13 rehearsed forms: `U+00A7 U+2014`.

## The sequence in a scratch clone

**Setup.**

- Clone: `git clone --shared --no-checkout` of this repository into `review-r6\clone`, local only.
  Settings: `core.longpaths true` and `core.autocrlf false`. The `origin` remote was removed
  (`git remote -v` count 0), then 7238d064a9 was checked out.
- Dirty state mirrored for S13, by explicit paths only:
  - the 9 ` M` files, including `CLAUDE.md` (`0555b210...3ee2`) and
    `tests/demo3_run_request_draft.py` (`124adcc7...2e05`);
  - the 26 untracked files under `src`, `tests` and `schemas` (17 porcelain entries).
  - Porcelain count: 26.
- Interpreter: this repository's venv, through a junction. `PYTHONPATH` pointed at the clone's
  `src`, and every run logged `hayes_verify` resolving there.
- Runs: one pytest process at a time, each `-q --tb=short -p tests.aa4_suite_netblock`. "Both" means
  the two Phase 46 files (63 + 47 = 110 tests); "+pins" adds 46-08's two transport pins.
- **The mirror after switches.** After every switch to a branch at L, `CLAUDE.md` and the draft
  were copied from this repository by bytes, and `44-VERIFICATION.md` was written back from its
  blob. Every mirror line logged `0555b210...`, both swap paths ` M`, and porcelain 26.
- Records: every record is synthetic, written by `apply_answers` from `_base_answers()`, and
  existed only in the clone.
- Cleanup: the junction was removed with `rmdir`, the repository venv was checked (`repo venv ok
  3.12.10`), and the clone was deleted.

**46-07, as its plan commits it.**

- Task 1 commits `tests/suite_estimates.json` (the two Phase 46 rows only) and its ledger section
  together.
- Task 2 commits its ledger section.
- The orchestrator then commits `46-07-SUMMARY.md` with appends to STATE.md, ROADMAP.md and
  REQUIREMENTS.md. That commit is K.

| Step | State in the clone | Porcelain | Result (pytest's final line) |
|------|--------------------|-----------|------------------------------|
| A | before K: 7238d064a9, unchanged; Both | 26 | `110 passed in 332.85s (0:05:32)` |
| 07a | 46-07 Task 1: f077ee21 (estimates + ledger); Both | 26 | `110 passed in 304.55s (0:05:04)` |
| 07b | 46-07 Task 2: ee3bfff1 (ledger); Both | 26 | `110 passed in 304.81s (0:05:04)` |
| 07c | 46-07 SUMMARY + STATE, ROADMAP, REQUIREMENTS: 1a0364e7 (= K); Both | 26 | `110 passed in 303.39s (0:05:03)` |
| B | K line on disk, uncommitted. Task 1 verify printed `([], 'NOT_PERFORMED', True, 13, True)`. Step 2 printed `EXIT=0` and ` M tests/demo3_run_request_draft.py`. Both+pins | 27 | `112 passed in 275.00s (0:04:35)` |
| L, no R | L 0f3b087f (ledger alone, on K). `K..HEAD` files: the ledger only; `K..T` `0`. Both | 26 | `110 passed in 274.08s (0:04:34)` |
| R | R 9bbb1c15 (record alone, one parent L, every call answered, dated 2026-11-01). The record has 0 CRs; `git diff --quiet HEAD -- $REC` and `K HEAD -- src` both printed `EXIT=0`. Both+pins | 26 | `112 passed in 276.91s (0:04:36)` |
| past R (D) | on R, these commits, then one uncommitted edit:<br>- 46-08-SUMMARY.md;<br>- S: a new 45 rulings file, appends to 45-VERIFICATION.md, 45-CONTEXT.md, STATE.md and the ledger, and a new schema;<br>- U: the developer's swap committed;<br>- T: a comment-only line in `run_service_lifecycle.py` (4034cf2f);<br>- plus an uncommitted edit of 44-VERIFICATION.md.<br>Both | 25 | `110 passed in 270.19s (0:04:30)` |
| E | D, then V 6e8a6b1c: `REFUSAL_CODES`, `STATES` and `STOP_CODES` each +1, `EXIT_ARGUMENTS_REFUSED = 36`, one more flag-table match. Both | 25 | `110 passed in 271.53s (0:04:31)` |
| E2 | D, then V2 659ff378: `REFUSAL_CODES = REFUSAL_CODES[:-1]`. Both | 25 | `110 passed in 280.01s (0:04:40)` |
| E3 (extra) | D, then V3 6f0b3988: `HALT_CODES = STOP_CODES`, `del STOP_CODES`. Both | 25 | **`1 failed, 109 passed in 262.97s (0:04:22)`**: WR46R6-01 |
| E3, fix in memory | E3, with the scratch plugin `r6_attr_locator` (WR46R6-01's fix, applied in memory; writes no file). Both | 25 | `110 passed in 269.67s (0:04:29)` |
| E4 (extra) | D, then V4 38cca730: `LIFECYCLE_STATES = STATES`, `del STATES`, and its two src readers (`run_service_chain.py`, `run_service_recovery.py`) updated. Both | 25 | **`1 failed, 109 passed in 265.28s (0:04:25)`**: WR46R6-02 |
| F (extra) | D, with V's four appends uncommitted. Both. Reverted by bytes from HEAD afterwards. | 29 | **`1 failed, 109 passed in 281.51s (0:04:41)`**: IN46R5-02, stated |
| decline + SUMMARY | a branch at L, mirror restored; `46-08-SUMMARY.md` (NOT PERFORMED, a test input) committed alone, f52e984a. Both | 26 | `110 passed in 283.22s (0:04:43)` |
| decline + STATE | then `.planning/STATE.md` committed alone, fffa1220. Both | 26 | `110 passed in 283.27s (0:04:43)` |
| R dated 2026-01-01 | a branch at L; R dated SYNTHETIC_PROVENANCE_DATE; gate file | 26 | `1 failed, 62 passed in 60.56s (0:01:00)`: the record test (13 problems). Refused. |
| R relayed | a branch at L; provenance `Relayed by a subagent on 2026-11-01.`; gate file | 26 | `4 failed, 59 passed in 48.76s`. Refused. |
| R with agent prose | a branch at L; one agent sentence after an `**Option selected` line; gate file | 26 | `4 failed, 59 passed in 48.41s`. Refused. |
| R malformed | a branch at L; one `**Question as asked:**` line removed; gate file | 26 | `4 failed, 59 passed in 49.34s` (`NEXT: ruled but never recorded as asked`). Refused. |
| R after a SUMMARY | a branch at L; SUMMARY committed, then R on it; gate file | 26 | `4 failed, 59 passed in 50.89s` (`R's only parent is not the commit recording K`). Refused. |
| R crowded with STATE | a branch at L; the record and STATE.md in one commit; gate file | 26 | `4 failed, 59 passed in 47.74s` (`the ruling commit R touches more than the record`). Refused. |

In the refused rows that read `4 failed`, the failures are the record test (or, for the last two
rows, the R-commit test) and the three rehearsals that run it. Each refused R is refused by more
than one test.

**The passed counts match.** B and R both read 112, as 46-08 Task 2 requires.

**Not run.** As in round 5, I did not run 46-07 Task 2's 1.5 to 2-hour phase-gate pass.

## Warnings

### WR46R6-01: After K, a later rename or removal of any cited constant outside `lifecycle` turns `test_a_later_code_edit_moves_no_k_value` red for good

**File:**
- `tests/test_v6_closing_packet.py:2343-2346`: the before-K leg, which reads the live modules;
- `tests/v6_closing_packet.py:618`: `getattr(PY_MODULES[module_name], name)` in `_py_value`;
- `tests/v6_closing_packet.py:1204`, `:1254` and `:947`: the `except` tuples of `_fig_problems`,
  `figure_problems` and `block_problems`, none of which holds `AttributeError`.

**Issue:** The test's last leg pins the before-K path in every state, after K too. On that path,
`_py_value` reads every py FIG and every py derived block from the imported module. The test
shadows only `run_service_lifecycle` (`STATES=("PLANTED",)`). The 18 other py FIG lines cite names
in `run_service_terminal`, `run_service_entry` and `run_service_request`: `BLOCKED_CODES`,
`STOP_CODES`, `REFUSAL_CODES`, the seven `EXIT_*` names and the rest.

A missing name raises `AttributeError`, which none of the three `except` tuples catches. So the
error escapes `figure_problems`, where it should have become a problem. The leg asserts
`figure_problems(...) != []`, and it errors instead.

The fixer stated this limit for `STOP_CODES` alone, and expected the fix to be a renderer change.
That is right, but the class is every cited name outside `lifecycle`.

**Severity: Warning.** It is in WR46R5-01's class, which round 5 rated Warning and R46-14 ruled to
be fixed:

- no 46-07 or 46-08 step fails;
- the test fails closed;
- but the red is permanent, and repairing it after K means editing a Phase 46 test.

A rename of a cited constant is an ordinary refactor in the next milestone.

**Failure scenario (reproduced, row E3):**

1. After R, commit `HALT_CODES = STOP_CODES` and `del STOP_CODES` in `run_service_terminal.py`.
2. Both files read `1 failed, 109 passed in 262.97s (0:04:22)`:

   ```
   tests\test_v6_closing_packet.py:2345: in test_a_later_code_edit_moves_no_k_value
   tests\v6_closing_packet.py:618: in _py_value
   E   AttributeError: module 'hayes_verify.run_service_terminal' has no attribute 'STOP_CODES'
   ```

3. The red holds at every later commit.

**Fix (before K, smallest, additive):** In `_py_value`, report a missing name as a `LocatorError`.
The three callers already turn that into a problem, so the leg's `!= []` holds, and the before-K
check fails closed with a message instead of a traceback.

```python
    module = PY_MODULES[module_name]
    if not hasattr(module, name):
        raise LocatorError(f"py locator {locator}: {module_name} defines no {name}")
    value = getattr(module, name)
```

I measured this in memory. The scratch plugin `review-r6\plug\r6_attr_locator.py` wraps
`_py_value` the same way, and with it E3 reads `110 passed in 269.67s (0:04:29)`. The renderer's
output does not change while every name exists, so the packet bytes stay `290fa945...dc8f`. The
file still has to be staged, `write_packet()` re-run, and the packet committed with it.

Add a RED with an in-memory leg: `monkeypatch.delattr(terminal, "STOP_CODES")`, then assert that
`figure_problems` of the committed packet holds `FIG stop_codes: py locator ...`. That leg also
covers `raising=False`'s case.

Not fixing it before K is also open to the orchestrator. 46-07 requires only 0 Critical. If so,
state the class (every cited name outside `lifecycle`) in the debt carried to the next milestone,
not just `STOP_CODES`.

### WR46R6-02: After K, a later rename of `STATES` turns `test_py_and_gate_values_are_bound_to_this_repository` red for good

**File:** `tests/test_v6_closing_packet.py:1147-1180`:

- `:1150`: `p.fig_line(..., f"len({STATES_LOCATOR})", ...)` on the live module;
- `:1155`: `STATES=lifecycle.STATES`;
- `:1167-1168`: after `undo()`, the live module is read again.

**Issue:** The test pins the before-K path in every state, and reads `lifecycle.STATES` live
twice. The fix record called this limit "by inspection (not measured)". It is now measured.

A rename of `STATES` needs its two src readers edited too (`run_service_chain.py:54`,
`run_service_recovery.py:184`). That makes it less likely than WR46R6-01's rename, but it is the
same permanent red.

IN46R5-02 (row F) has the same root: the before-K pin also requires the working file to equal
HEAD.

**Failure scenario (reproduced, row E4):**

1. After R, commit `LIFECYCLE_STATES = STATES` and `del STATES` in `run_service_lifecycle.py`,
   with both readers updated.
2. Both files read `1 failed, 109 passed in 265.28s (0:04:25)`, with
   `AttributeError: module 'hayes_verify.run_service_lifecycle' has no attribute 'STATES'`.
3. With WR46R6-01's fix applied, this test is still red: `fig_line` does not catch, so it raises
   `LocatorError` instead.

**Fix (before K, additive, test only):** Bind the binding test to a module that is equal to HEAD
and built from the value the routes check, not to the live name. Apply the plant at the start and
again after each `undo()`:

```python
def _bound_plant(monkeypatch: pytest.MonkeyPatch) -> None:
    """The before-K path over a lifecycle module equal to HEAD: K's STATES from K on."""
    monkeypatch.setattr(p, "evaluation_commit", lambda root: None)
    monkeypatch.setitem(p.PY_MODULES, LIFECYCLE_MODULE, types.SimpleNamespace(
        STATES=_states(), __file__=str((ROOT / LIFECYCLE_PATH).resolve())))
    head = _blob_at(_head(), LIFECYCLE_PATH).encode("utf-8")
    real = p.working_bytes
    monkeypatch.setattr(p, "working_bytes", lambda root, path: head
                        if path == LIFECYCLE_PATH else real(root, path))
```

Then replace `lifecycle.STATES` at `:1155` with `_states()`.

The `working_bytes` plant also closes IN46R5-02, but only if the before-K "differs from HEAD" check
reads through `p.working_bytes`. Confirm that before relying on it. If the check shells out to
`git diff`, plant that call instead, or keep IN46R5-02 stated.

Measure the fix at E4 and F before K.

## Info

### IN46R6-01: The ruling-claim sweep still misses noun forms, the plural and a soft hyphen, and the packet does not state its limits

**File:** `tests/v6_closing_packet.py:1415-1431` (`RULING_VERB_WORDS`, `_SENTENCE_GAP`, `_POSSESSIVE`,
`RULING_CLAIM_RE`)

**Issue:** Measured in memory (`probe_r6.py`). Each of these gives `[]` from `ruling_text_problems`:

- `The developers accepted the service.` (`developer\b` does not match `developers`);
- `The developer's decision was Accept as built.`;
- `The developer\u2019s choice is Accept as built.`;
- `Approval was given by the developer.`;
- `The developer gave approval on review.`;
- `Developer sign-off: given for the service.`;
- `The developer said yes to Accept as built.`;
- `Accept as built is what the developer picked.`;
- `The developer has accept\u00aded the service.` (a soft hyphen inside the verb);
- `The developer\u02bcs ruling is Accept as built.` (U+02BC, a modifier-letter apostrophe);
- `The developer, on review; accepted the service.` (a semicolon ends the sentence, by design).

The number sweep's limits are now stated in the packet. This sweep, the named check for T-1-07
claims, has no such statement.

Two fail-closed effects of the wider gap, also measured:

- the gap crosses markdown table rows: `| developer | x |\n| accepted | y |` matches;
- the passive arm has no `NOT YET` guard: `NOT YET RULED by the developer` matches.

Neither occurs in the packet or in any pinned text at HEAD (0 matches). Both would appear only after
a renderer change, and they fail closed.

**Failure scenario:** A renderer edit before K adds `The developer's decision was Accept as built.`
to an agent-prepared section. `test_the_committed_packet_passes_every_sweep` passes, and the claim
reaches the developer. No such edit is planned: 46-07 changes no code, and the packet is frozen at
K. So this is Info.

**Fix:** Either:

- add one line to the packet beside `NUMBER_SWEEP_LIMITS`, naming what the claim sweep does not
  catch (noun forms such as "decision", "choice" or "approval", other verbs, and characters inside
  a word); or
- widen to `developers?` and a short list of nouns (`decision|choice|selection|approval|sign-off`)
  after the possessive. Measure that over `_claim_sweep_texts()` and `_all_texts()` first, because
  any match in a pinned text is an S12 stop.

### IN46R6-02: `NUMBER_SWEEP_LIMITS` says "a token shaped like a listed id", but the packet lists no shapes

**File:** `tests/v6_closing_packet.py:1506-1510` (`NUMBER_SWEEP_LIMITS`), `:1265-1276` (`ID_SHAPES`)

**Issue:** The statement points to a list the developer cannot see. The packet does not render
`ID_SHAPES`. Several of the shapes are not ids in the ordinary sense. In memory, each of these gives
`[]` from `unmeasured_number_problems`:

- `Closed on 2026-13-14.` (date shape);
- `Phase 13 is closed.`;
- `Closed: v13.14.` (version shape);
- `Closed: deadbee13.` (hex shape with a letter);
- `Closed: T-13-14.`;
- `Closed: AB13-14.`;
- `Closed: CR13R14-01.`.

A reader would take "a listed id" to mean an id the packet lists. A date, a version or a
`Phase <n>` would not read as one.

**Failure scenario:** The developer relies on the stated limits and reads `Phase 13` or a date-shaped
token as swept. No such token holds a planted figure at HEAD (the packet passes the sweep). This is
a gap in the disclosure, not a fail-open in the code.

**Fix:** Name the shapes in the statement, for example: "... a number inside a date, a version
(`v<n>.<n>`), `Phase <n>`, a hex token of seven or more characters, or a token shaped like a
finding, ruling, decision or threat id, whether or not it exists ...". Then re-render the packet
in the same commit. The test's `words` legs need the new phrases.

## Not raised

- **`-X utf8` changes the child's default encoding** for `open()` as well as stdout. The py FIG
  programs only import a module and print a length or an integer. In every state, the K command
  route reproduced the packet value (`test_one_figure_command_of_each_kind_reproduces_its_value`
  green), so nothing the routes read depends on it.
- **The non-ASCII temp test changes `tempfile.tempdir`**, a process global, only through
  `monkeypatch`, and undoes it inside the loop. The context manager removes its roots even when an
  assertion fails. On a UTF-8 code page its disarm leg is skipped, as stated.
- **The CJK clause matches only the 81 numeric CJK ideographs.** Simplified `\u4e24` ("two") is not
  among them and passes. That belongs with the stated words limit.
- **46-07 Task 1's `NEWEST` assertion** reads this file: one line matches `^  critical: `, and it
  reads `  critical: 0`.

---

_Reviewed: 2026-11-03_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
_Round: 6_
