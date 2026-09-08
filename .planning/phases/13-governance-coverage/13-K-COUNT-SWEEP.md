# Phase 13 — GOV-02 `-k` Collection Count Sweep

**Date:** 2026-09-07

**Status:** Closed sweep record for GOV-02. Every project-wide acceptance criterion asserting an
exact pytest collection count (the `collects exactly N` shape) is measured once, on this dated
table, against the tree as it stood at commit `6152968859` (`git log -1 --format=%H`, HEAD at the
start of this plan). Four criteria are found arithmetically wrong and corrected in place under
`## Corrections, disclosed` below (plan Task 2). Two criteria (rows 16-17) are a relative-delta
shape and are evaluated as delta arithmetic, not corrected. Three criteria (rows 20, 21, 23) are a
whole-file, intra-plan growth-checkpoint shape — correct for their own task's moment, since
superseded by legitimate later growth of the same shared file — and are likewise not corrected.
This record, and only this record, is what proves any of the 26 counts today; nothing re-runs them.

> **Amendment, 2026-09-07 — two transcription defects corrected.** Phase 13's verification pass
> (`13-VERIFICATION.md`) found that the "Measuring command and output" blocks at **Site 2** and
> **Site 4** each quoted a test name that has never existed in this repository, and each transcribed
> the collection order wrongly. Both blocks have been re-measured and replaced, and each carries an
> inline dated correction note stating verbatim what it previously said. **Neither count moved** — 3
> and 5 respectively, re-collected and confirmed — so all four corrections this sweep justifies, and
> T-9-p's verbatim citation, stand entirely unaffected. The defect was in transcribed output, not in
> arithmetic. It is recorded here at the top because the sentence immediately above claims this
> record is the sole proof of these counts, which makes an invented line in it materially
> misleading rather than cosmetic.

**Rule applied throughout.** Per `CLAUDE.md` § *Threat models: a mitigation must name what enforces
it*: a row asserting that something is enforced must name the executable check that enforces it, or
carry `accept` with a rationale. This sweep is the written record D13-02/D13-08 require to exist in
place of an enforcing gate — see `## No gate enforces these counts` below, which states plainly that
no such gate exists for these 26 counts, rather than letting this table imply one.

---

## Population derivation

Per Task 1's explicit instruction, the population is **derived independently in this plan**, not
taken from `13-RESEARCH.md`.

**Command (raw, whole-file text, any section, all `*-PLAN.md` under `.planning/phases/`):**

```
./.venv/Scripts/python.exe -c "
import re, glob
files = sorted(glob.glob('.planning/phases/**/*-PLAN.md', recursive=True))
hits = []
for f in files:
    text = open(f, encoding='utf-8').read()
    for i, line in enumerate(text.splitlines(), start=1):
        if re.search(r'\bcollects\b', line) and re.search(r'\bexactly\b', line):
            hits.append((f, i, line.strip()))
print(len(hits))
for f, l, line in hits:
    print(f, l, line[:100])
"
```

**Raw hit count: 27.** Twenty-six hits are genuine `<acceptance_criteria>` lines asserting a pytest
collection count. The 27th is:

```
.planning/phases/13-governance-coverage/13-04-PLAN.md:112
`.planning/phases/` for the criterion phrase (the words `collects` and `exactly` on the same
```

— a line inside **this plan's own `<action>` prose**, describing the sweep instruction itself
(*"the words `collects` and `exactly` on the same acceptance-criteria line"*), not a criterion
asserting a count. **Excluded, named here per Task 1's requirement.** No other `13-*-PLAN.md` file
(`13-01`, `13-02`, `13-03`) carries either word combination — confirmed by re-running the same
search scoped to each file individually; zero hits in all three.

A second, tighter pass restricted the search to text strictly inside `<acceptance_criteria>...
</acceptance_criteria>` tags (rather than the whole file) and independently returned **26** hits,
zero from any Phase 13 file — corroborating the raw-count-minus-one-exclusion arithmetic above by a
second method.

**Final population: 26**, distributed 7 files in Phase 9 (`09-01`…`09-07`), 1 file in Phase 10
(`10-07`), 5 files in Phase 11 (`11-01`, `11-02`, `11-03`, `11-06`, `11-07`) — 13 files, matching
`13-CONTEXT.md`'s "7/1/5" file-count claim and `13-RESEARCH.md`'s independently-measured 26-criterion
table exactly. This plan's own derivation agrees with, but was not copied from, that table.

---

## Dated sweep table

All 26 commands were run **sequentially, one at a time, in the foreground**, under
`./.venv/Scripts/python.exe`, with `--collect-only` appended and any `-x` removed, per Task 1's
instruction. No command was backgrounded; no two pytest processes ran concurrently. Total wall time
for all 26 invocations: well under 30 seconds (each individual run 0.05s–0.53s, consistent with
`13-RESEARCH.md`'s timed rows).

**Untracked-Wave-2D-test reproducibility, disclosed once for all 26 rows:** every command below
names an explicit test-file path argument (never an unscoped `-k` over the whole suite), and
`git status --porcelain` on all eight distinct target files
(`test_portfolio_phase_governance.py`, `test_portfolio_purity.py`,
`test_portfolio_certification_gate.py`, `test_portfolio_certification_record.py`,
`test_portfolio_envelope_boundary_agreement.py`, `test_stream_portfolio_reader.py`,
`test_portfolio_enforced_claim_gate.py`, `test_stream_identity_authority.py`) returns nothing —
all eight are clean, tracked, committed files with no untracked shadow. **No row in this sweep is
therefore affected by the untracked Wave 2D test-file population** that made plans 13-02/13-03's
raw suite-wide collection counts (830 vs 834) environment-dependent; a file-scoped `--collect-only`
against a clean tracked file is not.

| # | File:Line | `-k` expression (or `whole-file`) | Stated N | Measured N | Match? | Command |
|---|---|---|---|---|---|---|
| 1 | `09-01-PLAN.md:176` | `"port_gate or analyser"` | 2 | 2 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q --collect-only -k "port_gate or analyser"` |
| 2 | `09-01-PLAN.md:244` | `"detector_fires or detector_can_actually_fire"` | 2 | **5** | ✗ **WRONG** | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q --collect-only -k "detector_fires or detector_can_actually_fire"` |
| 3 | `09-02-PLAN.md:392` | `"exactly_the_two_allowed_modules or rejects_an_impure_module"` | 2 | **3** | ✗ **WRONG** | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_purity.py -q --collect-only -k "exactly_the_two_allowed_modules or rejects_an_impure_module"` |
| 4 | `09-03-PLAN.md:140` | `"verdict or matrix_key"` | 5 | 5 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q --collect-only -k "verdict or matrix_key"` |
| 5 | `09-03-PLAN.md:206` | `"pinned_by_measured_equality or bare_open_string or spans_the_streams or span_detector"` | 4 | 4 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q --collect-only -k "pinned_by_measured_equality or bare_open_string or spans_the_streams or span_detector"` |
| 6 | `09-03-PLAN.md:273` | `"arithmetic or vocabulary_detector or another_streams_vocabulary"` | 4 | 4 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q --collect-only -k "arithmetic or vocabulary_detector or another_streams_vocabulary"` |
| 7 | `09-04-PLAN.md:405` | `"certification_gate_closure_is_exactly or writer"` | 3 | 3 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_purity.py -q --collect-only -k "certification_gate_closure_is_exactly or writer"` |
| 8 | `09-05-PLAN.md:154` | `"today or anchor_durability_of_the_three_streams"` | 3 | 3 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q --collect-only -k "today or anchor_durability_of_the_three_streams"` |
| 9 | `09-05-PLAN.md:227` | `"capable_of_firing or reachable_at_all or colliding_code"` | 3 | 3 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q --collect-only -k "capable_of_firing or reachable_at_all or colliding_code"` |
| 10 | **`09-05-PLAN.md:228`** | `"disjoint or another_streams_authority"` | 2 | **3** | ✗ **WRONG (W-3)** | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q --collect-only -k "disjoint or another_streams_authority"` |
| 11 | `09-05-PLAN.md:296` | `"certification_code or certification_namespace or surface_do_not_overlap"` | 3 | 3 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q --collect-only -k "certification_code or certification_namespace or surface_do_not_overlap"` |
| 12 | `09-06-PLAN.md:280` | `"can_actually_fire or bounded_and_not_a_blanket_disable"` | 2 | 2 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q --collect-only -k "can_actually_fire or bounded_and_not_a_blanket_disable"` |
| 13 | `09-06-PLAN.md:281` | `"bound_command"` | 2 | 2 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q --collect-only -k "bound_command"` |
| 14 | `09-06-PLAN.md:342` | `"closed_judgements or does_not_recur or re_present"` | 4 | 4 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q --collect-only -k "closed_judgements or does_not_recur or re_present"` |
| 15 | **`09-07-PLAN.md:183`** | `"needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or defect_in_a_later_plan"` | 4 | **5** | ✗ **WRONG (W-3)** | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q --collect-only -k "needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or defect_in_a_later_plan"` |
| 16 | `10-07-PLAN.md:162` | `"check_4"` (**relative**: stated "exactly one more test than before this task", baseline 11) | 12 (11+1) | 12 | ✓ delta holds | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -q --collect-only -k "check_4"` |
| 17 | `10-07-PLAN.md:247` | `whole-file` (**relative**: stated "exactly 2 more tests than the 70 collected at end of plan 10-06") | 72 (70+2) | 75 (today) | see note below | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -q --collect-only` |
| 18 | `11-01-PLAN.md:146` | `test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes` | 1 | 1 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_stream_portfolio_reader.py -q --collect-only -k test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes` |
| 19 | `11-01-PLAN.md:203` | `"fires_on_a_mutated_adapter_reason_code or rejects_a_degenerate_single_code_stream"` | 2 | 2 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_stream_portfolio_reader.py -q --collect-only -k "fires_on_a_mutated_adapter_reason_code or rejects_a_degenerate_single_code_stream"` |
| 20 | `11-02-PLAN.md:177` | `whole-file` (Task 1's own snapshot) | 3 | 14 (today) | see note below | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q --collect-only` |
| 21 | `11-02-PLAN.md:297` | `whole-file` (Task 2's own snapshot) | 6 | 14 (today) | see note below | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q --collect-only` |
| 22 | `11-03-PLAN.md:163` | `"imported_citation_helpers or wrong_file"` | 2 | 2 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q --collect-only -k "imported_citation_helpers or wrong_file"` |
| 23 | `11-03-PLAN.md:246` | `whole-file` (Task's own snapshot) | 12 | 14 (today) | see note below | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q --collect-only` |
| 24 | `11-06-PLAN.md:143` | `test_the_stream_tables_match_the_adapters` | 1 | 1 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_stream_identity_authority.py -q --collect-only -k test_the_stream_tables_match_the_adapters` |
| 25 | `11-06-PLAN.md:207` | `"no_production_module_imports or fires_on_a_synthetic_importer"` | 2 | 2 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_stream_identity_authority.py -q --collect-only -k "no_production_module_imports or fires_on_a_synthetic_importer"` |
| 26 | `11-07-PLAN.md:278` | `test_this_gate_file_names_no_bare_python_invocation` | 1 | 1 | ✓ | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q --collect-only -k test_this_gate_file_names_no_bare_python_invocation` |

**17 of 26 match exactly. 4 are wrong and corrected below (rows 2, 3, 10, 15). 2 are the
relative-delta shape (rows 16, 17), evaluated by delta arithmetic. 3 are a third, newly-discovered
shape (rows 20, 21, 23), evaluated below and found correct-for-their-own-moment, not wrong.**

### Rows 16–17 (`10-07-PLAN.md`) — relative-delta shape, evaluated, not corrected

Per Task 1's explicit instruction, these two rows state a delta against a running total, not a
fixed count against a stable selector, and must not be "corrected" into an absolute.

- **Row 16** (`-k "check_4"`): stated delta is "one more than the 11 matched at plan-write time" →
  12. Measured today: **12**. Delta holds exactly, and this file is not touched by any later plan's
  `-k "check_4"` additions (confirmed: 12 today, same as at 10-07's own close per
  `10-07-SUMMARY.md:158`, `"12 passed, 59 deselected in 0.61s"`).
- **Row 17** (whole-file): stated delta is "2 more than the 70 collected at end of plan 10-06" → 72.
  Measured **today**: 75, not 72 — but `10-07-SUMMARY.md:195` records the file at **exactly 72**
  passed immediately after plan 10-07's own two tasks landed (*"Matches the plan's own predicted `72
  passed` exactly (70 at 10-06's close + 2 new test functions)"*). The delta arithmetic 70+2=72 is
  **confirmed true for plan 10-07's own moment**. The gap between 72 (10-07's close) and 75 (today)
  is legitimate, disclosed growth by three **later** plans touching the same file: 10-08 (unchanged
  at 72), 10-09 (+1 → 73, per `10-09-SUMMARY.md`), 10-10 (+2 → 75, per `10-10-SUMMARY.md`, *"75
  passed (file), 1263 passed / 0 failed (full suite)"*). **Not corrected** — the criterion is a true
  historical statement about what plan 10-07 itself delivered, and rewriting it to read "75" would
  falsely attribute three later plans' work to this one.

### Rows 20, 21, 23 (`11-02-PLAN.md`, `11-03-PLAN.md`) — a third shape, discovered during this sweep

**Not anticipated by `13-RESEARCH.md`'s table or by this plan's own `<action>` text**, which names
only rows 16–17 as the delta exception. Measured independently during Task 1's sweep: all three
whole-file criteria targeting `tests/test_portfolio_enforced_claim_gate.py` state N=3, N=6, N=12
respectively; the file collects **14** today.

Applying the same delta-evaluation principle Task 1's action instructs for rows 16–17 (evaluate
whether the stated count was true **at that task's own moment**, rather than mechanically
"correcting" every mismatch to the present figure):

- **Row 20** (`11-02-PLAN.md:177`, Task 1's own snapshot, stated 3): `11-02-SUMMARY.md:129` records
  *"File-level test run: `pytest tests/test_portfolio_enforced_claim_gate.py -q` → `6 passed`"* at
  **Task 2's** close, and the plan's own Task 1 acceptance criterion of 3 is corroborated by
  `11-02-SUMMARY.md:131`'s reconciliation (*"baseline 1266 + Task 1's 3 + Task 2's 3 = 1272, exactly
  as expected"*) — Task 1 alone contributed exactly 3. **True at Task 1's own moment.**
- **Row 21** (`11-02-PLAN.md:297`, Task 2's own snapshot, stated 6): `11-02-SUMMARY.md:129` confirms
  **`6 passed`** at this plan's close. **True at Task 2's own moment.**
- **Row 23** (`11-03-PLAN.md:246`, stated 12): `11-03-SUMMARY.md:131` confirms *"`pytest
  tests/test_portfolio_enforced_claim_gate.py -q` → `12 passed` (up from 11-02's 6; matches the
  plan's stated collection count exactly for both tasks)"*. **True at plan 11-03's own close.**

The gap between 12 (11-03's close) and 14 (today) is legitimate, disclosed growth by **plan 11-07**,
which added exactly two new tests to the same shared file
(`test_every_claimed_module_level_constant_names_a_test_that_reads_it` and
`test_this_gate_file_names_no_bare_python_invocation`) — confirmed by `11-07-SUMMARY.md:406`:
*"matching plan 11-06's baseline of `1280` plus this plan's two new tests ... exactly. No test count
is missing or duplicated."* and `11-07-SUMMARY.md:124`'s own file-level count, *"every other test in
the gate file still passed (`12 passed, 1 deselected`)"* immediately before Task 1 added its own.

**Not corrected, for the same reason as rows 16–17.** These three criteria are whole-file snapshots
of a single shared file's growth across three separate plans (`11-02`, `11-03`, `11-07`), each true
for its own task's completed state. Rewriting `11-02-PLAN.md:177`'s "exactly 3" or
`11-03-PLAN.md:246`'s "exactly 12" to read "14" would misattribute plan 11-07's later work to an
earlier, closed plan — the same falsification the delta-shape exception for rows 16–17 exists to
prevent, applied to a case this plan's own `<action>` text did not anticipate but which the same
principle plainly covers. **`13-04-SUMMARY.md` records this as a discovered, disclosed extension of
the plan's own delta-shape reasoning**, per the deviation rules governing discoveries not explicitly
in the plan (Rule 1 class: the underlying fact-pattern is the same as the anticipated exception,
just instantiated in a file the plan's authors had not examined).

---

## No gate enforces these counts

**Stated plainly: no gate — in this suite, in this repository, anywhere — enforces any of the 26
counts in the table above, corrected or not.** Two reasons, both measured hazards in this tree, not
theoretical ones (D13-08):

1. **A pinned-count gate would have to run pytest inside pytest.** `pyproject.toml`'s `addopts` pin
   `--basetemp=.pytest-temp` — a single fixed path. A nested pytest invocation (even a
   `--collect-only` one, which executes no test body) still opens its own pytest session sharing
   that same basetemp with whatever outer run is already using it; two live sessions against the
   same fixed path can delete each other's live `tmp_path`. This is the exact hazard this very plan's
   own `<environment_invariants>` bind against ("No concurrent pytest... never nest a pytest inside a
   pytest") and the reason plans `12-15`..`12-18` in this same milestone ran their own gates as
   targeted per-file invocations rather than a continuous in-suite check. It is measured, not
   supposed: `pytest's fixed basetemp collides across sessions` is a standing operational note this
   project already carries.
2. **These are acceptance criteria inside *closed* plans.** Nothing in this repository's CI or test
   suite re-runs a closed plan's own acceptance criteria after the plan ships. A red suite, if one
   somehow existed pinning these counts, would signal only that an unrelated test had been added to
   or removed from one of these eight files by some later, unrelated plan — exactly what happened,
   legitimately, to rows 16–17 and 20/21/23 above. Such a gate would make adding any test to a file
   any of these 26 criteria happens to touch a red build for a documentation reason having nothing to
   do with the new test's own correctness.

**The dated table above is the record.** Re-running this sweep by hand — one `--collect-only`
invocation per row, in the foreground, one at a time — is the only way to re-establish it. The exact
command for every row is named in its own table cell; there is no other mechanism, named or implied,
that keeps any of these 26 numbers true over time.

---

## Corrections, disclosed

Four criteria were found wrong (rows 2, 3, 10, 15 above). All four are corrected in place, digit
only, `exactly` form preserved, `-k` expressions and every test name inside them byte-identical to
before. D13-06's rule ("change the digit and nothing else") is applied uniformly across all four,
not just the two GOV-02 named them by number (`09-05` Task 2, `09-07` Task 1) — D13-07 requires the
whole sweep corrected, not just the two W-3 named, and leaving `09-01`/`09-02`'s equally-wrong text
standing when the fix costs two characters is not an option this requirement offers. Both
`09-01-PLAN.md` and `09-02-PLAN.md` are added to `13-04-SUMMARY.md`'s file list accordingly.

### Site 1 — `09-01-PLAN.md:244`

**Before:**
```
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q -x -k "detector_fires or detector_can_actually_fire"` exits 0 and collects exactly 2 tests — both non-vacuity controls run.
```

**After:**
```
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q -x -k "detector_fires or detector_can_actually_fire"` exits 0 and collects exactly 5 tests — both non-vacuity controls run.
```

**Measuring command and output:**
```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_phase_governance.py -q --collect-only -k "detector_fires or detector_can_actually_fire"
```
```
tests/test_portfolio_phase_governance.py::test_the_name_marker_detector_fires_on_a_synthetic_colliding_name
tests/test_portfolio_phase_governance.py::test_the_phase_nine_domain_token_detector_can_actually_fire
tests/test_portfolio_phase_governance.py::test_the_verdict_token_detector_can_actually_fire
tests/test_portfolio_phase_governance.py::test_the_span_detector_fires_on_a_synthetic_portfolio_row
tests/test_portfolio_phase_governance.py::test_the_column_vocabulary_detector_fires_on_a_contaminated_column

5/25 tests collected (20 deselected) in 0.29s
```
**Root cause:** the selector's two keywords, `detector_fires` and `detector_can_actually_fire`,
are substrings shared by five distinct detector-control tests across this file (name-marker, phase
nine domain token, verdict token, span, and column-vocabulary detectors), not the two the author
had in mind when the criterion was written — the same substring-collision shape W-3 already found
in `09-05`, here undiscovered until this sweep.

### Site 2 — `09-02-PLAN.md:392`

**Before:**
```
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_purity.py -q -x -k "exactly_the_two_allowed_modules or rejects_an_impure_module"` exits 0 and collects exactly 2 tests.
```

**After:**
```
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_purity.py -q -x -k "exactly_the_two_allowed_modules or rejects_an_impure_module"` exits 0 and collects exactly 3 tests.
```

**Measuring command and output:**
```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_purity.py -q --collect-only -k "exactly_the_two_allowed_modules or rejects_an_impure_module"
```
```
tests/test_portfolio_purity.py::test_portfolio_coverage_matrix_closure_is_exactly_the_two_allowed_modules
tests/test_portfolio_purity.py::test_the_purity_gate_rejects_an_impure_module
tests/test_portfolio_purity.py::test_portfolio_certification_gate_closure_is_exactly_the_two_allowed_modules

3/10 tests collected (7 deselected) in 0.10s
```

> **Correction, 2026-09-07.** The block above was re-measured and replaced. As originally written it
> named a third test `tests/test_portfolio_purity.py::test_the_impure_module_probe_rejects_an_impure_module`,
> **which has never existed in this repository** — `git log --all -S` over `tests/` returns no commit
> introducing that spelling. The real third collected test is `test_the_purity_gate_rejects_an_impure_module`,
> and the real collection order places it second, not third. Collection order was confirmed stable
> across two consecutive runs (no `pytest-randomly` or `pytest-random-order` is installed; pytest
> 8.4.2). **The count did not move: 3 collected, 7 deselected, both before and after.** The root
> cause below and the correction this site justifies are unaffected — what was wrong was the
> transcription of the output, in a document whose premise is that every figure was re-measured
> rather than recalled.
**Root cause:** `exactly_the_two_allowed_modules` matches **both** the coverage-matrix closure test
and the certification-gate closure test (each proving a different module's import closure), not one
— the criterion's author evidently had only one of the two purity gates in mind.

### Site 3 — `09-05-PLAN.md:228` (the W-3 named criterion)

**Before:**
```
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q -x -k "disjoint or another_streams_authority"` exits 0 and collects exactly 2 tests.
```

**After:**
```
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q -x -k "disjoint or another_streams_authority"` exits 0 and collects exactly 3 tests.
```

**Measuring command and output:**
```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q --collect-only -k "disjoint or another_streams_authority"
```
```
tests/test_portfolio_certification_gate.py::test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary
tests/test_portfolio_certification_gate.py::test_the_disjointness_check_fires_on_a_deliberately_colliding_code
tests/test_portfolio_certification_gate.py::test_no_certification_refusal_rests_on_another_streams_authority

3/50 tests collected (47 deselected) in 0.07s
```
**Root cause (established by `13-RESEARCH.md`, re-confirmed here):** `09-05-PLAN.md`'s own threat
row `T-9-p` cites only **two** of these three tests
(`test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary`,
`test_the_disjointness_check_fires_on_a_deliberately_colliding_code`) in its mitigation cell; the
third, `test_no_certification_refusal_rests_on_another_streams_authority`, is cited under a
**different** threat row (`T-9-e`, per `09-SECURITY.md`) but still matches the `-k` expression's
`another_streams_authority` keyword. The criterion's author counted threat-row citations, not `-k`
collection — the two are different populations, and this is the gap between them.

### Site 4 — `09-07-PLAN.md:183` (the W-3 named criterion)

**Before:**
```
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q -x -k "needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or defect_in_a_later_plan"` exits 0 and collects exactly 4 tests.
```

**After:**
```
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q -x -k "needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or defect_in_a_later_plan"` exits 0 and collects exactly 5 tests.
```

**Measuring command and output:**
```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q --collect-only -k "needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or defect_in_a_later_plan"
```
```
tests/test_portfolio_certification_record.py::test_the_re_presentation_needles_each_fire
tests/test_portfolio_certification_record.py::test_phase_contains_at_least_one_checkpoint_plan
tests/test_portfolio_certification_record.py::test_the_checkpoint_plan_detector_ignores_a_prose_mention_and_finds_the_real_plan
tests/test_portfolio_certification_record.py::test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary
tests/test_portfolio_certification_record.py::test_the_approval_needles_each_fire

5/18 tests collected (13 deselected) in 0.03s
```

> **Correction, 2026-09-07.** The block above was re-measured and replaced. As originally written it
> named a fifth test `tests/test_portfolio_certification_record.py::test_a_defect_in_a_later_plan_does_not_mask_an_earlier_ones_ruling`,
> **which has never existed in this repository** — `git log --all -S` over `tests/` returns no commit
> introducing that spelling. The real test is
> `test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary`, and the real
> collection order differs from the order originally transcribed. Order was confirmed stable across
> two consecutive runs. **The count did not move: 5 collected, 13 deselected, both before and after** —
> so the root cause below (`needles_each_fire` matching two distinct tests, not one) and the
> correction this site justifies both stand exactly as written.
**Root cause:** the `needles_each_fire` keyword alone matches **two** distinct tests (the approval
needle and the re-presentation needle), where the author's count of 4 apparently treated
`needles_each_fire` as naming a single test.

### No-collateral-change proof, named and run

**Digit-only diff proof, all four edited files, one command, Python-side (not `awk`/`sed`/`cmp`):**
```
./.venv/Scripts/python.exe -c "import re,subprocess,sys;p=['.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-01-PLAN.md','.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-02-PLAN.md','.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-05-PLAN.md','.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-07-PLAN.md'];d=subprocess.run(['git','diff','-U0','--']+p,capture_output=True,text=True).stdout;rem=[l[1:] for l in d.splitlines() if l.startswith('-') and not l.startswith('---')];add=[l[1:] for l in d.splitlines() if l.startswith('+') and not l.startswith('+++')];assert len(rem)==len(add),(len(rem),len(add));strip=lambda s:re.sub(r'[0-9]','',s);assert [strip(x) for x in rem]==[strip(y) for y in add],'more than the count changed';print('pairs',len(rem))"
```
Output: `pairs 4` — four removed/added line pairs, one per corrected criterion, and every pair is
byte-identical once ASCII digits are stripped from both sides. Nothing but a digit moved, on any of
the four files.

**Raw-byte line-ending check, all four edited files, Python-side, `git show HEAD:<path>` vs the
working file, split on `b"\n"`:** every line's TEXT (ending `\r` stripped before comparison) is
identical to the committed blob except the one intended line in each file. Full result:

| File | Lines w/ text changed | Result |
|---|---|---|
| `09-01-PLAN.md` | 1 (line 244) | Clean — 0 unrelated ending-only differences |
| `09-02-PLAN.md` | 1 (line 392) | Clean — 0 unrelated ending-only differences |
| `09-05-PLAN.md` | 1 (line 228) | Clean — 0 unrelated ending-only differences |
| `09-07-PLAN.md` | 1 (line 183) | 381 lines show a bare CR present in the working file and absent from the blob — **pre-existing**, confirmed present before this plan made any edit (measured at session start: 382/382 lines CRLF on disk against an LF blob), consistent with this repository's own documented `core.autocrlf=true` checkout convention (`.gitattributes`: *"782 tracked files in this repository check out CRLF from an LF blob; that is `core.autocrlf` working as configured and is harmless everywhere the bytes are not asserted"*). Not introduced by this plan. |

**Self-caught deviation, disclosed (Rule 1 — bug, fixed inline):** the Edit tool's write to
`09-01-PLAN.md` and `09-02-PLAN.md` initially converted **every** line in each file from LF to CRLF
(confirmed: pre-normalization, both files were 100% CRLF on disk against an LF blob and LF-only
sibling files `09-03`/`09-04`/`09-06` in the same directory — the opposite direction from this
project's known ROADMAP.md CRLF-to-LF hazard, but the same class of defect: an edit touching more of
a file's byte representation than the one intended line). **Caught before commit** by the raw-byte
comparison this acceptance criterion requires, and **fixed** by rewriting both files with `\r\n`
replaced by `\n` throughout (content, including the intended digit change, otherwise untouched),
restoring them to the LF-only convention their own git blob and every untouched sibling file in the
directory already carry. Re-verified clean (table above) after the fix. `09-05-PLAN.md` and
`09-07-PLAN.md` were not affected by this defect — `09-05` was LF before and after, `09-07` was
CRLF before and after (pre-existing, unrelated to this plan, per the table above).
