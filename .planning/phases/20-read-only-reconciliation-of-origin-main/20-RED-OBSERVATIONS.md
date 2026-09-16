# Phase 20 -- RED Observations

This file collects RED-first evidence for checks in this phase that assert a behavior before the
code that satisfies it is believed. Sections are appended in the order the underlying work
happened; earlier sections are historical record and are not edited by later ones.

Every command below spells `./.venv/Scripts/python.exe`. A bare `python` here analyses a sibling
worktree that shadows `hayes_verify` on the system interpreter (T-1-28, measured), so a bare-`python`
observation would be evidence about the wrong repository.

## Plan 20-02 Task 1 -- the new guards were RED before they were implemented

**Context.** Task 1 was executed test-first. `tests/test_demo1a_reconciliation_schema.py` and the
appended block of `tests/test_demo1a_reconciliation.py` were written and committed
(`1f7a0f97e7`, `test(20-02)`) before a single line of `src/hayes_verify/demo1a_reconciliation.py`
was touched.

**RED command:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_reconciliation_schema.py tests/test_demo1a_reconciliation.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
15 failed, 60 passed, 1 error in 69.70s (0:01:09)
```

**The two behavioural REDs -- a real code path running and not refusing.** These are the strongest
evidence in this section, because they are not "the attribute does not exist yet": the builder ran
end to end over all 289 rows against a `reuse` judgement it should have refused, and returned a
record instead.

```
>       with pytest.raises(m.ReconciliationRefusedError) as excinfo:
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_reconciliation.ReconciliationRefusedError'>
```

observed twice -- once for `test_reuse_is_refused_for_code_with_a_first_party_import` and once for
`test_reuse_is_refused_for_code_that_imports_subprocess`.

**The remaining thirteen failures and the one error** are absent-API REDs on the surface Task 1
creates, each naming the symbol it expected:

```
E       AttributeError: module 'hayes_verify.demo1a_reconciliation' has no attribute 'ruling_claim_hits'
E       AttributeError: module 'hayes_verify.demo1a_reconciliation' has no attribute 'pinned_blob_maps'
E       TypeError: write_record() got an unexpected keyword argument 'repository_root'
```

plus `python_import_facts` and `derive_authority_blocked`, each reported the same way.

**Disclosure -- the twelve schema negative controls were GREEN from the first run, deliberately.**
`tests/test_demo1a_reconciliation_schema.py` passed 24 of 24 parametrized cases at RED time, because
plan 20-01 already wrote every D20-07 constraint into
`schemas/demo1a_reconciliation_record.schema.json`. Those tests are not a RED-then-GREEN cycle and
are not claimed as one: they are the negative controls CLAUDE.md requires beside a structural
constraint -- the proof that a constraint already in the tree actually *fires*, which nothing before
this plan established. Their non-vacuity rests on two legs in the same file:
`test_the_unmutated_committed_record_validates` (the schema does not reject everything) and the
accept-leg inside `test_the_fifth_state_cannot_be_judged_as_a_technical_state` (the same slot
accepts all four judgeable states). No schema byte was changed by this plan, which is why the
committed record's bytes are unchanged by it.

## Plan 20-02 Task 1 -- the ruling-claim sweep is non-vacuous (CLAUDE.md, T-20-19)

**Context.** `ruling_claim_hits` returning `[]` for the committed record is the claim that no
agent-authored text in it asserts a developer ruling. That claim is worth nothing unless the sweep
has been observed firing on a real violation. Run uncaught, outside pytest, before the pytest
assertion was trusted.

**RED command:**

```
./.venv/Scripts/python.exe -c "import json, hayes_verify.demo1a_reconciliation as m; d=json.load(open('docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json',encoding='utf-8')); print('HITS', m.ruling_claim_hits(d)); d['rows'][[r['judgement'] is not None for r in d['rows']].index(True)]['judgement']['rationale'] += ' approved by the developer'; print('INJECTED', len(m.ruling_claim_hits(d)))"
```

**Output, verbatim:**

```
HITS []
INJECTED 1
```

**Reading.** The clean, committed record produces zero hits -- the positive control that the sweep
is not firing on everything. Injecting the single phrase `approved by the developer` into a real
judgement's rationale produces exactly one hit. The sweep can fail, and it does not fail on the
record as written.

## Plan 20-02 Task 1 -- the first-party reuse refusal fires (D20-04, D20-11, T-20-17)

**Context.** `judgement_consistency_refusals` claims that a `reuse` judgement of a `.py` origin blob
carrying a first-party import is refused. Run uncaught against the behaviour case's own tmp slice --
a slice written under the interpreter's temporary directory, never inside this repository.

**RED command:**

```
./.venv/Scripts/python.exe -c "
import json, pathlib, tempfile
import hayes_verify.demo1a_reconciliation as m
d = pathlib.Path(tempfile.mkdtemp())
(d / 'red.json').write_text(json.dumps({'schema_version': '1.0.0', 'slice': 'red', 'judgements': [{'path': 'tests/test_aa4_live_evaluator.py', 'technical_state': 'reuse', 'rationale': 'A rationale long enough to satisfy the schema forty-character floor.', 'charter_clause': 'deterministic-collectors-and-evaluators', 'charter_relation': 'serves', 'depends_on_unheld_authority': False, 'authority_dependency_reason': None, 'citations': [{'role': 'classified-artifact', 'commit': 'ee9aa255451591e1e64c611b2ffbcb6e60e43ede', 'path': 'tests/test_aa4_live_evaluator.py', 'blob': 'a4814dc186579b7b6bf279aa7f6d91c924d108ac'}]}]}), encoding='utf-8')
m.build_record(repository_root=pathlib.Path('.'), judgements_dir=d)
print('BUILD_RETURNED_NORMALLY')
"
```

**Output, verbatim:**

```
Traceback (most recent call last):
  File "<string>", line 6, in <module>
  File "C:\temp\standars\hayes-verify\src\hayes_verify\demo1a_reconciliation.py", line 704, in build_record
    raise ReconciliationRefusedError(
hayes_verify.demo1a_reconciliation.ReconciliationRefusedError: JUDGEMENT_CONTRADICTS_ORIGIN_BLOB: REUSE_REQUIRES_IMPORT_REWRITE: tests/test_aa4_live_evaluator.py
```

Exit code `1`, and `BUILD_RETURNED_NORMALLY` was never printed.

**Reading.** The refusal names its code and its path, and it reaches the caller rather than being
swallowed. The same slice under the unmutated builder before this task's implementation returned a
record with `final_state: reuse` -- that is the `DID NOT RAISE` pair in the first section above. The
non-vacuity leg on the other side is
`tests/test_demo1a_reconciliation.py::test_reuse_stays_available_for_code_with_neither_import`,
which proves the refusal is not simply refusing every `reuse` judgement.

## Disclosure -- `gsd_run check tdd-red-evidence` cannot classify a pytest run

Carried forward from plan 20-01's own disclosure, and re-confirmed here rather than assumed. The
gate parses its `output` field as `node --test` TAP (`^# tests (\d+)`, `^not ok \d+ - (.+)$`);
pytest emits none of those tokens, so a perfectly valid pytest RED returns `INVALID_RED` /
`zero_tests_discovered`. It also expects camelCase record keys (`command`, `exitCode`,
`targetTest`) that `tdd.md` does not document.

**What was not done.** No TAP lines were synthesized into an evidence record. Hand-writing
`not ok 1 - <test name>` would fabricate exactly the artifact the gate exists to verify, and would
turn its verdict green on invented evidence. The real RED is recorded above instead, read from
pytest's own summary line and from two uncaught interpreter runs.

## Plan 20-03 Task 1 -- the pytest RED, before the proof module existed

**Context.** Task 1 was executed test-first. `tests/test_demo1a_readonly_proof.py` was written and
committed (`af3ef8b06e`, `test(20-03)`) while `src/hayes_verify/demo1a_readonly_proof.py` was not in
the tree at all: the module file was held outside this repository for the duration of the run, so
the RED is the genuine absence of the surface under test rather than a stub written to fail.

**RED command:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_readonly_proof.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
1 error in 0.38s
```

**The failing import, verbatim:**

```
tests\test_demo1a_readonly_proof.py:42: in <module>
    from hayes_verify import demo1a_readonly_proof as p
E   ImportError: cannot import name 'demo1a_readonly_proof' from 'hayes_verify'
```

**Stated plainly: this is an absent-module RED, and it is the weakest evidence in this section.** It
proves the test file names a surface that did not exist. It proves nothing about whether any layer
can discriminate a violation from a clean tree. The two runs below are the load-bearing evidence,
and both were run uncaught, outside pytest, against the implemented module, before any of its green
results were believed.

## Plan 20-03 Task 1 -- the moderate layer goes red on a checkout of an origin-only commit (T-20-26)

**Context.** The moderate layer's claim is that no HEAD reflog entry names the pinned origin commit
or an origin-only commit. A count of zero is worth nothing unless that count has been seen non-zero.
A synthetic HEAD reflog was written under the interpreter's own temporary directory -- never inside
this repository -- carrying one benign entry and one entry whose `new` field is the pinned origin
commit. The planted message deliberately carries no abbreviation of that commit, so the single hit
is unambiguously the object-name field rather than the message text.

**RED command:**

```
./.venv/Scripts/python.exe -c "
import pathlib, tempfile
import hayes_verify.demo1a_readonly_proof as p
d = pathlib.Path(tempfile.mkdtemp())
planted = 'ee9aa255451591e1e64c611b2ffbcb6e60e43ede'
ident = 'Synthetic Reflog <synthetic@example.invalid>'
a = '0'*40
b = '1'*40
l1 = a + ' ' + b + ' ' + ident + ' 1787850572 -0400' + chr(9) + 'commit (initial): local work'
l2 = b + ' ' + planted + ' ' + ident + ' 1787850572 -0400' + chr(9) + 'checkout: moving from main to a detached head'
(d / 'HEAD').write_bytes((l1 + chr(10) + l2 + chr(10)).encode('utf-8'))
layer = p.moderate_layer(head_reflog_path=d / 'HEAD', origin_commit=planted, origin_only=(planted,), origin_only_subjects=frozenset(), ends_at_or_before_merge_base=lambda s: True)
print('HOLDS', layer['holds'], 'REASON', layer['reason'])
print('FACTS', layer['facts'])
raise SystemExit(0 if layer['holds'] else 1)
"
```

**Output, verbatim (the file the run was captured into, outside this repository):**

```
HOLDS False REASON None
FACTS {'sha_field_hits': 1, 'message_abbreviation_hits': 0, 'subject_hits': 0, 'origin_main_movements_beyond_merge_base': 0}
EXIT=1
```

**Reading.** The layer does not hold, `reason` is null rather than `REFLOG_UNAVAILABLE` (the reflog
was present and readable -- this is a finding, not an absence), and exactly one of the four counted
facts moved. The other three staying at zero is what makes this a control rather than a blanket
failure: the layer discriminates which violation it saw. The other side of the non-vacuity argument
is `tests/test_demo1a_readonly_proof.py::test_a_pull_ending_exactly_at_the_merge_base_holds`, which
proves the same layer still returns `holds` True on a reflog that conforms.

## Plan 20-03 Task 1 -- the strong layer goes red when an origin-only commit is merged (T-20-24)

**Context.** The strong layer's claim is that the merge base is still the pinned commit and that no
origin-only commit is reachable from HEAD. Proving it can fail requires a history in which one
genuinely was merged, and no such history may be created in this worktree (T-1-11). A throwaway
repository was built in the interpreter's own temporary directory with plumbing only -- `mktree`,
`commit-tree`, `update-ref`, `symbolic-ref`, `config`. No checkout, merge, cherry-pick, switch,
reset, clean or stash verb was used, there or anywhere else in this plan. The script asserts its
target is not this repository's root before every git call.

**RED command** (the script is `red_strong_layer_2003.py` in the session scratchpad, outside this
repository):

```
./.venv/Scripts/python.exe <scratchpad>/red_strong_layer_2003.py
```

**Output, verbatim:**

```
ORIGIN_ONLY 2
BASELINE_HOLDS True FACTS {'merge_base_of_head_and_origin': '9fc45d0c9bc5ae96e99791297395cf8a5d97358c', 'origin_only_commits_reachable_from_head': 0}
AFTER_MERGE_HOLDS False FACTS {'merge_base_of_head_and_origin': '8f92e477aeef34a862031aec42d960a0368a70f3', 'origin_only_commits_reachable_from_head': 2}
STRONG_LAYER_WENT_RED_ON_THE_MERGE
EXIT=1
```

**Reading.** Both legs are in one run, which is what makes it a control rather than a demonstration.
On the baseline the layer holds, reports the merge base `c0` and counts zero reachable origin-only
commits. After a two-parent commit of `l1` and `o2` becomes HEAD, the same function on the same
repository reports a different merge base -- `o2` itself, because the merged history now contains
it -- and counts both origin-only commits as reachable. The two commit ids differ between runs
because `commit-tree` records a wall-clock timestamp, so a rerun produces a fresh throwaway history
rather than these exact ids; what is reproducible is the pair of verdicts and the count of 2.

**Both RED controls exited 1.** Neither exit code was read through a pipe: each command was run
directly and its own status captured, and each run's output was written to a file outside this
repository and read back from there.

## Plan 20-04 Task 1 -- the pytest RED, before the adoption module existed

**Context.** Task 1 was executed test-first. `tests/test_demo1a_adoption_manifest.py` was written
and committed (`1ef78e3fa1`, `test(20-04)`) while `src/hayes_verify/demo1a_adoption_manifest.py`
was not in the tree at all.

**RED command:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_adoption_manifest.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
1 error in 0.27s
```

**The failing import, verbatim:**

```
tests\test_demo1a_adoption_manifest.py:40: in <module>
    from hayes_verify import demo1a_adoption_manifest as m
E   ImportError: cannot import name 'demo1a_adoption_manifest' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)
```

**Stated plainly: this is an absent-module RED, and it is the weakest evidence in this section.**
It proves the test file names a surface that did not exist. It proves nothing about whether the
adoption gate can tell a mismatched adoption from a correct one. The run below is the load-bearing
evidence, and it was run uncaught, outside pytest, against the implemented module, before any of
its green results were believed.

## Plan 20-04 Task 1 -- the adoption gate goes red on a mismatched source blob (T-20-36)

**Context.** `check_adoption_provenance`'s central claim is that every entry's `source_blob` is
recomputed from committed objects rather than trusted as written. A gate that reports no problem
for the committed manifest is worth nothing unless it has been seen reporting one. Both legs --
a mismatched blob, and the correct blob recomputed at run time through `walk_blobs` -- run in one
process, which is what makes this a control that discriminates rather than a demonstration that
merely reports something.

Every planted file lives under the interpreter's own temporary directory. The script asserts that
its workspace is not this repository's root before it writes anything, no git write verb is
invoked anywhere in it, and `git status --porcelain` was unchanged across the run (T-1-11).

**RED command** (the script is `red_adoption_blob_2004.py` in the session scratchpad, outside this
repository):

```
./.venv/Scripts/python.exe <scratchpad>/red_adoption_blob_2004.py
```

**Output, verbatim (the file the run was captured into, outside this repository):**

```
WRONG_BLOB_PROBLEMS ['SOURCE_BLOB_MISMATCH: ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_registry.py is 421fb3cf1ef3634a4b66a07bc42ff9c6de9f77ed, the entry says 0000000000000000000000000000000000000000']
CORRECT_BLOB_PROBLEMS []
GATE_DISCRIMINATES True
EXIT=1
```

**Reading.** The planted adoption is correct in every other respect -- the header agrees with its
entry, the destination exists, the named adoption test is defined, and the source row is
classified `adapt` -- so exactly one problem can fire, and exactly one does. The refusal names the
blob it recomputed and the blob the entry claimed, side by side, rather than reporting a bare
mismatch. Changing only the `source_blob` to the recomputed value clears it: the same gate, the
same workspace shape, no problems. That second leg is what rules out a gate that simply refuses
every adoption it is shown.

**Exit code `1`**, captured directly from the command's own status rather than through a pipe.

**Disclosure -- `gsd_run check tdd-red-evidence` was not run for this plan.** The gate parses its
`output` field as `node --test` TAP, which pytest never emits, so a valid pytest RED returns
`INVALID_RED` / `zero_tests_discovered`; the section above headed "Disclosure" records the same
finding for plans 20-01 and 20-02, and plan 20-03 hit it again. Following that precedent, the gate
was not invoked here. Its verdict for plan 20-04 is therefore **not recorded, because the gate was
not run** -- not because it passed. No TAP was synthesized: hand-writing `not ok 1 - <test name>`
would fabricate exactly the artifact the gate exists to verify.

---

## plan 20-05

### Task 1 -- a one-byte change to a DEMO-0 artifact is refused by `assert_demo0_file_matches_pin`

RECON-04's pin has two legs, and this control drives the first. A copy of
`generated/demo/demo_0_summary.json` is made under the interpreter's own temporary directory, one
byte of the **copy** is changed by XOR-ing its first byte with `0x01` -- not appended, not
truncated, so the copy stays exactly as long as the original -- and
`assert_demo0_file_matches_pin` is then called on it with no `pytest.raises` around it, so the
`AssertionError` is the process's own output rather than something a test framework absorbed.

Nothing under `generated/demo/` or `docs/demo/` was opened for writing (start ruling Q8, T-1-11).
The script asserts that its workspace is outside this repository before it writes anything, it
invokes no git verb at all, and `git status --porcelain -- generated/demo docs/demo` printed `0`
lines immediately after the run.

**RED command** (the script is `red_demo0_byte_2005.py` in the session scratchpad, outside this
repository):

```
./.venv/Scripts/python.exe <scratchpad>/red_demo0_byte_2005.py
```

**Output, verbatim (the file the run was captured into, outside this repository):**

```
SOURCE_UNTOUCHED True
COPY_LENGTH_UNCHANGED True
CLEAN_FILE_PASSES True
Traceback (most recent call last):
  File "<scratchpad>\red_demo0_byte_2005.py", line 47, in <module>
    t.assert_demo0_file_matches_pin(
  File "C:\temp\standars\hayes-verify\tests\test_demo1a_demo0_byte_unchanged.py", line 161, in assert_demo0_file_matches_pin
    assert computed == pinned_blob, (
           ^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: <tempdir>\demo_0_summary_one_byte_changed.json: normalised blob id d571bdc54785466259617ec59dedf0dd52ad3a8f does not equal the pin 6c4c2632006453179efa759059e4c3ffc5946275
```

**Exit code `1`**, captured directly from the command's own status rather than through a pipe.

**Reading.** The refusal names the blob it recomputed and the blob the pin claims, side by side,
rather than reporting a bare mismatch. `CLEAN_FILE_PASSES True` is printed by the same helper, in
the same process, moments earlier against the untouched artifact: that second leg is what rules
out a check which simply refuses every file it is shown. Two paths in the traceback were shortened
to `<scratchpad>` and `<tempdir>`; no other character of the output was altered.

The companion line-ending control is not reproduced here because it is not a separate mechanism:
`::test_a_line_ending_only_change_is_detected_by_the_carriage_return_pin` converts a copy to CRLF,
asserts that the normalised blob id **still equals** the literal -- so the blob-identity leg alone
would pass it -- and then observes the same helper raising on the carriage-return pin. That
assertion pair is the whole argument for pinning the counts per file, and it is run on every
invocation of the test file rather than once by hand.

**Disclosure -- `gsd_run check tdd-red-evidence` was not run for this plan.** The gate parses its
`output` field as `node --test` TAP, which pytest never emits, so a valid pytest RED returns
`INVALID_RED` / `zero_tests_discovered`; plans 20-01 through 20-04 each recorded hitting this.
Following that precedent and this plan's dispatch, the gate was not invoked. Its verdict for plan
20-05 is therefore **not recorded, because the gate was not run** -- not because it passed. No TAP
was synthesized: hand-writing a `not ok` line would fabricate exactly the artifact the gate exists
to verify.

### Task 2 addendum -- the counterpart refusal, and the M20-12 regression this plan introduced

**What went wrong first.** `build_demo0_scope_limitation` originally located each DEMO-0
counterpart by `row["group"]` **and** a path prefix/suffix. `group` is a *derived* label, and
D20-02 says a group is descriptive metadata that never replaces a row. Plan 20-02's mutant
`M20-12` collapses `derive_group` to the default group for every path; under it the rule matched
zero rows, this builder raised `DEMO0_SCOPE_COUNTERPART_UNRESOLVED` inside `build_record`, and
`killer_group_counts` never reached its assertion. `pytest.raises(AssertionError)` therefore saw
no `AssertionError` and **M20-12 stopped being killed by its named control**. The orchestrator's
full-set gate caught it; this plan's own verification sets did not include
`tests/test_demo1a_reconciliation_mutation_kills.py`.

**The fix.** Counterparts are now located by path shape alone -- `("src/", "_applicability.py")`
and `("src/", "_live_evaluator.py")`, each matching exactly one of the 289 rows. A path is the
artifact's own identity in the origin tree, which no mutation of this module's derivations can
move. The group is still recorded on each counterpart; it is simply no longer what finds it. The
refusal is unchanged and fires on exactly the same condition: not exactly one matching row.
Nothing in the mutation ledger was touched, no killer was relaxed, and no refusal was downgraded.

**Evidence 1 -- the refusal still fires, uncaught, on an unresolvable counterpart:**

```
./.venv/Scripts/python.exe -c "... build_demo0_scope_limitation(..., rows=[], ...)"
```

```
  File "src\hayes_verify\demo1a_reconciliation.py", line 1107, in build_demo0_scope_limitation
    raise ReconciliationRefusedError(
hayes_verify.demo1a_reconciliation.ReconciliationRefusedError: DEMO0_SCOPE_COUNTERPART_UNRESOLVED: spec item 3 matched 0 rows
```

Exit code `1`, taken from the command's own status rather than through a pipe. The repository path
prefix was shortened; no other character was altered. The same control also drives the two-match
case (`matched 2 rows`) and then resolves the real rows cleanly in the same test, so the refusal
is shown to discriminate rather than to refuse everything.

**Evidence 2 -- M20-12 is killed by its own named control again**, observed through wave 2's own
`observe_red` helper so the harness rather than a hand-written reproduction is what reports:

```
./.venv/Scripts/python.exe -c "... observe_red('M20-12') ..."
```

```
KILLED type=AssertionError  group_counts_in_message= True
MESSAGE_HEAD: group_counts expected {'onboarding-module': 11, 'onboarding-test-or-schema': 22, ...
```

The exception is an `AssertionError` carrying `group_counts`, which is exactly what
`test_every_declared_mutant_is_killed_by_its_named_control[M20-12]` requires -- not the
`ReconciliationRefusedError` that had been pre-empting it.

**Both properties now hold at once**, each with a named control:
`::test_the_scope_limitation_does_not_depend_on_the_derived_group` pins that a collapsed group
column still resolves both counterparts, and `::test_an_unresolvable_counterpart_is_refused` pins
that a genuinely unresolvable one still refuses loudly.
