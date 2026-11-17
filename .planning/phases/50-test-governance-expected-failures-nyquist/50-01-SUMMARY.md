---
phase: 50-test-governance-expected-failures-nyquist
plan: 01
subsystem: test-governance
tags: [HXF-01, D50-02, R50-05, diagnosis, expected-failures]
requires: []
provides:
  - 50-XF-CHECK.py.txt (run judgement, diagnosis record mode, --scan-scripts, SELF-TEST 10/10)
  - 50-XF-DIAGNOSIS.md (the 13 ids, each with def, cluster, observed line, cause, measurements)
affects: [50-02 fix-or-keep checkpoint (D50-03)]
tech-stack:
  added: []
  patterns: [check as .py.txt, in-memory negative controls]
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-XF-CHECK.py.txt
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-XF-DIAGNOSIS.md
  modified: []
decisions: []
metrics:
  started: 2026-11-06T13:10Z
  completed: 2026-11-06T13:46Z
  tasks: 2 of 3 by the executor (Task 1 by the orchestrator)
requirements-completed: [HXF-01]
---

# Phase 50 Plan 01: Diagnosis of the 13 expected failures, summary

Written by the executor. It rules on nothing. The orchestrator commits it.

The one run of the 13 ids gave `13 failed in 1094.13s (0:18:14)`, and each id failed for its
pre-registered cause. The one timed `demo0_summary` build returned 0 in 333.37 s. The diagnosis
and its check are committed, each alone. **One stop (S11) occurred, at Task 3's last acceptance
check; see § Stop.**

## Baseline

- `P0` = `074e970c77` (EMS record #1, committed by the orchestrator, Task 1). `N0` = 268.
- Interpreter (S1): `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- S7: `sha256sum CLAUDE.md` = `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`,
  and both ` M` lines are present, at the start and at the end.
- Venv python processes: 0 before each launch and after each notice.

## Commits

| Task | Commit | Files (`git show --name-status --format= HEAD`) | Porcelain after |
|---|---|---|---|
| 1 (orchestrator) | `074e970c77` | `A 50-EMS-RECORD.md` | 268 |
| 3, check | `e38c051266` | `A .planning/phases/50-.../50-XF-CHECK.py.txt` (only) | 269 (E1; `?? 50-XF-DIAGNOSIS.md`) |
| 3, diagnosis | `3f3fccc7d0` | `A .planning/phases/50-.../50-XF-DIAGNOSIS.md` (only) | 268 |

After each commit: `git diff --quiet HEAD -- .planning/STATE.md` gave EXIT=0 before it;
`git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave EXIT=0; the conftest
probe printed 0. `git diff --quiet 074e970c77 HEAD -- src schemas tests scripts generated
evidence contracts pyproject.toml .gitignore` gave EXIT=0.

## Stop (S11 / template rule 14)

Task 3's acceptance criterion pre-registers `git ls-files -- "$PH/50-*-PLAN.md" | wc -l` as `6`
and `ls "$PH"/50-*-PLAN.md | wc -l` as `6`. After the diagnosis commit, both printed **`7`**. The
seven paths matched:

```
50-01-PLAN.md
50-02-PLAN.md
50-03-PLAN.md
50-04-PLAN.md
50-05-PLAN.md
50-06-PLAN.md
50-RULINGS-PLAN.md
```

`50-RULINGS-PLAN.md` was last changed at `2815128e88`, which is before P0. The figure differs from the
pre-registered one, so the executor stopped. Nothing was committed after it. The executor does not
rule on what the difference means.

## Measurements (Task 2 A): `$SP/p50-01-measure.txt`, exit 0

```
== defs
#1 ...gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
    def tests/test_demo1a_certification_gate_record.py:1530
#2  def tests/test_demo1a_certification_replay.py:297
#3  def tests/test_demo1a_certification_replay.py:402
#4  def tests/test_demo1a_readonly_proof.py:483
#5  def tests/test_demo1a_readonly_proof.py:523
#6  def tests/test_demo1a_readonly_proof.py:1142
#7  def tests/test_demo1a_reconciliation.py:742
#8  def tests/test_governance_coverage_phase_fourteen_checkpoint.py:1549
#9  def tests/test_governance_gate_mutation_kills.py:835
#10 def tests/test_demo0_terminal_determinism.py:185
#11 def tests/test_demo0_terminal_determinism.py:143
#12 def tests/test_demo0_summary.py:407
#13 def tests/test_demo0_summary.py:403
== reflog
reflog exists True size 0 sha256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
git rev-parse refs/remotes/origin/main -> rc 0 out 'ee9aa255451591e1e64c611b2ffbcb6e60e43ede' err ''
== evidence
evidence/ exists True
evidence/demo1a_runs exists True
    demo1b-riskmvp-42aa362c7698
== 14-14-SUMMARY.md lines 112-130
(printed verbatim in the scratch file; :118 "## Task 3 -- ... Status", :124 "## Task 5 -- ... Status")
== #7 committed record
test compares against: ['m.RECORD_PATH', 'm.write_record']
m is: from hayes_verify import demo1a_reconciliation as m
RECORD_PATH = REPOSITORY_ROOT / 'docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json'
record size 819249 sha256 2896d475e6ead2363d69263ac122464ff03460e460e7f5f9407b401817710aa1
bytes 4331-4431: b'\n      {\n        "layer": "REF",\n        "holds": true,\n        "reason": null,\n        "covers": [\n'
== problems
PROBLEMS 0
```

(The node ids of #2-#13 are abbreviated here; the scratch file prints each in full.)

### `$SP/p50-01-measure.py`

The full text is at
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f94c4009-e147-462f-8f4a-cafd953e9b5c\scratchpad\50-01\p50-01-measure.py`.
It uses the standard library and `ast` only, and it writes nothing. It (1) finds each of the 13
defs by `ast.parse` of the test file, as a top-level `def` that occurs exactly once; (2) reads
the reflog with `open(..., "rb")` and asserts size 0; (3) runs `git rev-parse
refs/remotes/origin/main` with `GIT_*` dropped from `env`; (4) lists `evidence/demo1a_runs` and
asserts that it exists; (5) prints lines 112-130 of `14-14-SUMMARY.md`; (6) reads the #7 test's
`m.*` attributes by AST, resolves `DEFAULT_OUTPUT_RELATIVE_PATHS["record"]` from
`src/hayes_verify/demo1a_reconciliation.py` with `ast.literal_eval`, and prints
`repr(bytes[4331:4431])`. It exits 1 on any mismatch. `--scan-scripts` over it gave `PROBLEMS 0`.

### `$SP/p50-01-timed-build.py`

```python
ROOT = Path(r"C:\temp\standars\hayes-verify")
OUTPUT = Path(__file__).resolve().parent / "p50-01-demo0-summary.json"
env = dict(os.environ)
env["PYTHONHASHSEED"] = "0"
command = [sys.executable, "-m", "hayes_verify.demo0_summary", "--output", str(OUTPUT)]
start = time.perf_counter()
result = subprocess.run(command, cwd=str(ROOT), env=env, capture_output=True, text=True)
seconds = time.perf_counter() - start
# prints returncode, seconds (2 dp), 180 - seconds, output size, last 20 stderr lines
```

The full file is at the same scratch directory, `p50-01-timed-build.py`. `--scan-scripts` over it
gave `PROBLEMS 0`.

## The run (Task 2 C)

- Final summary line, verbatim: `13 failed in 1094.13s (0:18:14)`. Research's earlier run, made
  before the bracket, gave 1137.64 s.
- Each failure matches its `50-PREREGISTRATION.md` § A cause. #1 is `evidence/demo1a_runs` exists
  (`:1549`). #2 and #3 are `assert True is False` on `evidence` (`:315`, `:448`). #4 is
  `assert None is not None` (`:491`). #5 is `assert False is True` (`:524`). #6 is "the reflog line
  carries no identity segment" (`:1151`). #7 is "At index 4381 diff: b'f' != b't'" (`:750`). #8 is
  `14-14-SUMMARY.md :: 118` and `:: 124` (`:1589`). #9 is the baseline not green because of #8
  (`:855`). #10 and #11 are `subprocess.TimeoutExpired` after 180 s (`:83`). #12 and #13 are a
  2-item list from `'ems_commit'` to `...IES_MODIFIED'` (`:409`, `:404`).

## The timed build (Task 2 D)

```
returncode 0
seconds 333.37
margin 180 - seconds = -153.37
output exists True size 79961
stderr last 20 lines:
```

The prior range was 178.6-190.6 s. The seconds were pre-registered as a measurement, not a
prediction (`50-PREREGISTRATION.md` § A), so this is recorded in the diagnosis, not ruled on. The
`generated evidence` porcelain digest was `6c15eadd...899b` before and after, and `cmp` exited 0.

## Check outputs

- `--self-test` (Task 2, before launch): r1-r6 as expected, `SELF-TEST 6/6`, EXIT=0.
- `--scan-scripts p50-01-measure.py p50-01-timed-build.py`: `PROBLEMS 0`, EXIT=0.
- `--run "$SP/r50-01-xf13.txt"`: 13 `FAILED NODE` lines, then `RUN PASS` and `PROBLEMS 0`,
  EXIT=0 (also re-run after Task 3: `RUN PASS`).
- No argument (record mode): `PROBLEMS 0`, EXIT=0, before both commits.
- `--self-test` (final): r1-r6 as expected; m1 matched (`quote missing from record: R50-05`); m2
  matched (`section incomplete: 7 Cause`); m3 matched (`phrase missing: before the bracket`); m4
  matched (`cluster sizes differ`); `SELF-TEST 10/10`, EXIT=0.
- S15: the check file measured `0 324 True` before its commit, with the longest line 99 columns
  and no tab and no non-ASCII byte. The diagnosis measured `0 312 True`.

## Deviations and disclosures

- **Diagnosis line length.** The plan allows lines over 100 columns only for verbatim quote and
  FAILED lines. The 13 `### #<n> <node>` headings are also over 100 columns, because the plan
  fixes that heading form (with the full node id) and the record mode matches it exactly. The
  § Clusters table was shortened to stay under 100 columns, and each row's cells are in notes C1-C5.
- **Citation fixes before the commit.** Four line citations in the draft diagnosis were wrong
  (phase 28 `deferred-items.md` `:124`/`:125`/`:126-128`, and `31-RED-OBSERVATIONS.md:1400`). They
  were corrected to `:126`/`:127`/`:128-130` and `:1402` after re-reading the sources.
- **A waiting command.** A foreground loop polled the run's output file for the final line. It
  gave up after about 9 minutes, before the run ended. The run's own completion notice was then
  waited for. Pass or fail was read only from the file's final summary line.
- **A stray command.** A `ruff check --no-cache -` over empty stdin was run once by mistake. It
  read no repository file and changed nothing.
- In-repo `.pytest-temp/` directories were used by the run through the repository's own pytest
  configuration. No `--basetemp` was passed. Porcelain stayed at N0 + 1.

## Left to the re-plan after 50-02

The HXF fix plans, the D50-04 constant, EMS record #2, the R50-07 extra run, the D50-15 gate and
the D50-13 Nyquist pass with its end-of-phase checkpoint are not part of this plan. They are
planned after the 50-02 answers.

## Self-Check: PASSED (files and commits exist), with the stop above open

- FOUND: `50-XF-CHECK.py.txt` at `e38c051266`; FOUND: `50-XF-DIAGNOSIS.md` at `3f3fccc7d0`.
