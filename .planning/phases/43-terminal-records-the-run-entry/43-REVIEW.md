---
phase: 43-terminal-records-the-run-entry
reviewed: 2026-10-22T03:44:27Z
depth: deep
diff_range: 6da0a470f7..306e7d22c8
files_reviewed: 23
files_reviewed_list:
  - src/hayes_verify/run_service_chain.py
  - src/hayes_verify/run_service_store.py
  - src/hayes_verify/run_service_terminal.py
  - src/hayes_verify/run_service_entry.py
  - schemas/run_service_manifest.schema.json
  - schemas/run_service_terminal_record.schema.json
  - docs/run_service/PINNED_APPLICABILITY_RECORDS.json
  - docs/run_service/TERMINAL_RECORD_GOLDEN.json
  - tests/test_run_service_applicability_pin.py
  - tests/test_run_service_chain.py
  - tests/test_run_service_command.py
  - tests/test_run_service_entry.py
  - tests/test_run_service_entry_gates.py
  - tests/test_run_service_entry_sources.py
  - tests/test_run_service_replay.py
  - tests/test_run_service_store.py
  - tests/test_run_service_store_records.py
  - tests/test_run_service_store_sealed.py
  - tests/test_run_service_terminal.py
  - tests/test_run_service_terminal_gates.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/suite_shards.json
  - tests/suite_estimates.json
findings:
  critical: 1
  warning: 5
  info: 5
  total: 11
status: issues_found
---

# Phase 43: Code Review Report

**Reviewed:** 2026-10-22T03:44:27Z
**Depth:** deep
**Files Reviewed:** 23
**Status:** issues_found
**Finding prefix:** `CR43-` (all tiers; the tier is stated on each finding)

## Summary

The scope was the 23 files in the brief, changed between `6da0a470f7` and `306e7d22c8`. I did not
use the git-diff fallback. I read the four src modules in full, along with the called code they
depend on: `demo3_fixture_run.build_document`/`load_fixture`/`document_kind_of`/`_document_valid`,
`run_service_chain.verify_chain`/`current_state`/`_canonical_document`, and
`run_service_lifecycle.derive_state`. I also read the root, link and publish helpers of
`run_service_store`. I read the six plans and summaries, the CONTEXT and both rulings files, and
the LAST `<threat_model>` block of each plan (90 rows).

**Threat rows.** I checked every test function and test file named in a threat row's Mitigation
Plan cell with a script against the tree. All 121 names exist. Most rows are genuinely enforced.
T-43-48's working-directory half is not (CR43-01).

**Behaviour probes.** Seven probes ran under `./.venv/Scripts/python.exe -I`, with every store,
repository and fixture under the session scratchpad (`probe43.py`, `probe43b.py`). Each finding
below that says "reproduced" was observed in that run. I ran no pytest.

**What holds:**
- The single seal: an exclusive link publish, terminal before the final event, and a second seal
  refused.
- The R43-05 cross-check: `seal_problems` is total, with one code per planted defect.
- The byte-for-byte replay of SEALED runs.
- The closed hand-written parser.
- The pinned applicability file check.
- The exit table and its disjointness.
- The runtime env recorder: zero reads across the seven covered exit paths.
- The `except Exception` placement after CONSUMED (R43-04).

**What does not hold:**
- The `-m` command resolves every relative path argument against the working directory, which
  D43-16 and plan 43-06 forbid. The test named for that invariant only ever passes absolute
  paths (CR43-01).
- The run seals SEALED over a substituted `--repository-root`, whose criteria and package schema
  are not pinned (CR43-02).
- A `package.json` beside a BLOCKED or FAILED record, or missing beside a SEALED one, passes both
  `seal_problems` and replay (CR43-03).
- A non-object fixture manifest opens and BLOCKs a run, while an absent one is exit 35 (CR43-04).
- A BLOCKED run permanently occupies the request's run id in that store (CR43-05).

## Critical Issues

### CR43-01 (Critical): the `-m` command reads the working directory for every relative path, and the named mitigation cannot detect it

**File:** `src/hayes_verify/run_service_entry.py:751,755-756` (with `:352`, `:402`, `:430`).
Reached through `src/hayes_verify/run_service_store.py:167,200,317`. The tests involved are
`tests/test_run_service_command.py:653-672` and `tests/test_run_service_entry_gates.py:106-108`.

**Issue:** D43-16 says "Nothing comes from `__file__`, the cwd, the clock or git HEAD". Plan
43-06 (line 67-68) adds that `--fixture-dir`, `--store-root` and `--repository-root` are "never
resolved against the working directory". `main` does wrap each flag value in `Path(...)` without
resolving it. However:
- `_parse_arguments` accepts any value that does not start with `--`, including `""` and
  relative paths.
- Every later use resolves those values against `os.getcwd()`. This includes
  `Path(path).read_bytes()` (`:402`, `:352`), `load_fixture`, and the store's
  `Path(store_root).absolute()` (`store.py:200,317`) and `os.path.realpath` (`store.py:167`).

Reproduced (probe P2): run from a scratch cwd with `--request inputs/request.json --authorization
inputs/authorization.json --store-root store --repository-root repo`, `main` returned exit 0 and
wrote `terminal.json` under `<cwd>/store`. `--fixture-dir ""` likewise reads `./manifest.json`
from the cwd. Which request, fixture, pinned file and store a run uses therefore depends on the
cwd. That is the T-1-28 class this repository has already been hurt by.

**Why the mitigation does not enforce it.** T-43-48 (43-06-PLAN) names
`test_the_command_reads_nothing_from_the_working_directory` for the working-directory half. That
test builds every argv value with `str(<absolute tmp_path>)` (`_argv`, `test_run_service_command.py:141-157`).
An absolute path is cwd-independent by construction, so the test cannot go RED for this defect.

The module-location half names `test_the_entry_closure_reads_no_environment_variable`. Its
`LOCATION_NAMES` set (`test_run_service_entry_gates.py:106-108`) covers `__file__`, `getcwd`,
`cwd`, `home` and `expanduser`. It does not cover `absolute`, `resolve`, `realpath` or `abspath`,
which are the calls that actually read the cwd here. So the static gate passes over the store's
`.absolute()` and `realpath` sites.

Under CLAUDE.md § Threat models, this is a `mitigate` row whose named check does not enforce the
mitigation.

**Fix:** Refuse non-absolute paths before anything is read. `Path.is_absolute()` is pure and reads
no cwd; on Windows it is False for `C:foo` and for `\foo`. The refusal is exit 35 with nothing
written:

```python
_PATH_FLAGS: Final[tuple[str, ...]] = (
    "request", "authorization", "fixture_dir", "store_root", "repository_root"
)

def _paths_absolute(parsed: dict) -> bool:
    return all(parsed[key] != "" and Path(parsed[key]).is_absolute() for key in _PATH_FLAGS)

# in main(), right after _parse_arguments:
if parsed is not None and not _paths_absolute(parsed):
    parsed = None
```

Then make the test able to fail. Add argv cases to
`test_the_command_refuses_bad_arguments_with_exit_35_and_writes_nothing` that use a relative path
for each of the five path flags, plus `""`, and assert exit 35 with nothing written. Add
`absolute`, `resolve`, `realpath` and `abspath` to the location gate's names, with the store's
measured sites pinned the same way `MEASURED_LOCATION_READS` pins `__file__`. This adds an
argument refusal to a ruled parser (R43-14), so put it to the developer.

## Warnings

### CR43-02 (Warning): `--repository-root` is trusted for the criteria, design records and the package schema; a substituted tree seals SEALED with exit 0

**File:** `src/hayes_verify/run_service_entry.py:525-529,747-757`. The callee is
`src/hayes_verify/demo3_fixture_run.py:169-188` (`_read_bound_inputs`) and `:324-339`
(`_document_valid` reads the schema from `repository_root`).

**Issue:** `run` passes the caller's `repository_root` to `build_document`. That function reads
the five bound files (the design record, the design ruling, the criteria ruling and both package
schemas) from that tree. It validates the assembled document against the schema it read from
that same tree. Nothing on this path compares those files against a pinned digest:
- the entry pins only the applicability file (`PINNED_APPLICABILITY_SHA256`);
- the run manifest binds only the request, the authorization, the corpus and the EMS pin;
- `replay` rebuilds from the same supplied root.

Reproduced (probe P3): a fake repository whose `CRITERIA_RULING_RECORD.json` was only
reformatted sealed `SEALED` with package `79e8fa55...` instead of the golden `94826fc0...`. A
criteria file with changed content, or a `{}` package schema, seals the same way. The terminal
record and the run report this as a clean SEALED run, and replay with the same root returns
`()`. The only trace is the package's `bindings.*.sha256`, which no service check reads.

**Fix:** Pin the five bound files the way the applicability file is pinned. Add a closed
`PINNED_BOUND_FILE_SHA256S` table in `run_service_entry`, checked in `main` before submission
(exit 34, nothing written) and in `run` before CONSUMED (BLOCKED). Alternatively, bind those
digests in the manifest. D43-02 says "an edit beyond adding this field is a new developer stop",
so either route needs a ruling.

### CR43-03 (Warning): `package.json` is not bound to `terminal_state`, so a package next to a BLOCKED or FAILED record, or no package for a SEALED one, passes the seal check

**File:** `src/hayes_verify/run_service_terminal.py:534-557` (`seal_problems` takes no package)
and `src/hayes_verify/run_service_entry.py:677-703` (the non-SEALED replay never reads
`package_bytes`). The code path that leaves one behind is `run_service_entry.py:539-564`.

**Issue:** The SC1 checker and replay share `seal_problems`. It never sees the package bytes, so
it cannot tell a SEALED run with no package from a BLOCKED or FAILED run with one. Replay of a
non-SEALED run ignores `package_bytes` entirely, and `test_run_service_replay.py:292-299` asserts
that as intended.

Reproduced:
- **P4.** A package published with `store.publish_package` into a sealed BLOCKED run gives
  `seal_problems` = `()`.
- **P5.** A SEALED run with `package.json` removed gives `seal_problems` = `()`. Only replay
  notices it (REPLAY_PACKAGE_ABSENT).
- **P6.** A `ValueError` raised inside the SEALED `_seal` (from `terminal_record_for`, after
  `publish_package` succeeded at `:539`) is caught at `:557`. The run is re-sealed FAILED
  `SVC_RUN_RAISED_UNEXPECTEDLY` with `package.json` still in the run directory. Both
  `seal_problems` and `replay` then return `()`.

The matrix case `failed_package_publish_refused` likewise ends FAILED next to a package, and it
passes `_checker`.

`publish_package` also accepts a run that is already terminal (`store.py:637-650` checks only
that the manifest exists).

**Fix:** Give `seal_problems` the package bytes and add `TERMINAL_PACKAGE_MISMATCH`. For SEALED,
the package must be present and its sha256 must equal `package_sha256`. For BLOCKED, it must be
absent. For FAILED, it must be absent unless the reason is `SVC_RUN_RAISED_UNEXPECTEDLY` or
`SVC_PACKAGE_PUBLISH_REFUSED`, which need a decision. Have replay report it for non-SEALED runs
too. In `run`, build the SEALED terminal record (pure, it can raise) before `publish_package`, so
a builder refusal can never leave a package beside a FAILED record.

### CR43-04 (Warning): a fixture manifest that parses but is not an object opens a run and BLOCKs, contrary to R43-03

**File:** `src/hayes_verify/run_service_entry.py:189-195` (`_acceptance_digest`) compared with
`:232-239` (`_fixture_readable`).

**Issue:** R43-03 ruled that a fixture manifest unreadable before a run is exit 35 with nothing
written. Its option text says the BLOCKED `SVC_FIXTURE_MANIFEST_UNREADABLE` path is reachable
"only if the corpus changes between acceptance and the input check". The two sides of that rule
disagree:
- `_acceptance_digest` accepts any JSON value: `fixture_corpus_sha256` is `json.dumps` over
  anything.
- `_fixture_readable` requires a `dict`.

So a `manifest.json` holding `null`, `[]` or `42` passes acceptance, opens a run (manifest plus
three events), and then BLOCKs with the same code that exit 35 uses.

Reproduced (P1): `null` gives `BLOCKED SVC_FIXTURE_MANIFEST_UNREADABLE`, exit 30, and a run
directory. An absent manifest gives exit 35 and nothing written. One condition therefore has two
exits and two write behaviours. Through CR43-05, the null-manifest case also occupies the
request's run id.

**Fix:** Make the acceptance read agree with the input check:

```python
def _acceptance_digest(fixture_directory: object) -> str | None:
    try:
        manifest = globals()["_fixture_manifest"](fixture_directory)
        if type(manifest) is not dict:
            return None
        return fixture_run.fixture_corpus_sha256(manifest)
    except _READ_ERRORS:
        return None
```

Add a `null`-manifest row to the pre-run part of the SC1 matrix.

### CR43-05 (Warning): a BLOCKED run occupies the request's run id, so the same authorization can never run in that store, despite D43-10's "a refused input never spends the authorization"

**File:** `src/hayes_verify/run_service_entry.py:463-505`, with the store's run id in
`run_service_store.py:537-568`.

**Issue:** The run id is derived from the request identity, and stage 3 pins that identity to the
authorization's scope. T-43-14 (43-06-PLAN) itself says "every accepted request naming the same
authorization has the same identity and run id". The CONSUMED event is the only spend, and a
BLOCKED run never writes it.

But once a BLOCKED run has written its manifest, any retry with corrected inputs gets
`STORE_RECORD_EXISTS` on that manifest. Reproduced (P7): a run with a mis-cited record gives
`BLOCKED SVC_APPLICABILITY_NOT_BOUND` (exit 30). The same request with the correct pinned records
then gives `STORE_RECORD_EXISTS` (exit 33).

So a BLOCKED input check does make the authorization unusable in that store. This is the
opposite of what the D43-10 ordering was chosen to guarantee. No plan, threat row or
`known_limitations` text records it.

**Fix:** At minimum, record it in a threat row and in the plan text, and put it to the developer
for Phase 44 (resume or retry-after-BLOCKED). If retry must work in Phase 43, the input checks
that do not depend on the store would have to run before `submit_request`. The applicability
binding can be checked against the request's own pin before acceptance. That moves a BLOCKED stop
to a pre-run refusal, which changes D43-10 and R43-11 and is a developer stop.

### CR43-06 (Warning): the missing-source test through the run cannot go RED for a missing-source regression

**File:** `tests/test_run_service_entry_sources.py:144-166`.

**Issue:** The test's name and its threat row (T-43-13) claim "a missing source through the run
is a named condition, never PASS or FAIL". Under real authority, every row is masked to
`MASKED_ROW = (UNSUPPORTED, EVALUATOR_NOT_INVOKED)`. A clean corpus gives exactly the same 21
rows (`test_run_service_entry.py:404-407`). So the four plants are indistinguishable from no plant
at all: deleting the plant, or breaking demo3's missing-source handling, leaves the test green.
R43-02 accepted the masking, and the named conditions are proven on the pure builder over a
stand-in artifact. Still, this test's name asserts more than it checks, and the CLAUDE.md rule
requires a mitigation's test to enforce what it names.

**Fix:** Rename the test to what it proves, for example
`test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate`. Add an assertion that
does depend on the plant: the sealed package's `bindings.fixture_corpus_sha256` and `package_sha256`
differ from the clean run's, and the planted controls' `cited_records` lose the dropped records.
Then deleting the plant turns the test RED.

## Info

### CR43-07 (Info): the coded FAILED seals are inside the `except Exception`, so a builder refusal there is re-coded as RAISED_UNEXPECTEDLY, and a second failure escapes `main` without an envelope

**File:** `src/hayes_verify/run_service_entry.py:530-564`, `:747-759`.

**Issue:** The two coded FAILED seals and the SEALED seal all sit inside the inner `try`:
`_seal(FAILED, SVC_FIXTURE_ASSEMBLY_REFUSED, cause=exc.code)`,
`_seal(FAILED, SVC_PACKAGE_PUBLISH_REFUSED, ...)` and `_seal(SEALED)`. If `terminal_record_for`
raises in any of them, for example because a demo3 code does not match `CAUSE_CODE_PATTERN`, the
handler re-seals it as `SVC_RUN_RAISED_UNEXPECTEDLY` with a null cause. The real demo3 or store
cause is lost.

If the handler's own `_seal` raises a non-store error, the exception leaves `run`, and `main`
prints no envelope. That would happen, for example, when `chain.current_state(events)` returns
None on a log changed concurrently. `main` then exits 1 with a traceback, which contradicts
D43-17's "one JSON object ... for every outcome".

**Fix:** Build each terminal record before entering any publish, outside the broad handler. In
`main`, wrap `run` so that any escaping `Exception` still prints one envelope with a fixed code.
That code needs a ruling, because the exit table is ruled.

### CR43-08 (Info): `run` seals SEALED without checking the package's own corpus binding against the manifest

**File:** `src/hayes_verify/run_service_entry.py:525-554`. Compare `replay` at `:669-675`.

**Issue:** T-43-34 accepts the corpus race on the grounds that replay compares
`bindings.fixture_corpus_sha256`. But `run` already has both values in memory and does not
compare them, so a raced corpus seals SEALED with exit 0 and is detected only if someone replays
it.

**Fix:** Before `publish_package`, check that `document["bindings"]["fixture_corpus_sha256"]`
equals `manifest["fixture_corpus_sha256"]`. On a mismatch, seal FAILED with the existing
`SVC_FIXTURE_ASSEMBLY_REFUSED` or a new stop code; a new code needs a ruling (D43-12 table).

### CR43-09 (Info): the module docstring's file-handling claim is stale since plan 43-06

**File:** `src/hayes_verify/run_service_entry.py:4-6` compared with `:70`, `:349-354`, `:398-404`.

**Issue:** The docstring says the module "opens no file ... and imports no filesystem module of
its own". Since 43-06 it imports `pathlib` and reads three files itself: the pinned file, the
request and the authorization. `test_the_entry_writes_only_through_the_store` checks writes only,
so the stale claim is not caught. (The 43-05 summary records that the docstring was deliberately
left unchanged.)

**Fix:** Reword the docstring: "writes only through the store; reads the three command input
files in `main`".

### CR43-10 (Info): an EVALUATED row's unresolved condition may name a different control

**File:** `src/hayes_verify/run_service_terminal.py:209-223,349-359`.

**Issue:** `_condition_ok` checks that the condition's `control_id` has the right shape, but not
that it equals the row's `control_id`, and the schema cannot express that either. A record whose
EMS-CTRL-009 row carries a condition for EMS-CTRL-010 passes `terminal_record_problems`.

**Fix:** In `_row_value_ok`, require `row["unresolved_condition"] is None or
row["unresolved_condition"]["control_id"] == row["control_id"]`. Add it to `HAND_STRICTER` with a
labelled mutation.

### CR43-11 (Info): the runtime env recorder covers seven exit paths, not every path

**File:** `tests/test_run_service_command.py:206-225`, `:544-575`.

**Issue:** The recorder drives exits 0, 30, 31, 32, 33 (absent root), 34 and 35 (help). It does
not drive:
- the R43-03 pre-run exit 35 (unreadable fixture);
- a mid-run store refusal (exit 33 with a run id);
- the `SVC_RUN_RAISED_UNEXPECTEDLY` and `SVC_PACKAGE_PUBLISH_REFUSED` stops.

The test's name says "on any exit path", and the plan says "every exit path".
`_RecordingEnviron` does not intercept `values`, `__len__`, `setdefault` or `pop`, and the test
docstring states the blind spot for platform-module reads. I found no env read on the undriven
paths by inspection. The claim is supported, but not by this test as named.

**Fix:** Add the four missing outcomes to `OUTCOMES`, and record `values` and `__len__` in the
recorder.

---

_Reviewed: 2026-10-22T03:44:27Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
