---
phase: 83-end-suite-disposition-closure
reviewed: 2026-12-11T00:00:00Z
depth: deep
files_reviewed: 7
files_reviewed_list:
  - src/hayes_verify/demo5_read_model.py
  - scripts/demo5_real_render.py
  - tests/test_demo5_read_model.py
  - tests/test_demo5_real_render_driver.py
  - tests/test_run_service_retained_gates.py
  - .planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt
  - .planning/v7.1-END-DISPOSITION-CHECK.py.txt
findings:
  critical: 4
  warning: 5
  info: 5
  total: 14
status: issues_found
---

# Phase 83: Code Review Report

**Reviewed:** 2026-12-11
**Depth:** deep
**Files Reviewed:** 7
**Status:** issues_found

## Narrative Findings (AI reviewer)

### Summary

Scope: `git diff 3764639e2f..HEAD` over the seven files listed above, and nothing else. I found
nothing new in the product fixes (`demo5_read_model.py`, `demo5_real_render.py`) beyond what was
already disclosed. The two new checkers do have fail-open paths. ENDCHK (the END disposition
check) prints `PROBLEMS 0` for a table where a row is ACCEPTED on a ruling that was never about
that row. I proved this against the committed table and rulings, in memory, with
`./.venv/Scripts/python.exe -B` running a scratch probe (`check_table` on a re-rendered table;
no file in the repository was written). CHECK83 (the pre-registration checker) has three
structural fail-opens: it takes rulings from any file, it accepts a re-run with no Fix ruling,
and its timeout check looks at only part of the failure section. The first and third were
checked by reading the code and by probe; the second by reading the code only. The known gaps
were not re-reported: `_parse_consumption` RecursionError, CHECK83 having no Part-R pass-2
form, and no ruling hook for P83.pin under R83-E04. The result of record was not re-judged.

## Critical Issues

### CR83-CR-01: ENDCHK skips every type check for any row that cites an `R83-T` ruling

**File:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:328-334` (with `:283-294`)
**Issue:** After `check_section` passes, `if "-T" in ruling: return` exits before the
type/selection agreement and before the section-B tally check. The type binding at `:321-327`
applies only to the two ids in `T_ROWS`. Any other row can therefore cite `R83-T01` or `R83-T02`,
copy that ruling's selection into its cell, and take any type.
**Proven scenario:** in the committed table, row `IN-01` (section A, FIXED, ruling `-`) was
rewritten in memory to `ACCEPTED | - | - | R83-T02 | ACCEPTED citing R80-39 (Recommended)`. The
result was `check_table -> []`, which prints `PROBLEMS 0`. A finding is then recorded as
ACCEPTED by a developer ruling about SHARD3-RESHARD. This is the gate's central guarantee
(header `:4`: "a row is ACCEPTED only by a developer's verbatim selection").
**Fix:**
```python
if "-T" in ruling:
    if T_ROWS.get(rid) != ruling:
        add("END.type_disagrees", rid, f"{ruling} rules only on {[k for k, v in T_ROWS.items() if v == ruling]}")
    return
```

### CR83-CR-02: ENDCHK never binds a ruling to the row that cites it (section A)

**File:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:130-146, 335-351`
**Issue:** `parse_rulings` throws away the subject in each heading (`## R83-01 -- CR81-WR-01
(...)`). `row_problems` checks only three things: the cited section exists, its selection
equals the cell, and its prefix matches the type. Section B is bound by the 83 tally. Section A
has no binding at all.
**Proven scenario:** row `IN-02` (section A, FIXED) was rewritten in memory to ACCEPTED, citing
`R80-01` with that ruling's selection. `R80-01` is the ruling for `META-66`. The result was
`check_table -> []`. Any of the 33 Accept rulings can therefore stand in for any section-A row,
and any FIXED row can be turned into an ACCEPTED one without a developer ruling on that item.
**Fix:** store the heading subject in `parse_rulings`
(`subj = lines[k].split(" -- ", 1)[1].split(" (")[0]`). In `row_problems`, add
`END.accept_no_ruling` (or a new `END.ruling_subject`) when `sec["subject"] != rid`, except
for an explicit allow-map of rulings that name several items (for example
`R80-39 -> SHARD3-RESHARD`). Add a self-test plant that cross-cites a donor ruling.

### CR83-CR-03: CHECK83 `--classify` takes Accept rulings and the record from any unpinned path

**File:** `.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt:608-634, 143-173, 483`
**Issue:** `run_classify` reads `--run-rulings` from any path the caller passes. It never compares
that path with `rec["run_rulings_path"]` (the path `check_record` pins at `:430`), and never
requires the file to be committed or hash-pinned. In the same way, `--prereg` is any JSON: it
is not compared with the committed `83-PREREG.json` blob, and `sources` pins are taken from the
record itself (`:471-474`). So an empty `sources` list passes the pin check. A ruling is
accepted on structure alone: one quoted selection that starts with `Accept`, plus the relay
line as literal text. When two sections name the same node, the last one wins
(`ruled = {r["node"]: r ...}`, `:479`), so a later Accept silently overrides an earlier Fix.
**Scenario:** an executor writes `scratch/rulings.md` holding
`## R83-E09 -- x`, `**Node:** tests/t.py::test_red`, `**Selection (verbatim):** "Accept"` and
the relay line. It then runs `--classify --prereg 83-PREREG.json --pass-dir P
--run-rulings scratch/rulings.md`. The red becomes `CLASS83 RULED` and the run prints
`FINDINGS 0`. That is an agent-authored ruling with no developer in the loop, which CLAUDE.md
§ Human checkpoints forbids.
**Fix:** in `run_classify`, refuse (exit 2) unless `Path(prereg).resolve() == ROOT /
RECORD_FILES[0]` and its bytes equal `git show HEAD:<record>`. Refuse unless `run_rulings`
resolves to `ROOT / rec["run_rulings_path"]` and has no uncommitted diff
(`git diff --quiet HEAD -- <path>`). Report a node named by more than one ruling as
`P83.ruling_malformed`.

### CR83-CR-04: CHECK83 `--check-rerun` passes a re-run that has no Fix ruling and a self-declared baseline

**File:** `.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt:664-707, 710-749`
**Issue:** `rerun_problems` checks Fix rulings only for the ids listed in `ruling_ids`, and fix
ancestry only for the commits listed in `fix_commits` (`:675-680`). Both may be empty lists, and
`need` (`:713`) requires only that the keys exist. `f1 = reg["frozen1"]` (`:723`) is also taken
from the registration. It is never compared with the record's FROZEN1 (C83-P, which
`run_freeze` derives at `:641-643`).
**Scenario:** a shard-3 test file is edited at FROZEN_k, and the registration has
`fix_commits: []`, `ruling_ids: []`, `touched_test_files: [<that file>]` and
`rerun_shards: ["shard-3"]`. `--check-rerun` prints `PROBLEMS 0`. `--check-effective` then
accepts pass 2 for shard-3, which replaces the red counted output without any developer Fix
ruling. A `frozen1` set to `FROZEN_k~1` also shrinks the diff, so earlier unregistered test or
code edits are hidden.
**Fix:** require `len(reg["ruling_ids"]) >= 1` and `len(reg["fix_commits"]) >= 1`. Require
`reg["frozen1"]` to equal the commit that added `RECORD_FILES[0]`, using the same
`git log --diff-filter=A` derivation as `run_freeze`. Require each Fix ruling's `node` to lie
in a file in `touched_test_files` or in a shard in `rerun_shards`.

## Warnings

### CR83-WR-01: `section_of` stops at pytest's in-traceback separators, so an AssertionError after a TimeoutExpired is not seen

**File:** `.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt:94, 450-462, 517-526`
**Issue:** `HEAD_ANY_RE = ^_+ .+ _+$` matches pytest's frame separator line
`_ _ _ _ _ _ ...` (probe: `True`). As a result, `section_of` returns only the text before the
first separator inside the failure.
**Proven scenario (probe):** the section holds a chained failure: first
`E subprocess.TimeoutExpired`, then "During handling ...", then a separator, then
`E AssertionError`. `section_of` returned 10 lines with `has timeout True` and
`has assert False`. The DEMO0-TIMEOUT node is then classed `PRE_TIMEOUT`, when the test is
really failing on an assertion. The same truncation also causes the opposite error: a real
timeout whose `E` line is in a later frame is reported as `P83.timeout_not_timeout`. Separately,
`section_of` matches on the bare function name, so two tests with the same name in different
files share the first section found.
**Fix:** end the section only at a header that matches `^_{3,} \S.* _{3,}$` and is not of the form
`^(_ )+_?$`, or at a `=` banner. Match the header on the full `Class.test` or file-qualified
name where pytest prints it.

### CR83-WR-02: ENDCHK accepts any revision expression as a commit and does not bind commits to rows

**File:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:71-77, 302-305`
**Issue:** `git cat-file -e <x>^{commit}` resolves `HEAD`, `main`, `HEAD~3` and any other
revision expression. The probe set row `IN-01`'s commit cell to `HEAD` and got `PROBLEMS 0`.
A FIXED row needs only one resolvable commit and any PASSED test, with nothing tying either
of them to the finding.
**Fix:** require `re.fullmatch(r"[0-9a-f]{10,40}", c)` before `git_resolves`. You may also
require the commit to touch the file of at least one named test (`git show --name-only`).

### CR83-WR-03: CHECK83 `--classify` without `--compare79` silently drops three checks

**File:** `.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt:569, 584-606, 615`
**Issue:** `--compare79` is optional (`pairs` need-set `{--prereg, --pass-dir}`). When it is left
out, `P83.gone_unregistered`, `P83.node_count` (new79/gone79 predictions) and
`P83.new_not_passed` never run, and nothing is printed to say so. In that case a shard that
quietly lost a block of collected nodes still reaches `FINDINGS 0`, as long as no listed node is
among those lost.
**Fix:** make `--compare79` required, or print `INFO COMPARE79 none` and add a
`P83.node_count` finding when `rec["predictions"]` exists but no baseline was supplied.

### CR83-WR-04: `--check-effective` trusts that a registration file exists, and takes the first of two duplicate COUNTED lines

**File:** `.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt:752-803`
**Issue:**
1. `regs[k]` is read from `83-RERUN-PASS{k}.json` whenever the file exists. Nothing checks that
   `--check-rerun` passed on it, or that it is committed, so an uncommitted draft registration
   will do.
2. Two `COUNTED pass-2 shard-3 <a>` / `<b>` lines silently keep the first (`k > top[...]` is
   strict).
3. `name` is `\S+`, so `../pass-1/shard-3.txt` makes a "pass-2" output be the pass-1 bytes.

**Scenario:** a failing pass-2 window and a later passing window are both listed. Whichever is
listed first is used, and `EFFECTIVE_OK` is printed.
**Fix:**
- Report a duplicate `(k, shard)` as `P83.effective_mismatch`.
- Refuse a `name` that contains `/`, `\` or `..`.
- Run `check_rerun` (or a check that the file is committed) inside `check_effective` for
  every `k >= 2`.

### CR83-WR-05: ENDCHK runs unpinned code and accepts a CLOSED row with no evidence

**File:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:171-172, 314-315`
**Issue:** `load_env` runs `83-SITTING-CHECK.py.txt` through `runpy.run_path` with no sha256
pin. CLASS72 is pinned, and CHECK83 pins this same file as `SIT_C`. Any edit to SITCHECK
therefore changes `tally_lines` and `BANNED`, which are the inputs for section B binding and
the banned-word check. Separately, `OA-SYNTH` may be CLOSED with ruling `-` and no test.
Nothing beyond `git_resolves` on its commits backs that status.
**Fix:** pin SITCHECK the same way as CLASS72, using the CHECK83 `SIT_C` value. For
`OA-SYNTH`, require the named commits to be exact hex and require a named ruling or test.

## Info

### CR83-IN-01: `_parse_consumption` has the same RecursionError gap (already disclosed)

**File:** `src/hayes_verify/demo5_read_model.py:230`
**Issue:** a deeply nested consumption record raises a bare RecursionError rather than being
refused as READ_RECORDS_UNREADABLE. The driver reports it as an `error results` hit, so it fails
closed. This is the known disclosure, recorded here only so the finding list is complete.
**Fix:** `except (ValueError, RecursionError)` at that site, with a test like
`test_a_deeply_nested_run_record_is_refused_unreadable`.

### CR83-IN-02: driver steps before the render can still print tracebacks that contain paths

**File:** `scripts/demo5_real_render.py:470-471, 549-566`
**Issue:** `Path(root).resolve()` (for example on an unreachable UNC root), `listing`,
`build_inputs` (a missing retained child or consumption record) and the `input_digests`
`json.loads` are all outside any guard. Any failure there prints a full traceback that includes
the path, despite the module docstring's "never a traceback, a path or a value" (D82-02). This
is fail-closed, but it contradicts the stated contract.
**Fix:** wrap these steps the same way as `deliver` (`print("error " + _error_entry(step, e))`,
then return a non-zero exit).

### CR83-IN-03: an error line names a private helper instead of the check

**File:** `scripts/demo5_real_render.py:286-301`; `tests/test_demo5_real_render_driver.py` (`== ["error _limitation_hits: PlantedError"]`)
**Issue:** `_guarded` reports `call.__name__`, so the error for the "limitations" check prints
the nested function's name, and the test pins that name. Renaming the helper changes the
operator-facing output.
**Fix:** set `_limitation_hits.__name__ = "limitation_problems"`, or pass an explicit step name to
`_guarded`.

### CR83-IN-04: ENDCHK silently resolves duplicate ids

**File:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:141-145, 262-264`
**Issue:**
- A repeated `## Rnn-xx --` heading silently replaces the earlier section, and the later
  selection wins.
- `R80`, `R83` and `R83T` sections are merged with `dict.update`.
- The same id in both section A and section B is not reported, because `END.duplicate` works
  within one section only.

**Fix:** report a ruling id seen twice, and an id that appears in both sections, as `END.duplicate`.

### CR83-IN-05: an expected red counts as PRE whatever its failure text

**File:** `.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt:504-509`
**Issue:** any FAILED or ERROR on an `expected_red` node is classed `PRE`. A registered red that
fails for a new reason (a regression masked by an old one) is not noticed. Only the
timeout-only list checks the reason.
**Fix:** for each red, register the expected first `E` line (or the exception class) and compare
it with the section, once CR83-WR-01 is fixed.

---

_Reviewed: 2026-12-11_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
