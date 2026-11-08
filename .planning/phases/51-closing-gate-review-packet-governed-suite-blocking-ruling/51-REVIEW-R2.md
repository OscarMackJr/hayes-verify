---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-08T20:45:00Z
round: 2
base: f541477995
head: 3999f02305
depth: deep
files_reviewed: 9
files_reviewed_list:
  - tests/test_run_service_store_gates.py (51-12 block, lines 2853-3362 only)
  - tests/v61_closing_gate.py (51-13 additions)
  - tests/test_v61_closing_gate.py (51-13 additions and the two changed assertions)
  - tests/v61_closing_packet.py (51-14 and 51-15 additions)
  - tests/test_v61_closing_packet.py (51-14 and 51-15 additions)
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REACH-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-13-B2-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-14-B3-CHECK.py.txt
  - src/hayes_verify/run_service_store.py (read only, subject of the 51-12 rules; unchanged since f541477995)
findings:
  critical: 2
  warning: 3
  info: 7
  total: 12
status: issues_found
---

# Phase 51: Code Review Report (round 2)

**Reviewed:** 2026-11-08, diff f541477995..3999f02305
**Depth:** deep. Plants were run through every gate that covers the store: the four namespace
rules, `record_mutation_problems`, `module_level_import_problems`, `closure_problems`,
`environment_reads`, `clock_reads`, the discovery and outcome token sweeps, and the crash matrix's
`_dynamic_name_access` and `_frame_introspection`.
**Files Reviewed:** 9
**Status:** issues_found

Every probe ran through `./.venv/Scripts/python.exe`, in memory, or on a planted copy of the store
written under the session scratchpad (`p51-r2-*`). No repository file was edited, and no plant was
written into the repository. The only execution of a plant was in an isolated `dict` namespace. It
returned the reached function object and called nothing.

## Summary

There are two Critical findings. Both are fail-opens inside round-1 fixes, as in earlier rounds.

1. **CR51R2-C1.** The C1 fix (R5 plus the 69-name attribute allowlist) checks only `ast.Attribute`
   nodes and subscripts. An attribute can also be read through a literal `getattr` or a
   class-pattern keyword (`case object(__globals__=table)`). Neither produces an `ast.Attribute`,
   and `.get` is one of the 69 pinned names. With these, a plant appended to the store reaches the
   module namespace, then `os`, then `os.remove`, and **every** store gate returns `[]`. The store
   itself already reads one attribute through a literal `getattr` that the 69-name pin does not
   list (`st_reparse_tag`, `run_service_store.py:178`). The packet's SELFKEY row, now bound by test
   to the 47 known plants, still renders `fixed`.
2. **CR51R2-C2.** The C3 fix reads each commit's files with `git diff-tree --name-only -r <sha>`.
   For a merge commit that command prints nothing. Measured on this repository's merge
   `25d92e4717`: 0 files from diff-tree, 5 against its first parent. A merge after R can therefore
   rewrite the ruled record, or revert it to the skeleton, and both new rules return `[]`.

The other round-1 fixes hold as ruled: C2, W1, W3, W4, I2-I6, and W2 parts 1 and 2. W2 part 3
and W5 were built exactly as ruled (R51-38, R51-39). The claims they bind are still weaker than
the disclosure text says (CR51R2-W1, and C1 for SELFKEY).

## Critical Issues

### CR51R2-C1: The namespace is still reachable through a literal getattr or a class-pattern keyword; every store gate returns []

**File:** `tests/test_run_service_store_gates.py:3171-3182` (`namespace_attribute_problems` reads
`ast.Attribute` only), `:3104-3168` (R5 reads subscripts only), `:2896` (`"get"` is a pinned
store name); consequence at `tests/test_v61_closing_packet.py:1540-1567`
(`selfkey_outcome_problems`) and threat rows T-51-89 and T-51-90.

**Issue.** R51-22 asked for a fix that closes "the class, not the spelling". The class here is
reading a namespace attribute. The attribute-name allowlist enforces "every attribute name is one
the store uses" only for `ast.Attribute` nodes. Python has two other attribute-read forms with no
`ast.Attribute` node:

- `getattr(x, '<literal>')`. A literal key passes `literal_lookup_problems` unless it is an exact
  mutating name. It also passes the crash matrix, which flags only non-literal names.
- the keyword of a class pattern, `case object(<name>=v)`. Its names are in
  `ast.MatchClass.kwd_attrs`. Only the frame gate reads them, and only for frame names.

R5 sees no subscript in either form, because the mapping is read with the pinned `.get`. The
51-12 SUMMARY's residual risk names only the *non-literal* getattr and `eval`. Both are refused
today (see Q3 below), so the stated residual is the closed part and the open part is not stated.

**Failure scenario (probe `p51-r2-crossgate.py`).** Input: the real store text with each plant
appended, written to `<scratchpad>/p51-r2-pkg/hayes_verify/run_service_store.py`. Plant
`match_class_globals_remove`:

```python
def _later(path):
    match _later:
        case object(__globals__=table):
            match table.get('o' + 's'):
                case object(remove=rm):
                    rm(path)
```

Output, all gates:

```
getattr_literal_dunder_globals REFUSED_BY NONE
match_class_dunder_globals REFUSED_BY NONE
match_class_globals_remove REFUSED_BY NONE
match_class_os_remove REFUSED_BY ['record_mutation']   # control: the os-bound name is still caught
```

The checks returning `[]` were reach51 (`_reach_appended`: allowlist, R5, attribute rule and R3d,
plus the inventory comparison), record_mutation, module_level_import, closure, env, clock, tokens,
crash `_dynamic_name_access` (new rows) and crash `_frame_introspection` (new rows). The
`getattr_literal_dunder_globals` plant is
`table = getattr(_later, '__globals__'); return getattr(table.get('o' + 's'), 'system')(command)`.

Reach: the return-the-object variants, run in an isolated namespace with `import os`, printed
`getattr_literal_dunder_globals reaches True` (the result `is os.system`) and
`match_class_dunder_globals reaches True` (the result `is os.remove`). So a record-deleting call
through an alias of `os.remove` gets past `record_mutation_problems`, the gate whose purpose is
"every way the module could delete or overwrite a written record".

**Fix (additive, each rule armed with an in-memory leg).** Extend the attribute-name allowlist to
the two other read forms, and pin the one literal-getattr name the store uses:

```python
STORE_GETATTR_NAMES: Final[frozenset[str]] = frozenset({"st_reparse_tag"})  # run_service_store.py:178

def namespace_attribute_read_problems(tree: ast.AST) -> list[str]:
    if not STORE_ATTRIBUTE_READ_RULE_ARMED:
        return []
    problems = []
    for node in ast.walk(tree):
        if isinstance(node, ast.MatchClass):
            problems += [f"line {node.lineno}: class-pattern attribute {name}"
                         for name in node.kwd_attrs if name not in STORE_ATTRIBUTE_NAMES]
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id in {"getattr", "hasattr"} and len(node.args) >= 2):
            key = _folded_string(node.args[1])
            if key is None or key not in STORE_GETATTR_NAMES:
                problems.append(f"line {node.lineno}: getattr name {key!r} is not pinned")
    return sorted(set(problems))
```

Add it to `_reach_on`. Add the three `REFUSED_BY NONE` plants above to `NAMESPACE_REACH_EXTRA_PLANTS`
(built from fragments). Add a real-store pin test: the literal getattr names equal
`STORE_GETATTR_NAMES`, and there are no `MatchClass` nodes. Until the fix lands, the SELFKEY
`fixed` outcome is contradicted by these plants. The 47-plant binding R51-39 ruled is satisfied as
built, so whether SELFKEY renders `fixed` before this fix is the developer's question, not an
agent's call.

### CR51R2-C2: A merge commit after R rewrites or reverts the ruled record unseen; `_commit_row` lists no files for a merge

**File:** `tests/v61_closing_gate.py:1740-1745` (`_commit_row`: `diff-tree --no-commit-id
--name-only -r <sha>`), `:1729-1736` (LATER_RECORD_RULE), `:1825-1832` and `:1835-1850`
(`reverted_record_problems`, `_skeleton_at_head_problems`)

**Issue.** Both C3 rules decide "this commit changes the record" from `row[2]`. For a merge commit
given alone, `git diff-tree -r` prints nothing unless `-m`, `-c` or `--cc` is given. So a merge
commit after R has `files == frozenset()`, whatever it does to the record. The chain checks
parents only for commits up to R, so after R a two-parent commit is not examined at all. Round 1's
fix text proposed blob equality between HEAD and R (`_committed_blob(head, record) ==
_committed_blob(R, record)`). It was not built, and nothing else binds the record at HEAD to the
bytes R committed.

**Failure scenario (probe `p51-r2-record.py`).**

- `g._commit_row("25d92e4717...")`, a real merge in this repository, prints `merge row parents 2
  files []`. `git diff --name-only 25d92e4717^1 25d92e4717 | wc -l` prints `5`.
- The simulated valid chain plus a merge row after R,
  `("ab"*20, (<tip>, "cd"*20), frozenset())`, gives `ruling_commit_problems` `[]`.
- Under `reverted_record_problems` the merge row adds nothing. Only R's own row is reported.

So a merge whose result rewrites the record (another ruled form, or one dated today with no
rehearsal mark, which CR51-C2's check accepts) passes `committed_ruling_problems`. A merge that
restores the skeleton passes as well. The guard denies the `merge` verb. It does not deny `git
commit-tree -p A -p B`, and a developer merge of the diverged `origin/main` is a recorded
possibility. The precondition is unusual. The effect is the exact C3 defect, carried over in the
fix.

**Fix (additive).** In `committed_ruling_problems`, once R is found: (a) require
`_committed_blob(head, record) == _committed_blob(R, record)`; (b) report any commit in `F..HEAD`
with more than one parent; (c) build `files` with `diff-tree -m --first-parent` or
`git diff --name-only <sha>^1 <sha>`. Each needs a plant (a merge row, and a HEAD blob that differs
from R's) and a disarm leg.

## Warnings

### CR51R2-W1: A new ruling-claim qualifier escapes both the sweep and the claim test; the disclosure overstates it

**File:** `tests/test_v61_closing_packet.py:1445-1447` (`CLAIM_QUALIFIERS`, a fixed 3-tuple),
`:1518` (rows with any other qualifier are skipped unless the word is `developer-accepted`),
`:1497-1503` (`claim_binding`); `tests/v61_closing_packet.py:2080-2085` (`_qualifier_word`
defaults to `recorded`), `:2122-2126` (`RULING_CLAIM_DISCLOSURE`: "so no further claim of that
kind can be added unseen")

**Issue.** Since 51-15, every line of `ID_OUTCOMES` is a used form, so it is blanked before
`RULING_CLAIM_RE`. Take a row with a new qualifier that claims a ruling, for example
`accepted by the developer` with word `recorded`. The qualifier maps to `recorded` by default
(`qualifier_word_problems` passes). Its line is blanked (the sweep skips it), and `claim_bindings`
skips it because the qualifier is not one of the three. Measured (probe `p51-r2-packet.py`):
`'**Outcome (agent-prepared reading):** recorded -- accepted by the developer'` matches
`RULING_CLAIM_RE` (`True`), so before 51-15 the sweep would have caught it. Unused, it is still
caught. Used by a row, it is caught by nothing.

`claim_binding` is also loose:

- Any body holding the words "Option selected" anywhere counts as `selection`. Probe:
  `"No Option selected yet; the developer has not ruled."` gives `selection`.
- Any ruling id of R44-R51 counts as `named`, even when it is unrelated to the claim.
  `"Unrelated: see R51-31 for an executor deviation."` gives `named`.

The 19/10/16 counts pin today's rows, so this only bites on new rows. New rows are the case W2
targeted.

**Fix.** Select claim rows by `RULING_CLAIM_RE.search(outcome_line(word, qualifier))` (or by a
`QUALIFIER_CLAIMS` set pinned against every qualifier in `OUTCOME_QUALIFIERS`), not by a fixed
tuple. Make `QUALIFIER_WORDS` an explicit table with a test that every qualifier has an entry.
For `selection`, require a line that starts with `SELECTION_LINE_MARK`.

### CR51R2-W2: The skeleton-revert rule returns [] when F is unreadable, raises, or reads past the ruled commit

**File:** `tests/v61_closing_gate.py:1835-1850` (`_skeleton_at_head_problems`: `except
FreezeCommitError: return []`, `if freeze is None: return []`)

**Issue.** The ruled-record path reports `record: ruled, but <error>` and `FREEZE_UNREAD_PROBLEM`.
The revert path swallows both into a pass. F is read from records at HEAD, which can change after
R (a later measurement run appended moves `runs[-1]`), so F can also land after the touch.

**Failure scenario (probe `p51-r2-revert.py`, the test's own git leg, rebinding only
`freeze_commit`):**

```
F = parent of the touch (control) -> REFUSED ['4863889d0d: changed the record after F, ...']
F unreadable (FreezeCommitError) -> []
F absent (None) -> []
F moved to HEAD, past the touch -> []
```

**Fix.** On the revert path, report the FreezeCommitError as the ruled path does. Detect the
revert from the record's own history, not from F: any commit reachable from HEAD that holds a
non-skeleton blob of the record, with the skeleton at HEAD, is a problem
(`git log --format=%H -- <record>` over blobs). Add plants for the three `[]` lines above.

### CR51R2-W3: Three of SELFKEY's four sub-checks have no plant

**File:** `tests/test_v61_closing_packet.py:1540-1567`, `:1598-1611`

**Issue.** `test_the_selfkey_outcome_follows_the_c1_fix` disarms R5 and the attribute rule, so it
proves only the plant loop. The commit-subject check (`test(51-12): `), the store-clean check and
the freeze-facts check (`(ticks or rounds) and freeze_fact_problems() != []`) are never driven to
a problem. Deleting any of them turns no test red. This is the same class as CR51-W1.

**Fix.** Add one in-memory leg per sub-check: rebind `_first_commit_holding` to a commit whose
subject is not `test(51-12): `; rebind `STORE_MODULE.read_text` to a planted store; rebind
`freeze_facts` and `freeze_fact_problems` to a recorded-but-failing pair. Assert one exact problem
each.

## Info

### CR51R2-I1: Unreachable `return problems` in `freeze_fact_problems` (R51-37 deviation 5)

**File:** `tests/v61_closing_packet.py:1703`. Line 1702 returns on every path, so line 1703 is
dead. It is harmless; the plan required it to stay. Remove it with a later edit that is allowed to
remove lines.

### CR51R2-I2: R3d's `parents` argument is unused (R51-31 deviation 5)

**File:** `tests/test_run_service_store_gates.py:3185-3193`. `del parents` is explicit and the
docstring says why (a uniform signature). No defect.

### CR51R2-I3: Duplicate skeleton comparison in `committed_ruling_problems` (R51-32 deviation 8)

**File:** `tests/v61_closing_gate.py:1757-1760`. The second comparison runs only when
`SKELETON_REVERT_RULE_ARMED` is False, so it is the disarmed path and behaves correctly. Compute
`skeleton == recorded` once.

### CR51R2-I4: Docstring and comment now contradict the C3 rule

**File:** `tests/v61_closing_gate.py:1696-1697` ("commits after R ... are not examined"),
`tests/test_v61_closing_gate.py:997` (same). The correction comments sit beside them, but the
original sentences still assert the old behaviour.

### CR51R2-I5: Two label spellings for the same 33 family plants (R51-31 deviation 4)

**File:** `tests/test_run_service_store_gates.py:2995-2997` (`fam_` prefix in
`NAMESPACE_REACH_RUN_PLANTS`), against `51-REACH-CHECK.py.txt:41-46` and
`tests/test_v61_closing_packet.py:1558` (unprefixed `NAMESPACE_ALLOWLIST_PLANTS`). No label
collides either way, so this is cosmetic. `_NAMESPACE_REACH_GEN` reproduces R51-29's verbatim
strings: the three plan-block plants equal the test constants (AST evaluation of the plan block,
`True` x3). `_dynamic_key_on` is a thin helper. No defect.

### CR51R2-I6: The B2 and B3 proofs exit 0 whatever they print; two threat rows still cite $SP

**File:** `51-13-B2-CHECK.py.txt`, `51-14-B3-CHECK.py.txt` (print only, no exit status),
`51-13-PLAN.md` T-51-107 and `51-14-PLAN.md` T-51-117 (`$SP/p51-13-b2.py`, `$SP/p51-14-b3.py`).
Only a reader comparing the printed lines can see a failed proof. The committed replacements are
recorded in R51-33 and R51-36 only, and the plan text is unedited, as ruled. Make each script exit
1 when its expected line does not hold.

### CR51R2-I7: Cached readers ignore in-memory rebinding

**File:** `tests/v61_closing_packet.py:2071` (`used_form_lines`, `functools.cache`),
`tests/test_v61_closing_packet.py:1466`, `:1513` (`_ruling_block_has_selection`, `claim_bindings`,
cached, reading HEAD). A later test that monkeypatches `ID_OUTCOMES` or `OUTCOME_QUALIFIERS` sees
stale sets, which is why the W1 probe needed a disarm rather than a rebinding. Add `cache_clear()`
in any leg that rebinds their inputs.

## Answers to the round-2 questions

**Q1. Is each round-1 finding fixed as ruled?**

- **C1** (R51-22, R51-27): built as ruled. R5 and the 69-name allowlist are armed, with legs. All
  47 R51-27 plants and the 4 extras are refused. The 51-REACH-CHECK reports PROBLEMS 0 per its
  ledger. The three plan-block strings equal the test constants. **Not closed as a class:**
  CR51R2-C1.
- **C2** (R51-23): fixed. `rehearsal_problems` is ported and applied to the record read at HEAD,
  with a flag leg. Exactly two pre-existing assertion lines changed, at `:999` and `:1057`. Both
  are the named ones (the numstat shows 2 removed lines). Unreadable provenance is skipped by
  `rehearsal_problems`, but `record_problems` refuses it. Probe: provenance removed, agent-text
  or relayed each give non-empty `_committed_record_problems`.
- **C3** (R51-23): fixed for single-parent commits, with plants and a disarm leg for both rules.
  **Open for merge commits:** CR51R2-C2. **The revert rule fails open on the F reading:**
  CR51R2-W2.
- **W1**: fixed. Each plant's exact problem list is its sub-rule's message alone, so deleting
  either sub-rule turns it red.
- **W2**: parts 1 and 2 fixed. Part 3 was built as ruled (R51-38), with weaknesses in CR51R2-W1.
- **W3**: fixed. The HEAD packet equals `render_packet_from(**head_inputs())`. The two renderers
  are tied (`render_packet_from(**disk_inputs()) == _rendered()`). The FIG sources are bound to
  HEAD.
- **W4**: fixed. The checks cover the REVIEW name, the newest round, critical/blocker values other
  than 0, tick reachability, the tick following the review's add commit, `freeze_due_problems`,
  and the condition line.
- **W5**: built as ruled (R51-39). The binding covers the 47 plants only. CR51R2-C1 shows the
  claim is still false.
- **I2-I6**: fixed (R3d, the wider word list over QUESTIONS, `freeze_reader_problems`, the EMS
  disclosure, `open_after_ruling`).
- **I1**: deferred to 51-08 (R51-25), and not reported here.

**Q2. New fail-opens.** CR51R2-C1 (attribute reads outside `ast.Attribute`), CR51R2-C2 (merge
rows), CR51R2-W2 (`FreezeCommitError` and None swallowed into a pass on the revert path) and
CR51R2-W1 (a new claim qualifier is unseen). No flag or stub was found left disarmed. Every new
`*_ARMED` constant is True at HEAD and is cleared only by monkeypatch.

**Q3. The stated residual (non-literal getattr, eval).** The existing gates refuse both against
the store (probe `p51-r2-crossgate.py`):

- `q3_getattr_nonliteral` and `q3_getattr_variable` are refused by `record_mutation`
  (`non-literal lookup key`) and by crash `_dynamic_name_access` (`name`).
- `q3_eval` is refused by `closure` (`dynamic/IO call sites: ['eval']`) and by crash (`call`).
- `__builtins__.get(...)` is refused by crash (`members`).

The open route is the one the residual does not name: a *literal* getattr, or a class pattern
(CR51R2-C1).

**Q4. Carried deviations.**

- **R51-31.** (4) `NAMESPACE_REACH_RUN_PLANTS`, `_NAMESPACE_REACH_GEN` and `_dynamic_key_on` are
  sound. The labels are inconsistent only (CR51R2-I5). (5) is CR51R2-I2, no defect.
- **R51-32.** (1) `_all_accept_at_today`, `SIM_EXTRA_2`, `PLANTED_WIDER_DESCRIPTION` and
  `CLOSED_ID_COUNTS` are sound. `RECORD_COMMIT` is correct: it equals
  `git log --diff-filter=A --format=%H -- <record>`. (8) is CR51R2-I3.
- **R51-37.** (2) `_head_text`, `_git_lines` (uncached, correct for HEAD), `_FRONT_SEVERITY_KEYS`,
  `W3_ABSENT_PATH` (asserted absent at HEAD), `_ems_equal_record`, `STRICT_*`, `_strict` and
  `repository_root` in the input dicts are sound. (5) is CR51R2-I1.
- **R51-40.** (3) Confirmed: the plant assertion fails on its own. The test's own leg shows it:
  with `USED_FORMS_ARMED` cleared, `_problems(plant)` is `[]` (probe: `plant disarmed problems
  []`; armed, non-empty). Pre-51-15 code is the disarmed state, so `assert _problems(plant) !=
  []` fails without the count assertion. (5) The helpers are sound apart from CR51R2-W1 and
  CR51R2-I7. The coupling: `tests/` has no `__init__.py`, so the bare `import
  test_run_service_store_gates` inside `_store_gates()` gets the module pytest collected (or a
  fresh copy in a shard that does not collect it). Monkeypatching flags on it is consistent and
  undone. Renaming a 51-12 name turns the SELFKEY test red, which is fail-closed.
- **51-14's W3 ordering (R51-37).** The test fails only when HEAD's packet and HEAD's inputs
  disagree, or when the renderer code on disk is not the code that rendered HEAD's packet. It
  passes while the inputs and the re-rendered packet are both uncommitted, because HEAD agrees
  with HEAD and disk agrees with disk. Downstream:
  - 51-08 Task 2 runs the wave-merge set before its commit, with the ledger and the packet both
    uncommitted, and passes. `tests/suite_estimates.json` is not a packet input.
  - 51-09 F commits EMS record 1 alone. In the PENDING state `render_ems_section` ignores the EMS
    bytes, so F moves nothing.
  - 51-10 commits the measurement record and the packet together, and the pre-commit run passes
    by the same argument.
  - 51-11's R touches only the record, which is not an input.

  Nothing breaks, provided no plan commits the packet without its inputs or edits the renderer.
  The rule "commit before any whole-file run" is needed only when renderer code changes, as in
  51-14 and 51-15.

**Q5. Threat rows (probe `p51-r2-threats.py`, the last `<threat_model>` block, the block itself
excluded, names resolved against tracked files at HEAD).** Row counts are 17/14/14/12, as
expected. Every `mitigate` row names an existing test function, a committed `$PH/*.py.txt`, or a
named command with its expected output. The lint rows name the tracked
`tests/test_lint_line_length_regression.py`. The grep rows name their exact `-cxF` line and the
`1` they print. Exceptions:

- T-51-107 and T-51-117 still cite `$SP/p51-13-b2.py` and `$SP/p51-14-b3.py`. Their committed
  equivalents exist (`51-13-B2-CHECK.py.txt`, `51-14-B3-CHECK.py.txt`), recorded in R51-33 and
  R51-36 and not in the plan text. Each row also names an existing test (CR51R2-I6).
- T-51-89 and T-51-90 name tests that exist, but the threat they mitigate ("a namespace reached
  through an attribute (`__globals__` ...)") is not fully enforced (CR51R2-C1).

## Verification at HEAD

`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_run_service_store_gates.py tests/test_v61_closing_gate.py
tests/test_v61_closing_packet.py`, run once in the background: result:

`181 passed in 227.65s (0:03:47)`, exit 0. The suite is green at HEAD; every finding above is shown by a probe the suite does not contain.

## Probes (session scratchpad, not committed)

All under
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\f6058899-1779-42f5-a858-6f2c94399c59\scratchpad\`:
`p51-r2-crossgate.py`, `p51-r2-record.py`, `p51-r2-revert.py`, `p51-r2-packet.py`,
`p51-r2-threats.py`, `p51-r2-w2block.txt`, `p51-r2-d12.diff`, `p51-r2-pytest.txt`. Under R50-30
none of them counts for a `mitigate` row. A fix that relies on one must commit it as a
`$PH/*.py.txt`.

---

_Reviewed: 2026-11-08_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
