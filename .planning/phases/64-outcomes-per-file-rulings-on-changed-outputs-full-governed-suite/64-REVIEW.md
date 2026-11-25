---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
reviewed: 2026-11-25T00:00:00Z
depth: standard
files_reviewed: 8
files_reviewed_list:
  - tests/test_ems_v2_output_regen.py
  - tests/test_run_service_entry_sources.py
  - tests/test_run_service_replay.py
  - tests/test_run_service_resume.py
  - tests/test_run_service_entry.py
  - tests/test_ems_v2_run_records_purity.py
  - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK.py.txt
  - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-CLASSIFY.py.txt
findings:
  critical: 1
  warning: 7
  info: 6
  total: 14
status: issues_found
---

# Phase 64: Code Review Report

**Reviewed:** 2026-11-25
**Depth:** standard
**Files Reviewed:** 8
**Status:** issues_found

## Summary

Scope: the three files new in this phase (REGEN `tests/test_ems_v2_output_regen.py`, CHECK64
`64-DISPATCH-CHECK.py.txt`, the classifier `64-WREG-CLASSIFY.py.txt`), reviewed whole. For the five
run-service test files, only the hunks changed since `065d493be4`.

These measurements were all read-only:

- CHECK64 at HEAD prints `PLANS 28` / `PROBLEMS 0`.
- Each of the 20 `Diff sha256:` values in `64-WOUT-PACKET.md` equals the sha256 of its fenced
  diff block. For every line-edit id, that block also equals a `difflib` diff regenerated from
  `64-WOUT-EDITS.json` over the E63 bytes. So, at HEAD, the diffs the developer ruled on are the
  diffs that were applied. (Scratch: `rv_diffsha.py`.)
- `64-WOUT-RULINGS.md` is append-only across its six rulings commits (each commit's bytes start
  with the previous commit's bytes), and HEAD equals the last of them.

The applied state is consistent with the rulings. The defects are in the gates, which have to
stay correct after this phase:

- CHECK64's record parser silently drops a section whose heading is slightly malformed. That
  disarms `D11.stop`, the check that T-64-51 and T-64-52 name.
- Two record properties the phase depends on have no executable check:
  - the record is never edited (append-only);
  - the R64-06 diff-sha binding.
- The classifier treats a missing or unreadable Kernel-Power read as "clean".
- The classifier cannot see no-baseline nodes that are absent from the run.
- The ruled N02..N05 rewrites leave the original masking assertions unreachable. Fixing that
  needs a new ruling.

Already ruled, so not re-reported: the tree-dependent D7 fixture in CHECK64's self-test, the
unruled N07 miscite-sealing question, and the classifier interpretations disclosed in
64-09-SUMMARY.md.

## Critical Issues

### CR64-01: CHECK64 silently drops a rulings section with a malformed heading, so a recorded `Stop` does not halt (`D11.stop` and `D11.record_parse` both fail open)

**File:** `.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK.py.txt:678-694, 722-743, 754-761`

**Issue:** `record_sections` keeps only lines that match `^## (\S+) -- `. Any other line that
starts with `## ` still ends the previous section's body, but it starts no section of its own.
Its body, including its `**Option selected (verbatim):** "Stop"` line, is discarded without a
trace. As a result:

- `parse_record` never sees the section, so `record_bad` stays empty.
- `record_halts` only falls back to a raw scan for `Not ruled.`, never for `"Stop"`, so it
  returns False.

Reproduced in memory against the real module (scratch `rv_probe.py`). The base record holds a
well-formed W12 Accept, followed by a W13 `Stop` section under each heading variant:

| W13 heading | `record_halts` | `record_bad` | parsed ids |
|---|---|---|---|
| `## W13 -- tests/y.py` | True | [] | W12, W13 |
| `## W13 - tests/y.py` (single hyphen) | **False** | **[]** | W12 |
| `## W13 – tests/y.py` (en dash) | **False** | **[]** | W12 |

The record is hand-written by the orchestrator, so a one-character slip in a Stop section's
heading lets every later apply commit pass `D11.stop`, `D11.record_parse` and `D11.commit`, with
`PROBLEMS 0`. D64-05 ("Stop pauses the phase … nothing is written") would then be bypassed
without any signal. T-64-51 and T-64-52 (64-06-PLAN.md) name `D11.stop` as their enforcing
check. None of the self-test mutants (`mutant-record-dup-id`, `mutant-record-question`,
`mutant-record-label`, `mutant-stop-then-apply`, `mutant-not-ruled-then-apply`) uses a malformed
heading, so the self-test cannot catch this.

REGEN's `admitted_ids` (`tests/test_ems_v2_output_regen.py:964-975`) uses the same heading regex.
There it fails closed (an Accept with a bad heading is simply not admitted), but REGEN ignores
Stop anyway (see WR64-03).

**Fix:** Treat any record line that starts with `## ` but does not match the section form as a
parse finding. Also make `record_halts` fail closed on any selected `Stop` line, whatever section
it sits in. Add a strict mutant for each:

```python
def record_sections(text):
    ...
    for i, line in enumerate(lines):
        if not line.startswith("## "):
            continue
        m = re.match(r"^## (\S+) -- ", line)
        if not m:
            out.append(("<malformed>", line, []))   # parse_record reports it as record_bad
            continue
        ...

def record_halts(text):
    ...
    return text is not None and any(
        line.rstrip("\r") in (RECORD_SEL + NOT_RULED,) or
        (line.startswith(RECORD_SEL) and norm_label(line.rstrip("\r")[len(RECORD_SEL):].strip('"')) == "Stop")
        for line in text.split("\n")
    )
```

Add self-test mutants `mutant-stop-bad-heading` (`D11.stop`) and `mutant-record-bad-heading`
(`D11.record_parse`), using the single-hyphen and en-dash headings. CHECK64 is the dispatch check
of record, so this is a change to it: per 64-01 § Common, it needs a new plan.

## Warnings

### WR64-01: No check enforces that a recorded rulings section is never edited; a later commit that flips a selection passes CHECK64

**File:** `.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK.py.txt:1492-1604` (leg D11), `:513-516` (load)

**Issue:** 64-01 § Common says a recorded section is "never edited (T-63-98 class)". `load()`
reads the record text at every rulings commit, but `leg_d11` never compares one commit's
sections with the next.

Suppose a later commit rewrites W06's `"Keep old"` as `"Accept"`, leaving the question line
unchanged. Then:

- `D11.question` still passes (the question line is unchanged).
- `D11.label` still passes (the bullet exists).
- `admitted_ids` at HEAD admits W06.
- `D11.commit` finds that rewriting rulings commit as an admitting ancestor of the apply commit.

T-64-50 cites `D11.question` and `D11.label` against "an agent authors, infers … a ruling", and
neither can detect an edited selection. The record is append-only at HEAD (measured: each of the
six rulings commits is a byte prefix of the next), so nothing has gone wrong. But no executable
check enforces the property. Under CLAUDE.md's threat-model rule that is an intention, not a
mitigation.

**Fix:** In `leg_d11`, add sub-rule `D11.append_only`. For consecutive entries of
`d["rulings_commits"]`, require `prev_text` to be a byte prefix of `next_text`, or at least
require each earlier section's lines to be unchanged in every later commit. Give it a strict
mutant that flips one earlier selection.

### WR64-02: R64-06's "Rewrite is the ruling for exactly the quoted diff" is not re-verified by any committed check

**File:** `.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK.py.txt:1518-1529`; `tests/test_ems_v2_output_regen.py:923-931, 1387-1394`

**Issue:** `R6401_SENTENCE` says a Rewrite admits "exactly the quoted diff". However:

- `D11.label` only checks that a bullet ``- `<label>` -- "`` exists. It never reads the
  description, so it never checks the quoted `diff sha256 <hex>`.
- REGEN takes N edits straight from the committed table (`_edits_by_id`), with no hash binding.
- The only recomputation was the one-shot scratch `64-05-render.py --check` (T-64-40).
  `D11.edits_frozen` keeps the table fixed, but nothing ties the frozen table to the shas in the
  record.

A table and packet built inconsistently before the rulings would pass every committed gate. I
recomputed all 20 diff shas and the binding holds at HEAD, so this is a missing-regression-check
finding, not a present defect.

**Fix:** In CHECK64 (or as a REGEN test), for every admitted id whose selected option
description contains `diff sha256 <64 hex>`, rebuild the unified diff of E63 against E63 plus
that id's table edits (the same `difflib` form as the packet) and require its sha256 to equal the
quoted value. Add a mutant that changes one N edit's `new`.

### WR64-03: `--apply` ignores a recorded `Stop` or `Not ruled.` and writes admitted files anyway

**File:** `tests/test_ems_v2_output_regen.py:960-995, 1082-1101, 1328-1340`

**Issue:** REGEN's `admitted_ids` maps `Stop` and `Not ruled.` to "not admitted", but never
refuses on them. `apply_plan` writes every requested Accept/Rewrite id, even when the committed
record already holds a Stop in another section.

D64-05 says "Stop pauses the phase … nothing is written". Only CHECK64 `D11.stop` notices, and
only after an apply commit exists; by then the working tree has already been written. T-64-22
cites REGEN's own refusal tests for `--apply`, and none of them covers a halting record.

**Fix:** Make `admitted_ids`, or `committed_admission`, report halts, and have `apply_plan` raise
`ApplyRefused` when the committed record holds any `Stop` or `Not ruled.` selection. Extend
`test_the_admitted_set_is_read_from_an_answered_record` (whose record already contains
`P01: Stop` and `N07: Not ruled.`) to assert that `apply_plan` refuses on it.

### WR64-04: The N02..N05 rewrites make the masking assertions unreachable; no test now checks what the test name and module docstring claim

**File:** `tests/test_run_service_entry_sources.py:214-340` (dead tail `:326-340`); `:1-9`, `:69`, `:90-93`, `:148-156`

**Issue:** `MISSING_SOURCE_PLANTS` has exactly four members. N02, N03, N04 and N05 each add an
`if plant == ...: ... return` branch, so every parametrization returns before line 326. The
original assertions at `:326-340` can never run:

- every row `(UNSUPPORTED, EVALUATOR_NOT_INVOKED)`;
- no row is PASS or FAIL;
- the `_plant_effects` negative control.

`MASKED_ROW`, `_plant_effects` and `CLEAN_DIGESTS` are now used only by that dead code. The
function name `..._is_masked_by_the_applicability_gate` and the module docstring (`:3-9`: "every
control stops at the applicability gate … no row is PASS or FAIL") now say the opposite of what
the branches assert: N02 and N04 assert 9 PASS rows. The packet disclosed that "the test name
still says masked". The unreachable tail and the docstring were not raised.

The rewrites were ruled by diff sha256 (N02 `cc64ec1a`, N03 `ad685f62`, N04 `cc6f7655`, N05
`0f24bc10`), and `D11.content` pins these bytes, so **any fix needs a new ruling**.

**Fix (needs a new WOUT-01/R64-02 question):** Do one of the following:

- Delete the unreachable tail and the helpers only it uses, and rename the test and docstring to
  the measured behaviour.
- Restructure it as one table-driven assertion (see IN64-02).

### WR64-05: `CLEAN_DIGESTS` in `test_run_service_entry_sources.py` still holds the old clean-package digest; REGEN's site table missed it and has no sweep that would find it

**File:** `tests/test_run_service_entry_sources.py:90-93`; `tests/test_ems_v2_output_regen.py:277-281, 1517-1531`

**Issue:** `CLEAN_DIGESTS[0]` is `94826fc0…` (`_L948`), the pre-phase clean-run package sha256.
The clean package golden is now `500a8e73…` (W01). That is the same meaning as the W04, W05,
W07, W08 and W09 sites REGEN regenerated, yet `test_run_service_entry_sources.py` has no
`OUTPUTS` site and is not in `SAME_LITERAL_EXCLUDED`.

It stays green only because of WR64-04: its only reader, `_plant_effects`, sits in unreachable
code. Add any fifth plant to `MISSING_SOURCE_PLANTS` and `_plant_effects(PACKAGE_GOLDEN_PATH...)
== ()` fails.

The underlying gap: `test_the_site_table_excludes_the_same_literal_sites` counts literal
occurrences only inside paths that already have sites. Nothing proves that the remaining
occurrences of the eight old literals elsewhere in `tests/` are all "different meaning". A grep
at HEAD finds `94826fc0` in `test_run_service_entry_sources.py`, `test_run_service_terminal.py`
and `test_demo3_run_request.py`; only the latter two are excluded.

**Fix:** Add a REGEN test that sweeps `tests/*.py` at HEAD for each old literal and requires every
hit to be either an `OUTPUTS` site's path or a `SAME_LITERAL_EXCLUDED` path. Then put the
`CLEAN_DIGESTS` site to the developer (or delete it with WR64-04's tail). Either way it needs a
ruling.

### WR64-06: The classifier counts a re-run as "clean" when the Kernel-Power read is empty or failed, and accepts a re-run for any shard

**File:** `.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-CLASSIFY.py.txt:82, 292-299, 311-318`

**Issue:** A re-run is "clean" exactly when its `--rerun-kp` text has no `Id : 506|507` line, no
`TimeoutExpired`, and ends with a summary line. Clean is therefore the default for an absent
signal:

- The recorded KP script (`64-09-kp.ps1` in 64-09-SUMMARY.md) calls `Get-WinEvent ...
  -ErrorAction SilentlyContinue`. An access-denied or log-unavailable error writes only the
  `window local …` line, which the classifier reads as clean.
- `EVENT_RE` matches only `Format-List` output. A `Format-Table` read of a real 507 event would
  also look clean.

Also, `classify` accepts `--rerun n=...` for any shard, and a clean re-run then replaces the
shard's outcomes outright. D64-13 allows a re-run only for a shard that overlapped standby or
timed out, but that precondition lives only in a separate scratch rerun-check. Within the
committed classifier, a red shard that was re-run until green is absorbed as `CLASS RERUN`, not
reported as a FINDING.

**Fix:** Require a positive "read succeeded" marker in the KP text, for example a line
`events <n>` with `n` parsed, written by the script without `SilentlyContinue`. Treat a missing
marker as unclean. Give `classify` the original shard's KP text as well, and raise a finding for
any `--rerun` of a shard that had no standby event, no timeout and a summary line. Add mutants for
both.

### WR64-07: The classifier cannot detect no-baseline nodes that are absent from the run

**File:** `.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-CLASSIFY.py.txt:379-384`

**Issue:** Absence is detected only for nodes in the expected file (`CLASS.absent`) or in the
baseline (`CLASS.baselined`). At F the run had 5973 `NO_BASELINE_PASS` nodes, about 64% of 9387,
and any of them could disappear without a finding. Ways that can happen:

- a deselect or `-k`;
- a manifest row dropped;
- a summary of `no tests ran`, which `parse_body` accepts as `{}` and `counts_agree` accepts.

64-09 compensated with a separate scratch collection check, and its recorded per-shard summary
totals do equal the collected counts (57, 1534, 1622, 1498, 1305, 3371). But the committed
classifier that the WREG-01 records cite cannot see the gap.

**Fix:** Pass `tests/suite_shards.json` (or the collection-check output) to `classify`. Require
each shard's effective node count, or its summary total, to equal that shard's `collected`, with
a new sub-rule `CLASS.collected` and a mutant that drops one no-baseline node.

## Info

### IN64-01: Stale provenance comments and docstrings on regenerated values (each needs a ruling, since D11.content pins the bytes)

**File:** `tests/test_run_service_entry.py:921-923, 926-927`; `tests/test_run_service_entry_sources.py:1-9, 70-71`

**Issue:** `A2_PACKAGE_SHA256` and `DISARMED_PACKAGE_SHA256` still say "Pre-registered at
planning (43-13-PLAN.md / 43-09-PLAN.md)", and `PLANT_DIGESTS` still says "pre-registered at
planning (43-08-PLAN.md)". All of these values were regenerated by REGEN in Phase 64 (W03,
N02..N05).

**Fix:** Name the Phase 64 regeneration (REGEN, its WOUT-01 id) in a future ruled edit.

### IN64-02: N02..N05 repeat the same 25-line block four times (ruled; refactor needs a new ruling)

**File:** `tests/test_run_service_entry_sources.py:214-325`

**Issue:** The counting loop, the digest checks and the golden negative control are copied four
times; only the expected `counts` dict differs. They are also placed inconsistently around the
`record["terminal_state"]` and `len(rows) == 21` asserts. N02 skips the record-level `SEALED`
assert.

**Fix:** Use one `EXPECTED_COUNTS[plant]` table and one assertion path, under a new ruling.

### IN64-03: N06's plant raises `ValueError` rather than a test assertion when no dict condition exists

**File:** `tests/test_run_service_replay.py:234-238`

**Issue:** `[condition, *_rest] = [...]` raises an unpacking `ValueError` inside the planted
callback if the package has no dict condition. The test then errors inside the replay harness
instead of failing with a clear message. The diff is ruled (e44ff02b).

**Fix:** In a future ruled edit, assert the list is non-empty with a message.

### IN64-04: CHECK64's `main` silently ignores unknown arguments

**File:** `.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK.py.txt:2623-2641`

**Issue:** A typo such as `--self-tset` runs the plain check and prints `PROBLEMS 0`. A
verify one-liner that greps only the exit code would read that as a self-test pass.

**Fix:** Reject any argument other than `--end <rev>` and `--self-test` with exit 2.

### IN64-05: Two REGEN determinism legs are weaker than their names

**File:** `tests/test_ems_v2_output_regen.py:1378-1384, 1397-1413`

**Issue:**

- `test_the_fresh_regeneration_check_is_load_bearing` compares `expected_tree(...)` with
  `expected_tree(...)`. It shows that `output_problems` sees a flipped byte, but never runs the
  working-tree read (`_tree_bytes`) that the real test depends on.
- `test_two_regenerations_are_byte_identical` regenerates twice in one interpreter, so
  process-level caches are shared. Cross-process determinism comes only from the W-A child test.

**Fix:** In the load-bearing test, build `actual` from a temporary directory through the same
reader the real test uses. Note in the docstring that cross-process determinism is covered by
`test_the_regeneration_does_not_depend_on_the_helper_modules_edits`.

### IN64-06: REGEN and CHECK64 parse the same edits table to different standards

**File:** `tests/test_ems_v2_output_regen.py:998-1021` vs `64-DISPATCH-CHECK.py.txt:780-880`

**Issue:** REGEN's `edits_table` does not check any of the following:

- the `kind` field;
- that paths are in `CONTENT_PATHS`;
- field types;
- the 22-id order;
- literal counts.

A missing `new`, `old` or `path` key escapes as a bare `KeyError`, not a `TableError`. `--apply`
writes to `REPO_ROOT / edit["path"]` on the strength of that weaker parse, protected only
indirectly (`start_bytes` must exist at E63, and drift is checked).

**Fix:** Have REGEN apply CHECK64's structural rules, at least the path allowlist and the
kind/type checks, before `--apply` writes.

---

_Reviewed: 2026-11-25_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
