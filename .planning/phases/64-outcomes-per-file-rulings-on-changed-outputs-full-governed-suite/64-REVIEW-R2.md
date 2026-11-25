---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
reviewed: 2026-11-25T00:00:00Z
depth: standard
files_reviewed: 4
files_reviewed_list:
  - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK-R2.py.txt
  - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-CLASSIFY-R2.py.txt
  - tests/test_ems_v2_output_regen.py
  - .planning/v6.5-DISPATCH-RULE.md
findings:
  critical: 0
  warning: 4
  info: 2
  total: 6
status: issues_found
---

# Phase 64: Code Review Report, gap round R2 (plans 64-11..64-14)

**Reviewed:** 2026-11-25
**Depth:** standard
**Files Reviewed:** 4
**Status:** issues_found

## Summary

Scope:

- CHECK64R2 (`64-DISPATCH-CHECK-R2.py.txt`), reviewed as its diff against CHECK64 plus the functions that diff calls;
- classifier R2 (`64-WREG-CLASSIFY-R2.py.txt`), reviewed as its diff against the 64-09 classifier plus `classify`
  whole;
- the REGEN hunks since G0 (`6868b854b4..HEAD`);
- the `## The Phase 64 gap closure (plan 64-12)` section appended to `.planning/v6.5-DISPATCH-RULE.md`.

All measurements were in memory, with `./.venv/Scripts/python.exe` only. The scratch scripts are
`rv2_cr6401.py`, `rv2_wr.py` and `rv2_wr01.py` under
`C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/`.

**CR64-01 reproduced independently.** CHECK64R2 facts were loaded at HEAD (baseline PROBLEMS 0). A W13 `Stop`
section, and separately an S2 and an S1 `Stop` section, were appended under a single-hyphen heading and under an
en-dash heading:

| Record / heading | CHECK64R2 result | REGEN result |
|---|---|---|
| WOUT `## W13 - tests/y.py` + Stop, as a new rulings commit followed by a content commit | `leg_d11` sids `[D11.record_parse, D11.stop]`; `check()` PROBLEMS 2; `record_halts` True | `halt_reasons` = `[malformed section heading '## W13 - tests/y.py', 'Stop']`; `admitted_ids` raises `RecordError ... (CR64-01)` |
| WOUT `## W13 – tests/y.py` (en dash) + Stop | same: `[D11.record_parse, D11.stop]`, PROBLEMS 2 | same two reasons; `RecordError` |
| SUITE `## S2 - …` / `## S2 – …` + Stop | `leg_d7` sids `[D7.record_heading]` | n/a. REGEN never reads the suite record. `halt_reasons` over that text would still name both causes. |
| SUITE `## S1 - …` / `## S1 – …` + Stop | `[D7.record_heading]` | n/a |

I also tried headings that `malformed_headings` cannot see: `##W13 -- …`, `### W13 -- …` and ` ## W13 -- …`.
Each one fails closed by another route:

- The Stop body attaches to the previous section (N07). That section then has two selected lines, so
  `D11.record_parse` fires.
- `record_halts` still returns True through its raw scan.

So the CR64-01 class is closed in both CHECK64R2 and REGEN's parsers. I found one residue, on REGEN's `main` path
(WR64R2-01).

**The other closures, checked over real HEAD facts:**

- WR64-01: rewriting W06's selected line in place, as a new rulings commit, fires `D11.append_only`. With that sid
  disarmed, it no longer appears.
- WR64-02: changing N06's `new` in the table fires `D11.diff_binding`. `binding_results` reads 21 bound of 21
  admitted.
- IN64-04: `parse_args(["--self-tset"])` returns None.
- WR64-06: `kp_state` reads an empty, window-only, `read failed`, doubled-marker or mis-cased text as UNREAD.

No Critical issues remain. The four warnings are:

- a contract and test gap in REGEN's `--apply` refusal path;
- dispatch-rule prose that claims more scope than CHECK64R2 enforces;
- an operator-supplied, count-only `--collected` input;
- no executable check that the check files themselves stay unedited.

Known items, not re-reported: CHECK64R2 `--self-test` 132/132 at HEAD; the classifier's `grep -c 'FAIL'` = 11
(a 64-14 verify-wording issue).

## Warnings

### WR64R2-01: REGEN `--apply` over a committed record with a malformed heading dies with an uncaught `RecordError` before the halt check; the documented exit-3 refusal is unreachable and untested

**File:** `tests/test_ems_v2_output_regen.py:1368-1372` (main), `:1576-1596` (test)

**Issue:** `main` calls `committed_admission()` (line 1368) before `committed_halts()` (line 1369).
`committed_admission` calls `admitted_ids`, which now raises `RecordError` on any malformed `## ` line. `main` does
not catch `RecordError`, so the `halts` branch (exit 3, `refused: the committed record halts (D64-05): …`) is never
reached for that cause.

Reproduced in memory: with `_blob` patched to return the HEAD record plus a `## W13 - tests/y.py` Stop section, and
`regenerate` patched to raise, `main(["--work", <tmp>, "--apply", "W01"])` raised
`RecordError malformed section heading '## W13 - tests/y.py' (CR64-01)`. It did not return 3.

The result is still fail-closed: nothing is regenerated or written. But 64-13-SUMMARY states that `--apply` "now
refuses, with exit 3 … when the committed `64-WOUT-RULINGS.md` holds … any `## ` line that is not a section heading".
For that cause the statement is false. The process exits 1 with a traceback, which a verify one-liner keyed on exit 3,
or on the `refused:` stderr line, would misread.

`test_main_apply_refuses_a_halting_record_before_regenerating` patches `committed_halts` and leaves
`committed_admission` on the real HEAD record. So the test never exercises a record that both `committed_admission`
and `committed_halts` read, and it cannot see the ordering defect.

**Fix:** Evaluate halts first, and catch the parse error under the same refusal:

```python
    halts = committed_halts()
    if halts:
        print("refused: the committed record halts (D64-05): " + "; ".join(halts), file=sys.stderr)
        return 3
    try:
        admitted, table = committed_admission()
    except (RecordError, TableError) as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 3
```

Add a test that patches `_blob` (not `committed_halts`) to serve a malformed-heading record, and asserts `main(...) ==
3` with the D64-05 message. REGEN edits need a plan under the dispatch rule.

### WR64R2-02: The appended dispatch-rule sentence claims controls CHECK64R2 does not enforce ("any `## ` line of a rulings record", "a halt on a selected `Stop` wherever it sits")

**File:** `.planning/v6.5-DISPATCH-RULE.md:272`; `64-DISPATCH-CHECK-R2.py.txt:96-104, 755-769, 1460-1477, 1803-1810`

**Issue:** `GAP64_SENTENCE` is pinned by `D2.gap64`. It says the check of record refuses "any `## ` line of a rulings
record that is not a section heading" and halts "on a selected `Stop` wherever it sits". What the code does:

- `malformed_headings` is applied only to `64-WOUT-RULINGS.md` (via `parse_record`, `D11.record_parse`) and to
  `64-SUITE-RULINGS.md` (`D7.record_heading`).
- `64-GAP-RULINGS.md` gets only `section("## G00 -- ")`, so a malformed G01..G03 heading is invisible.
- `64-WREG-RULINGS.md` is not read by CHECK64R2 at all: not for headings, and not for append-only.
- The Stop halt (`record_halts` → `D11.stop`) exists only for the WOUT record. A `Stop` in a suite section, well-formed
  or not, is not a halt. `suite_items` simply admits no items for it, and a malformed one is reported only as
  `D7.record_heading`.

Under CLAUDE.md's threat-model rule, a later plan that cites this sentence as the mitigation for a GAP or WREG record
edit would cite a gate that does not exist. That is the T-1-19 / T-1-22 pattern.

**Fix:** In the next CHECK revision, either:

- narrow the sentence to the records actually covered ("`64-WOUT-RULINGS.md` and `64-SUITE-RULINGS.md`"; "a halt on a
  selected `Stop` in `64-WOUT-RULINGS.md` wherever it sits"); or
- extend `malformed_headings` and `prefix_breaks` to `64-GAP-RULINGS.md` and `64-WREG-RULINGS.md`, each with a strict
  mutant.

The rule is append-only, so a correction is an appended section that supersedes the sentence. It is not an in-place
edit.

### WR64R2-03: `CLASS.collected` checks an operator-typed number, by count only; it is not bound to `tests/suite_shards.json` or to any pinned collection artifact

**File:** `.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-CLASSIFY-R2.py.txt:296-303, 389-393, 764, 773-777`

**Issue:** WR64-07's fix asked for `classify` to read `tests/suite_shards.json`, or the collection-check output. R2
instead takes `--collected a,b,c,d,e,f` from the command line and compares only `len(counted)`. Two consequences:

1. **The input can be tautological.** Nothing ties the figures to an artifact, a sha256 or the manifest. Figures
   copied from the run's own summary totals make the rule vacuous. 64-WREG-RECHECK.md line 175 passes literals
   (57, 1534, …), which equal the effective counts by construction of how they were measured.
2. **It is identity-blind.** A shard that drops a no-baseline node and gains any other node of the same count still
   passes, for example a renamed test or a newly added test such as the five REGEN nodes from 64-13. A dropped
   `NO_BASELINE_PASS` node therefore remains invisible whenever another node offsets it. That is the original WR64-07
   gap, narrowed but not closed.

Related: 64-13-SUMMARY records that the REGEN shard's manifest `collected` figure is now 5 short. If the next run reads
its figures from the manifest, `CLASS.collected` will fire on that shard. If it reads them from the run, rule 1
applies.

**Fix:** Have `main` take `--manifest tests/suite_shards.json` (or the collection-check output, sha256-pinned on the
command line) and derive `collected` from it. Better still, take the collected node-id list per shard and require
`set(counted) == collected_ids[i]`, under a strict mutant that swaps one node for another at an equal count.

### WR64R2-04: No executable check keeps the check files themselves unedited; the "not edited" sentences and the `r2_present` gate rest on prose

**File:** `.planning/v6.5-DISPATCH-RULE.md:274`; `64-DISPATCH-CHECK-R2.py.txt:97, 570, 1201-1206, 1286-1288`

**Issue:** The new rule section says "`64-DISPATCH-CHECK.py.txt` is not edited". G03's ruled option says "CHECK64 itself
stays unedited". 64-14 states that the 64-09 classifier "stays the classifier of the 64-09 run … never edited". The
only enforcement of any of these is a one-shot verify line (`CHECK64_UNCHANGED`, `CLASSIFY_UNCHANGED`) at execution
time.

CHECK64R2 pins neither its own bytes, nor CHECK64's, nor either classifier's. A later commit that weakens
`record_halts` or `binding_results` in CHECK64R2 would be checked by the weakened copy and read `PROBLEMS 0`.

Separately, `D2.gap64` and the D1 pin of G00 apply only while `r2_present`. A later commit that deletes
`64-DISPATCH-CHECK-R2.py.txt` disarms both without a finding.

This is the same class as WR64-01: an invariant the phase relies on, stated but not executable.

**Fix:** Add a sub-rule to the next CHECK revision with a strict mutant for each case. It should require:

- each of `64-DISPATCH-CHECK.py.txt`, `64-DISPATCH-CHECK-R2.py.txt`, `64-WREG-CLASSIFY.py.txt` and
  `64-WREG-CLASSIFY-R2.py.txt` to have exactly one touching commit (its add) up to the checked revision;
- `r2_present` to stay true at every revision after C64-G1 `57ed81376b`.

## Info

### IN64R2-01: `binding_results` silently skips an admitted id whose binding quote cannot be computed

**File:** `64-DISPATCH-CHECK-R2.py.txt:1018-1047, 1062-1064`

**Issue:** `binding_quote` returns None in several cases: a path absent at E63, `apply_edits` returning None, a
`UnicodeDecodeError` in the strict `udiff` decode, or an entry with neither edits nor a whole entry.
`binding_results` then skips the id (`continue`), so `D11.diff_binding` cannot fail for it.

`parse_table` covers the first two cases as `D11.edits_parse`. It does not cover the third: `text_lines` decodes with
`errors="replace"`, so non-UTF-8 E63 bytes pass parsing and fail only the binding, silently. At HEAD, 21 of 21
admitted ids are bound, so this is latent.

**Fix:** Report `D11.diff_binding` for an admitted id with edits, or with a whole entry, whose quote is None. Or require
the INFO `bound` count to equal the number of admitted ids that carry edits or a whole entry.

### IN64R2-02: The READ marker's meaning lives in an uncommitted scratch script

**File:** `64-WREG-CLASSIFY-R2.py.txt:99-111`

**Issue:** `kp_state` trusts any text with one `read ok events <n>` line whose `n` matches its `Id : 506|507` lines.
That marker means "the read succeeded" only because `$SCRATCH/64-14-kp-strict.ps1` (sha256 `44a09966…`, quoted in
64-14-SUMMARY.md) emits it only on success. The script is not committed, and the classifier does not name its sha256.
A future run that produces KP texts with any other script that prints the marker, for example from a catch block,
would be read as clean.

**Fix:** Commit the strict KP script beside R2. Name its path and sha256 in R2's header and usage, and have the run
record cite it.

## Disposition of 64-REVIEW.md findings

| ID | Disposition | Evidence and reviewer's reading |
|---|---|---|
| CR64-01 | closed | CHECK64R2 at C64-G1 `57ed81376b`: `malformed_headings` feeds `D11.record_parse` and `D7.record_heading`; `record_halts` raw-scans a selected `"Stop"` (`D11.stop`). Strict mutants: `mutant-record-bad-heading-hyphen` / `-endash`, `mutant-stop-bad-heading-hyphen` / `-endash`, `mutant-suite-bad-heading`. REGEN at C64-G2 `35d9030fea`: `test_admitted_ids_refuses_a_malformed_heading`, `test_the_halt_reasons_name_stop_not_ruled_and_malformed_headings`. My own reading: reproduced in memory over HEAD facts (see Summary). Both heading forms, in the WOUT and suite records, give the expected sids in CHECK64R2, and REGEN's `halt_reasons` and `admitted_ids` refuse. The checks exist and are load-bearing. Residue: WR64R2-01 (REGEN `main` path). |
| WR64-01 | closed | CHECK64R2 `D11.append_only` (plus `D7.append_only` and `D2.gap_append_only`), `mutant-record-edited`, `control-append`, `57ed81376b`. My own reading: an in-place flip of W06's selected line, as a new rulings commit over HEAD facts, fires `D11.append_only`; with that sid disarmed, it is gone. Load-bearing. 64-WREG-RULINGS.md is not covered (WR64R2-02). |
| WR64-02 | closed | CHECK64R2 `D11.diff_binding` (`binding_quote` / `binding_results`), `mutant-diff-unbound` (W03), `mutant-whole-unbound` (W01), `57ed81376b`. My own reading: changing N06's `new` in the HEAD table fires `D11.diff_binding`, and HEAD binds 21 of 21 admitted ids. Load-bearing. Latent skip path: IN64R2-01. |
| WR64-03 | closed | REGEN `halt_reasons`, `committed_halts`, `apply_plan(..., *, halts)`, and the `main --apply` halt branch, at `35d9030fea`. Tests: `test_apply_refuses_a_halting_record`, `test_main_apply_refuses_a_halting_record_before_regenerating`, `test_the_committed_record_does_not_halt_and_admits_21_ids`. My own reading: for a well-formed Stop or `Not ruled.`, `admitted_ids` succeeds and `main` reaches the exit-3 refusal, so the check exists and is load-bearing. For a malformed heading the refusal is an uncaught `RecordError` (WR64R2-01). |
| WR64-04 | ruled | 64-GAP-RULINGS.md § G01, `**Option selected (verbatim):** "Carry as named debt"`. Carried to the v6.5 milestone audit by name. |
| WR64-05 | ruled | 64-GAP-RULINGS.md § G02, `**Option selected (verbatim):** "Carry, latent"`. Carried to the v6.5 milestone audit by name. |
| WR64-06 | closed | Classifier R2 at C64-G3 `e36b1ccf7a`: `kp_state` / `READ_RE`, `CLASS.kp_unread`, `CLASS.rerun_unjustified`, and the required `--shard-kp`. Mutants: `mutant-kp-silent`, `mutant-kp-table`, `mutant-kp-rerun-silent`, `mutant-rerun-unjustified`. 64-09 re-check at C64-G4 `2d03a1f3c0`. My own reading: `kp_state` returns UNREAD for empty, window-only, `read failed …`, doubled-marker and mis-cased texts, and READ only when the marker count equals the Id-line count. The re-run gate uses the shard's own KP. Load-bearing. Residue: IN64R2-02. |
| WR64-07 | closed | Classifier R2 `CLASS.collected`, with `--collected` required. Mutants: `mutant-collected-drop`, `mutant-no-tests-ran`, `mutant-deselected`. `e36b1ccf7a`. My own reading: the rule exists and fires on a count difference and on `deselected` / `no tests ran`. Its input is operator-typed, and the comparison is count-only (WR64R2-03). |
| IN64-01 | ruled | 64-GAP-RULINGS.md § G01, `**Option selected (verbatim):** "Carry as named debt"`. The option text names IN64-01. Carried to the v6.5 milestone audit. |
| IN64-02 | ruled | 64-GAP-RULINGS.md § G01, `**Option selected (verbatim):** "Carry as named debt"`. The option text names IN64-02. Carried to the v6.5 milestone audit. |
| IN64-03 | carried | Outside G00's scope; no plan closed it. Carried by name (N06 plant `ValueError`, tests/test_run_service_replay.py:234-238) to the v6.5 milestone audit. |
| IN64-04 | closed | CHECK64R2 `parse_args` plus the `main` exit 2, and `control-argv` (9 cases), at `57ed81376b`. My own reading: `parse_args(["--self-tset"])` returns None, so `main` prints usage and exits 2. CHECK64 itself is unedited and still ignores unknown arguments, but it is not the check of record from C64-G1 on. |
| IN64-05 | carried | Outside G00's scope; no plan closed it. Carried by name (the weak REGEN determinism legs) to the v6.5 milestone audit. |
| IN64-06 | carried | Outside G00's scope; no plan closed it. Carried by name (REGEN `edits_table` is weaker than CHECK64's `parse_table`) to the v6.5 milestone audit. |

---

_Reviewed: 2026-11-25_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
