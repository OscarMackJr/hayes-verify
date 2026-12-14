---
phase: 86-end-suite-disposition-closure
reviewed: 2026-12-14T16:55:13Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - .planning/v7.2-END-DISPOSITION-CHECK.py.txt
  - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
  - .planning/phases/86-end-suite-disposition-closure/86-SITTING-CHECK.py.txt
findings:
  critical: 2
  warning: 3
  info: 3
  total: 8
status: issues_found
---

# Phase 86: Code Review Report, round 2 (gap plans 86-07, 86-08, 86-09)

**Reviewed:** 2026-12-14T16:55:13Z
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

The scope was set explicitly: END72 (`.planning/v7.2-END-DISPOSITION-CHECK.py.txt`, changed by 86-07 at 642e2730a6),
CHECK86 (`86-PREREG-CHECK.py.txt`, changed by 86-08 at 2b8e5a696d and by 86-09 at 080bc2f136), and SIT86
(`86-SITTING-CHECK.py.txt`, unchanged, included only to confirm the gates). The diff base is `d5ccaf052d..HEAD`
(HEAD fe44fa37a1). No git-diff fallback was used. Finding ids use the `R2-` prefix, so they cannot collide with
86-REVIEW.md. 86-REVIEW.md was not touched.

The working-tree bytes equal HEAD for all three files. The sha256 values match the SUMMARYs: END72 `b4c00c46...cbf3a2`,
CHECK86 `9061f5e0...78bb5e`, SIT86 `147d6a5a...c3c857`. The gates, each run one at a time with
`./.venv/Scripts/python.exe -B`, gave:

| Gate | Result |
|------|--------|
| END72 `--self-test` | `SELF-TEST 87/87` |
| END72 `--rehearse` | `REHEARSE_OK` |
| CHECK86 `--self-test` | `SELF-TEST 107/107` |
| SIT86 `--self-test` | `SELF-TEST 80/80` |
| SIT86 `--check-record ... --rev 25d5251c83` | `UNRULED 0`, `PROBLEMS 0` |
| CHECK86 `--check-record PH/86-PREREG.json` | `REFUSED ... added by 0 commits` (fail-closed; no record is committed yet) |

No old case regressed. All 78 names in `86-07-old-cases.txt` print `ok` in END72. All 83 names in `86-08-old-cases.txt`
and all 91 in `86-09-old-cases.txt` print `ok` in CHECK86.

The gap plans' disarm and real-value probes were re-run:
- `86-07-disarm` and `86-09-disarm` are byte-equal to their saved outputs.
- `86-09-real` is byte-equal to its saved output.
- `86-08-disarm` differs only because D1 now also kills an 86-09 case. D5 still SURVIVES.

Every claim in this report was tested with an in-memory probe under `C:/temp/v72-p86/review86r2/`. Outputs are saved
next to the scripts:
- `r2_end72.py` / `.out`
- `r2_wr04_seam.py` / `.out`: real git in a throwaway repository under `review86r2/seamrepo`, never the project
  repository.
- `r2_check86.py` / `.out`
- re-runs of the round-1 probes and the 86-07 A6 probe.

No repository file other than this report was written.

**Closed by the gap plans:**
- CR-01's all-six clause, when the all-six pass is the highest pass.
- WR-01 and WR-02.
- WR-03.
- WR-04, proved through the real `head_equal` seam.
- The CR-02 lists that 86-09 names.

**Two Critical findings remain:**
- **R2-CR-01 (END72).** The all-six rule fires only when the all-six pass is also the *highest* pass. A partial pass 3
  after an all-six pass 2 brings back a pass-1 PASSED. This case is not covered by R86-G01, which rules only on a
  partial pass 2.
- **R2-CR-02 (CHECK86).** A pass-1 record can still carry a self-declared red. Give the entry any scope other than
  `pass-1`. `check_record` leaves it out of the RR + R71-E1 comparison, `derived_problems` binds pass-2 reds only in
  PASS2-kind records, and `--classify` then counts the node as PRE. `--check-record` prints `PROBLEMS 0`.

### Answers to the orchestrator's points

- **(a) CR-01: closed for the case D86-07's all-six clause names, but only when that pass is the highest pass.**
  - Probe A6 (six pass-1 headers, six pass-2 headers, the node absent from pass 2) prints
    `A6 ['END.test_not_passed'] []`. The row is not passed, and no pass-1 NODEPASS line is printed.
  - Probe A1, the reviewer's case A (one `pass-2 shard-1` header), still prints
    `A1 [] ['NODEPASS AUD71-5 tests/test_end72_synthetic.py::test_row_00 PASS 1 PASSED']`.
  - `p2_end72_edges.py` is byte-equal to the round-1 saved output.
  - The partial-pass behaviour is a ruled, disclosed limit, not a fix: R86-G01 "All-six only, carry rest
    (Recommended)". A node absent from a partial later pass keeps its earlier outcome, and NODEPASS states that
    earlier pass (`PASS 1 PASSED`). Case C2 pins this.
  - **The rule also has a defect outside R86-G01 (R2-CR-01).** When an all-six pass 2 is followed by any partial
    pass 3, the all-six rule stops applying. The node then gets back its pass-1 PASSED (`r2_end72.out` E1/E1b). Pass 2
    did re-run all six shards in that case, so D86-07 says pass 2 alone decides. The ruled limit does not cover it.
- **(b) WR-04: closed.** `r2_wr04_seam.py` seeds a throwaway git repository with copies of every file `--check`
  reads, commits them, and execs END72 with its `ROOT` inside that repository. `run_check` then runs real
  `head_equal`. For each of the four INPUT_PATHS:
  - A working-tree edit gives exactly one `PROBLEM END.input_stale <that path>` (PROBLEMS 109 -> 110).
  - A staged-but-uncommitted edit gives the same.
  - Restaging the original bytes clears it.
  - A node record removed from HEAD and left untracked gives `END.input_stale`.

  One weakness remains: the self-test does not pin the `load_env` wiring (R2-WR-02).
- **(c) WR-01, WR-02 and WR-03: closed.**
  - Probes PROBE-F, F2, G, H and H2 now report.
  - An `R86-E` heading is parsed, and an unknown `## R<digits>-` heading is reported.
  - A repeated id is reported and neither section is used.
  - Both sides of a rename are judged.

  Some heading forms are still silently ignored (R2-IN-01).

  **D5 is redundant code, not a gap in the test.** The `run_freeze_pass2` copy of the rename rule computes `ns_ok`
  from the same `gitf["name_status"](frozen)` that `record_problems` judges in the same call. Every reachable input
  that makes `ns_ok` false also makes `record_problems` non-empty:
  - With a PASS2-kind record, the two rules are identical.
  - With any other record kind, P86.record fires (`r2_check86.out` Q7).
  - With no record, the output is `no record`.

  No self-test input can therefore kill D5. Stubbing `record_problems` to `[]` shows that the copy itself works: the
  real code gives `NOT_OK` and D5 gives `FREEZE_OK` (Q6). T-86-96's "Disarms D4 and D5 `KILLED`" is false as
  written. The 86-08 SUMMARY disclosed this. The smallest fix is one shared helper used by both sites, so that D4
  covers both and no second copy exists:
  `def pass2_touched(ns_lines): return [t for x in ns_lines for t in x.split("\t")[1:]]`.
  The alternative is to keep the copy and add a case that stubs `record_problems`, as Q6 does (R2-IN-02).
- **(d) CR-02: closed for the lists 86-09 names. Not closed as a whole (R2-CR-02).**
  - `p3_check86.py` PROBE-A..E now each report `P86.derived`. PROBE-D reports three texts. The output is
    byte-equal to `86-09-post-p3.txt`.
  - Disclosed limits, ruled R86-G02 "Accept limits, disclose (Recommended)":
    - `predictions.new79` is not re-derived. Its effect is limited to the NEW79 count check, because a new red is
      still `P86.new_not_passed`.
    - The `shard` field of exemption entries is not judged. `classify83` never reads an entry's `shard`, since
      `shard_of` comes from the outputs, so the field has no effect on classification.
  - **Exemption paths that are still self-declared:**
    1. A pass-1 record's `expected_red` entry whose `scope` is anything but `pass-1`, such as `pass-2` or `whatever`
       (R2-CR-02; Q1, Q1b, Q1c, Q2).
    2. `--classify --baseline <path>`. This is an unbound on-disk file that drives `gone_unregistered` and the
       GONE79/NEW79 counts. It predates the gap commits (R2-WR-03).
  - **86-09 deviations:**
    - Cases 14-16 passing bytes is correct. It matches the real `_show`, which returns bytes.
    - Case 13 emitting one text when the run-rulings file is absent is fail-closed and acceptable. Q3 shows two
      unbound pass-2 reds giving one text, so the per-entry list is not printed until the file exists.
- **(e) D3 (`top >= 2`): it matters on exactly one reachable input, a `# run: pass-0 shard-N` header.** RUN_RE accepts
  that header with no problem.
  - Real code: `pass-0 shard-1` with the node PASSED, then an all-six pass 1 without the node, prints
    `[] [... PASS 0 PASSED]`.
  - Under D3, the same input prints `['END.test_not_passed'] []` (E2/E2-D3). A pass-0-only record is also passed
    (E2b).
  - Every other `k = 0` node comes from an outcome line before any header, or after a malformed header, and those
    already give `END.node_record`.

  The guard has a second job: it short-circuits `ran[top]` when no header exists. The literal disarm without `.get`
  raises `KeyError 0` (E4). The fix is to make the header grammar reject pass 0 and shards outside 1..6 (R2-WR-01).
  D3 then becomes an equivalent mutant.
- **(f) New defects:**
  - R2-CR-01: the all-six rule is computed over the highest pass only. It was introduced by 86-07.
  - R2-WR-02: the `load_env` seam is unpinned. It was introduced by 86-07.
  - R2-IN-03: the gone79 "def still defined" rule over-reaches. It was introduced by 86-09.
  - R2-CR-02 is the remainder of CR-02 that 86-09 did not cover.

  No old case regressed (see the Summary).

## Critical Issues

### R2-CR-01: END72 applies D86-07's all-six clause only when the all-six pass is the highest pass; a partial pass 3 revives a pass-1 PASSED

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:278-282` (`parse_nodes`)
**Issue:** The rule is:
```python
top = max(ran, default=0)
if top >= 2 and ALL_SHARDS <= ran[top]:
    nodes = {nd: kv for nd, kv in nodes.items() if kv[0] == top}
```
It looks only at the highest pass. CHECK86 supports pass-k re-runs for any k >= 2 (`pass_registration(k)`, which
reads `86-RERUN-PASS{k}.json`, and `check_effective`'s `COUNTED pass-(\d+)`). After an all-six pass 2, a fix to a
pass-2 red and its touched-shard re-run is therefore pass 3. As soon as any `# run: pass-3 shard-N` header appears,
`top` is 3 and `ran[3]` is not all six, so nothing is dropped. A node that the all-six pass 2 did not collect gets
back its pass-1 PASSED, and NODEPASS states `PASS 1 PASSED`. That is the failure CR-01 described (T-86-71, T-86-84),
reached by a different input.

R86-G01 does not cover this case. Its question and the T-86-86 row are about a node "absent from a *partial* later
pass", and their example is a partial pass 2. Here the pass that skipped the node *did* re-run all six shards, so
D86-07 ("If pass 2 re-ran all six shards, pass 2 alone decides") applies directly. A node absent from a partial pass
3 should keep its outcome from the all-six pass 2, which here is absent. It should not keep its pass-1 outcome.
**Failing input** (`review86r2/r2_end72.out`):
```
E0 control (all-six pass 2, no pass 3) ['END.test_not_passed'] []
E1 all-six pass 2 + partial pass 3 [] ['NODEPASS AUD71-5 tests/test_end72_synthetic.py::test_row_00 PASS 1 PASSED']
E1b all-six pass 2 + empty partial pass 3 header only [] ['NODEPASS AUD71-5 ... PASS 1 PASSED']
```
**Fix:** decide from the highest *all-six* pass K >= 2, and drop only the nodes whose deciding pass is below it:
```python
full = [k for k, s in ran.items() if k >= 2 and ALL_SHARDS <= s]
if full:
    floor = max(full)
    nodes = {nd: kv for nd, kv in nodes.items() if kv[0] >= floor}
```
With this rule C1-C6 are unchanged, E1/E1b give `END.test_not_passed`, and E1c is unchanged: a node FAILED in pass 2
that pass 3 did not re-run stays FAILED. Add the plant
`latest pass: a partial pass 3 does not revive a pass-1 PASSED over an all-six pass 2`, wanting
`END.test_not_passed`.

### R2-CR-02: CHECK86 still accepts a self-declared red in a pass-1 record: any non-`pass-1` scope escapes both the RR derivation and the run-ruling binding

**File:** `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt:517-521` (`record_problems` scope
check, pass 2 only), `:454-456` (`derived_problems` binds pass-2 reds only when `record_kind` is `_PASS2`),
`:619-620` (`check_record` compares only `scope == "pass-1"`), `:721-730` (`classify83` makes every `expected_red`
node PRE whatever its scope)
**Issue:** Four places treat the `scope` field differently:
- In a pass-1 record (`record_kind == RECORD_KIND`), `record_problems` never validates `scope`. Its
  "neither pass-1 nor pass-2" check runs only when `two` is true.
- `check_record` filters `got` to `e.get("scope", "pass-1") == "pass-1"`, so an entry with `scope: "pass-2"` (or
  `"whatever"`) is left out of the RR + R71-E1 comparison.
- `derived_problems` binds `scope == "pass-2"` reds only inside a PASS2-kind record.
- `classify83` ignores `scope`, so any `expected_red` node that fails with a matching registered reason is
  `CLASS83 PRE`.

A pass-1 pre-registration can therefore add any red. It needs a well-formed reason and a non-`pass-1` scope.
`--check-record` prints `PROBLEMS 0` and `--classify` gives no finding. This is the CR-02 failure ("the
pre-registration can register arbitrary exemptions, and CDEND-02's `FINDINGS 0` then holds over a suite that should
not pass") reached through the one list 86-09 bound for pass-2 records only. The R86-G02 limits (new79, shard) do not
cover it.
**Failing input** (`review86r2/r2_check86.out`, injected into `self_test`; want `[]` = "CHECK86 reports nothing"):
```
ok Q1 pass-1 record: self-declared red with scope pass-2 (record_problems)
ok Q1b pass-1 record: same through check_record                  (["PROBLEMS 0", "rc 0"])
ok Q1c classify: the self-declared pass-2-scoped red in a pass-1 record is PRE
ok Q1c' classify control: same red unregistered                   (["P86.red_unregistered"])
ok Q2 pass-1 record: self-declared red with scope 'whatever'
```
Q1b runs the full `check_record` through the synthetic seam. `derive_red` is replaced in memory by a clean derivation
equal to `rec1`'s pass-1 reds.
**Fix:** bind every red in every record kind:
```python
# record_problems: scope grammar for both kinds
allowed = ("pass-1", "pass-2") if two else ("pass-1",)
for e in rec.get("expected_red", []):
    if e.get("scope", "pass-1") not in allowed:
        p("record", f"expected_red {e.get('node')} scope {e.get('scope')!r} not allowed here")
# check_record: compare everything that is not a pass-2 red of a pass-2 record
got = sorted((e.get("id"), e.get("node")) for e in rec.get("expected_red", [])
             if not (two and e.get("scope") == "pass-2"))
```
Alternatively, drop the `record_kind` condition in `derived_problems` so that any `scope == "pass-2"` red needs an
Accept run ruling. Add plants `record: pass-1 record with a pass-2-scoped red` and
`record: pass-1 record with an unknown scope`, each wanting `P86.record`.

## Warnings

### R2-WR-01: END72 run-header grammar accepts `pass-0` and shard numbers outside 1..6; a pass-0 PASSED decides silently

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:238` (`RUN_RE`), `:254-261`
**Issue:** `RUN_RE = r"^# run: pass-(\d+) shard-(\d+)$"` accepts the following with no `END.node_record` problem
(`r2_end72.out` E3):
- `pass-0`
- `shard-0`
- `shard-7`
- zero-padded forms such as `pass-02 shard-01`

A `# run: pass-0 shard-1` block gives its nodes deciding pass 0. A FIXED row whose node PASSED only under pass 0 is
passed, and the output reads `NODEPASS ... PASS 0 PASSED` (E2b). The docstring says pass 0 means "outside any pass",
which already gives a problem, so a header that *names* pass 0 contradicts it.

This is also the only input on which the `top >= 2` guard (86-07 disarm D3) is observable (E2 vs E2-D3). Out-of-range
shards count toward `ran` but never toward `ALL_SHARDS`, so they are harmless to the all-six test, but they are not
reported.
**Fix:** `RUN_RE = re.compile(r"^# run: pass-([1-9]\d*) shard-([1-6])$")`. Any other `# run:` line already becomes
`malformed run header`. Add a plant for `pass-0` and one for `shard-7`, each wanting `END.node_record`. With this
grammar, D3 is an equivalent mutant except for its `KeyError` role on an empty `ran` (E4), which is worth a one-line
comment.

### R2-WR-02: END72 self-test does not pin `load_env`'s `input_equal=head_equal`; the WR-04 wiring can be disarmed with `SELF-TEST 87/87`

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:370-376` (`load_env`), self-test `:1023-1030`
**Issue:** All three WR-04 cases run on `synthetic_env`, where `input_equal` is injected. Replacing `load_env`'s
`input_equal=head_equal` with `input_equal=lambda path: True` leaves the self-test at `SELF-TEST 87/87`
(`r2_end72.out` E5: `SURVIVED`). Shrinking `INPUT_PATHS` is killed (E5b).

The live binding is evidenced only by the one-off scratch probe `86-07-inputs.py`, which is a text search for
`input_equal=head_equal` in the source. That probe lives outside the tree and runs no `--check`. T-86-87 cites it as
confirmation. Under the project rule that a mitigation must name an executable check, this half of T-86-87 has no
regression gate. The behaviour is correct today, as `r2_wr04_seam.out` proves through real git.
**Fix:** hoist the live seams into a module constant. For example:
```python
LIVE_SEAMS = dict(gov=gov_changed, ..., input_equal=head_equal)
```
`load_env` would `env.update(LIVE_SEAMS)`. Then add
`flag("inputs: load_env binds input_equal to head_equal", LIVE_SEAMS["input_equal"] is head_equal, True)`. This needs
no disk read of the absent node record.

### R2-WR-03: CHECK86 `--classify --baseline` is an unbound working-tree path; the 79 baseline that controls gone/new exemptions is self-chosen

**File:** `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt:878` (`run_classify`), `:798-818`
**Issue:** The issue predates the gap commits. It is reported because point (d) asks for every exemption path that is
still self-declared.

`base79 = final79(Path(baseline).read_bytes()...)` reads whatever file the caller names. It is never compared with
`79-WREG-BASELINE.txt` at the record's `base79` commit, nor at the add commit. Which nodes are `gone_n` and `new_n`
depends entirely on it. That set determines:
- whether `P86.gone_unregistered` fires;
- whether a red is `new_not_passed` or `red_unregistered`;
- the GONE79/NEW79 count checks.

86-09 now judges `expected_gone79` against `79-WREG-BASELINE.txt` at AT, while `--classify` judges collection against
the CLI file, so the two sides of one rule read different sources. A baseline file that leaves out a node removed
since 79 suppresses `gone_unregistered` for it.
**Fix:** read the baseline as `gitf["show"](rec["base79"], PH79 + "/79-WREG-BASELINE.txt")`, or refuse unless the
`--baseline` bytes equal that blob. Add a plant with a baseline missing one gone node, wanting `REFUSED` or
`P86.gone_unregistered`.

## Info

### R2-IN-01: CHECK86 run-rulings: several heading forms are still silently ignored; R83 ids still accepted in the Phase 86 file

**File:** `86-PREREG-CHECK.py.txt:261`, `:270-272`
**Issue:** The unknown-heading check is `^## R\d+-`. The following headings are neither parsed nor reported
(`r2_check86.out` Q4, `parsed 0, problems 0`):
- `### R86-E01 -- x`
- `##  R86-E01 -- x` (two spaces)
- `## r86-e01 -- x`
- ` ## R86-E01 -- x` (leading space)

`## R86-E1 -- `, `## R86-E01 --x` and `## R84-E01 -- ` are reported. The ignored forms fail closed, because the
ruling is invisible and the red stays a FINDING, but there is no diagnostic: this is WR-01's failure in narrower
forms. The planner pick that accepts `R83-E..` in `86-RUN-RULINGS.md` keeps open round 1's point that Phase 86
rulings can borrow Phase 83's id space.
**Fix:** report any line matching `(?i)^\s*#{1,6}\s*R\d+-` that `RUN_HEAD_RE` does not match. Consider accepting
only `R86-E` in a Phase 86 file and moving the R83-numbered self-test cases to R86.

### R2-IN-02: CHECK86 `run_freeze_pass2` path rule duplicates `record_problems`; T-86-96 "D4 and D5 KILLED" is not true

**File:** `86-PREREG-CHECK.py.txt:951-952` and `:567-571`; `86-08-PLAN.md` T-86-96
**Issue:** See answer (c). D5 cannot be killed through `run_freeze_pass2`, because `record_problems` on the same seam
always fires as well (Q6/Q7). The code is correct and the threat is mitigated by D4 and case g. The threat row's
claim about D5 is inaccurate, as the 86-08 SUMMARY disclosed.
**Fix:** use one helper for both sites, or add the Q6-style case that stubs `record_problems`. Annotate T-86-96 in the
next record that cites it.

### R2-IN-03: CHECK86 gone79 "function still defined" rule over-reaches for parametrised ids and same-named methods

**File:** `86-PREREG-CHECK.py.txt:440-445`
**Issue:** The rule strips `[...]` and searches the whole file for `def <fn>(`. A gone79 id such as
`tests/x.py::test_a[p1]`, gone because one parameter was removed while `test_a` remains, is reported as still
defined (`r2_check86.out` Q5: `['P86.derived']`). So is `Cls::test_m` when another class in the same file has
`test_m`. The rule fails closed: the entry cannot be registered, and the developer would need a ruling.
**Fix:** for `[`-ids, require that the parametrised id is absent from a collection record, or exempt `[`-ids from the
def rule and bind them to the baseline only. For class ids, search inside the class body.

---

_Reviewed: 2026-12-14T16:55:13Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
