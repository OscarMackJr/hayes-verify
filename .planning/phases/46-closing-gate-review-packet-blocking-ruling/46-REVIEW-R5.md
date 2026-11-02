---
phase: 46-closing-gate-review-packet-blocking-ruling
reviewed: 2026-11-02T23:45:00Z
round: 5
depth: deep
head: d949d6c2cd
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
  info: 4
  total: 6
status: issues_found
---

# Phase 46: Code Review Report, round 5

**Reviewed:** 2026-11-02, HEAD d949d6c2cd
**Depth:** deep. I read the round-4 fix diff (89d25d0a2b..d949d6c2cd) and every function it calls in
both helper modules and both test files. I traced the new code against 46-07-PLAN.md, 46-08-PLAN.md
and 46-01 § Standing rules. I ran the real 46-07 sequence and then the 46-08 sequence, both its
outcomes included, in a fresh scratch clone.
**Files Reviewed:** 7
**Status:** issues_found

## Summary

I measured every figure below myself with `./.venv/Scripts/python.exe`. I did not edit, stage or
commit anything in the repository. The porcelain count was 268 before this file and 269 after it,
and HEAD is still d949d6c2cd.

An earlier round-5 attempt was stopped before it wrote a report. Its clone held 9 extra branches and
leftover commits (HEAD a1b10981), so I did not reuse it. I removed its venv junction with `rmdir`,
deleted it, and moved its outputs to `review-r5\old\`. Nothing from them is cited here. Every
figure below comes from this attempt's own runs: `seq-*.txt` and `summary.txt` (pass 1) and
`seq2-*.txt` and `summary2.txt` (pass 2), all in the session scratchpad under `review-r5\`.

**No Critical.** Neither 46-07 nor 46-08 has a step that fails, and nothing lets a wrong, stale or
agent-authored record or packet pass. Specifically:

- every Phase 46 test reads 0 failed in each state the brief names, including the real 46-07
  sequence before K;
- every refused R stays refused;
- two placements of R that the round-4 code does not plant are refused as well: R after a SUMMARY,
  and R crowded with tracking.

**What the new code broke.** Two of the round-4 fixes repeat the pattern of earlier rounds: each
introduces a narrower form of the fault it closed.

- **WR46R5-01.** The fix-up 9b75e4972e still compares with live values. A later commit that
  *removes* one refusal code turns `test_the_k_route_is_load_bearing` red for good (reproduced).
- **WR46R5-02.** The adapted ruling-claim pattern no longer catches forms that the round-3 pattern
  caught: an all-capitals claim, and a claim broken across a line.

## The sequence in a scratch clone

**Setup.**

- Clone: `git clone --shared --no-checkout` of this repository into `review-r5\clone`, local only.
  Settings: `core.longpaths true` and `core.autocrlf false`. The `origin` remote was removed, then
  d949d6c2cd was checked out.
- Dirty state mirrored for S13, by explicit paths only:
  - the 9 ` M` files, including `CLAUDE.md` (sha256 `0555b210...3ee2`) and
    `tests/demo3_run_request_draft.py` (`124adcc7...2e05`);
  - the 17 untracked entries under `src`, `tests` and `schemas`.
  - Porcelain count: 26.
- Interpreter: this repository's venv, through a junction removed at the end. `PYTHONPATH` pointed
  at the clone's `src`, and `hayes_verify` resolved there in every run.
- Runs: one pytest process at a time, each with `-p tests.aa4_suite_netblock`. "Both" means
  `tests/test_v6_closing_gate.py tests/test_v6_closing_packet.py`; "+pins" adds 46-08's two
  transport pins.
- Records: every record is synthetic, written by `apply_answers` from `_base_answers()`, and
  exists only in the clone. The clone and the junction were removed at the end.

**46-07, as its plan commits it.**

- Task 1 commits the two estimate rows and its ledger section together. The rows were set to
  `63 passed in 61.48s (0:01:01)` and `43 passed in 216.80s (0:03:36)`, and their `seconds`
  match those lines under `load_estimates`' rule.
- Task 2 commits its ledger section.
- The orchestrator then commits `46-07-SUMMARY.md` together with appends to STATE.md, ROADMAP.md
  and REQUIREMENTS.md.
- The brief also names `tests/suite_shards.json`. 46-07-PLAN.md does not: its `files_modified` and
  its Task 1 acceptance ("no other file outside the ledger changed") exclude it. So I ran the shard
  change separately, as row 07s.

| Step | State in the clone | Result (pytest's final line) |
|------|--------------------|------------------------------|
| A | d949d6c2cd, unchanged; Both | `106 passed in 294.88s (0:04:54)` |
| 07a | 46-07 Task 1: bf5d3a0d (`tests/suite_estimates.json` + ledger); Both | `106 passed in 294.12s (0:04:54)` |
| 07b | 46-07 Task 2: 4172b3c3 (ledger); Both | `106 passed in 279.98s (0:04:39)` |
| 07c | 46-07 SUMMARY + tracking: aa50f23e (= K); Both | `106 passed in 281.34s (0:04:41)` |
| 07s | brief's variant: bf5d3a0d + `suite_shards.json` seconds (77f715fa); Both; pass 2 | `106 passed in 279.16s (0:04:39)` |
| B | K line on disk, uncommitted. Task 1 verify printed `([], 'NOT_PERFORMED', True, 13, True)`. Step 2 printed `EXIT=0` and ` M tests/demo3_run_request_draft.py`. Both+pins | `108 passed in 247.35s (0:04:07)` |
| L, no R | L 44058e6f (ledger alone, on K). `K..HEAD` files: the ledger only; `K..T` `0`. Both | `106 passed in 252.95s (0:04:12)` |
| C (R) | R c201f36e (record alone, on L, every call answered, dated 2026-11-01). The record holds 0 CRs; `git diff --quiet HEAD -- $REC` and `K HEAD -- src` both printed `EXIT=0`. Both+pins | `108 passed in 251.42s (0:04:11)` |
| D (past R) | Five commits on R, then one uncommitted edit:<br>- 46-08-SUMMARY.md (46b6d3b4);<br>- S: a new 45 rulings file, appends to 45-VERIFICATION.md, 45-CONTEXT.md, STATE.md and the ledger, and a new schema (dbc047cb);<br>- U: the developer's swap committed, `CLAUDE.md` and the draft (13647f21);<br>- T: a comment-only line in `run_service_lifecycle.py` (ada16d40);<br>- plus an uncommitted edit of 44-VERIFICATION.md.<br>Both | `106 passed in 244.75s (0:04:04)` |
| E (value +) | D, then V b292e5aa: `REFUSAL_CODES`, `STATES` and `STOP_CODES` each +1, `EXIT_ARGUMENTS_REFUSED = 36`, and one more flag-table match; Both | `106 passed in 248.42s (0:04:08)` |
| E2 (value -) | D, then V2 75d61225: `REFUSAL_CODES = REFUSAL_CODES[:-1]`; Both | **`1 failed, 105 passed in 233.51s (0:03:53)`**: WR46R5-01 |
| F (value, uncommitted) | D, with V's four appends left uncommitted in the working tree; Both; pass 2 | **`1 failed, 105 passed in 255.56s (0:04:15)`**: IN46R5-02 |
| Decline, SUMMARY | a branch at L; `46-08-SUMMARY.md` (NOT PERFORMED, a test input) committed alone (25298793); Both; pass 2 | `106 passed in 252.91s (0:04:12)` |
| Decline, STATE | then `.planning/STATE.md` committed alone (aa095a8d); Both; pass 2 | `106 passed in 254.33s (0:04:14)` |
| R dated 2026-01-01 | a branch at L; R dated SYNTHETIC_PROVENANCE_DATE; gate file; pass 2 | `1 failed, 62 passed in 59.37s`: the record test (13 rehearsal problems). Refused. |
| R relayed | a branch at L; one provenance line `Relayed by a subagent on 2026-11-01.`; gate file; pass 2 | `4 failed, 59 passed in 50.33s`. Refused. |
| R agent prose | a branch at L; one agent sentence inside a ruling body; gate file; pass 2 | `4 failed, 59 passed in 48.47s`. Refused. |
| R malformed | a branch at L; one `**Question as asked:**` line removed; gate file; pass 2 | `4 failed, 59 passed in 48.24s` (`NEXT: ruled but never recorded as asked`). Refused. |
| R after a SUMMARY | a branch at L; SUMMARY committed, then R on it; gate file; pass 2 | `4 failed, 59 passed in 47.21s` (`R's only parent is not the commit recording K`). Refused. |
| R crowded | a branch at L; the record and STATE.md in one commit; gate file; pass 2 | `4 failed, 59 passed in 47.75s` (`the ruling commit R touches more than the record`). Refused. |

In the four refused-R rows that read `4 failed`, the failures are:

- the on-disk record test, or the R-commit test for the last two rows;
- the three rehearsal tests that run it: `test_the_k_and_r_tests_hold_over_a_ruled_head`,
  `test_the_k_and_r_tests_hold_after_a_decline` and `test_the_decline_rehearsal_is_load_bearing`.

So each refused R is refused by more than one test.

**A slip in pass 1, disclosed.** The pass-1 driver committed U on branch d (`CLAUDE.md` and the
draft) and then switched to branches based at L. Two things went wrong:

- the switch wrote L's original `CLAUDE.md` and draft blobs back into the working tree, so the S13
  mirror was lost;
- the uncommitted 44-VERIFICATION.md edit travelled with the switch.

Every row marked "pass 2" was run again with the mirror restored by bytes, from the repository's
working copies and `git show HEAD:<44-VERIFICATION.md>`. Each pass-2 run printed porcelain 26 and
` M` for both swap paths. The pass-2 results equal pass 1's, except for 07s. In pass 1, 07s read
`9 failed`: before K the packet tests require each cited file to equal HEAD, and the stray
44-VERIFICATION.md edit broke that. This is by design (`_check_fig`'s before-K `git diff --quiet`
leg), and no 46-07 step leaves a cited file dirty.

**Not run.** I did not run 46-07 Task 2's 1.5 to 2-hour phase-gate pass. As a proxy, I checked
that no `tests/test_run_service_*.py` or `tests/test_demo0_*.py` file calls `importlib.reload`,
assigns or deletes `sys.modules` entries, or calls `os.chdir`. None does. Those calls are the
usual ways one file's state leaks into a later file in the same process.

## Round-4 findings: closure at HEAD

| Id | Round-4 scenario, re-run at HEAD | Verdict |
|----|----------------------------------|---------|
| CR46R4-01 | Decline at L, then SUMMARY, then STATE: `106 passed` in both rows (pass 2), where round 4 read `1 failed`. `_r_can_follow` plants R only on L or the planted L. I traced every state of the brief through it: before K, K on disk, at L, past L unruled, at R and past R. It plants R exactly where 46-08 allows one. `test_the_decline_rehearsal_is_load_bearing` is red with the round-3 rule. | **Closed** |
| WR46R4-01 | Clone E (cited values +1, committed after R): `106 passed`, where round 4 read `3 failed`. | **Closed for the scenario as planted.** A later *removal* of one code turns the load-bearing leg red for good (E2): WR46R5-01. An uncommitted later edit is IN46R5-02. Stated residuals (the py command text names the installed package; a module rename breaks collection) are still stated in 46-REVIEW-FIX-R4.md. |
| WR46R4-02 | The seven named forms each report exactly their claim (`test_every_round_four_claim_form_is_caught`). In memory (`probe_claim_fix.py`), the pattern gives 0 matches over the packet's agent-prepared text, the 152 pinned texts, the skeleton, and the 13 rehearsed forms' agent-authored parts and answer values. | **Closed for the named forms.** Two forms the round-3 pattern caught no longer match: WR46R5-02. |
| IN46R4-01 | The three `NUMERAL_PLANTS` (circled digits, superscripts, Roman Ⅻ) are swept, and their disarm leg is in the test. | **Closed in part, as ruled.** Invented id shapes remain a limit stated in `tests/test_v6_closing_packet.py:783` and in the fix record, not in the packet. Category-Lo and ASCII numerals pass: IN46R5-04. |
| IN46R4-02 | `test_the_frozen_tree_takes_a_full_commit_alone` refuses `HEAD` and a 10-hex id in both `write_frozen_tree` and `frozen_report`, before the cache is reached. `_k_values` asserts the same shape. | **Closed** |
| IN46R4-03 | `probe_longtemp_r5.py` used a 301-character temp root. The renderer printed `OK 201 loaded` (tree path 320 characters), and the test file's own `_k_report` printed `OK 160 loaded`, binding `[]` (tree path 314 characters). | **Closed** for both routes. The new route has a separate dependence on the environment: IN46R5-01. |
| IN46R4-04 | `test_the_frozen_subprocesses_load_no_network_module` is green in every state above. The `_socket.pyd` load is disclosed in the fix record and in the test's comment. | **Closed as a tested disclosure.** No netblock runs in the subprocesses. That is still stated. |
| IN46R4-05 | 46-07-PLAN.md:53 reads "stages its files first, then re-runs `write_packet()`, then commits". | **Closed** |
| IN46R2-06 | The stale rows (`5 passed in 0.41s`, `8 passed in 17.48s`) are still in `tests/suite_estimates.json`. 07a rehearses 46-07's refresh of them; the result is green. | Left to 46-07, as directed |

## Warnings

### WR46R5-01: The fix-up for WR46R4-01 still builds its plant from live values, so a later removal turns the K-route test red for good

**File:** `tests/test_v6_closing_packet.py:1321-1340` (`_later_values` reads `request.REFUSAL_CODES`,
`lifecycle.STATES` and `terminal.STOP_CODES` from the live modules); `:1394-1398`
(`test_the_k_route_is_load_bearing`: `assert moved == len(request.REFUSAL_CODES) !=
SERVICE_FIGURES["refusal_codes"]`).

**Issue:** The fix-up 9b75e4972e replaced `SERVICE_FIGURES + 1` with the live count, to survive a
later value change. But the plant is still the *live* tuple plus one. The assertion therefore
holds only while the live count + 1 differs from K's count. That is false exactly when a later
commit leaves the live count at K's count − 1, for example by removing one refusal code.

`_later_values` also dereferences three live constants by name. A later rename or removal of
`REFUSAL_CODES`, `STATES` or `STOP_CODES` raises `AttributeError` in both of these tests:

- `test_a_later_value_change_moves_no_independent_route`;
- `test_the_k_route_is_load_bearing`.

The fix record states as a residual only the rename of a whole *module*. The rename of a constant
is not stated.

This is the fault the round-4 fix-up was written to close, and it is still present in one
direction. The test is green only in some later states.

**Failure scenario (reproduced in the scratch clone, row E2):**

1. After R and the later commits of row D, commit V2, which appends
   `REFUSAL_CODES = REFUSAL_CODES[:-1]` to `run_service_request.py`.
2. Both files then read `1 failed, 105 passed in 233.51s (0:03:53)`:

   ```
   tests\test_v6_closing_packet.py:1398: in test_the_k_route_is_load_bearing
       assert moved == len(request.REFUSAL_CODES) != SERVICE_FIGURES["refusal_codes"]
   E   AssertionError: assert 21 != 21
   ```

3. The red holds at every later commit. Repairing it means editing a Phase 46 test after K.

The first round-5 attempt measured the same line (unverified, not cited as evidence). This
attempt reproduced it independently.

**Fix (before K):** Build the plant from the values the test is checking, not from the live
module. `_code_value` already returns K's value from K on and the live value before K.

```python
def _later_values(monkeypatch):
    module = sys.modules[__name__]
    later = {
        "request": ("REFUSAL_CODES", (*_code_value(REQUEST_MODULE, "REFUSAL_CODES"), "SVC_LATER_PLANTED")),
        "lifecycle": ("STATES", (*_code_value(LIFECYCLE_MODULE, "STATES"), "LATER_PLANTED")),
        "terminal": ("STOP_CODES", (*_code_value(TERMINAL_MODULE, "STOP_CODES"), "STOP_LATER_PLANTED")),
        "service_entry": ("EXIT_ARGUMENTS_REFUSED", 36),
    }
    ...  # shadows as now

# test_the_k_route_is_load_bearing: patch _freeze before _later_values, so the plant is K + 1
def at_k():
    monkeypatch.setattr(module, "_freeze", lambda: freeze)
    monkeypatch.setattr(p, "evaluation_commit", lambda root: freeze)
    _later_values(monkeypatch)
...
assert moved == SERVICE_FIGURES["refusal_codes"] + 1
```

To stay under 100 columns, the module names need their own constants, wrapped as the file does
elsewhere. Then run again with V2, a rename of `STOP_CODES`, and V.

### WR46R5-02: The adapted ruling-claim pattern misses claims the round-3 pattern caught, and any claim with a "." inside the sentence

**File:** `tests/v6_closing_packet.py:1406-1420` (`RULING_VERB_WORDS`, `RULING_VERBS` with
`(?-i:...)`, `_SENTENCE_GAP = r"[^.;\n]"`, `RULING_CLAIM_RE`)

**Issue:** Two of the round-4 adaptations narrowed the pattern below the round-3 one. The
round-3 pattern is still in the test file as `ROUND_THREE_CLAIM_RE`.

- **Verbs in lower or initial-capital case only.** `THE DEVELOPER ACCEPTED THE SERVICE.`,
  `The developer ACCEPTED the service.` and `ACCEPTED BY THE DEVELOPER.` match the round-3 pattern
  and do not match HEAD's.
- **The gap excludes `\n`.** The round-3 `\s+` crossed a line break, so
  `The developer\naccepted the service as built.`, `The developer has\naccepted ...` and
  `Accepted by\nthe developer on review.` matched the round-3 pattern. HEAD's misses all three.
- **The gap also excludes every `.`, so the sentence ends at the first period.** This packet's
  prose is full of periods inside a sentence: `v6.0` appears 6 times in its scannable text, and
  `.md` appears 155 times. Each of these gives `[]` from `ruling_text_problems`:
  - `The developer, for v6.0, accepted the service.`
  - `The developer, per 46-RULINGS-EXECUTE.md, accepted the service.`
  - `Accepted (v6.0) by the developer.`

  The round-3 pattern missed these too, so they are new bypasses rather than regressions.

All eight results were measured in memory (`probe_claims_r5.py`, `probe_sweeps.py`).
None of the eight holds an `ASSESSMENT_WORDS` entry either.

The round-4 fix record says "The round-3 `CLAIM_FORM_PLANTS` give the same claim texts as before".
That holds for the planted forms only. No test compares the two patterns over a wider set, so the
regression went unnoticed. This sweep is the named check for T-1-07 claims.

**Failure scenario:** A renderer edit adds `The developer, for v6.0, accepted the service as built.`
to the debt section. Then:

- `test_the_committed_packet_passes_every_sweep` passes;
- `write_packet()` re-renders the packet, and the byte binding accepts it.

Before round 4, an all-capitals or line-wrapped claim was caught. At HEAD, neither is.

**Fix (before K):** Restore case-insensitivity and the line break. Keep the reason for the case
restriction with a lookbehind for the record's status token, and let a period that is followed by
a word character stay inside the sentence. I measured this candidate (`probe_claim_fix.py`,
re-run in this round):

```python
VERBS = (r"(?:rules|ruled|accepts|accepted|selects|selected|approves|approved|decides|decided"
         r"|chooses|chose|chosen|opts|opted|signed\s+off)")
GAP = r"(?:[^.;\n]|\.(?=\w)|\n(?!\s*\n))"
RULING_CLAIM_RE = re.compile(
    r"\b(?:the\s+)?developer's\s+ruling\s+(?:is|was)\b"
    rf"|\b(?:the\s+)?developer(?:'s)?\b{GAP}{{0,60}}?(?<!`NOT YET )\b{VERBS}\b"
    rf"|\b{VERBS}\b{GAP}{{0,20}}?\bby\b{GAP}{{0,10}}?\bdeveloper\b"
    r"|^\*\*(?:Option selected|Options selected|Selected)",
    re.IGNORECASE | re.MULTILINE,
)
```

It gives 0 matches over the five text sets that `_claim_sweep_texts()` returns:

- the packet;
- the pinned texts;
- the skeleton;
- the agent-authored text;
- the answer values.

It catches all seven round-4 forms, all seven round-3 forms, the two all-capitals forms it was given, the two
line-break forms and `The developer, for v6.0, accepted the service.`.

Then add a leg asserting that every plant `ROUND_THREE_CLAIM_RE` catches is also caught by
`RULING_CLAIM_RE`, so that a later narrowing goes red. A typographic apostrophe (`developer’s
ruling is`) passes both patterns. Fold `’` into the possessive at the same time.

## Info

### IN46R5-01: The test file's own py-command route fails when the temp path is not ASCII

**File:** `tests/test_v6_closing_packet.py:301` (`K_COMMAND_SUFFIX = "; print(m.__file__)"`),
`:392-397` (`_k_command_output` decodes the child's stdout as UTF-8)

**Issue:** The child process runs under `-I`, so `PYTHONIOENCODING` and `PYTHONUTF8` are ignored.
It prints the module path in the console's code page (cp1252 here), and the parent then decodes
those bytes as UTF-8. I set `tempfile.tempdir` to a non-ASCII scratch directory
(`probe_nonascii_temp.py`):

- `témp`: `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9`;
- `témp-日本`: the child itself raises `UnicodeEncodeError: 'charmap' codec can't encode
  characters`.

Under both directories, the renderer's frozen report and the test file's `_k_report` print `OK`,
because both emit JSON, which is ASCII. So round 4's measured robustness to a non-ASCII temp path
holds for those two routes and fails for this one.

**Failure scenario:** The machine's `%TEMP%` lies under a user name with an accented letter. From K
on, `test_one_figure_command_of_each_kind_reproduces_its_value` and
`test_the_k_route_is_load_bearing` raise on every run. This fails closed.

**Fix:** Add `"-X", "utf8"` to the child's argv (a command-line option, which `-I` does not
ignore), or print `json.dumps(m.__file__)` and `json.loads` it in the parent.

### IN46R5-02: After K, an uncommitted edit to `run_service_lifecycle.py` turns a packet test red until it is committed

**File:** `tests/test_v6_closing_packet.py:1028-1034`
(`test_py_and_gate_values_are_bound_to_this_repository` forces `evaluation_commit` to `None` in every
state)

**Issue:** The test pins the before-K path in every state, including after K. On that path, a cited
module's working file must equal HEAD.

**Failure scenario (reproduced, row F):** after R, a developer of the next milestone has V's four
appends uncommitted in `src/hayes_verify`. Both files read
`1 failed, 105 passed in 255.56s (0:04:15)`, with
`FIG planted_py: src/hayes_verify/run_service_lifecycle.py differs from HEAD`. The red clears once
the edit is committed, as row E shows. It is transient, but it is a Phase 46 red in the most
ordinary later working state.

**Fix:** From K on, plant the line against a HEAD-equal copy. Alternatively, skip the
`figure_problems` legs when `git diff --quiet HEAD -- <LIFECYCLE_PATH>` fails, and state that skip.

### IN46R5-03: 46-07's rehearsal step deselects both K/R hold rehearsals

**File:** `.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-07-PLAN.md:92`
(Task 1 step 2, `-k "rehears or gate_fails or record_is_the_skeleton"`)

**Issue:** Measured with `--collect-only` at HEAD: the step selects `21/63 tests collected (42
deselected)`. Two tests are deselected:

- `test_the_k_and_r_tests_hold_over_a_ruled_head`;
- `test_the_k_and_r_tests_hold_after_a_decline`.

These are the rehearsals that closed CR46R3-01 and CR46R4-01. Their load-bearing twins are
selected. Task 1 step 3 runs the whole gate file, so 46-07 as a whole still covers both, and no
step fails. T-46-61's row describes step 2 as the rehearsal gate, and it does not run these two.

**Fix:** Line-neutrally, add `or k_and_r` to the `-k` expression in Task 1 step 2 and in the
T-46-61 row.

### IN46R5-04: Numerals outside `Nd`, `No` and `Nl`, and ASCII Roman numerals, pass the number sweep

**File:** `tests/v6_closing_packet.py:1279-1285` (`NUMERAL_CATEGORIES`, `_holds_numeral`)

**Issue:** In memory (`probe_sweeps.py`), each of these gives `[]`:

- `Closed: 三 of 十四.` (CJK numerals are category `Lo`);
- `Closed: XIII of XIV.`;
- `Closed: xiii of xiv.`.

These belong with the stated words limit. As in round 4, the limits (words and invented id shapes)
are stated in a test comment (`tests/test_v6_closing_packet.py:783`) and in the fix records. The
packet, which is what the developer reads, does not state them.

**Fix:** Either `unicodedata.numeric(char, None) is not None` beside the category test, which
covers the CJK numerals, or state the limits in the packet's opening lines. The ASCII Roman
numerals belong with the words limit.

## Not raised

- `low-risk` and `high-risk` pass `assessment_problems` (measured). `low-risk` was already raised
  in round 3 and left out by R46-10's scope, so I do not raise it again.
- `_k_binding_problems` refuses only this repository's `src` and `tests`, the same denylist shape
  as the renderer's `frozen_binding_problems`. A submodule of `hayes_verify` resolves through the
  package's own `__path__` in the tree, so a sibling worktree cannot supply one. I found no
  fail-open.
- The record-grammar constants come live from `demo1a_profile_consumption_gate` and the Phase 38
  helpers. That is the same live-value class as WR46R4-01. A change to them already breaks at least
  ten pre-existing gate-record test files, so Phase 46 adds no new exposure.

---

_Reviewed: 2026-11-02_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
_Round: 5_
