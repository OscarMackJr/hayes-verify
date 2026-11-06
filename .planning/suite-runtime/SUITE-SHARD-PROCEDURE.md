# Suite shard procedure

Exact commands for measuring the full suite as six serial shards from the committed manifest
`tests/suite_shards.json`. Written for Phase 33 (SUITE-01, SUITE-02, SUITE-03; D33-02, D33-04,
D33-06, D33-11, D33-12) and revised by Phase 40 (SHARD-01 to SHARD-04; D40-09 to D40-16) under the
developer's ruling commit R40 `c9efeddc2761a241fb669a3c3b95a364d1ff3bcb`, item E9, block G4. The
shard count is six (RS2), and the assignment comes from recorded timings with no new unsharded
baseline (RS3).

## Purpose and the no-launcher rule

Nothing in this repository launches pytest on anyone's behalf. Every command below is a plain
command that a person or an executor types and runs, one at a time. The helper
`scripts/suite_shard_tools.py` assigns files to shards, checks captured text and builds the
measurement record from it. It never starts a test run, and the manifest, not the script, is the
contract.

Notation: `$SP` is the session scratchpad directory, outside the repository. Run outputs (the
collect-only and shard output text files, the junit XML files) and the durations table are written
only under `$SP` and are never committed or copied into the repository. The weights record of
§ Assignment is not a run output: it is written into the phase directory and committed.
`<FILES>` stands for the sorted file list of one shard, printed by the one-liner in the shard
section.

Each pass writes its outputs under its own directory: `$SP/pass-1/` for the first pass and
`$SP/pass-2/` for a second pass, if one runs. `$P` below stands for the directory of the pass
being run. A pass never writes into another pass's directory, so the pass-1 outputs are still
there, unchanged, when § Record reads them after the last pass. No command below creates `$P`:
run `mkdir -p "$P"` before the first command of each pass, and before a pass-2 assignment.

## Preconditions (before every collection or shard run)

Record the porcelain count `N0` once, at the very start of the work, and require the same number
before every run and after every commit. The count includes untracked paths.

```
ps -W | grep -i venv | grep -ic "pytho[n]"
git status --porcelain | wc -l
git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?
ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"
```

Expected: the process count prints 0, the porcelain count prints `N0`, `EXIT=0`, and the last
command prints 0. Also walk `.pytest-temp` and confirm it holds no dangling link; do not delete
leftovers while a gate runs.

Forbidden anywhere in a run command: a test selection flag (the keyword filter, a marker filter,
a deselect option, an ignore option, a last-failed option, a stop-at-first-failure option, a plugin
disable option) and the base-temp override flag. Selecting less than the whole shard silently loses
coverage, and the base-temp location belongs to the pinned pytest configuration.

## No unsharded baseline (RS3)

No unsharded run of the whole suite is made. The reference for the same-suite proof is one
whole-tree collect-only at the frozen commit (§ Collection check): it gives the reference id set
and the collected total. The Phase 33 unsharded baseline and its comparison are history and are
not repeated.

## Assignment (manifest file only)

Assign files to six shards from the recorded junit files, one `--junit` per file, weighing any
untimed file from the committed estimates. The command writes the manifest and the weights record
of this assignment in the repository, and the durations table under `$SP`.

The tool refuses an estimate for a timed file. So before assigning from a measurement newer than
the estimates file, first cut `tests/suite_estimates.json` down, by code, to the entries for files
that have no testcase in that measurement's junit files (as plan 40-07 does in its second pass,
step (2)). Run this with one argument per junit file:

```
./.venv/Scripts/python.exe -c "import json,runpy,sys; t=runpy.run_path('scripts/suite_shard_tools.py'); p='tests/suite_estimates.json'; m=json.load(open('tests/suite_shards.json')); k=sorted({f for s in m['shards'] for f in s['files']}); c=t['merged_junit']([open(x,encoding='utf-8').read() for x in sys.argv[1:]],k)[1]; e=json.load(open(p,encoding='utf-8')); e['entries']=[x for x in e['entries'] if c.get(x['path'],0)==0]; open(p,'w',encoding='utf-8',newline='\n').write(json.dumps(e,indent=2)+'\n')" "<JUNIT_1>" "<JUNIT_2>" "<JUNIT_3>"
```

Then assign:

```
./.venv/Scripts/python.exe scripts/suite_shard_tools.py assign --shards 6 --junit "<JUNIT_1>" --junit "<JUNIT_2>" --junit "<JUNIT_3>" --estimates tests/suite_estimates.json --manifest tests/suite_shards.json --write-manifest tests/suite_shards.json --weights-out "<WEIGHTS_RECORD>" --table-out "$P/durations.txt"
```

Here `$P` is the directory of the pass this assignment is for; create it first with
`mkdir -p "$P"`.

`<JUNIT_1>` and the others are the junit files of the last recorded measurement, read where they
are; there is one `--junit` argument per file, as many as that measurement wrote.
`<WEIGHTS_RECORD>` is the phase's committed weights record in its phase directory, for example
`.planning/phases/40-six-shard-governed-suite/40-ASSIGNMENT-WEIGHTS.json` (a second pass writes a
second one, `40-ASSIGNMENT-WEIGHTS-PASS2.json`). The estimate rule
(D40-09): an untimed file is weighed at the seconds pytest reports when that file is run alone,
recorded in `tests/suite_estimates.json` with the summary line it came from. A file is timed when
the junit files hold at least one testcase for it, whatever its seconds (D40-11). For an untimed
file with no estimates entry the command prints `REFUSED` and exits 1, and no manifest is written.
The command prints each shard's predicted seconds and file count. The manifest is not committed
alone: it is committed by explicit path in one commit with the weights record of the same
assignment, and with the estimates file when that changed. The phase's plan may name other paths
for the same commit; at Phase 40 the first manifest commit also held three test files, and a
second-pass commit also holds the run pre-registration.

## A new test file between measurements

Once the manifest is measured, a new test file goes to the shard whose recorded seconds are lowest,
the lowest index on a tie, and gets an estimates entry from the file's own single-file run under
D40-09 (D40-12). Existing files are not re-assigned between measurements. A measured shard's
recorded count must stay at or above the AST floor of its files, so the lightest shard can lack
room for the new file. What happens then is the developer's D5 answer:

D5 answer: "Next lightest"

That is, the file goes to the shard with the lowest recorded seconds among the shards that have
room, the lowest index on a tie.

## Pre-shard checks

Run the precondition commands again before each shard and before the collection check.

## Collection check

Collect the whole tree and each of the six shards without running tests, then compare the node-id
sets. This is the only check that catches a recorded count that is stale but above the floor of
the AST count, and the whole-tree collection is the reference of § Union check.

```
./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock > "$P/collect-whole.txt" 2>&1
./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock <FILES> > "$P/collect-shard-1.txt" 2>&1
./.venv/Scripts/python.exe scripts/suite_shard_tools.py collect-check --whole "$P/collect-whole.txt" --shard "$P/collect-shard-1.txt" --shard "$P/collect-shard-2.txt" --shard "$P/collect-shard-3.txt" --shard "$P/collect-shard-4.txt" --shard "$P/collect-shard-5.txt" --shard "$P/collect-shard-6.txt"
```

The second command is repeated for shards 2 to 6 with their own file lists and output names.
`collect-check` prints `PROBLEMS 0` when the six shard sets are disjoint and their union equals the
whole tree.

## The six shards

Print one shard's file list from the manifest (change the index for each shard):

```
./.venv/Scripts/python.exe -c "import json; m=json.load(open('tests/suite_shards.json')); print(' '.join(m['shards'][0]['files']))"
```

The run for one shard, in the background with a 7200000 ms timeout:

```
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$P/shard-1.xml" -p tests.aa4_suite_netblock <FILES> > "$P/shard-1.txt" 2>&1
```

The same command is run for each of the six shards, with its own file list and output names.

- Who runs them (D40-16): the orchestrator, in session, never an executor subagent. One process at
  a time, each through the Bash tool's background mode, never two at once.
- Before each launch: the pre-shard checks. After each launch: confirm the output file exists and
  is not empty, and that a live process exists.
- Run order: the order of the six shards is registered in writing before the first launch.
- Freeze: no repository edit and no commit between the first launch and the end of the sixth
  shard. The commit the shards run at is the frozen commit, and its manifest reads
  `measured: false`.
- Cut-off rule: an output without pytest's final summary line (`N failed, M passed, K skipped in
  S s`) is cut off and is never a result. Read the summary line from the file, never from an exit
  code.
- If a shard run is killed while the mutation-harness test is running, compare the sha256 of the
  tracked modules it edits against HEAD before any further run.

## Union check

The same-suite proof (D40-13) compares the six run outputs with the whole-tree collect-only of the
frozen commit:

```
./.venv/Scripts/python.exe scripts/suite_shard_tools.py union-check --whole "$P/collect-whole.txt" --run "$P/shard-1.txt" --run "$P/shard-2.txt" --run "$P/shard-3.txt" --run "$P/shard-4.txt" --run "$P/shard-5.txt" --run "$P/shard-6.txt"
```

It requires, by exact node id: the union of the six runs' ids equals the whole-tree id set; no id
appears in two runs; the failed set equals the thirteen ids of the tool's `EXPECTED_FAILED_IDS` (the
nine `KNOWN_FAILED_IDS`, two S13 timeout ids, two provenance ids of `tests/test_demo0_summary.py`);
no error id appears; and no id is skipped other than the one Phase 39 id held in a literal set
inside `union_problems`,
`tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`
(the developer's round-4 ruling Q4, "Skips = known set (Recommended)"). A skipped id outside
that set is reported as `skipped id outside the known set: <id>`, and a new skip anywhere is a
stop for the developer, not a pass. It refuses any output that lacks the final summary line. It prints
`PROBLEMS 0` and exits 0 only when every requirement holds. The older `compare` command remains in
the tool for the history of Phase 33; it needs an unsharded baseline and is not used here.

## Record

The figures are written by code from the output files (D40-15), in the commit after the last
frozen one. `measure-record` runs only after the last pass, never between passes: nothing is
written into the repository between the end of one pass and the start of the next, other than the
re-assignment commit of § Re-sharding rule. Whether a second pass applies is read from the six
summary lines, not from a record. After the last pass the command runs once for every pass, in
order, and each call reads only its own pass's directory: `--pass-number 1` first, then, if a
second pass ran, `--pass-number 2` with `--prior-record` naming the record the first call wrote.
Each call's `--manifest` is the manifest its pass ran from. A re-assignment commit changes
`tests/suite_shards.json` after pass 1, so the pass-1 call never reads the live file: it reads the
manifest from pass 1's frozen commit, written out of `git show` into a scratch file first.
`--write-manifest` is given only on the call for the measured (last) pass: on the pass-1 call
when no second pass ran, and otherwise only on the pass-2 call.

For pass 1, write its manifest from its frozen commit, then record it:

```
git show <FROZEN_COMMIT_1>:tests/suite_shards.json > "$SP/manifest-pass-1.json"
./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest "$SP/manifest-pass-1.json" --whole "$SP/pass-1/collect-whole.txt" --run "$SP/pass-1/shard-1.txt" --run "$SP/pass-1/shard-2.txt" --run "$SP/pass-1/shard-3.txt" --run "$SP/pass-1/shard-4.txt" --run "$SP/pass-1/shard-5.txt" --run "$SP/pass-1/shard-6.txt" --run-commit <FROZEN_COMMIT_1> --run-order "<RUN_ORDER_1>" --measured-on <YYYY-MM-DD> --pass-number 1 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-40.json
```

When no second pass ran, pass 1 is the measured pass: the pass-1 command is run with
`--write-manifest tests/suite_shards.json` added at its end, and there is no second call. When a
second pass ran, the pass-1 command is run exactly as fenced, without `--write-manifest`; its
`CEILING` is the expected result, and the pass-2 call follows. No commit between the end of
pass 2 and the record changes `tests/suite_shards.json` (a summary or tracking commit may fall
between them), so the live file is the manifest of pass 2's frozen commit. The command for pass 2:

```
./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest tests/suite_shards.json --whole "$SP/pass-2/collect-whole.txt" --run "$SP/pass-2/shard-1.txt" --run "$SP/pass-2/shard-2.txt" --run "$SP/pass-2/shard-3.txt" --run "$SP/pass-2/shard-4.txt" --run "$SP/pass-2/shard-5.txt" --run "$SP/pass-2/shard-6.txt" --run-commit <FROZEN_COMMIT_2> --run-order "<RUN_ORDER_2>" --measured-on <YYYY-MM-DD> --pass-number 2 --prior-record .planning/suite-runtime/SUITE-MEASURE-PHASE-40.json --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-40.json --write-manifest tests/suite_shards.json
```

The pass-2 call keeps pass 1's run in the record as the pass-1 call wrote it, with its own seconds
and its own ceiling list. The tool cannot tell one pass's outputs from the other's: a pass-1 call
given pass 2's outputs would record them as pass 1. The separate pass directories and the pass-1
manifest from its frozen commit are what keep the two passes apart.

`<FROZEN_COMMIT_1>` and `<FROZEN_COMMIT_2>` are the full 40-character ids of each pass's frozen
commit; `<RUN_ORDER_1>` and `<RUN_ORDER_2>` are each pass's registered order as comma-separated
shard names. The `--run` arguments are given in manifest shard order. The command
refuses (`REFUSED`, exit 1, nothing written) when the union check fails, a run holds an id outside
its shard's files, or the shard counts do not sum to the collect-only total. It also refuses, the
same way, the inputs named by the developer's round-4 ruling Q3 ("Validate inputs
(Recommended)"): a pass number other than 1 or 2; a run order that is not the manifest's shard
names or not a permutation of `shard-1` to `shard-6`; a run commit that is not 40 lowercase hex
characters or that the repository does not resolve to a commit (`git cat-file -e
<id>^{commit}`); a measured-on date that is not `YYYY-MM-DD` or not a valid ISO date; a pass-2
call with no `--prior-record`; and a prior record that is not a pass-1 record whose run
re-checks. The prior-record refusals cover its kind, its record and run shapes, a measured pass
other than 1, a runs list that is not exactly pass 1, and a run that does not re-check: the six
shard names in order, the collect-only source, the sha256 values, the seconds against each
summary line, the shard counts, the collected total, the failed ids, the ceiling list, the run
order and the run commit. A prior run whose shards do not cover the manifest's files is refused
too. Otherwise it writes the record and prints `RECORD pass <N> collected <M>`. When no shard is at or over 3600 s it also
writes the manifest with `measured: true`, the six collected counts, the six seconds and the
collect-only total, and prints `MANIFEST measured`. When a shard is at or over 3600 s it prints
`CEILING <shard names>` and exits 1: the record is written and the manifest is not. On the pass-1
call of a two-pass measurement that `CEILING` is the expected result, and the pass-2 call follows.
The order is: the frozen commit of each pass and its six runs, then, after the last pass, the
record and the manifest's `measured: true` in one following commit.

## Re-sharding rule

A shard measured at 3600 seconds or more gets one automatic re-assignment, from the new six-shard
timings (§ Assignment with the six junit files of that measurement, `$SP/pass-1/shard-<n>.xml`,
the estimates file first cut down to untimed files), and one re-run of all six shards at a new
frozen commit, its outputs under `$SP/pass-2/`. Both runs are recorded as measured, never
adjusted, by the two `measure-record` calls of § Record made after the re-run: the second is built
with `--pass-number 2` and `--prior-record` naming the first. A shard still at or over 3600 s
after that re-run is a stop for the developer (D40-14).

D4 answer: "Every case"

That is, the one pass runs whichever shard is at 3600 s or more, including a shard that holds a
single file.

## Stated limits

- The AST floor in the partition test does not catch a stale recorded count above the floor. Only
  the recorded collection check does.
- The 60-minute ceiling is judged on the last measurement recorded in the manifest, not live.
- No test ties the manifest's recorded figures to the measurement record (D40-02).
- Tests added after the frozen commit run in gates and in no shard run until the next measurement.
- CR40R4-09 (`40-REVIEW-R4.md:313`): `union-check` does not tie the runs to the manifest. One
  unsharded run of the whole tree, or two shard outputs whose file lists were swapped, still give
  `PROBLEMS 0`; a swap is caught later, by the outside-files check of `measure-record`.
- CR40R4-10 (`40-REVIEW-R4.md:329`): a committed record's `output_sha256` values are checked only
  as 64 hex characters. The tool's command test compares each value with its output file's bytes
  when a record is written, but nothing compares a committed record's values with the output files
  or with the SHA256 lines a run's notes quote.
- CR40R4-11 (`40-REVIEW-R4.md:341`): `CEILING` and `REFUSED` share exit 1, and only the printed
  text tells them apart. `CEILING` keeps exit 1 (D50-09).
- CR40R4-12 (`40-REVIEW-R4.md:351`): the record holds one `measured_on`. In a two-pass record the
  pass-2 date replaces the pass-1 date, though the two passes can fall on different days.
- CR40R4-13 (`40-REVIEW-R4.md:361`): `measure-record` writes the three under-counted files and its
  statements (among them `run_order`, `demo0_pass` and `manifest`) as fixed text that the tool
  cannot check against the run, and `--phase` defaults to `40`.
- CR40R4-14 (`40-REVIEW-R4.md:380`): `--weights-out` without `--estimates` can write a table that
  does not reproduce the assignment, because the table holds rounded seconds and the assignment
  uses the raw ones. This procedure always passes `--estimates`.
- CR40R5-03 (`40-REVIEW-R5.md:225`): a prior record from a pass that needed no second pass is
  accepted as the prior of a pass 2. The route and order rules of the measuring plan are the
  checks that apply.
- CR40R4-17 (`40-REVIEW-R4.md:415`): the re-sharding rule's one re-assignment is made only through
  a signed manifest edit for the phase, because the manifest is a pinned file.
- CR40R4-15 (`40-REVIEW-R4.md:390`): the `PROBLEMS 0` of `collect-check` means the six shards
  partition the whole tree only when the whole count is not zero. Since plan 50-04 the tool also
  reports an empty whole list as a problem.
