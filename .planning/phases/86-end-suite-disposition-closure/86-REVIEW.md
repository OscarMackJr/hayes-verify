---
phase: 86-end-suite-disposition-closure
reviewed: 2026-12-14T03:12:19Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
  - .planning/v7.2-END-DISPOSITION-CHECK.py.txt
  - .planning/phases/86-end-suite-disposition-closure/86-SITTING-CHECK.py.txt
findings:
  critical: 2
  warning: 5
  info: 8
  total: 15
status: issues_found
---

# Phase 86: Code Review Report

**Reviewed:** 2026-12-14T03:12:19Z
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

The scope was set explicitly and covers three checkers: CHECK86 (`86-PREREG-CHECK.py.txt`), END72
(`v7.2-END-DISPOSITION-CHECK.py.txt`) and SIT86 (`86-SITTING-CHECK.py.txt`). No git-diff fallback was used.
Every self-test passes at the working tree: CHECK86 `SELF-TEST 83/83`, END72 `SELF-TEST 78/78`, SIT86
`SELF-TEST 80/80`, and SIT86 `--check-record` over the committed sitting record gives `PROBLEMS 0`.

Every claim below was tested with an in-memory probe under `C:/temp/v72-p86/review86/`. The probes edit source text
in memory or inject cases into `self_test()` in memory. No repository file was edited. Probe outputs are saved next to
the scripts (`p1..p4_*.out`).

There are two Critical findings:
- END72 does not apply D86-07's "if pass 2 re-ran all six shards, pass 2 alone decides". A node that pass 2 did not
  collect keeps its pass-1 PASSED.
- CHECK86's `--check-record` no longer re-derives anything except `expected_red` (pass-1 scope) and the
  `expected_pass` ledger binding. A record can carry self-declared exemptions (known skips, timeout-only reds, absent
  and gone nodes, pass-2 reds, predictions) and still print `PROBLEMS 0`. That is weaker than CHECK83.

The 86-05 and 86-06 rules themselves are load-bearing. All 22 in-memory disarms were killed by the self-test.

### Answers to the orchestrator's points

- **(a) § C row without its sitting ruling, now limited to C_IDS: checked, no defect.** A § C row outside C_IDS
  always gets `END.c_ids` ("has an id outside its frozen set", `:446-447`). A C_IDS row in § C with ruling `-` gets
  `END.type_disagrees` (`:566`). A C_IDS row with a ruling goes through the tally leg (`:590-593`). The early returns
  were traced and every one is closed by a problem the production maps produce:
  - CLOSED gives `END.closed_wrong`, because `CLOSED_EVIDENCE` is empty.
  - A `-T` ruling gives `END.type_disagrees`, because `T_ROWS` is empty.
  - A section with no selection gives `END.selection_not_verbatim`.
  - A missing section gives `END.accept_no_ruling`.

  A C_IDS id placed in another section gives that section's `_ids` "outside" problem plus `END.c_ids` "lacks". No row
  escapes both checks.
- **(b) 86-05 self-test cases: genuinely load-bearing.** `p1_end72_disarm.py` disarmed each rule in memory and ran
  the self-test. Every one was KILLED, in each case by the case named for it:
  - M01: C row without its ruling.
  - M02: C tally.
  - M03/M04: `t_want` both / doubled (CR83G-WR-01).
  - M05/M06: duplicate heading in-file / cross-file (CR83-IN-04).
  - M07: `commit_form` (CR83G-IN-01).
  - M08/M09: pinned loader refuses / runs the hashed bytes (CR83G-WR-02/03).
  - M10: `ruling_subject`.
  - M11: `-T` cross-cite.
- **(c) END72 86-06 additions.** The rules are load-bearing: M12-M22 were all KILLED. There are three gaps:
  - D86-07's all-six clause is not implemented (CR-01).
  - Path canonicalisation, generic labels, the ignored exit status and `;` in labels are Info items (IN-01..IN-04).
  - The path rule fails closed in every case probed. Absolute paths, a leading `/` and backslashes are rejected.
    `..`, `./`, `.PLANNING/` and `C:.planning/` pass `check_path_ok`, but then always fire `END.check_commit`,
    because `touches` compares the literal path with git's normalised `--name-only` output.
  - The 3 non-clean CHECK cases that were `ok` before the rule existed are meaningful now. Each is killed by
    disarming its own clause: M15 for the path, M18 for "twice", M19 for "absent". Against removing the CHECK routing
    altogether (M21) they still print `ok`, because they want `END.test_missing`. Only the clean CHECK case and the
    three other non-clean cases catch that disarm. This is acceptable, but stated in IN-05.
- **(d) CHECK86 H3, `## R83-E\d\d` only: a defect (WR-01).** It fails closed, but it is silent. It also forces
  Phase 86 rulings to borrow Phase 83's id space, and the 86-04 self-test cases build `R86-E..` dicts the parser
  cannot produce.
- **(e) SIT86 fixes for 86-REVIEW-SIT CR-01, CR-02, WR-01 and WR-02 (53d05ba9d8):**
  - CR-01 and CR-02 are fixed correctly.
  - WR-01 is fixed.
  - WR-02 is fixed only partly. The review's own reproduction line passes when it is placed after the notes line
    (WR-05). IN-01..06 of 86-REVIEW-SIT are not re-reported.
- **(f) Ruff, on scratch copies outside the repository with the repository config:** END72 has 7 findings and ENDCHK
  has 4. The 3 new ones are FURB167 x2 (`:837`) and PERF402 (`:305`). None is a defect (IN-08). CHECK86 is clean.

## Critical Issues

### CR-01: END72 lets a pass-1 PASSED stand when an all-six pass 2 did not collect the node (D86-07 not implemented)

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:230-263` (`parse_nodes`), `:420-421`, `:538-544`
**Issue:** D86-07 (86-CONTEXT.md:71-73) reads: "the latest pass that ran the node decides. **If pass 2 re-ran all six
shards, pass 2 alone decides.**"

`parse_nodes` keeps, for each node id, the highest pass in which that id appears on an outcome line. It never records
which shards each pass ran. A node can be missing from pass 2 for several reasons: its file failed to collect (pytest
writes `ERROR tests/<file>.py`, a file id, not the node id), it was deselected, or it was renamed. In each case the
node keeps its pass-1 `PASSED`. NODEPASS then states `PASS 1 PASSED` as the deciding pass, which breaks both D86-07
and T-86-71 ("a stale pass-1 PASSED stands").

**Failing input** (`p2_end72_edges.py` case A): `# run: pass-1 shard-1` with every node PASSED, then
`# run: pass-2 shard-1` with every node except the FIXED row's node PASSED, plus `ERROR tests/test_end72_synthetic.py`.
Output:
```
A all-six pass 2 without the node: ([], ['NODEPASS AUD71-5 tests/test_end72_synthetic.py::test_row_00 PASS 1 PASSED'])
```
The result is no problem, and the row counts as FIXED on a pass that D86-07 says does not decide.

**Fix:** record the shards each pass ran, from the `# run: pass-K shard-N` headers. Decide a node from the highest
pass whose shard set contains the node's shard. When the highest pass ran all six shards, a node absent from it is
`END.test_not_passed` ("absent from the deciding pass"), not the earlier pass's outcome. Sketch:
```python
ran: dict[int, set[int]] = {}           # pass -> shard numbers seen in headers
...
m = RUN_RE.match(x); cur = int(m.group(1)); ran.setdefault(cur, set()).add(int(m.group(2)))
...
top = max(ran) if ran else 0
if len(ran.get(top, ())) == 6:
    nodes = {n: v for n, v in nodes.items() if v[0] == top}   # pass 2 alone decides
```
Add the plant `latest pass: a node absent from an all-six pass 2 is not passed`, which wants `END.test_not_passed`.

### CR-02: CHECK86 `--check-record` accepts self-declared exemption lists; the record gate is weaker than CHECK83's

**File:** `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt:459-549` (`record_problems`),
`:564-595` (`check_record`); dead `rederive`/`fix_items` at `:311-445`
**Issue:** CHECK83's `check_record` re-derived every list of the record from pinned sources and compared it with the
record (`83-PREREG-CHECK.py.txt:363-420`). It covered list counts, `expected_red_timeout_only`, `expected_absent`,
`known_skips`, `watch`, `param_ids`, the `expected_gone79` nodes against the 79 record together with "function still
exists" and the `removed_by` commit-id form, and the predictions arithmetic.

CHECK86 dropped `rederive`. The 86-04 SUMMARY states this, and the function is still in the file as dead code. What
replaced it checks only two things:
- `expected_red` entries of scope `pass-1`, against `derive_red`;
- `expected_pass`, against the record's own ledger at the same commit.

`--classify` exempts by these lists:
- `known_skips` gives KNOWN_SKIP.
- `expected_red_timeout_only` gives PRE_TIMEOUT.
- `expected_absent` gives ABSENT_OK and suppresses `gone_unregistered`.
- `expected_gone79` suppresses `gone_unregistered`.
- `predictions` sets the NEW79/GONE79 targets.
- Pass-2 `expected_red` entries give PRE.

So the pre-registration can register arbitrary exemptions, and CDEND-02's `FINDINGS 0` then holds over a suite that
should not pass.

**Failing input** (`p3_check86.py`: cases injected into `self_test`, using its `rec1`/`rec2` and seams). Each case
prints `ok`, which means `record_problems` reports nothing:
```
ok PROBE-A record: self-declared known_skips entry
ok PROBE-B record: self-declared timeout-only red
ok PROBE-C record: self-declared expected_absent
ok PROBE-D record: gone79 entry with no commit id, predictions off by 6
ok PROBE-E pass-2 record: self-declared pass-2 red
```
`check_record` adds only the `derive_red` comparison, which filters out scope `pass-2` (`:588-589`). PROBE-E
therefore also passes the full `--check-record`.

**Fix:** restore re-derivation at AT for every list that `--classify` treats as an exemption. Bind each list to a
named committed source and read it through the seam at AT, as `derive_red` does:
- timeout-only from S76;
- `known_skips` from `scripts/suite_shard_tools.py`;
- `expected_absent` from 72-WREG-EXPECTED;
- `watch` from the 79 prereg;
- `expected_gone79` against the baseline node record, with the `removed_by` form and "def no longer exists" at AT;
- the predictions arithmetic.

Pass-2-scoped reds need a named source too, such as a run ruling or the pass-2 registration's own measured list, and
must not be free-form. Then delete `rederive`/`fix_items`, or wire them back in. Add one `P86.record` plant per list.
Until this is fixed, T-86-48's row ("judges ... every source at the record's own add commit") overstates what is
enforced.

## Warnings

### WR-01: CHECK86 run-rulings parser reads only `## R83-E\d\d` headings; Phase 86 rulings are silently ignored (H3)

**File:** `86-PREREG-CHECK.py.txt:228-257` (`:230`); self-test `:1582-1601`
**Issue:** `RUN_RULINGS` is `86-RUN-RULINGS.md`, but the heading regex accepts only `R83-E..` ids. A section
`## R86-E01 -- ...` is neither parsed nor reported as malformed. In `--classify`, the developer's Accept is invisible
and the red stays a FINDING. In `--check-rerun`, every `ruling_ids` entry is "not a run-rulings section selecting Fix".

This fails closed, but there is no diagnostic, so a STOP cannot be told apart from a real red. The only way to make
round-2 rulings visible is to number them `R83-E..` in a Phase 86 file, which collides with Phase 83's real `R83-E01..`
ids.

The 86-04 self-test cases (`rul4`, ids `R86-E13`/`R86-E14`) are hand-built dicts that the parser can never produce.
They therefore prove a state that production cannot reach (a synthetic fixture shaped to fit).
**Failing input** (`p3_check86.py`):
```
ok PROBE-H an R86-E01 section is neither parsed nor reported          (parsed 0, problems 0)
ok PROBE-H2 classify: the developer's R86 Accept is invisible         (['P86.red_unregistered'])
```
**Fix:** match `^## (R86-E\d\d[a-z]?) -- ` (or `R8[36]-E`, if the 83 records must still parse). Report any
`^## R\d\d-` heading that does not match as `P86.ruling_malformed`. Build the 86-04 rerun cases through
`parse_run_rulings(ruling_md("R86-E13", ...))`, not through literal dicts.

### WR-02: CHECK86 run rulings: one id on two sections is not reported; `--check-rerun` lets the last one win

**File:** `86-PREREG-CHECK.py.txt:228-257`, `:1023-1035`
**Issue:** `parse_run_rulings` has no duplicate-id check. Its END72 sibling gained one for CR83-IN-04.
- In `--check-rerun`, `rmap`/`{r["id"]: r ...}` keep the last section. Two sections with the same id but different
  nodes or selections are resolved silently, which is the "no ruling silently wins" failure that CR83-CR-03 closed for
  nodes.
- In `--classify`, both sections are applied, each to its own node.

**Failing input** (`p3_check86.py`): `ruling_md("R83-E01", tx, "Accept (Recommended)") + ruling_md("R83-E01", red[0],
"Fix it")` parses to `["R83-E01=Accept", "R83-E01=Fix"]` with no problems (`ok PROBE-G`).
**Fix:** collect the ids. A repeated id becomes a problem line `run-rulings: <id> heading seen more than once`, and
neither section is used.

### WR-03: CHECK86 pass-2 freeze path check reads only the new side of a rename

**File:** `86-PREREG-CHECK.py.txt:541-546` (`record_problems`), `:916-921` (`run_freeze_pass2`), `:209` (seam)
**Issue:** `name_status` runs `git show --name-status --format=` with rename detection on by default (verified in this
repository: `e3a31e3737` lists `R100\t<old>\t<new>`). `x.split("\t")[-1]` keeps only the destination. A FROZEN_R that
renames a file outside the allowed four into an allowed path therefore passes `P86.pass2_paths`, and `--freeze --pass
2` prints `FREEZE_OK`. The `lastfix..FROZEN_R` diff guard covers only `src` and `scripts`, so a test file removed this
way goes unseen at freeze time. Combined with CR-02's unchecked `expected_gone79`, the classify side can mask it as
well.

**Failing input** (`p3_check86.py`): names `M tests/suite_shards.json`, `M tests/suite_estimates.json`,
`R087 tests/test_demo5_real_render.py <86-ASSIGNMENT-WEIGHTS-PASS2.json>`, `A <86-PREREG-PASS2.json>`. Output:
```
ok PROBE-F pass-2 record: a rename out of tests/ into an allowed path     (no problem)
ok PROBE-F2 --freeze --pass 2 over the same rename                       (FREEZE_OK)
```
**Fix:** use `git show --name-status --no-renames --format= <rev>` in the seam, and check every tab-separated path
field: `for t in x.split("\t")[1:]`. Add the rename plant.

### WR-04: END72 `--check` reads the rulings, packet and node record from the working tree; GOV_PATHS does not cover them

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:54`, `:188-189`, `:318-347`, `:350-355`
**Issue:** `_base_env` reads `84-SITTING-RULINGS.md`, `86-SITTING-RULINGS.md` and `86-SITTING-PACKET.md` from disk,
and `load_env` reads `86-WREG-END.txt` from disk. `gov_changed` covers only CHECK80, `CLAUDE.md` and `.gitignore`. An
uncommitted edit to a ruling section therefore changes what `--check` accepts, and `PROBLEMS 0` can rest on bytes no
commit holds. Such an edit could be a different selection, or a new `## R86-..` section, which SIT86's tally (also fed
disk bytes, `:320`) would follow. The same applies to an uncommitted edit of the node record.

The self-test itself takes EXTRA from the committed HEAD record (`committed_placement`). This is RESEARCH trap 6, the
reason CHECK86 judges records at a commit.
**Failing input:** any working-tree edit to `86-SITTING-RULINGS.md` that SIT86 still judges clean. Nothing in
`--check` compares those bytes to HEAD. Proved by inspection: no `git diff`/`git show` touches these four paths on the
`--check` path.
**Fix:** read the four inputs with `git_blob("HEAD", rel)` in `_base_env`/`load_env`, or add them to `GOV_PATHS`
and refuse on a diff. Add a plant with `gov=lambda: True` keyed to a ruling-file change.

### WR-05: SIT86 WR-02 fix is partial: any line after the free-text notes line is exempt from the section whitelist

**File:** `.planning/phases/86-end-suite-disposition-closure/86-SITTING-CHECK.py.txt:311-338`
**Issue:** To allow multi-line notes (WR-01), the parser skips every line from `**Free-text notes (verbatim):**` up to
the relay line (`:319-320`). The 86-REVIEW-SIT WR-02 reproduction line is reported when it follows the selection. It
passes unreported when it follows the notes line, and so does a near-miss selection line. T-86-17's mitigation (now
`S.section_shape`) therefore still has the hole WR-02 described, moved down by one line.

**Failing input** (`p4_sit86.py`, form A, R86-13):
```
1  WR-02 line after the notes line: ([], ('R86-13', 'Leave out (EXTRA 6) (Recommended)', 1))
1' same line after the selection  : (['S.section_shape'], ...)
2  near-miss selection in notes    : ([], ...)          # '**Selection:** "List in section D (EXTRA 7)"'
```
**Fix:** record the notes the way selections are recorded, as one JSON string on the notes line (WR-01's escaping
rule). Then whitelist strictly: every non-blank line must be a known field line. Alternatively, keep multi-line notes
but report `S.section_shape` for any notes line that starts with `**`, `## ` or `- \``. Add the "after notes" plant.

## Info

### IN-01: END72 `check_path_ok` accepts non-canonical paths (fails closed later)

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:175-180`
**Issue:** `.planning/../.planning/x.py.txt`, `./.planning/x.py.txt`, `.PLANNING/x.py.txt` and
`C:.planning/x.py.txt` all return True (`p2_end72_edges.py` case C). Every one is then caught by `END.check_commit`,
because the literal path never equals git's `--name-only` output. However, the plant still runs and the problem
reported is misleading. No self-test case covers absolute, backslash or drive-relative paths. Disarming the
`is_absolute`/backslash clauses kills nothing.
**Fix:** require `path == PurePosixPath(path).as_posix()`, with no `.`/`..` parts and a `.planning/` prefix, before
resolving. Add absolute and backslash paths to the bad-path case.

### IN-02: END72 CHECK evidence accepts any label of any plant a row commit touched

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:493-511`
**Issue:** `CHECK .planning/v7.2-END-DISPOSITION-CHECK.py.txt::clean control` on an unrelated row passes the
selftest leg with the real seam (`p2_end72_edges.py` case D: "no problem"). Nothing ties the label to the finding the
row closes. This matches the node form's looseness and is flagged as a planner reading, not a ruling (header
`:13-14`).
**Fix:** record per row the plant labels its fix commit added: the label is absent from the plant at the commit's
parent and present at HEAD.

### IN-03: END72 ignores the plant's `--self-test` exit status

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:162-172`, `:509-511`
**Issue:** `run_selftest` caches stdout only, so a plant that prints `SELF-TEST n/n` and then exits non-zero is
judged full.
**Fix:** cache `(returncode, stdout)` and require `returncode == 0` in `check_cell`.

### IN-04: END72 labels containing `;` cannot be cited

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:380-381`, `:399-400`
**Issue:** The tests cell is split on `;`, so `CHECK p::a; b` becomes `['CHECK p::a', 'b']` (case F).
**Fix:** state the restriction, or split CHECK cells before the `;` split.

### IN-05: Three non-clean CHECK cases are vacuous against removing the CHECK routing

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:951-964`
**Issue:** Under M21 (routing removed, the old ENDCHK behaviour), "plant label absent", "plant label twice" and "path
not a .py.txt under .planning" still print `ok`, because `END.test_missing` comes from `def_count`. The disarm is
still caught by the clean case and the other three cases, so this is not a gap. However, these three cases name a
rule they do not isolate.
**Fix:** in each of them, also assert that no `def_count` call was made, or include a distinguishing message
substring.

### IN-06: END72 node-record grammar differs from CHECK86's `final79`

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:227`, `:241-246`
**Issue:** `RUN_RE` requires `^# run: pass-K shard-N$`. CHECK86 `final79` accepts `# run: ... uncounted` and skips
it. On a record that marks a pass uncounted, END72 reports `END.node_record` on the header and on every following
outcome line (case B: `['END.node_record']`). This fails closed, but the two checkers of one record family disagree
on its grammar.
**Fix:** define one header grammar, accept or forbid `uncounted` explicitly in both, and plant it.

### IN-07: CHECK86 / SIT86 robustness items

**File:** `86-PREREG-CHECK.py.txt:528`; `:997`; `:1017`; `86-SITTING-CHECK.py.txt:114-123`
**Issue:**
- A ledger entry with `kind: TEST` but no `evidence` key raises `KeyError` after being reported as malformed
  (`ok PROBE-I`).
- `check_rerun` raises on a path outside ROOT (`relative_to`) and on a bad self-declared `frozen1` (JSON of empty
  stdout) before it reaches its own `frozen1` check.
- SIT86 `sel_text` accepts JSON escapes, so `"Leave out \u0028EXTRA 6) (Recommended)"` is clean in SIT86 (case 3)
  although the line is not the verbatim label. END72 compares raw text and would refuse it.

All of these fail closed or crash.
**Fix:** use `.get("evidence")` in `have`, wrap `relative_to`, and read the manifest at `facts["record_add"]`.
Require `json.dumps(v, ensure_ascii=False) == raw` in `sel_text`.

### IN-08: Ruff on scratch copies (repository config)

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:142,305,375,837,211,288`
**Issue:** END72 has 7 findings and ENDCHK has 4. The 3 new ones are FURB167 `re.M`/`re.S` (`:837`) and PERF402
(`:305`, `for sid in d: dups.append(sid)`). The other 4 are inherited: FURB167 `:142`, S102 `exec` `:211` (intended,
pinned), PIE810 `:288`, FURB188 `:375`. CHECK86 is clean. SIT86 has 5 (ISC004 x4 for intentional implicit
concatenation, FURB188 x1). None is a defect, and `.py.txt` files are outside the lint gate.
**Fix:** optionally use `dups.extend(d)` and `re.MULTILINE | re.DOTALL`. Never run `ruff --fix` in this tree.

---

_Reviewed: 2026-12-14T03:12:19Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
