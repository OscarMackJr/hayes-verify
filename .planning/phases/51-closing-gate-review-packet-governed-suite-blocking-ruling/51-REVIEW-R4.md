---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-09T18:00:00Z
round: 4
base: b51468ad83
head: 8ae0453853
depth: deep
files_reviewed: 5
files_reviewed_list:
  - tests/test_run_service_store_gates.py (51-19 Task 1 hunks, lines 3483-3485 and 3610-3886)
  - tests/v61_closing_gate.py (51-19 Task 2: I5 comment 1856-1857, W5 clause 2013-2016, block 2023-2041)
  - tests/test_v61_closing_gate.py (51-19 Task 2: lines 1355, 1383, 1389, 1395 and block 1399-1510)
  - tests/test_v61_closing_packet.py (51-19 Task 3: inserted clauses 1492-1495, 1689-1691, block 1863-2137)
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-19-W6-REHEARSAL.py.txt
findings:
  critical: 0
  warning: 2
  info: 6
  total: 8
status: issues_found
---

# Phase 51: Code Review Report (round 4)

**Reviewed:** 2026-11-09. Diff b51468ad83..8ae0453853 (gap plan 51-19: 4e9803e2ef, 3a7fbef7a2,
8ae0453853), on the five files named in the dispatch only. The commit-message fallback was not
used. `git diff --quiet 8ae0453853 HEAD` on those five paths exits 0, so HEAD (7385d8048d) holds the
same bytes.
**Depth:** deep
**Files Reviewed:** 5
**Status:** issues_found

Every probe ran through `./.venv/Scripts/python.exe`. No plant was executed. The new plants were
read only as test-module constants, and every gate function ran on text. The only code executed
was test-module code, the committed rehearsal and block check, and the reviewer's own probes. Each
mutation or simulation was an in-memory `pytest.MonkeyPatch`, undone in `finally`. No tracked file
was edited. Nothing in the repository was written except this report: the in-process pytest probe
ran with `-p no:cacheprovider`. No permission, guard or classifier denial occurred.

## Summary

**There are no Critical findings.** Each of R3's W1-W7, I3 and I5 is closed or partly closed as
ruled (see the table below). The scoped suite is green at HEAD. I found no reachable escape and no
claim at HEAD that is wrongly bound. There are two Warnings:

- **WR-01.** 51-19's W5 predicate counts any non-skeleton blob in the record's history as a
  ruling. That includes a skeleton rendered from older inputs, and a CRLF copy of today's
  skeleton. Once such a blob is committed, the gate stays red until the ruling commit, and this
  repository's git bans leave no way to clear it.
- **WR-02.** The W4 "related" binding reads a whole range heading as each endpoint ruling's own
  block. Every Phase 51 ruling sits under a range heading. So a claim can cite R51-59 for an id
  that only R51-60 carries, and it is accepted as `named`. No row reaches this at HEAD.

The six Info items are residuals and stale text.

## Closure of round 3's findings

| R3 finding | Status | Evidence |
|---|---|---|
| CR51R3-W1 (positional class pattern) | **Closed** | `match_class_problems` refuses both plants (lines 17/19 and 13/15 alone; two problems each when appended). `attribute_read_refusers` gives `frozenset()` and `_reach_r2_appended` gives `[]`, so no other gate refuses them. The leg reopens both plants. The store now has two holders: the new `match_class_problems(store_tree) == []` and the old absence pin at `:3548`. A rule mutated to positional-only would also fail `hit == [the two match_class_ plants]`, because those plants use keyword patterns. The rule is deliberately not wired into the four-gate check or SELFKEY (IN-06). |
| CR51R3-W2 (starred getattr) | **Closed** | The plant's `args[1]` folds to the pinned `st_reparse_tag`. Armed refusers are exactly `{"rule"}`. Deleting the starred clause from source makes the armed assertion fail (key becomes pinned, so `[]`). The inserted disarm clause reproduces that state, and the nine round-2 rule lists are unchanged under it. |
| CR51R3-W3 (plant text weakened green) | **Closed for ATTRIBUTE_READ_PLANTS; partly closed otherwise** | The nine plants are now bound three ways: an in-file digest, `rows == list(ATTRIBUTE_READ_PLANTS)` against the 51-16 plan blocks, and the block check's own registered block sha256 (I re-ran it: `BLOCK-MATCH 3/3`, `SWEEP-MATCH 6/6`, `PROBLEMS 0`, exit 0). The other four pinned tuples (50 plants) are held only by a digest in the same file, and more than ten plant tuples are not pinned at all (IN-05). |
| CR51R3-W4 (unrelated `named`) | **Closed at HEAD; residual opened** | `related_ruling_claim_problems() == []` with the split 19/8/18. CR50R3-W1 and CR50R3-I3 are pinned in `UNRELATED_RULING_CLAIMS`, and the leg names exactly those two. Block granularity is coarse for range headings (WR-02). The disclosure carries no count (IN-04). |
| CR51R3-W5 (MALFORMED not ruled) | **Closed, over-broad** | MALFORMED and other non-skeleton forms now give the three exact problems, and the leg restores the P0 `[]`. But unruled skeleton variants also count as ruled (WR-01). |
| CR51R3-W6 (red by construction at 51-11) | **Closed** | The four authorized lines read `_record_ruled_over_a_skeleton_history()` and `_committed_over_a_simulated_chain()`. I re-ran the committed rehearsal: 8 `passed` lines, the SIM line, `REHEARSAL OK`, exit 0. I also ran the whole gate file under the rehearsal's SIM (`p51-r4-wholegate.py`): 35 passed and 3 failed. All three failures are `git cat-file exited 128` on a fake sha the SIM does not serve (q11 quotes and the two CLAUDE.md pins), so they are simulation artifacts and not red by construction. |
| CR51R3-W7 (claim sweep) | **Partly closed** | Qualifiers naming `Rnn-nn`, `ruled` or `ruling` are now selected. The four R3 examples are selected, and X-1..X-3 are caught. Residual: suffixed ids, decision ids, C-rulings and owner/approval wording (IN-02). |
| CR51R3-I3 (Hold / substring) | **Partly closed, as ruled** | `"Hold for me"` is no selection, and `_ruling_block_has_selection` is line-anchored. The I3 second half (another ruling's selection line inside a quoted span) is not addressed; R51-60 did not ask for it. It is not live: each of the 19 `selection` rows holds exactly one selection line, under a heading of its own ruling, and its body holds its own id (`p51-r4-claims.py` §4). Hold matching is exact only (IN-01). |
| CR51R3-I5 (stale docstring) | **Closed** | The correction comment is at `v61_closing_gate.py:1856-1857`, and no line was removed. The same class recurs at `record_ruled_in_history` (IN-03). |

## Warnings

### CR51R4-W1: The W5 predicate reads an unruled skeleton variant as a ruling, and nothing in this repository can clear it

**File:** `tests/v61_closing_gate.py:2013-2016` (the clause), `:2026-2041` (`record_touched_in_history`:
`data != skeleton` against today's `render_checkpoint_skeleton()`)

**Issue.** `record_touched_in_history` is True for any blob in the record's `--full-history` that
differs from today's rendered skeleton by any byte. The skeleton is rendered from code constants:
`ITEM_IDS`, `ITEM_TITLES`, `COVERS` and `HEADER_STATEMENTS`. Several unruled blobs therefore count
as "ruled":

- a skeleton committed before a later change to any of those constants;
- the same skeleton with CRLF line endings;
- the same skeleton with an extra trailing newline. The 51-19 test itself plants this form and
  asserts it is held as ruled.

Probe `p51-r4-touched.py` (in memory, restored, `touched False` afterwards) put each variant at
RECORD_COMMIT, with today's skeleton at HEAD. Neither variant has any ruled selection:

```
real: touched False ruled False committed []      real freeze_commit: None
older skeleton (one title differs): checkpoint_state MALFORMED ruled_selection {}
   armed:    touched True ruled True committed ['record: ruled, but no freeze commit F is read from the committed records']
   disarmed: ruled False committed []
CRLF skeleton: checkpoint_state NOT_PERFORMED ruled_selection {}
   armed:    touched True ruled True committed ['record: ruled, but no freeze commit F is read from the committed records']
```

Before 51-19 the predicate was PERFORMED-only, and both variants gave `[]`. Now one stray commit,
for example a legitimate re-render after a change to `COVERS` or `ITEM_TITLES`, makes the gate
red:

- `committed_ruling_problems()` returns the problem above;
- that fails `test_v61_closing_gate.py:1397` and 51-13's HEAD assertions;
- after F is read, `REVERT_PAST_F_PROBLEM` takes over, because no commit after F touches the
  record;
- this lasts until the ruling commit replaces the skeleton at HEAD.

The history cannot be cleaned, because CLAUDE.md forbids `git reset`. So the only ways out are a
test edit (disarming the flag) or a developer ruling. The messages also say "a ruled form is in its
history" when nothing was ruled.

**Why not Critical.** It fails closed: it refuses, it never passes. It is not live at HEAD: the
history holds one blob, and it equals today's skeleton byte for byte. R3's own fix text proposed
"differs from the skeleton bytes", and R51-59 adopted it.

**Fix (additive, its own flag and leg).** Pin the accepted skeleton blobs explicitly, and count as
touched only a blob that is outside the pin:

```python
SKELETON_BLOB_IDS: Final[frozenset[str]] = frozenset({"<blob id of 4863889d0d:record>"})
SKELETON_PIN_ARMED: bool = True

def record_touched_in_history() -> bool:
    ...
        if data is None:
            continue
        if SKELETON_PIN_ARMED and _blob_id(data) in SKELETON_BLOB_IDS:
            continue
        if data != skeleton:
            return True
```

Add a test that HEAD's record blob is in `SKELETON_BLOB_IDS` whenever HEAD holds the skeleton, so a
re-render must extend the pin in the same commit. Keep the MALFORMED and extra-blank plants: they
are not in the pin, so they stay "ruled". Add a CRLF-skeleton plant to show the pin is exact. As an
alternative, normalise CRLF and trailing whitespace and compare only the non-agent-authored lines
(question, options and ruling sections) against their NOT_YET forms. Either way, reword
`RULED_ONCE_FREEZE_PROBLEM`'s premise to "a non-skeleton form".

### CR51R4-W2: The related binding treats a range heading as each endpoint ruling's own block

**File:** `tests/test_v61_closing_packet.py:1907-1934` (`_ruling_blocks`: a block opens at any `## `
line holding `rid` as a word and runs to the next `## `), `:1937-1947` (`named_and_related`: any
block qualifies)

**Issue.** Every Phase 51 ruling is filed under a range heading, such as `## R51-41..R51-44, ...`,
`## R51-59..R51-60, ...` or `## R51-61..R51-64, ...`, with `### R51-nn` sub-blocks. For an
endpoint id, `_ruling_blocks` returns both the `###` block and the whole `##` range block.
`named_and_related` accepts either. So "the named ruling's own block holds the claim's id" is
judged over every ruling in the range, not at the `###` granularity R3's fix named.

The same reading creates two more false blocks:

- `## R50-12, header "R50-07 files"` is read as an R50-07 block;
- both `## Orchestrator selections under R44-95 (not developer rulings)` sections are read as
  R44-95 blocks. They hold no selection line today.

**Reproduction (`p51-r4-claims.py` §1, read-only).**

```
R51-59 blocks [53, 14] ['## R51-59..R51-60, code review round 3 dispositions', '### R51-59, header "R3 warns"']
R51-59 own ids ['CR50R3-W1', 'CR51R3-W6'] sibling-only ['CR51R2-I4', 'CR51R3-I1', 'CR51R3-I3', 'CR51R3-W1']
   named_and_related CR51R3-I1 via R51-59 -> True | related_claim_binding -> named
   named_and_related CR51R3-I3 via R51-59 -> True | related_claim_binding -> named
R50-07 blocks headings: ['## R50-12, header "R50-07 files"', '## R50-07, header "Nyq evidence"']
R44-95 blocks [30, 34, 25] ['## R44-95, developer message (verbatim)', '## Orchestrator selections under R44-95 ...', ...]
```

CR51R3-I1 was accepted under R51-60. A row claiming it "carried open under R51-59" would be bound
`named` and related, which is the R51-58 residual again. The pre-existing
`_ruling_block_has_selection` has the same coarse reading and never sees `###` headings at all. As
a result, middle ids such as R51-42 and R51-43 can never bind (this fails closed), while endpoint
ids bind through the whole range.

**Why not Critical.** It is not reachable at HEAD. The eight `named` rows all cite R50 rulings, and
each R50 ruling has its own single-id `## ` heading. A gate-time row citing a Phase 51 ruling would
reach it.

**Fix (additive, flag + plant + leg).** Make a ruling's own block a heading that *opens* with the
id: `re.match(rf"#{{2,3}} {re.escape(rid)}(?:,|\s|$)", line)` and not followed by `..`. When a `###`
block opens with the id, prefer it over a `##` range block. Plant the R51-59/CR51R3-I1 pair above
(it must be `unbound`), and add a leg that restores the coarse reading. To avoid changing pinned
counts, apply the same anchored opening in a new reader beside `_ruling_block_has_selection` rather
than editing it.

## Info

### CR51R4-I1: Only the exact `"Hold for me"` is no selection

**File:** `tests/test_v61_closing_packet.py:1883-1888`. `"Hold for me (Recommended)"`, `"hold for
me"`, an unquoted `Hold for me` and `"Hold"` each still count as a selection (§3 of the probe). This
matches R51-60's words. It is not live: no rulings file selects any Hold form.

### CR51R4-I2: The wide sweep misses suffixed ids and other ruling vocabularies; its backstop is a count pin

**File:** `tests/test_v61_closing_packet.py:1879-1881`, `:1989-1993`. The probe found these
unselected:

- `accepted under R51-53a`, the suffixed form R51-53 and R3 use (`\b` fails before `a`);
- `accepted under R5-01`;
- `carried open as decided in D51-01`;
- `accepted per C3`;
- `approved by the owner`.

The only guard against a new unclassified qualifier is `len(p.OUTCOME_QUALIFIERS) == 40`. An edit to
41 passes it without classifying anything. R3's `QUALIFIER_CLAIMS` table, which classifies every
qualifier explicitly, would close this.

### CR51R4-I3: `record_ruled_in_history`'s docstring still states PERFORMED-only

**File:** `tests/v61_closing_gate.py:2007-2008`. Since 51-19 the armed clause returns True for any
non-skeleton blob. The inline comment at `:2013` says so, but the docstring does not. This is the
same class as CR51R3-I5 and CR51R2-I4. The problem texts at `:1997-2004` ("a ruled form is in its
history") overstate for MALFORMED and whitespace forms; see WR-01.

### CR51R4-I4: R51-59's "disclosure count corrected" has nothing to correct; the two new pins appear only in a test file

**File:** `tests/v61_closing_packet.py:2117-2128`; packet line 298. The disclosure sentence carries
no count and names no id. CR50R3-W1 and CR50R3-I3 are pinned as unbound only in
`tests/test_v61_closing_packet.py`. The packet, which the developer reads at the gate, does not tell
them apart from bound claims. R51-62 chose this knowingly ("the disclosure sentence carries no
count"). It is recorded here so that 51-11 does not read the W4 option text as done in the packet.

### CR51R4-I5: Plant-text pinning is same-file for 50 plants and absent for the other plant tuples

**File:** `tests/test_run_service_store_gates.py:3664-3673`.

- `NAMESPACE_REACH_PLANTS`, `NAMESPACE_ALLOWLIST_PLANTS`, `MATCH_CLASS_PLANTS` and
  `ATTRIBUTE_READ_STARRED_PLANTS` are bound only by a digest in the same file. One commit that
  changes a plant and its digest together stays green. `51-REACH-CHECK.py.txt` reads the plants
  from the module, so it binds no text.
- These tuples are not digest-pinned at all: `MUTATION_PLANTS`, `MODULE_LEVEL_IMPORT_PLANTS`,
  `NAMESPACE_SCOPE_ESCAPE_PLANTS`, `NAMESPACE_CLASS_BODY_PLANTS`, `NAMESPACE_SELF_KEY_PLANTS`,
  `NAMESPACE_ATTRIBUTE_PLANTS`, `NAMESPACE_EXTRA_SHAPE_PLANTS`, `NAMESPACE_KEY_PIN_PLANT`,
  `NAMESPACE_REACH_EXTRA_PLANTS`, `NAMESPACE_SUB_RULE_PLANTS` and `NAMESPACE_DYNAMIC_KEY_PLANTS`.

I did not measure, tuple by tuple, whether each tuple's own test would catch a weakening. This is
the R3 W3 class beyond the 56 plants R51-59 named.

### CR51R4-I6: The match-class rule is outside the four-gate check, SELFKEY and the reach check

**File:** `tests/test_run_service_store_gates.py:3686-3697`. This is deliberate (51-19 plan Note
(i): widening SELFKEY needs its own ruling). `51-REACH-CHECK.py.txt --attribute-reads` and
`attribute_read_refusers` still report the two positional plants as refused by no gate. Only
`test_a_positional_class_pattern_is_refused_by_the_match_class_rule` and the `:3548` absence pin hold
the route.

Two minor points in `_block_check_results` (`:3720-3748`):

- It deletes the re-executed `tests.test_run_service_store_gates` from `sys.modules`, but the
  `tests` package keeps an attribute pointing at that discarded module object.
- The test's `set(sys.modules) - modules_before == set()` holds by construction of the `finally`.

## New fail-open search (new gates)

- **Store gates.** No weakened plant or rule keeps the suite green for the W1 or W2 rules:
  - a positional-only `match_class_problems` fails the `hit` assertion;
  - deleting the starred clause fails the armed `{"rule"}` assertion;
  - narrowing it to `arguments[:1]` changes nothing, because a starred `args[1]` never folds;
  - replacing a plant fails the digest, and for the nine plants also the plan-block binding.
- **Gate module.** The W5 clause only adds `True` results, so it cannot open a path. Its
  over-breadth is WR-01. The simulated chain in `_committed_over_a_simulated_chain` intercepts only
  the record's history read and four-argument `rev-list` calls. Every other read is real.
- **Packet.** The new readers sit beside the old ones (`ruling_claim_problems` and
  `swept_ruling_claim_problems` are still asserted). Both I3 clauses only remove lines from
  consideration, so they fail closed. The one opening is WR-02.

## Verification at HEAD

- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -p no:cacheprovider
  tests/test_run_service_store_gates.py tests/test_v61_closing_gate.py
  tests/test_v61_closing_packet.py` (background, no other venv Python running): `198 passed in
  298.52s (0:04:58)`, exit 0, read from the run's own output and not from a pipe.
- `51-19-W6-REHEARSAL.py.txt`: `REHEARSAL OK`, exit 0, with the 8 lines and the SIM line as
  registered.
- `51-16-BLOCK-CHECK.py.txt`: `BLOCK-MATCH 3/3`, `SWEEP-MATCH 6/6`, `PROBLEMS 0`, exit 0. The exit
  code came from `PIPESTATUS`; the output was piped only through `tail`.

## Probes (session scratchpad, not committed)

All are under
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\`:

- `p51-r4-claims.py`, with output in `p51-r4-claims.txt`: block granularity, wide sweep, Hold
  variants, the 19 selection rows
- `p51-r4-touched.py`, with output in `p51-r4-touched.txt`: the W5 predicate on skeleton variants
- `p51-r4-wholegate.py`, with output in `p51-r4-wholegate.txt`: the whole gate file under the
  rehearsal SIM, run through in-process pytest
- `p51-r4-suite.txt`: the scoped run

Under R50-30 none of them counts for a `mitigate` row.

---

_Reviewed: 2026-11-09_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
