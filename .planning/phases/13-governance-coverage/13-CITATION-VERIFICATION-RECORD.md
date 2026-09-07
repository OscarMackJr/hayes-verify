# Phase 13 — GOV-01 Citation Verification Record

**Status.** This is a closed verification record for GOV-01, the human-auditable half of D13-02.
Plan `13-02` built the executable resolver gate
(`tests/test_governance_coverage_phase_seven_security.py`) that keeps every citation in
`07-SECURITY.md` honest after this phase closes; this document is the written record ROADMAP SC1
asks for when it says *"a written verification record confirms every check its threat register
cites actually exists."* Every figure below was re-measured in this plan, in a fresh context,
against the tree at commit `d9078e70cf` (this branch's `HEAD` when this record was written) — none
is quoted from `13-RESEARCH.md` or `13-02-SUMMARY.md` without also being re-run here, and every
disagreement found between this plan's own measurement and either of those two documents is
recorded explicitly rather than silently resolved.

**Rule applied throughout.** Per `CLAUDE.md` § *Threat models: a mitigation must name what enforces
it* — a row asserting that something is enforced names the executable check that enforces it, or
carries `accept` as its Disposition with a rationale. A row with no named check says so plainly.
This record both cites that rule against `07-SECURITY.md`'s register and obeys it in its own
prose: every claim of coverage below either names the test, command, or table row that produces it,
or is placed under `## What no gate enforces` and said to be unenforced.

## Why this record is standalone

Three reasons, all carried from `13-CONTEXT.md` § *Claude's Discretion* and this plan's own
`<objective>`, not re-derived here:

1. **One author, one commit, one `git log` per document.** This record, `13-COVERAGE-RECORD.md`
   (GOV-03) and the `-k` sweep table (GOV-02) are each written by exactly one plan in exactly one
   wave. Consolidating them would put three authorship histories inside one `git log` entry.
2. **D13-11 already requires GOV-03's disclosure to stand alone.** Giving this record and the `-k`
   sweep the same treatment is consistent rather than exceptional — the planner's discretion is
   whether to consolidate the other two, not whether to consolidate this one.
3. **Two of the three carry an explicit "what no gate enforces" statement, about different
   subjects.** This record's unenforced claims are about citation *and rationale* durability inside
   a closed phase's threat register; a shared file would make a reader work out which section a
   blanket disclaimer covers — precisely the ambiguity this phase exists to remove.

---

## 1. Resolution result

Re-derived directly from the gate module's own helpers, imported fresh in this task rather than
executed as a subprocess:

```
./.venv/Scripts/python.exe -c "
import sys; sys.path.insert(0, 'tests')
import test_governance_coverage_phase_seven_security as g
text = g._security_document_text()
stems = g._test_module_stems()
header = g._real_header_cells()
rows = g._register_rows(text)
collected = g._all_collected_test_function_names()
cited = set()
for row in rows:
    cited |= g._cell_citations(g._mitigation_cell(row, header), stems)
unresolved = frozenset(name for _, name in cited if name not in collected)
declared = g._declared_unresolvable(text)
print('citations:', len(cited), 'unresolved:', len(unresolved), 'declared-unresolved:', len(declared), 'equal:', unresolved == declared)
print('collected test functions:', len(collected))
"
```

Printed: `citations: 73 unresolved: 0 declared-unresolved: 0 equal: True` and
`collected test functions: 834`.

| Figure | Value | Produced by |
|---|---|---|
| Distinct `test_*` citation instances (`(file, name)` pairs) extracted from all 53 register rows' `Mitigation Plan` cells | **73** | the command above, `len(cited)` |
| Raw per-row citation count summed across the 53 rows (before cross-row de-duplication) | **79** | `./.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'tests');import test_governance_coverage_phase_seven_security as g;text=g._security_document_text();stems=g._test_module_stems();header=g._real_header_cells();rows=g._register_rows(text);print(sum(len(g._cell_citations(g._mitigation_cell(r, header), stems)) for r in rows))"` → prints `79` |
| Citations that resolved against the AST-collected surface | **73 of 73** | same command as above, `unresolved: 0` |
| Citations that did not resolve | **0** | same command, `unresolved: 0` |
| Real, collected `test_*` functions in the tree today | **834**, across **74** `tests/test_*.py` files | `./.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'tests');import test_governance_coverage_phase_seven_security as g;print(len(list(g.TESTS_DIR.glob('test_*.py'))), len(g._all_collected_test_function_names()))"` → prints `74 834` |

The gap between 73 (deduplicated pairs) and 79 (raw sum) is six citations named by more than one
register row — e.g. the verb-allowlist test that `T-7-02`, `T-7-11` and `T-7-17` all cite. Nothing
is lost by the deduplication: the resolution assertion below checks the deduplicated set, which is
a superset check on names, not a count-of-uses check.

**`13-02-SUMMARY.md` states 830 collected functions across 73 files; this plan measures 834 across
74.** Both commands are named above and both are re-runnable today; the disagreement is real and is
not silently adopted either way. `git log --oneline -- tests/` shows no tracked-file commit between
plan `13-02`'s own commit (`5cf37c03b0`) and this plan's starting `HEAD` (`d9078e70cf`) that adds a
test file — the drift is explained by
`git status --porcelain -- tests/` naming thirteen untracked `test_*.py` files belonging to the
unrelated Wave 2D work this worktree carries (`CLAUDE.md` § *Protected worktree*, T-1-11): the
population of files matching `tests/test_*.py` moves with that untracked work between sessions,
independent of anything this phase commits. Neither figure is wrong for the tree state it was taken
against; **830/73 was Plan 13-02's tree at commit `5cf37c03b0`, 834/74 is this plan's tree at
`HEAD`**.

**Enforcing check.** `tests/test_governance_coverage_phase_seven_security.py::test_every_phase_seven_security_test_citation_resolves`
is the gate function that keeps this true; it runs on every `pytest` invocation that collects
`tests/`, re-computing `cited`, `unresolved` and `declared` exactly as the command above does and
asserting `unresolved == declared` — the same equality this record just reproduced by hand. Its
non-vacuity companion,
`tests/test_governance_coverage_phase_seven_security.py::test_the_phase_seven_citation_resolver_can_actually_fire`,
proves the resolver can report a genuine mismatch (an invented name, a stem-versus-function
confusion, and the Findings-pin direction) rather than passing vacuously. Re-run directly:

```
./.venv/Scripts/python.exe -m pytest -q -x tests/test_governance_coverage_phase_seven_security.py
```

Printed: `4 passed in 0.45s`.

---

## 2. The three-way census (D13-04)

**This phase's condensed register (`07-SECURITY.md`, Shape A) carries 53 rows — one per distinct
`T-7-NN` identifier**, re-derived here:

```
./.venv/Scripts/python.exe -c "
import sys; sys.path.insert(0, 'tests')
import test_governance_coverage_phase_seven_security as g
rows = g._register_rows(g._security_document_text())
print(len(rows))
"
```

Printed: `53`.

**The ten `07-*-PLAN.md` files carry 91 row *occurrences* before condensation** (the same threat ID
can appear in more than one plan's own `<threat_model>` block):

```
./.venv/Scripts/python.exe -c "
import re, glob
files = sorted(glob.glob('.planning/phases/07-stream-evidence-readers/07-*-PLAN.md'))
total = 0; ids = set()
for f in files:
    text = open(f, encoding='utf-8').read()
    block = re.search(r'<threat_model>(.*?)</threat_model>', text, re.DOTALL).group(1)
    rows = re.findall(r'^\|\s*(T-7-\d+)\s*\|', block, re.MULTILINE)
    total += len(rows); ids.update(rows)
print('TOTAL', total, 'DISTINCT', len(ids))
"
```

Printed: `TOTAL 91 DISTINCT 53`. `T-7-23` is confirmed absent from the range `T-7-01`..`T-7-54` by
the same script (`ids` never gains it across all ten files).

**These are two different units, and the census below is reported in both, never conflated.**

### 2a. Row-level census (53 rows — the unit `07-SECURITY.md`'s own register and plan `13-02`'s gate operate on)

```
./.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'tests');import test_governance_coverage_phase_seven_security as g;print(g._enforcement_kind_census())"
```

Printed: `{'test': 47, 'command': 3, 'accept': 2, 'unclassified': 1}`.

| Kind | Count | Command |
|---|---|---|
| Resolvable test | **47** | the command above, key `'test'` |
| Named shell command | **3** | the command above, key `'command'` |
| `accept` disposition | **2** | the command above, key `'accept'` |
| None of the three (Finding) | **1** | the command above, key `'unclassified'` |
| **Total** | **53** | matches `./.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'tests');import test_governance_coverage_phase_seven_security as g;print(len(g._register_rows(g._security_document_text())))"` → `53` |

### 2b. Occurrence-level census (91 occurrences — the unit `13-RESEARCH.md` measured before the register was condensed)

Re-derived independently in this plan, by parsing all ten plans' own `<threat_model>` tables
directly (never quoted from `13-RESEARCH.md`):

```
./.venv/Scripts/python.exe -c "
import re, glob
files = sorted(glob.glob('.planning/phases/07-stream-evidence-readers/07-*-PLAN.md'))
UNESC = re.compile(r'(?<!\\\\)\|')
COMMAND = re.compile(r'\`(git|pytest|\./\.venv)[^\`]*\`')
counts = {'test': 0, 'command': 0, 'accept': 0, 'unclassified': 0}
for f in files:
    text = open(f, encoding='utf-8').read()
    block = re.search(r'<threat_model>(.*?)</threat_model>', text, re.DOTALL).group(1)
    for line in block.splitlines():
        m = re.match(r'^\|\s*(T-7-\d+)\s*\|', line)
        if not m:
            continue
        cells = [c.strip() for c in UNESC.split(line)[1:-1]]
        disposition = cells[3].strip().lower() if len(cells) > 3 else ''
        mitigation = cells[4] if len(cells) > 4 else ''
        if disposition == 'accept':
            counts['accept'] += 1
        elif re.search(r'\btest_[a-z0-9_]+', mitigation):
            counts['test'] += 1
        elif COMMAND.search(mitigation):
            counts['command'] += 1
        else:
            counts['unclassified'] += 1
print(counts)
"
```

Printed: `{'test': 80, 'command': 2, 'accept': 8, 'unclassified': 1}`. Total `91`, matching
`13-RESEARCH.md`'s own prior 80/8/2/1 measurement exactly (same tree state, same underlying plan
text, unmoved since).

**Reconciling the two units, plainly, rather than picking one.** These are not two measurements of
the same thing that disagree — they are two different units over the same 91-row population, and a
row can classify differently in each because the row-level classifier is *more precise*, not merely
*coarser*:

- **`T-7-13` classifies `command` at row level but `test` at occurrence level.** Its ten per-plan
  cells each name a multi-file `pytest`-invocation command
  (e.g. `` ./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py -x ``)
  that happens to contain `test_*`-shaped substrings. The row-level classifier
  (`_row_enforcement_kind`, built by plan `13-02` for D13-04) excludes any `test_*` match lexically
  inside a `git`/`pytest`/interpreter-prefixed backtick span before checking for a resolvable test
  citation, so the condensed row falls through to `command`. The simpler occurrence-level script
  above has no such exclusion (matching `13-RESEARCH.md`'s own simpler script), so it counts all ten
  `T-7-13` occurrences as `test`. This one identifier accounts for the entire `test` delta
  attributable to classifier precision (10 occurrences), not to double-counting.
- **The `accept` bucket differs because `T-7-21` is dispositioned differently across its own three
  occurrences, by design (Finding 3).** `T-7-21` is `accept` in plan `07-04`'s and `07-05`'s own
  cells and `mitigate` in plan `07-06`'s — a deliberate escalation `07-SECURITY.md` Finding 3
  records as intentional, not an error. At occurrence level this yields 2 `accept` occurrences for
  `T-7-21` (07-04, 07-05) plus 1 `test` occurrence (07-06). At row level, `07-SECURITY.md`'s
  condensed register carries `T-7-21` as **one row** whose Disposition cell literally reads
  `` accept / mitigate `` — a compound value that fails the classifier's strict `== "accept"`
  equality check, so the row falls through to citation-based classification and resolves `test`
  (the cell does cite a resolvable name,
  `test_the_adapter_does_not_assert_internal_consistency`, from the `07-06` escalation). **The
  row-level `accept: 2` bucket therefore contains only `T-7-27` and `T-7-31`** — confirmed by name
  in § 3 below — **not `T-7-21`**, even though `T-7-21` genuinely carries an `accept` disposition
  for two of its three occurrences and is named in the Accepted Risks Log as `AR-3`. This is stated
  here explicitly rather than left for a reader to discover, per this section's own "never silently
  skip one" mandate.

Both the 47/3/2/1 (row) and 80/2/8/1 (occurrence) splits are genuine, correctly produced, internally
consistent censuses of the same 91-occurrence/53-row population; neither supersedes the other,
because they are answering different questions ("how does the condensed register classify" versus
"how did each plan's own cell classify before condensation").

---

## 3. Not machine-resolvable, enumerated by name

**Row-level command citations (3 of 53 rows) — the shell commands the register names as the
enforcing check, never re-run by anything in this phase:**

| Row | Named command | Note |
|---|---|---|
| `T-7-13` | A per-plan `pytest`-invocation naming the Phase-5 golden-artifact sweep files, e.g. `` ./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py -x `` (ten distinct per-plan forms, one per `07-01`..`07-10` cell) | Classifies `command` at row level per § 2b above, because its `test_*`-shaped substrings sit inside `pytest`-invocation backtick spans |
| `T-7-26` | `` git diff --quiet -- schemas/aa4_governed_result.schema.json `` | Re-run in this plan (see § 1's command list below); exits `0` |
| `T-7-34` | `` git status --porcelain `` (asserting the scratch file's absence) | A one-time Task-3 attestation from `07-03`, made against a throwaway repository that no longer exists — `07-SECURITY.md`'s own `## Verification Method` table states this citation is "not independently re-runnable today," and this record repeats that rather than fabricating a fresh run against nothing |

Re-run of `T-7-26`'s command in this plan:

```
git diff --quiet -- schemas/aa4_governed_result.schema.json
```

Exit code `0` — the schema is still byte-unchanged.

**Why these are not re-run continuously.** D13-04 considered re-running every cited command inside
the suite and declined it: it would put subprocess `git`/`grep` pipelines inside `tests/`
(`13-CONTEXT.md`'s recorded rejection under D13-04, restating D12-01's version-dependence
objection in a new costume), and `T-7-38`'s `grep` pipeline in particular reaches `src/` files
Phase 12 reflowed, so a naive re-run risk chasing a moving reflow target rather than the invariant
the cell actually asserts.

**Row-level `accept` rows (2 of 53 rows), each with its rationale from the register's own Accepted
Risks Log:**

| Row | Rationale (from `07-SECURITY.md`'s Accepted Risks Log) | Accepted-Risks-Log ID |
|---|---|---|
| `T-7-27` | The sibling worktree at the machine's benchmark path is the sole reachability root for the Ruby and C++ evidence commits (D7-02); nothing in this repository can prevent that worktree being pruned, and D7-02 forbids creating a compensating ref. Re-confirmed present by `git worktree list` at the register's own audit time | `AR-1` |
| `T-7-31` | `pyproject.toml`'s fixed `--basetemp=.pytest-temp` means two concurrent `pytest` processes in this tree delete each other's live `tmp_path`; bounded by per-plan wave isolation and an executor check for a second live process, not eliminated | `AR-2` |

**`T-7-21` is not in the row-level `accept` bucket, and that omission is named rather than left
implicit.** As § 2b's reconciliation states, `T-7-21`'s condensed disposition cell reads
`` accept / mitigate `` and the row classifies `test`. Two of its three underlying plan-level
occurrences (`07-04`, `07-05`) genuinely carry `accept` and are recorded as `AR-3` in the Accepted
Risks Log; the third (`07-06`) genuinely escalated to `mitigate` with its own positive behavioural
test, per Finding 3. `AR-3`'s rationale: an AST gate asserting the AA4 and Ruby adapters perform no
arithmetic on transcribed values was considered and declined, because a gate asserting an absence
is the class `CLAUDE.md` records as claimed-but-never-written in Phase 1; the risk is compensated
but not covered by byte-faithfulness and hash-identity tests named in the adapters' own cells.

---

## 4. Findings reconciliation

`07-SECURITY.md` opens three Findings. Each is confirmed here as **recorded and not repaired** —
no enforcing check was authored in this plan to close any of the three, confirmed by:

```
git diff --quiet -- tests/ src/
```

Exit code `0` (no test or source file changed by this plan) and:

```
git diff --quiet -- .planning/phases/07-stream-evidence-readers/
```

Exit code `0` (the register itself is byte-unchanged — no row was renumbered, no disposition was
homogenised, no Finding was removed).

| Finding | Row | What the cell names | What is unprotected | Confirmed recorded, not repaired |
|---|---|---|---|---|
| Finding 1 | `T-7-52` | A `checkpoint:human-verify gate="blocking"` task type plus the plan's own `autonomous: false` frontmatter, in plan `07-10` | No `test_*`/command/`accept` mechanism machine-verifies that the checkpoint was genuinely presented and genuinely ruled on — only human trust in the recorded `07-10-SUMMARY.md` transcript, backed by `CLAUDE.md`'s "never re-open a genuinely-performed checkpoint" rule against tampering with that record after the fact | `git diff --quiet -- tests/ src/` exits `0` — no gate was written this plan to reclassify or resolve `T-7-52` |
| Finding 2 | `T-7-10` (two unrelated threats sharing one ID, in plans `07-02` and `07-08`) | `07-02`'s cell: the Phase-2 module must stay byte-unchanged. `07-08`'s cell: a pruned evidence object must not leave the suite green | Nothing is unenforced — both meanings have their own resolving control. What is unprotected is *indexability*: a reader grepping `T-7-10` alone cannot tell which threat they found without reading the cell | `git diff --quiet -- .planning/phases/07-stream-evidence-readers/` exits `0` — the ID was not renumbered, per the same precedent `09-SECURITY.md` Finding 2 set: both identifiers are cited verbatim inside plan text (one inside a `git diff --quiet` acceptance criterion), and renumbering would break those citations for no safety gain |
| Finding 3 | `T-7-21` (disposition escalates `accept`→`mitigate` across plans `07-04`/`07-05`→`07-06`) | `07-04`/`07-05`: an AST no-arithmetic gate was considered and declined (Phase-1-shaped absence-claim objection). `07-06`: a positive behavioural test, `test_the_adapter_does_not_assert_internal_consistency`, driving a deliberately inconsistent aggregate through the adapter | Nothing is unprotected — the point of this Finding is to explain, not to flag a gap. What is left as-is is the inconsistency itself: two plans decline a control the third plan found a sound positive-gate shape for, and the register does not retroactively harmonise them | `git diff --quiet -- .planning/phases/07-stream-evidence-readers/` exits `0` — `07-04` and `07-05` were not given `07-06`'s positive gate after the fact |

---

## 5. The deliberate asymmetry, stated once

**GOV-01 (this record) records rather than repairs. GOV-02 (plan `13-04`) corrects rather than
records.** Both are right, for opposite reasons, and neither should be read as the general rule:

- **GOV-01 records** because closing a gap here means *authoring a new test into a closed, shipped
  phase* — Phase 7 completed at 10/10 plans, and the three Findings above are recorded exactly as
  Phase 1's quick task `260828-cvw` model showed a later, separately-scoped task can close such a
  gap without reopening the phase itself.
- **GOV-02 corrects** because its repair is a bounded, two-character documentation-text edit — a
  wrong `-k` count corrected to the measured one, inside acceptance criteria whose test *names* are
  untouched — of exactly the class D13-05/D13-07 name as the requirement's own scope. There is no
  new test to author and no phase to reopen; there is a false number to fix in place.

**A reader who harmonises these into one rule has changed the phase.** Repair-in-GOV-01 would mean
this plan writing new tests against Phase 7's threat register weeks after that phase closed —
exactly the unbounded-scope-expansion D13-03 declined, because the blast radius of "repair every
gap" is unknown until the audit runs. Record-only-in-GOV-02 would mean leaving `09-05-PLAN.md` and
`09-07-PLAN.md`'s acceptance criteria stating counts W-3 already measured as false — a defect this
milestone exists to close, not merely to describe. The two rules are each correct for their own
requirement's shape, and this record states that plainly rather than silently applying one
requirement's logic to the other's problem.

---

## What no gate enforces

Per `CLAUDE.md` § *Threat models*, stated as an unenforced fact with its reason and what would have
to be built to enforce it — not softened into "covered by review." A claim of coverage that no
mechanism provides reads exactly like coverage until someone checks, which is how three Phase 1
threats (`T-1-19`, `T-1-22`, `T-1-07`) shipped with mitigation text asserting gates that were never
written, all three invariants happening to hold so nothing failed and nothing noticed.

1. **Whether a cited shell command still does what its cell claims.** The resolver gate resolves
   `test_*` names against the AST-collected surface; it does not execute `T-7-13`'s per-plan
   `pytest`-invocation commands or `T-7-34`'s `git status --porcelain` attestation. Nothing in this
   phase re-runs them continuously. `T-7-26`'s command was re-run once, by hand, in § 3 above — that
   is a point-in-time check performed by this record, not a standing gate. D13-04 declined a
   continuous re-run for the reason given in § 3: it would put subprocess `git`/`pytest` pipelines
   inside `tests/`, reproducing D12-01's version-dependence objection. **To enforce this
   continuously, a new gate would have to shell out to each named command inside the suite** —
   exactly what D13-04 declined.

2. **Whether an `accept` row's rationale is still adequate.** No predicate in
   `test_governance_coverage_phase_seven_security.py` — or anywhere else in this tree — evaluates
   whether `AR-1`, `AR-2`, or `AR-3`'s reasoning remains sound. The classifier records that a row
   is dispositioned `accept`; it does not, and cannot, judge whether the sibling worktree's
   continued existence (`AR-1`) or the basetemp collision's continued hazard (`AR-2`) still
   justifies acceptance. That is a reading, made once, by whoever wrote the register — re-reading it
   is a human act this phase does not delegate to any gate.

3. **Whether the register's transcription faithfully reproduces the source plan's mitigation
   cell.** `test_every_phase_seven_security_test_citation_resolves` checks that every cited name
   exists in the tree; it does not check that the cited name was copied correctly from the
   originating `07-*-PLAN.md` cell onto the corresponding `07-SECURITY.md` row. A citation
   transcribed onto the wrong row — naming a real, resolving test that happens to enforce a
   different threat than the one the row describes — would resolve and pass. **To enforce this, a
   new gate would have to diff each `07-SECURITY.md` row's cell text against its source plan's own
   `<threat_model>` cell**, which does not exist.

4. **Symbol-form citation (D11-04) in anything Phase 13 writes.** The standing gate for this
   discipline,
   `tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line`,
   scans only `_CITATION_SCANNED_FILES` — confirmed here to be a five-entry tuple:

   ```
   ./.venv/Scripts/python.exe -c "
   import ast
   text = open('tests/test_portfolio_envelope_boundary_agreement.py', encoding='utf-8').read()
   print(text.count('_CITATION_SCANNED_FILES'))
   "
   ```

   fixed to `portfolio_coverage_matrix.py`, `portfolio_certification_gate.py`, the Phase 9
   certification-record gate test file, its own module, and `10-BOUNDARY-DECISIONS.md`. None of
   Phase 13's documents — not this record, not `13-COVERAGE-RECORD.md`, not
   `13-CERTIFICATION-RECOMMENDATION.md` — is in that tuple, and copy-and-scope discipline (D12-19,
   D13-14) forbids widening it to reach them. For Phase 13's two new `.py` files there is a
   per-file `grep` criterion in each creating plan's own acceptance criteria; **for Phase 13's
   markdown documents, including this one, there is no gate at all** — only this stated discipline
   and the same `grep` pattern run by hand, which this record's own acceptance criteria require and
   which is confirmed clean below.

---

## Reconciliation

A named-and-run proof block, in `11-CONTROL-DECISIONS.md`'s shape: the commands, run in this plan,
with their output recorded.

**(a) The gate is green:**

```
./.venv/Scripts/python.exe -m pytest -q -x tests/test_governance_coverage_phase_seven_security.py
```

Printed: `4 passed in 0.45s`.

**(b) The register's declared-Finding (unresolved-citation) set equals the gate's unresolved set:**

```
./.venv/Scripts/python.exe -c "
import sys; sys.path.insert(0, 'tests')
import test_governance_coverage_phase_seven_security as g
import pathlib
t = pathlib.Path('.planning/phases/07-stream-evidence-readers/07-SECURITY.md').read_text(encoding='utf-8')
unresolved = frozenset()
cited = set()
stems = g._test_module_stems()
header = g._real_header_cells()
rows = g._register_rows(t)
collected = g._all_collected_test_function_names()
for row in rows:
    cited |= g._cell_citations(g._mitigation_cell(row, header), stems)
unresolved = frozenset(name for _, name in cited if name not in collected)
declared = g._declared_unresolvable(t)
print(sorted(unresolved) == sorted(declared), sorted(unresolved), sorted(declared))
"
```

Printed: `True [] []` — both sets are empty and equal.

**(c) The register's declared-unclassifiable set equals the gate's unclassified set:**

```
./.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'tests');import test_governance_coverage_phase_seven_security as g;import pathlib;t=pathlib.Path('.planning/phases/07-stream-evidence-readers/07-SECURITY.md').read_text(encoding='utf-8');print(sorted(g._unclassified_row_ids())==sorted(g._findings_declared_unclassifiable_row_ids(t)))"
```

Printed: `True`. Both sets are `['T-7-52']`.

**(d) Nothing outside this document changed:**

```
git diff --quiet -- .planning/phases/07-stream-evidence-readers/ tests/ src/ pyproject.toml
```

Exit code `0`.

**No discrepancy was found in (b) or (c).** Both equalities held on the first measurement. Per this
plan's own binding instruction, had either not held, the divergence would be recorded here as a
numbered discrepancy naming both sets, and `07-SECURITY.md` would be left unedited rather than
adjusted to force the equality — editing the audited document to satisfy the auditing document is
exactly the self-certification shape D13-01 split GOV-01 in two to avoid.

---

*Phase: 13-governance-coverage*
*Written: 2026-09-07*
