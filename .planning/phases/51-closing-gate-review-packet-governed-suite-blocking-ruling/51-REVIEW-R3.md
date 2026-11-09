---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-09T13:25:00Z
round: 3
base: 076a5029d4
head: 1855eb1d37
depth: deep
files_reviewed: 9
files_reviewed_list:
  - tests/test_run_service_store_gates.py (51-16 block, lines 3363-3606)
  - tests/v61_closing_gate.py (51-17 additions)
  - tests/test_v61_closing_gate.py (51-17 additions)
  - tests/v61_closing_packet.py (51-18 disclosure rewording)
  - tests/test_v61_closing_packet.py (51-16 Task 3 and 51-18 blocks, lines 1612-1854)
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-16-BLOCK-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REACH-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-18-B2-SELFCHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-18-B3-SELFCHECK.py.txt
findings:
  critical: 0
  warning: 7
  info: 5
  total: 12
status: issues_found
---

# Phase 51: Code Review Report (round 3)

**Reviewed:** 2026-11-09, diff 076a5029d4..1855eb1d37, on the nine files named in the dispatch only
(the commit-message fallback was not used)
**Depth:** deep
**Files Reviewed:** 9
**Status:** issues_found

Every probe ran through `./.venv/Scripts/python.exe`. Plants were analysed statically: they were
parsed with `ast`, and the gate functions ran on the parsed text or on a planted copy of the store
written under the session scratchpad (`p51-r3-*`). No plant was executed, and no namespace reaching
`os` was built. The one executed snippet (`p51-r3-semantics.py`) is the reviewer's own benign
code: it reads `__name__` through a positional class pattern and touches no `os` name. Mutation
probes rebound flags and functions in memory and restored them. No repository file other than
this report was written. No probe was denied.

## Summary

**There are no Critical findings.** Each round-2 finding the gap plans targeted is closed as
ruled, with one caveat for CR51R2-W2 (WR-05). I found no reachable escape in the real store under
the full governed suite: every escape I built is caught by at least one assertion in the suite.
There are 7 Warnings and 5 Info items:

- **Two load-bearing checks have no plant and no leg** (WR-01, WR-02). The positional class
  pattern escapes every gate *function*. That includes the attribute-read rule, the four-gate
  check that SELFKEY binds, and the `--attribute-reads` reach check. Only one store-level absence
  assertion holds it. The starred-argument clause of the new rule is the only refuser of a
  starred getattr that keeps the store's getattr pin satisfied. Deleting either line keeps the
  suite green and reopens the route.
- **A plant can be weakened while the suite stays green** (WR-03). The plant source text is bound
  only by `51-16-BLOCK-CHECK.py.txt`.
- **The R51-58 residual is live at HEAD** (WR-04). Two of the ten `named` bindings rest on
  unrelated rulings.
- **The 51-17 revert fix treats only PERFORMED as ruled** (WR-05). One of its own assertions turns
  red by construction once the real ruling is committed (WR-06).
- **The claim sweep ignores ruling claims that do not mention the developer** (WR-07).

## Warnings

### CR51R3-W1: A positional class pattern reaches the namespace past every gate function; only an unproven absence pin holds it (R51-53a)

**File:** `tests/test_run_service_store_gates.py:3456-3485` (`namespace_attribute_read_problems`
reads only `MatchClass.kwd_attrs`, never `patterns`), `:3548` (the only holder: `assert not
any(isinstance(node, ast.MatchClass) ...)`), `:3514-3532` (`attribute_read_refusers`, which SELFKEY
binds)

**Issue.** `case K(x)` reads `getattr(subject, K.__match_args__[0])`. A metaclass whose
`__instancecheck__` returns True makes `K` match any subject. So `__match_args__ = ('__globals__',)`
on a function subject yields the module namespace. No `ast.Attribute` node, no getattr call and no
keyword pattern is involved. The benign check `p51-r3-semantics.py` (subject a function,
`__match_args__ = ('__name__', '__qualname__')`) printed `positional read: target target`, which
confirms the mechanism.

**Reproduction (`p51-r3-crossgate.py`, static).** The plant below was appended to the real store
with the os import:

```
class _M(type):
    def __instancecheck__(cls, value):
        return True
class _G(metaclass=_M):
    __match_args__ = ('__globals__',)          # built from fragments in the probe
class _R(metaclass=_M):
    __match_args__ = ('remove',)
def _later(path):
    match _later:
        case _G(table):
            match table.get('o' + 's'):
                case _R(rm):
                    rm(path)
```

It printed `pos_match_args_globals_remove REFUSED_BY NONE`, and the same for
`pos_match_args_folded`. The gates that returned nothing were the rule, reach51, crash
`_dynamic_name_access`, crash `_frame_introspection`, `record_mutation_problems`,
`closure_problems`, `module_level_import_problems`, `environment_reads` and `clock_reads`. The
`NAMESPACE_CLASS_BODY_RULE` does not fire on `__match_args__`. The control, which matches `os`
directly, is refused by `record_mutation` (`os loaded other than as an attribute's value`).

**Why not Critical.** Inside the real store, `test_the_store_reads_attributes_only_through_pinned_forms`
fails at `:3548`, because the store has no `MatchClass` at all. That one assertion is the only
thing in the suite that holds the route. It has no plant and no leg. Deleting the line keeps every
test green: no plant in any tuple uses a positional pattern. The four-gate check and
`51-REACH-CHECK.py.txt --attribute-reads` would both report this plant as refused by no gate.

**Fix (additive).** Add a separate rule beside the existing one rather than changing it (the 9-plant
count is pinned):

```
STORE_MATCH_CLASS_RULE_ARMED: Final = True

def match_class_problems(tree: ast.AST) -> list[str]:
    if not STORE_MATCH_CLASS_RULE_ARMED:
        return []
    return sorted({f"line {n.lineno}: class pattern" for n in ast.walk(tree)
                   if isinstance(n, ast.MatchClass)})
```

Add a separate `MATCH_CLASS_PLANTS` tuple holding both probe plants, built from fragments. Add a
test that asserts each plant is refused by `match_class_problems` and by no other gate. Add an
in-memory leg that clears the flag and checks the plants are then open. Name the rule in the
SELFKEY round-two binding through a new appended function, so the 9-plant assertion is unchanged.

### CR51R3-W2: The starred-argument clause is the only refuser of a starred getattr that satisfies the getattr pin; it has no plant and no leg

**File:** `tests/test_run_service_store_gates.py:3478-3482`

**Issue.** Take `getattr(*[obj, '__globals__'], 'st_reparse_tag')`. It calls
`getattr(obj, '__globals__', 'st_reparse_tag')`, a three-argument read with a default.
`args[1]` folds to the pinned key `st_reparse_tag`. Only the clause
`not any(isinstance(argument, ast.Starred) for argument in arguments[:2])` turns that key into
`None` and so into a problem.

**Reproduction (`p51-r3-line178.py`, `p51-r3-starred.py`, static).** I rewrote the store's one
literal getattr at `run_service_store.py:178` in that form, in a scratch copy:

- the store pin at `:3535-3549` still passes (`count 1 keys {'st_reparse_tag'} == pinned True
  matchclass False`);
- the real rule gives `['line 178: getattr name None is not pinned']`;
- an in-memory copy of the rule without the starred clause gives `[]`;
- `_reach_on`, crash new rows, `record_mutation_problems`, `closure_problems` and
  `module_level_import_problems` all give `[]`.

Running all nine `ATTRIBUTE_READ_PLANTS` against the real rule and the mutant gives
`committed plants that kill the mutant: []`. So deleting the clause keeps the suite green and
reopens CR51R2-C1's literal-getattr route through the one call the pin allows.

**Fix (additive).** Add a plant tuple `ATTRIBUTE_READ_STARRED_PLANTS` holding the starred-default
form, built from fragments. Add a test asserting three things for it: the rule refuses it, the
folded `args[1]` equals a pinned key, and no other gate refuses it. That makes the clause
load-bearing by test.

### CR51R3-W3: A plant's source text can be weakened with the suite green; plant content is bound only by a script

**File:** `tests/test_run_service_store_gates.py:3380-3436` (`ATTRIBUTE_READ_PLANTS`), `:3552-3577`
(the plant test checks labels and refuser sets, not source text); `tests/test_v61_closing_packet.py:1625-1640`

**Issue.** `test_every_attribute_read_plant_is_refused` pins each label's exact refuser set.
`selfkey_round_two_problems` pins the count and checks each plant is refused by at least one gate.
Neither pins the plant source.

**Reproduction (`p51-r3-selfkey.py`, in memory).** I replaced plant 0's source with
`def _later(command):\n    return getattr(_later, 'x')\n`. Its refusers are `['rule']`, the
pinned set, and `selfkey_round_two_problems` gave `[]`. The new source reaches nothing.
`51-16-BLOCK-CHECK.py.txt` would print `BLOCK-MATCH 2/3`, but no test runs it. The same holds for
the 47 R51-27 plants (bound by `51-REACH-CHECK.py.txt`).

**Fix (additive).** Add a test that pins `hashlib.sha256` of each plant source, or of the joined
tuple, against the values the block check registers. Or add a test that imports the block check's
`fold_block` and compares it with the plan blocks. Do the same for `NAMESPACE_REACH_PLANTS` and
`NAMESPACE_ALLOWLIST_PLANTS`.

### CR51R3-W4: The R51-58 residual is reachable at HEAD; CR50R3-W1 and CR50R3-I3 are `named` through unrelated rulings

**File:** `tests/test_v61_closing_packet.py:1680-1689` (`strict_claim_binding`), `:1466-1495`
(`_ruling_block_has_selection`); `tests/v61_closing_packet.py:1081-1088`, `:2118-2121`
(`UNBOUND_RULING_CLAIMS`)

**Issue.** The probe `p51-r3-selfkey.py`, together with `p51-r3-named.py`, listed the ten `named`
rows with the ids in their bodies:

- CR50R3-W1 is bound by `R50-26` ("Class attr"). Its quote names R50-26 only as the rule under
  test ("no test checks that the R50-26 class-body rule stays quiet").
- CR50R3-I3 is bound by `R50-21` ("SC5 order"). Its quote names R50-21 only as wording ("This
  matches R50-21's ruled wording").

The ruling that carries both rows is R50-28 ("Fix W2 in a tiny plan; carry W1, I1-I3"), and
neither quote names it. Their siblings CR50R3-I1 and CR50R3-I2 come from the same 50-16 carry
bullets, name no id, and are pinned unbound and disclosed. The claims happen to be true, since
R50-28 did carry all four. But the test's evidence for W1 and I3 is accidental, and the disclosure
under-counts by two. The other eight `named` rows cite their own carry ruling (R50-17, R50-18,
R50-25, R50-20 x2, R50-30 x3).

**Fix (additive).** Add a stricter binding check, `named_and_related`. It requires the named
ruling's block, at `###` granularity, to contain the claim's own id, or holds a pinned
`(ident, rid)` table checked against the rulings files. Then either pin CR50R3-W1 and CR50R3-I3
as unbound, which needs a developer ruling because it changes a pinned tuple and the disclosure
count, or bind them to R50-28 explicitly.

### CR51R3-W5: The revert fix treats only a PERFORMED form as ruled; a MALFORMED record reverted with an unread F passes

**File:** `tests/v61_closing_gate.py:2005-2015` (`record_ruled_in_history`: `checkpoint_state(...)
== "PERFORMED"`), `:1856-1864`, `:1878-1883`

**Issue.** The HEAD path treats any non-skeleton record as "ruled" (`record: ruled, but
<error>`). The revert path treats a record as once-ruled only when a blob in its history reads
PERFORMED. A committed record whose headings are damaged (MALFORMED) and that is then reverted to
the skeleton is not "ruled" for any of the three new checks.

**Reproduction (`p51-r3-revert.py`, in memory, the 51-17 test's own setup).** The fake blob at
`4863889d0d` is the all-accept form with its first item heading duplicated, so `checkpoint_state`
is `MALFORMED`. The record at HEAD is the skeleton:

```
PERFORMED in history ruled_in_history True
    unreadable [...RULED_ONCE_FREEZE_PROBLEM...]  absent [FREEZE_UNREAD_PROBLEM]  past [REVERT_PAST_F_PROBLEM]
MALFORMED in history ruled_in_history False
    unreadable []  absent []  past []
```

When F is readable and comes before the touch, `reverted_record_problems` still catches the
revert. The gap is CR51R2-W2's three cases, restricted to a ruling that was committed damaged.

**Fix (additive).** Add `record_touched_in_history()`, which is True when any blob in the record's
`--full-history` log differs from the skeleton bytes. Use it in an appended rule with its own flag,
plants for MALFORMED and for "any non-skeleton bytes", and a leg.

### CR51R3-W6: `test_a_reverted_record_with_an_unread_f_is_refused` turns red by construction once the real ruling is committed

**File:** `tests/test_v61_closing_gate.py:1355` (`assert g.record_ruled_in_history() is False`,
unpatched, against real HEAD history)

**Issue.** Every other 51-13 and 51-17 git leg is written to hold whatever state HEAD is in (see
`:1184` "independent of the HEAD state"). This first assertion reads the real history. After
51-11 commits the developer's ruling, the record's history holds a PERFORMED blob, so the
function returns True. `p51-r3-revert.py` shows a PERFORMED blob in history giving `True`. The
test then fails on its first line, at the blocking gate. The fix would be an assertion change, and
under R51-43 that is a stop for the developer. This is the trap recorded as "rehearse gate tests
over a ruled record".

**Fix.** Before 51-11, ask the developer for one of two changes. Option 1: guard the line with
`if g.committed_ruling_problems() == [] and recorded == skeleton`. Option 2: replace it with the
patched form the rest of the test already uses. Then rehearse the whole gate file over an
in-memory ruled HEAD record before the checkpoint.

### CR51R3-W7: The claim sweep selects only claims that mention the developer; a ruling-id claim without that word is checked by nothing

**File:** `tests/test_v61_closing_packet.py:1670-1677` (`claim_row_selected`),
`tests/v6_closing_packet.py:1432-1439` (`RULING_CLAIM_RE`), `tests/v61_closing_packet.py:2122-2127`
(the reworded disclosure)

**Issue.** The probe `p51-r3-claims.py` ran `claim_row_selected("recorded", q)` for several
qualifiers:

| Qualifier | Selected |
|---|---|
| `accepted by the developer` | True |
| `accepted by developer selection` | True |
| `carried open under ruling R50-28` | False |
| `carried open as ruled in R50-28` | False |
| `accepted under R51-41` | False |
| `ruled accepted` | False |
| `approved by the owner` | False |

Each unselected qualifier maps to the word `recorded` by default (`_qualifier_word`). Its line is
blanked as a used form, so the packet-wide sweep skips it, and the qualifier is in no
`CLAIM_QUALIFIERS`. The fix was built as R51-43 worded it ("any line matching RULING_CLAIM_RE"),
so this is a residual of the ruling's own scope. But the new disclosure says the tests "check any
row whose qualifier or outcome line reads as a ruling claim". A row that cites a ruling id reads
as one and is not checked.

**Fix (additive).** Add an explicit `QUALIFIER_CLAIMS` table holding every qualifier in
`OUTCOME_QUALIFIERS` mapped to claim or no-claim. Add a test that the table's keys equal the
qualifier set, and that every qualifier matching `CLAIM_RULING_ID_RE` or `\bruled?\b|\bruling\b`
is classified as a claim. Select rows from the table as well as the regex.

## Info

### CR51R3-I1: SELFKEY stays green with R3d disarmed (question d)

**File:** `tests/test_v61_closing_packet.py:1537-1567`, `:1625-1640`. Disarming
`NAMESPACE_DYNAMIC_KEY_RULE_ARMED` (R3d, a 51-12 rule) leaves both SELFKEY functions at `[]`.
R3d's plants are not in the 47 that R51-39 bound. R3d is held by its own
`test_the_dynamic_key_rule_is_load_bearing`, so the suite still goes red. This is the binding as
ruled, and it is narrower than "the 51-12 rules". The same holds for the pre-51-12
`NAMESPACE_ATTRIBUTE_RULE_ARMED` and `NAMESPACE_CLASS_BODY_RULE_ARMED`.

### CR51R3-I2: SELFKEY's freeze-fact sub-check is skipped when the recorded facts are removed

**File:** `tests/test_v61_closing_packet.py:1564-1566`. The guard `(ticks or rounds)` means that
deleting both ledger lines after 51-08 makes the sub-check vacuous. In memory, with both facts
removed and the verifier forced to fail, the result was `[]`. `freeze_due_problems` covers this
only once F is read (51-09), so the window is 51-08 to 51-09.

### CR51R3-I3: Strict `selection` accepts any selection line; the block lookup still uses a substring

**File:** `tests/test_v61_closing_packet.py:1684-1685`, `:1492`. `strict_claim_binding('**Option
selected (verbatim):** "Hold for me"')` returns `selection`. So does a selection line of another
ruling inside the quoted span. `_ruling_block_has_selection` still tests `SELECTION_LINE_MARK in
text`, not `startswith`, which does not match the new strict rule.

### CR51R3-I4: The self-check controls exercise only a first-line mismatch; the two files are duplicates

**File:** `51-18-B2-SELFCHECK.py.txt:62-68`, `51-18-B3-SELFCHECK.py.txt:62-68`. `--control`
compares a mutated EXPECTED against the real output. It never drives the line-count or
non-zero-exit branches of `compare`. The two scripts differ only in `PROOF` and `EXPECTED`. Both
printed `SELF-CHECK OK` (exit 0) and `CONTROL exit 1` when I ran them.

### CR51R3-I5: `_skeleton_at_head_problems`'s docstring still states the swallowed-F behaviour

**File:** `tests/v61_closing_gate.py:1853-1855` ("`[]` while no F is read (None or
FreezeCommitError ...)"). Since 51-17 that holds only while no PERFORMED form is in the history.
This is the same class as CR51R2-I4. Add a correction comment.

## Fix-by-fix answers (question a)

**51-16 / CR51R2-C1: closed as ruled for every form it names.**

- All nine plants are refused, with exact refuser sets that match the pre-registration.
- `51-16-BLOCK-CHECK` printed `BLOCK-MATCH 3/3`, `SWEEP-MATCH 6/6`, `PROBLEMS 0`, exit 0.
- `51-REACH-CHECK --attribute-reads` printed `PROBLEMS 0`, and `--self-test` printed
  `SELF-TEST-R2 2/2`.
- The leg clears the flag and reopens exactly the five rule-only plants. The widened-names leg
  proves the kwd-attr membership check.
- The `STORE_GETATTR_NAMES` leg proves the store's own getattr pin.
- Open: the positional form (WR-01) and the unproven starred clause (WR-02).

**51-17 / CR51R2-C2: closed.**

- `_commit_row` lists merge `25d92e4717` against parent 1 (5 paths).
- The simulated merge row is built through `_commit_row` with byte answers. It is refused when
  armed and gives `[]` when disarmed.
- The blob pin compares HEAD with R. Its git leg differs on the R blob and has a disarm leg.
- I checked parent-order abuse with `commit-tree -p side -p R`. Side commits in `F..HEAD` that
  touch the record are flagged as later touches, and the blob pin catches any HEAD blob that
  differs from R's.
- I found no `[]`-on-error path. `_committed_blob` returns None, the pin compares `None != bytes`,
  and that is reported.

**51-17 / CR51R2-W2: closed for PERFORMED histories only** (WR-05), with one HEAD-state
assertion (WR-06). The R51-47 third case holds: any F before the reverting commit sees that
commit as a touch.

**51-17 / CR51R2-I4:** the comments are added. One stale docstring remains (IN-05).

**51-18 / CR51R2-W1: built as ruled.**

- The sweep leg reproduces the round-2 escape (`ruling_claim_problems() == []` against
  `swept_ruling_claim_problems() == ['X-9: ...']`).
- The strict-selection leg holds. The counts are 19/10/16.
- Open: residual WR-04 and the claim-scope gap WR-07.

**51-18 / CR51R2-W3: closed.** Each leg gives one exact message:

- the commit subject (a real non-51-12 commit, `7f3114cc83`);
- no commit (QuoteMarkerError);
- the store not clean (an in-memory `STORE_MODULE`; every other sub-check stays quiet);
- the freeze facts (recorded and failing, then a verifying control).

**51-18 / CR51R2-I6: closed.** Both self-checks exit nonzero unless the proof exits 0 with exactly
the recorded lines. `interpreter_ok` refuses a non-venv interpreter.

**51-18 / CR51R2-I7: closed.** `_clear_claim_caches` clears all three caches, and the test shows
the stale cache before clearing.

**Refusal paths that return [] on error (question a, third bullet):** the only one is the
`except FreezeCommitError: return []` at `v61_closing_gate.py:1867`, which is still reachable.
Its trigger is the non-PERFORMED history in WR-05.

## New escapes opened by a fix (question b)

None found. 51-17's merge branch only adds files, so it can only add problems. The blob pin is
an additional problem source. The prelude in `_skeleton_at_head_problems` returns only problems.
51-16's rule is not added to `_reach_on`, so the three pinned results are unchanged. 51-18's
helpers sit beside the old ones and do not replace them: `ruling_claim_problems` is still
asserted.

## Carried residuals (question c)

- **R51-53a (positional class pattern): not reachable in the real store, but held by one
  unproven assertion.** It escapes every gate function, including the four-gate check SELFKEY
  binds, and is caught only by the store-level `MatchClass` absence assertion at
  `test_run_service_store_gates.py:3548`. See WR-01.
- **R51-53b (getattr under another name): not reachable.** Each alias form I tried is refused by
  both crash `alias` and `record_mutation` (`lookup function bound or passed: getattr`):
  - `(lambda: getattr)()(...)`
  - `map(getattr, ...)`
  - `[getattr][0](...)` (reach51 refuses it as well)
  - a default argument `read=getattr`
  - a walrus `(read := getattr)(...)`
  - round 2's `_read = getattr`

  Routes to `os` that avoid getattr are refused by `record_mutation`:
  - `from hayes_verify.run_service_store import os as _o`
  - `from pathlib import os`
  - `from tempfile import _os`
  - `from hayes_verify.run_service_chain import os`

  `'{0.__globals__}'.format(...)` yields only a string, and reach51 refuses it (`format` is not
  pinned). The rule does not hold any of these, but two independent gates do. One reachable
  variant does exist: the starred spelling (WR-02). It is a literal getattr, not an alias.
- **R51-58 (`named` accepts any related-or-not ruling id): reachable at HEAD.** Two of the ten
  `named` rows (CR50R3-W1 via R50-26, CR50R3-I3 via R50-21) are bound by rulings unrelated to their
  carry. See WR-04.

## The R51-38/39 binding (question d)

I disarmed each rule in memory and ran `selfkey_outcome_problems()` and
`selfkey_round_two_problems()`:

| Disarmed | Result |
|---|---|
| R5 (`NAMESPACE_SUBSCRIPT_CALL_RULE_ARMED`) | 4 problems, red |
| Attribute allowlist (`STORE_ATTRIBUTE_RULE_ARMED`) | 6, red |
| `NAMESPACE_ALLOWLIST_RULE_ARMED` | 19, red |
| 51-16 rule (`STORE_ATTRIBUTE_READ_RULE_ARMED`) | 5 round-two problems, red |
| R3d | 0, green (IN-01) |

For the plants, the freeze facts and the 51-17 tests:

- **Plant count changed:** red (the `!= 9` check, and the test's `== 47`).
- **Plant text weakened:** green (WR-03).
- **Freeze facts recorded but failing:** red (the 51-18 leg).
- **Freeze facts removed:** green (IN-02).
- **51-17 tests:** each asserts the restored result after `undo()`.

## Verification at HEAD

`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_run_service_store_gates.py tests/test_v61_closing_gate.py
tests/test_v61_closing_packet.py` ran once in the background, with no other venv Python running:
`191 passed in 257.62s (0:04:17)`, exit 0 (from the background task, not a pipe). The suite is green at
HEAD; every finding above comes from a probe the suite does not contain.

## Probes (session scratchpad, not committed)

All are under
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\`:

- `p51-r3-crossgate.py`
- `p51-r3-semantics.py`
- `p51-r3-imports.py`
- `p51-r3-starred.py`
- `p51-r3-line178.py`
- `p51-r3-selfkey.py`, with output in `p51-r3-selfkey.txt`
- `p51-r3-named.py`
- `p51-r3-revert.py`
- `p51-r3-claims.py`
- `p51-r3-suite.txt`

Under R50-30 none of them counts for a `mitigate` row. A fix that relies on one must commit it as a
`$PH/*.py.txt`.

---

_Reviewed: 2026-11-09_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
