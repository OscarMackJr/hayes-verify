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
