# Phase 85: Suite Precheck & Code Fixes - Pattern Map

**Mapped:** 2026-12-12
**Files analyzed:** 17 (2 new scripts, 1 new test file, 8 edited tests/src/scripts, 2 checkers, 2 shard manifests, plus bookkeeping)
**Analogs found:** 16 / 17 (the ps -W venv-count has no in-repo analog; the scratch originals and RESEARCH.md are the source)

Line numbers are HEAD (2d989b2279 era) as read in this session. They move once a Phase 85 plan commits.
Python is always `./.venv/Scripts/python.exe` (T-1-28). No monkeypatch rebinding, `sys.modules`, `importlib` or `exec` text in test files.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `scripts/suite_dangling_walk.py` (new) | utility script | file-I/O (read-only tree walk) | `C:/temp/v71-p83/83-dangling.py` (scratch original, port); loader pattern `scripts/demo5_real_render.py` | exact (port) |
| `scripts/suite_precheck.py` (new) | utility script | request-response (injected runner) | `C:/temp/v71-p83/83-precheck.sh` (port); `main(argv, *, keyword injection)` shape of `scripts/demo5_real_render.py:518` | exact (port) |
| `tests/test_suite_precheck_scripts.py` (new, shard-1) | test | fixture-tree, injected runner | `tests/test_demo5_real_render_driver.py` (runpy load, `_outcome`, fixture legs) | role-match |
| `tests/test_v67_consumption_record.py` (edit) | test | file-I/O (tmp_path symlinks) | itself, `:143-176` | exact |
| `src/hayes_verify/demo5_read_model.py` (edit) | library | transform (bytes to refusal) | itself, `_records_shape_problem :178`, `_parse_consumption :225`, `_loads :170` | exact |
| `tests/test_demo5_read_model.py` (edit) | test | parametrised coded-refusal plants | `test_malformed_inputs_refuse_with_a_code :1481`, `test_a_deeply_nested_run_record_is_refused_unreadable :1656` | exact |
| `scripts/demo5_real_render.py` (edit) | driver script | request-response (exit codes) | itself, deliver guard `:577-581`, `_error_entry :221` | exact |
| `tests/test_demo5_real_render_driver.py` (edit) | test | fixture-store legs | `test_main_exit_codes_and_fail_closed_order :353-402`, `_run_main :92`, `_outcome :99` | exact |
| `tests/test_planning_record_frontmatter.py` (edit, 2 plans) | test | in-memory overlay plants | itself: `test_r_sum_is_load_bearing :657`, `test_r_inst_is_load_bearing :744`, `judge :501` | exact |
| `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` (edit) | checker | self-test case table | itself, `self_test :463-565` | exact |
| `.planning/phases/84-.../84-SITTING-CHECK.py.txt` (edit) | checker | self-test case table | itself, `self_test :450-611` | exact |
| `tests/suite_shards.json` (edit) | config | bookkeeping | shard-1 entry `:15-27` | exact |
| `tests/suite_estimates.json` (edit) | config | bookkeeping | row for `test_planning_record_frontmatter.py :86-90` | exact |

## Pattern Assignments

### `scripts/suite_dangling_walk.py` (utility, file-I/O)

**Analog:** `C:/temp/v71-p83/83-dangling.py` (read in full; deletes nothing)

**Core pattern** (scratch original):
```python
r = ".pytest-temp"
n = 0
for dp, dn, fn in (os.walk(r) if os.path.lexists(r) else []):
    for x in dn + fn:
        p = os.path.join(dp, x)
        if (os.path.islink(p) or os.path.isjunction(p)) and not os.path.exists(p):
            n += 1
if os.path.lexists(r) and (os.path.islink(r) or os.path.isjunction(r)) and not os.path.exists(r):
    n += 1
print("DANGLING", n)
```
Port as `dangling_count(root) -> int` plus `main(argv=None)` that defaults the root to
`Path(__file__).resolve().parents[1] / ".pytest-temp"` (never the cwd, D85-12) and prints `DANGLING <n>`. Keep it stdlib only and every line at or under 100 columns (the E501 total over tracked `scripts/*.py` is pinned).

**Test loader pattern** (`tests/test_demo5_real_render_driver.py:27,43`): scripts cannot be imported, so tests do `runpy.run_path(str(PATH))` and read `["dangling_count"]` from the returned dict. The dict is a copy of module globals, so patching it does not affect `main`.

---

### `scripts/suite_precheck.py` (utility, request-response)

**Analog:** `C:/temp/v71-p83/83-precheck.sh` (read in full). Print these lines byte-identically and stop at the first failure:

```sh
H=$(git rev-parse HEAD); echo "CHECK head $H"; [ "$H" = "$F" ] || fail head
PC=$(ps -W | grep -i venv | grep -ic "pytho[n]"); echo "CHECK venv $PC"; [ "$PC" = 0 ] || fail venv
P=$(git status --porcelain | wc -l | tr -d ' '); echo "CHECK porcelain $P"; [ "$P" = "$N0" ] || fail porcelain
git diff --quiet -- pyproject.toml src schemas contracts .gitignore .planning/STATE.md; D=$?
echo "CHECK diff $D"; [ "$D" = 0 ] || fail diff
C=$(ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"); echo "CHECK conftest $C"
DL=$(... 83-dangling.py ...); echo "CHECK dangling $DL"; [ "$DL" = "DANGLING 0" ] || fail dangling
echo PRECHECK_OK
```
Fail line is `PRECHECK_FAIL <what>` with exit 1; pass ends `PRECHECK_OK` with exit 0. Port the pathspec verbatim, including `.planning/STATE.md` (RESEARCH Open Question 3).

**Keyword-injection shape to copy** (`scripts/demo5_real_render.py:518-529`): `main(argv=None, *, runner=..., own_pids=..., repo_root=...)`. The default runner is `subprocess.run(argv_list, cwd=REPO_ROOT, capture_output=True, text=True, check=False)`, argument list only, no shell. REPO_ROOT derives from `__file__`, never a hard-coded `cd`.

**Venv self-count trap (verified in RESEARCH):** the venv launcher is the parent process and matches `venv`+`python`. Exclude lines whose WINPID (column 4 of `ps -W`) is in `{os.getpid(), os.getppid()}`:
```python
def venv_python_count(ps_text, own_pids):
    count = 0
    for line in ps_text.splitlines()[1:]:
        fields = line.split(None, 7)
        low = line.lower()
        if len(fields) >= 4 and fields[3] in {str(pid) for pid in own_pids}:
            continue
        if "venv" in low and "python" in low:
            count += 1
    return count
```
Catch `FileNotFoundError` when `ps` is absent and print `PRECHECK_FAIL venv` (fail closed). Reuse the walk through `runpy` or a shared function rather than a second definition.

---

### `tests/test_suite_precheck_scripts.py` (new test, shard-1)

**Analog:** `tests/test_demo5_real_render_driver.py` (runpy load at `:27,:43`; `_outcome :99-103`).

**Outcome helper to copy** (`:99-103`):
```python
def _outcome(call, *arguments, **keywords):
    try:
        return call(*arguments, **keywords)
    except Exception as error:  # noqa: BLE001 -- the class name is the outcome under test
        return type(error).__name__
```
Legs (D85-13): walk counts a planted dangling link (`Path.symlink_to(nowhere)`, `pytest.skip` on `OSError` exactly as `tests/test_v67_consumption_record.py:168-174`, and unlink in a `finally`); precheck fails on a wrong-head fake (assert output ends `PRECHECK_FAIL head` and the fake saw no `git status` call); porcelain-mismatch fake; foreign venv python line (count 1, fail) versus own-launcher-only (count 0, pass); `ps` missing gives `PRECHECK_FAIL venv`; clean path ends `PRECHECK_OK`. The fake runner is a dict keyed on `argv[:2]`. No real git mutation, no real process kill.

---

### `tests/test_v67_consumption_record.py` (edit; CDFIX-01 AUD71-5)

**Current test** (`:143-176`): after the three-link loop it creates dangling links with `path.symlink_to(nowhere)` and never removes them. Keep every assertion and the function name (`tests/test_suite_shard_completeness.py` fails on a removed top-level `def test_*`).

**Link-creation excerpt to wrap** (`:162-176`):
```python
    for index, (relative, check) in enumerate(links):
        root = _repository(tmp_path, f"link{index}")
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            path.symlink_to(nowhere)
        except OSError as exc:
            reason = f"the OS refused to create a symlink: {type(exc).__name__}"
            print(reason)
            pytest.skip(reason)
        assert not path.exists() and path.is_symlink()
        assert check(repository_root=root) is True, relative
```
Fix shape: after `symlink_to` succeeds, run the `assert` lines in `try: ... finally: path.unlink()`. A local `.unlink()` on a `tmp_path`-built path passes the demo1b sweep (rules (e),(f),(j),(o),(p),(s),(x) fire only on `demo1b_run` real-path receivers, `tests/test_demo1b_consumption_record.py:1230-1555`); that sweep also bans rebinding `_state_of`, `_tree_state` and `monkeypatch` (`:924-925`) and strings naming the run module outside `_MODULE_NAME_HOMES` (`:913`).

**New named test** (RESEARCH suggestion `test_the_aud71_5_test_leaves_no_dangling_link`): load `dangling_count` via `runpy.run_path`, call the AUD71-5 test directly over `tmp_path / "aud71-5"`, assert `dangling_count(inner) == 0`, and unlink any remaining dangling link in a `finally` so a RED run does not pollute `.pytest-temp`. RED is `3 == 0`, an AssertionError.

---

### `src/hayes_verify/demo5_read_model.py` (edit; CDFIX-02)

**Analog:** itself. `_loads` already shows the exception tuple to copy to `_parse_consumption`:

```python
    except (ValueError, RecursionError):
        raise ReadModelRefused(READ_RECORDS_UNREADABLE, "a run record is not JSON") from None
```
(`:170-171`)

**Shape-problem pattern to extend** (`:178-208`): one literal fixed detail per failing check, no path or value in the message, returned before `_check_binding`:
```python
    if (
        not isinstance(terminal, dict)
        or not isinstance(terminal.get("synthetic_controls_label"), str)
        or not _is_list_of_dicts(terminal.get("control_accounting"))
    ):
        return "the terminal record is not an object with a text label and accounting rows"
```
Add after this block: one `if` each for `manifest_sha256`, `package_sha256`, `terminal_state` missing from `terminal`, an accounting row lacking `control_id`, and (only when `package is not None`) a package control lacking `control_id`. Each detail must be a single literal string (adjacent literals concatenate; an f-string is a `JoinedStr` and fails `message[len(UNREADABLE_PREFIX):] in _source_strings()`).

**Consumption pattern** (`:225-232`): change `except ValueError:` to `except (ValueError, RecursionError):` and keep `return consumption`.

No new import, constant or refusal code (D85-08). `tests/test_demo5_purity.py` `CLOSURE_PINS` must stay green.

---

### `tests/test_demo5_read_model.py` (edit; CDFIX-02 plants)

**Analog (coded-refusal parametrised test), `:1481-1491`:**
```python
@pytest.mark.parametrize("plant", UNREADABLE_PLANTS)
def test_malformed_inputs_refuse_with_a_code(plain: runs.RunRecords, plant: str) -> None:
    assert _build(plain)["controls"]
    records, overrides = _unreadable_plant(plain, plant)
    raised = _raised_by(_build, records, **overrides)
    assert type(raised) is read_model.ReadModelRefused, (plant, repr(raised))
    assert raised.code == "READ_RECORDS_UNREADABLE", plant
    message = str(raised)
    assert message.startswith(UNREADABLE_PREFIX), message
    assert message[len(UNREADABLE_PREFIX) :] in _source_strings(), message
    assert read_model.READ_RECORDS_UNREADABLE == "READ_RECORDS_UNREADABLE"
```
The `type(raised) is ReadModelRefused` assertion makes today's `KeyError` an AssertionError (RED by assertion, never by KeyError collection). Plant construction pattern (`:1470-1478`): `json.loads(records.terminal)`, `copy.deepcopy`, delete the key, `assert planted != original`, `records._replace(terminal=_dumps(planted))`. Five plants: three terminal keys plus `control_id` on an accounting row and on a package control (two legs, one parametrised test).

**Disarm leg pattern (in memory), `:1494-1510` and `:1656-1673`:** swap the function for a stand-in and expect the old failure, then `monkeypatch.undo()`:
```python
    def no_shape_problem(*arguments: object) -> None:
        return None
    legs = (
        ("_loads", plain_loads, "bad_json_byte", ValueError),
        ("_records_shape_problem", no_shape_problem, "provenance_null", AttributeError),
```
and
```python
    monkeypatch.setattr(read_model, "_loads", plain_loads)
    assert isinstance(_raised_by(_build, deep), RecursionError)
    monkeypatch.undo()
    assert _code_of(_build, deep) == "READ_RECORDS_UNREADABLE"
```
The file takes `monkeypatch` as a parameter, which rule (u) allows (`tests/test_demo1b_consumption_record.py:924-925`). For deep nesting, build `retained_replay` with `consumption=b"[" * 200000`; after the fix there is no raise, so use an `_outcome`-style helper, not `_raised_by`, and assert the case-b label, not an exception.

---

### `scripts/demo5_real_render.py` (edit; CDFIX-03)

**Analog:** itself, the deliver guard (`:577-581`) and helper (`:221-223`):
```python
    try:
        written = deliver(result, output_dir, OUTPUT_NAME)
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        print("error " + _error_entry("deliver", error))
        return 5
```
```python
def _error_entry(step: str, error: Exception) -> str:
    """The one form an exception is ever reported in: its step and its class name (D82-02)."""
    return step + ": " + type(error).__name__
```
Apply the same try/except per call site in `main` (`:518-584`): `shadow_problems` and `output_overlap_problems` each wrapped (stage `resolve`, return 7), the four `listing(...)` calls (stage `listing`, 8), `build_inputs(...)` (stage `build_inputs`, 9), and `json.loads(inputs["manifest"])["retained_set_sha256"]` (stage `manifest`, 10). Parse the manifest right after `build_inputs` so code 10 returns before render. Existing codes 0, 2-6 and their order are unchanged. The helper emits `error <stage>: <ExcType>` with no message; follow the helper (RESEARCH Open Question 1). No new import (`test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist`), no line over 100 columns.

---

### `tests/test_demo5_real_render_driver.py` (edit; CDFIX-03 legs)

**Analog:** `test_main_exit_codes_and_fail_closed_order` (`:353-402`) and helpers (`:92-122`).

**Helpers to reuse:**
```python
def _run_main(output_dir: Path, case: DriverCase, **keywords) -> int:
    case_keywords = _case_keywords(case)
    accepted = set(_keyword_names(DRIVER["main"]))
    assert set(keywords) | set(case_keywords) <= accepted, sorted(accepted)
    return DRIVER["main"](["--output-dir", str(output_dir)], **{**case_keywords, **keywords})
```
`_error_lines(text)`, `_files(directory)`, `_driver_case(base)` (a fresh case copy; do not mutate the module-scope `driver_case`).

**Leg shape to copy** (`:373-380`):
```python
    unstable_dir = tmp_path / "out-2"
    assert _run_main(unstable_dir, case, render_fn=unstable) == 2
    assert _files(unstable_dir) == []
```
Each new leg asserts the exit code (7, 8, 9, 10), `_error_lines(out) == ["error <stage>: <ExcType>"]`, `_files(out_dir) == []`, `"Traceback" not in` stdout and stderr, and `str(tmp_path) not in` output. Injection routes: `monkeypatch.setattr(Path, "resolve", raiser)` (the file already patches `Path.replace` at `:606`) for resolve; a `Path.rglob` stub for listing (armed from the start for "before", armed by an injected `render_fn` for "after"); `repository_root=<empty tmp dir>` for build_inputs; a manifest rewritten to omit `retained_set_sha256` for manifest, with the `build_inputs_fn=None` keyword seam as fallback if `read_run` rejects it (RESEARCH Open Question 2). `DRIVER` is a runpy copy, so patching its entries does not affect `main`, and `__globals__` access is banned by `module_root_reads`.

---

### `tests/test_planning_record_frontmatter.py` (edit; 11 findings, plans 85-06 then 85-07)

**Analog:** itself. The in-memory plant harness (`judge(..., rules=..., overlay=...)`, `_without(rules, id)`, `problem_files`).

**Overlay plant pattern** (`test_r_sum_is_load_bearing`, `:657-683`):
```python
    only_sum = tuple(rule for rule in rules if rule[0] == "sum")

    def planted(*front_lines: str) -> list[str]:
        overlay = {SUMMARY_PLANT_PATH: _summary_plant(*front_lines)}
        found, _, _ = judge(PINNED, PINNED_FLOOR, rules=only_sum, overlay=overlay)
        return [p for p in found if p.startswith(f"sum {SUMMARY_PLANT_PATH}: ")]
    ...
    for front_lines, kind in (
        (("requirements-completed: [CLEND-09]",), "not-in-requirements: CLEND-09"),
        (("requirements-completed: [CLEND-01]", "requirements_note: see text"), "form: forbid"),
    ):
        found = planted(*front_lines)
        assert any(kind in p for p in found), (front_lines, found)
```
Use this for WR-02: add rows for `requirements-completed: []`, `requirements-partial: [...]`, `not complete` and legacy `requirements:`. Keep the `form: forbid` substring for the existing plant.

**Midnight/instant plant pattern** (`test_r_inst_is_load_bearing`, `:770-800`): `review_as(value)` builds an overlay of `82-REVIEW.md` over PINNED; the `inst_plants` tuple of `(label, path, overlay)` and the loop that appends the label to `missed` is where IN-01, CR84G2-WR-01 and CR84G2-WR-02 plants go:
```python
        missed: list[str] = []
        for label, path, overlay in inst_plants:
            found, _, _ = judge(PINNED, PINNED_FLOOR, rules=only_a, overlay=overlay)
            mine = [p for p in found if p.startswith(f"inst_a {path}: ")]
            if path not in problem_files(found, "inst_a") or not all(": (a) " in p for p in mine):
                missed.append(label)
        assert missed == [], f"plants not caught: {missed}"
```
For plants that make today's code raise (IN-01 `ValueError`, WR-01 `OverflowError`) wrap the `judge` call in `try/except (ValueError, OverflowError) as exc: missed.append(f"{label}: {type(exc).__name__}")` so RED is the `assert missed == []` AssertionError. For test-gap findings (CR84G2-WR-02/03, CR84G-IN-01) the RED is a mutant injected by parameter (`functools.partial(rule_inst_a, midnight=utc_only)` in a rules tuple), never by monkeypatch or an on-disk edit. For seams that do not exist yet (`coarse_scope_counts`, `floor_counts`, `_parse`), land a behaviour-preserving extraction commit first so the plant fails by assertion, not AttributeError (RESEARCH Pattern 1). Do not remove or alter any existing `assert` line (T-84-58): `git diff -U0 <BASE> HEAD -- tests/test_planning_record_frontmatter.py | grep -cE '^-\s*assert'` must print 0. Do not touch DEBT72's `CITED_TOKEN` (`D.figure` records depend on it).

---

### `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` (checker; WR-05, WR-06, WR-07, IN-05 half)

**Analog:** its own `self_test` (`:463-565`): a `case(name, got_list, want_list)` table; a case fails by printing `FAIL name: got ... want ...`, and every `SUBIDS` member must be fired by some case.

**Pattern to copy for WR-05/WR-06 plants** (`:511-526`):
```python
    case("D.selection_copy", judge(draft + "\n" + SEL_PREFIX + '"' + acc + '"\n', None),
         ["D.selection_copy"])
    case("D.selection_copy: quoted label", judge(draft + '\nas ruled: "Decline -> x"\n', None),
         ["D.selection_copy"])
    case("D.state", judge(ruled_record(draft, {...}), sit_a), ["D.state"])
```
New cases: an unquoted `The developer chose Accept (Recommended) for each.` and a backticked label, each wanting `["D.selection_copy"]`; `compare(...)` over a `control_sitting` whose selections read `"Accept, inferred by agent"` wanting `["D.state"]`; a fake-git `measure()` plant for WR-07; a `main([... "--rev", sha])` case for IN-05. RED is the `FAIL` line with zero `Traceback` (T-84-60 form). The interpreter-guard case at `:549-557` must also cover any new argv form. After edits, `--self-test` prints `SELF-TEST n/n` at the pre-registered count (above 24) and `--check-record` over the unchanged ruled records still prints `PROBLEMS 0`.

---

### `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt` (checker; WR-03, WR-04, IN-03, IN-05 half)

**Analog:** its own `self_test` (`:450-611`). Legs are in-memory mutations of the clean forms:

**Plant pattern** (`:541-566`):
```python
    def once(text: str, old: str, new: str) -> str | None:
        return text.replace(old, new, 1) if text.count(old) == 1 else None

    def pjudge_rec(rec: str | None) -> list[str]:
        return ["plant-precondition"] if rec is None else judge(rec)
    ...
    case("S.section_id: a follow-up with no base",
         pjudge_rec(once(a_form, h5 + "\n", "## R84-05a -- AUD71-7a (follow-up)\n")),
         ["S.section_id"])
```
Use `once(...)` plus `judge(...)` for WR-03 (replace or delete the `**Question as asked:**` line), IN-03 (a `header "WRONG"` heading wanting `["S.section_id"]`) and WR-04 (a bad packet built in memory, `build_form(bad_packet, lambda n: 2)`, wanting `S.packet_shape`/`S.route`). A `plant-precondition` return keeps a broken plant from passing silently. If WR-03 adds a new sub-id, add it to `SUBIDS` (`:52`) and fire it by a case, since the harness fails any unfired sub-id (`:606-609`). `--check-record <84-SITTING-RULINGS.md> --packet <84-SITTING-PACKET.md>` must still print `ITEMS 16 ACCEPT 16 DECLINE 0 UNRULED 0 PROBLEMS 0`.

---

### `tests/suite_shards.json` and `tests/suite_estimates.json` (config; new test file only)

**Shard-1 entry to extend** (`tests/suite_shards.json:15-27`): insert `"tests/test_suite_precheck_scripts.py"` in sorted position in shard-1 `files` (between `test_planning_record_frontmatter.py` and `test_v67_outcome_record.py` the order is alphabetical, so `test_suite_precheck_scripts.py` falls after `test_planning_record_frontmatter.py` and before `test_v67_outcome_record.py`), add its test count to shard-1 `"collected": 321` and to `"unsharded_collected": 10015` (`:4`).

**Estimates row to copy** (`tests/suite_estimates.json:85-89`):
```json
    {
      "path": "tests/test_planning_record_frontmatter.py",
      "seconds": 12.47,
      "summary_line": "10 passed in 12.47s"
    },
```
The summary line must end ` in <seconds>s` with the same number and no clock suffix (`tests/test_suite_shard_six_tools.py:355-369`). Assign the file in the same commit that introduces it (`tests/test_suite_shard_partition.py` discovers test files from disk). Only one plan per wave edits the manifests. `tests/test_v67_consumption_record.py` is already in shard-6 (`suite_shards.json:364`); no entry is needed for edits to existing files beyond the closing count reconciliation.

---

## Shared Patterns

### RED by assertion only
**Source:** `tests/test_demo5_read_model.py:1488` (`assert type(raised) is read_model.ReadModelRefused, (plant, repr(raised))`) and `tests/test_planning_record_frontmatter.py:788-791` (`assert missed == [], ...`).
**Apply to:** every CDFIX plan. A RED is the plant's AssertionError (or a checker `FAIL <case>: got ... want ...` line with `grep -c Traceback` equal to 0), recorded verbatim. Never ImportError, NameError, AttributeError or KeyError.

### In-memory plants and disarm legs
**Source:** `tests/test_demo5_read_model.py:1494-1510`, `:1656-1673`; `tests/test_planning_record_frontmatter.py:744-800`.
**Apply to:** all test edits. Parameter injection (`rules=`, `overlay=`, `functools.partial`) or the `monkeypatch` fixture as a function parameter with `monkeypatch.undo()`. No on-disk disarm legs, no `sys.modules`, `importlib` or `exec`, no `pytest.MonkeyPatch.context()`.

### Fixed-detail, path-free error text
**Source:** `scripts/demo5_real_render.py:221-223` (`_error_entry`), `src/hayes_verify/demo5_read_model.py:178-208` (literal details).
**Apply to:** CDFIX-02 and CDFIX-03. Step plus class name or a literal string; never `str(exc)`, a path or a value. Enforced by `message[len(UNREADABLE_PREFIX):] in _source_strings()` and by `str(tmp_path) not in out` in the driver legs.

### Consumption-record sweeps (verify set of every plan)
**Source:** `tests/test_demo1b_consumption_record.py:1197` (`test_no_test_writes_the_real_consumption_record`) and `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`.
**Apply to:** every plan that edits or adds a test file.

### No assertion removed (T-84-58)
**Command:** `git diff -U0 <BASE> HEAD -- <file> | grep -cE '^-\s*assert'` prints `0` per edited test file. A fix that cannot keep an assertion is a STOP for a developer ruling (D85-01).

### Explicit-path commits, lint only edited files
Commit explicit paths only. `./.venv/Scripts/python.exe -m ruff check <only the edited files>`, never `--fix`, never repo-wide. New or edited `scripts/*.py` are under the E501 line-length regression gate (`tests/test_lint_line_length_regression.py`).

### One pytest at a time, backgrounded
No `--basetemp`, no full suite, no `| tail` for exit codes. After adding a test file run `test_suite_shard_partition.py`, `test_run_service_pins.py`, `test_run_service_crash_matrix.py`, `test_demo0_component_discovery.py`.

### Phase 85's own records are judged by the tightened rules
Every `85-*-SUMMARY.md` needs one `requirements-completed:` flow-list line (or `requirements-contributed:`), no `#`, no `partial`/`not complete`, no other `requirements*` key. Only the plan finishing the last of the 18 findings writes `requirements-completed: [CDFIX-04]`.

## No Analog Found

| File / piece | Role | Data Flow | Reason |
|--------------|------|-----------|--------|
| `ps -W` venv-process count inside `scripts/suite_precheck.py` | utility | request-response | No Python process-listing code exists in `scripts/`; the only source is the shell form in `83-precheck.sh`. Use RESEARCH.md's `venv_python_count` with own-pid exclusion. |
| Any existing committed script under `scripts/` with a dedicated test file and an injected runner | script + test | injection | `scripts/demo5_real_render.py` plus `tests/test_demo5_real_render_driver.py` is the nearest (keyword injection plus runpy), but none injects a subprocess runner. |

## Metadata

**Analog search scope:** `scripts/`, `tests/` (driver, read-model, recurrence, consumption-record, shard manifests), `src/hayes_verify/demo5_read_model.py`, the two `.py.txt` checkers, `C:/temp/v71-p83/` scratch originals.
**Files scanned:** about 14 read in part or in full, plus targeted greps.
**Pattern extraction date:** 2026-12-12
