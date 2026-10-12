# Phase 39: Address Tech Debt 33-38 - Pattern Map

**Mapped:** 2026-10-12
**Files analyzed:** 14 new or modified (4 test files, 1 tests-side edit, 1 manifest edit, 5 records, 3 plan constructs)
**Analogs found:** 13 / 14 (one partial: the D39-07 replace-ref control)

Provenance: every excerpt below was read from the named file in this session. Anything not read is marked
INFERRED. Line numbers are at HEAD `a6a97b1922`.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `tests/test_demo3_debt_seam_and_schema.py` (D39-01, D39-02) | test | transform (AST sweep) + request-response (schema validate) | `tests/test_demo3_seam_isolation.py` (D39-01); `tests/test_demo3_fixture_run_end_to_end.py:150-175` + `tests/test_demo3_fixture_content.py:63-67` (D39-02) | exact / role-match |
| `tests/test_demo3_debt_closure_allowlist.py` (D39-06, D39-07, D39-08) | test | transform + file-I/O (scratch git) | `tests/test_aa4_launcher_purity.py` (`import_closure`, `assert_pure`); `tests/demo3_run_request_imports.py` (tests-side walker); `tests/test_stream_mutation_proof.py:131,221` (scratch git) | role-match (three analogs) |
| `tests/test_demo3_debt_records.py` (D39-04, D39-15, D39-19, D39-22, D39-25) | test | batch (read committed record, check cites) | `tests/test_governance_coverage_phase_fourteen_debt_closure.py`; `tests/test_demo3_run_request_ruling_record.py` | role-match |
| `tests/test_demo3_debt_suite_measurement.py` (D39-14, created after close run) | test | batch | `tests/test_suite_shard_partition.py` | role-match |
| `tests/demo3_run_request_ruling_builder.py` (modify :623-625, D39-05) | tests-side builder | transform | `tests/test_demo1a_phase27_governance.py:543-575` (`_crlf_pin_control_problems`) | role-match |
| `tests/suite_shards.json` (modify `files` lists only) | config | n/a | Phase 38 additions (commits `d340c3ba13`, `c275b8ac85`, `92723e957c`) | exact |
| `39-DISPOSITION.md` (+ fixed row ids) | planning record | census | `.planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md`, `14-DEBT-CLOSURE.md` | exact |
| `39-CHECKPOINT-DEBT-ACCEPTANCE.md` | planning record | event-driven (human) | `38-CHECKPOINT-RUN-REQUEST-GATE.md` (read only) | role-match |
| checkpoint task in a 39-NN plan | plan construct | n/a | `38-10-PLAN.md:181-215` | exact |
| Phase 39 `<threat_model>` superseding rows | plan construct | n/a | `22-12-PLAN.md:586-589`; `27-21-PLAN.md` T-27-148..153 | exact |
| `39-HANDOFF-CR38R3-W3.md` | planning record | n/a | none direct; follow 14-DEBT-TRIAGE "supersede, never edit" prose | partial |
| sibling measurement record (JSON) | record | batch | `tests/suite_shards.json` shape + `scripts/suite_shard_tools.py summarize` | role-match |
| `35-UAT.md` / audit commits | commits | n/a | no code analog; commit exact bytes with explicit paths | n/a |

## House conventions common to every new test file

All read from the analogs above.

- **Module docstring**: a one-line summary that names the decision ids, a paragraph on what is checked,
  then a `Reproduction (never a bare interpreter, T-1-28):` block. `tests/test_demo3_seam_isolation.py:1-19`:
  ```python
  """EVAL-03 / D36-12 / D36-13: the tests-only applicability seam is unreachable from the live path.
  ...
  Reproduction (never a bare interpreter, T-1-28):
      ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
          tests/test_demo3_seam_isolation.py
  """
  ```
  Copy the Reproduction block; change the file name. The `-p tests.aa4_suite_netblock` plugin blocks sockets
  and is part of every documented command, including the shard commands. Never drop it.
- **`from __future__ import annotations`** directly after the docstring (seam_isolation:21, ruling_record:14).
- **Repo root**: `REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent` (seam_isolation:36) or
  `.parents[1]` (launcher_purity:46, debt_closure:`REPO_ROOT`). Both forms are used; pick `parents[1]`.
- **Bare sibling imports**: there is no `conftest.py` and no `tests/__init__.py`. Tests-side helpers are
  imported by bare name: `import demo3_schema_checks as checks`, `import test_aa4_launcher_purity`,
  `from test_aa4_launcher_purity import import_closure` (seam_isolation:28-31). Package modules come in as
  `from hayes_verify import demo1a_git_reader as reader`.
- **Typing**: `from typing import Final`; module constants are `NAME: Final[T] = ...`.
- **Line length 100**, no tabs, no wide characters, no long unsplittable string literal (the E501 carve-out
  is a pinned set, so a new over-length token goes red only in the full suite). Split long strings.
- **Planted text built from fragments** so the file never spells the thing it forbids contiguously
  (seam_isolation:53, 87-95): `IMP = "im" + "port "`, `MARKER = "TEST_ONLY_" + "SEAM"`.
- **`monkeypatch` is a function parameter only.** Never `with ... as monkeypatch:` (v4.1 consumption sweep).
  Note `monkeypatch.undo()` mid-test is the house idiom (ruling_record:321).
- **No string constant containing `AUDIT.md` or `CONSUMPTION.json`.** Spell the audit file as
  `"MILESTONE-" + "AUDIT" + ".md"` (RESEARCH Q13).
- **Names to avoid** (hygiene globs): `run_request`, `fixture_run`, `demo2_`, `aa4_`; a tests-side helper
  must not start with `demo3_` (it would enlarge the very set D39-01 enforces).
- **Shards**: add each new file to a sorted `files` list in shard 1 or 3, never shard 2 (headroom 39).
- **Load-bearing leg**: in-memory only, named `test_<rule>_is_load_bearing` or
  `..._is_load_bearing` (ruling_record:312). No on-disk disarm; a moved module is not a RED.

## Pattern Assignments

### `tests/test_demo3_debt_seam_and_schema.py` (test, transform) - D39-01

**Analog:** `tests/test_demo3_seam_isolation.py`

**Imports pattern** (lines 21-34): as in the conventions block; reuse `import_closure` from
`test_aa4_launcher_purity` rather than a new walker. The file itself asserts the reuse at line 124-125:
```python
def test_the_sweep_uses_the_launcher_analyser() -> None:
    assert import_closure is test_aa4_launcher_purity.import_closure
```

**The set under repair** (lines 40-48, 140):
```python
TEST_ONLY_TOPS: Final[frozenset[str]] = frozenset(
    {"demo3_applicability_seam", "demo3_synthetic_criteria", "demo3_fixture_content",
     "demo3_degraded_matrix", "tests"}
)
SEAM_MODULE_NAMES: Final[frozenset[str]] = TEST_ONLY_TOPS - {TESTS_WORD}
```

**Core pattern** (lines 58-74, 77-78): `seam_reach_problems(sources, forbidden=None)` reads `TEST_ONLY_TOPS` at call
time; `demo3_modules()` globs `SRC.glob("demo3_*.py")`. The new test globs `TESTS_DIR.glob("demo3_*.py")`
(28 stems at research time), asserts a floor (`len(stems) >= 28`, vacuity guard modelled on line 128-137), and
asserts `stems <= TEST_ONLY_TOPS | {"tests"}`.

**Negative control** (lines 112-121): parametrized planted-source walk through `_plant(tmp_path, text, name)`
(81-84) and `seam_reach_problems(planted, forbidden)`. Copy: plant a stem that is not in a given set and
assert it is reported; plant one that is, assert it is not; call the new check with a set missing one stem
and assert it names that stem.

**Must change**: the new file imports `seam_isolation` (`import test_demo3_seam_isolation as seam`) rather than
re-declaring the set. The RED-first state is "24 of 28 stems missing"; the fix is either an additive edit of
that frozenset literal (an edit to an existing test file, surface it to the planner) or a derived set in the
new file (RESEARCH Q4). Run `tests/test_demo3_fixture_run_launcher.py` once before widening (lines 284-286
read `TEST_ONLY_TOPS`, RESEARCH A3).

---

### `tests/test_demo3_debt_seam_and_schema.py` (test, request-response) - D39-02

**Analog:** `tests/test_demo3_fixture_run_end_to_end.py:150-175` (spy on the entry) and
`tests/test_demo3_fixture_content.py:63-67` (schema check, `_schema_errors`, `SCHEMA_PATH` at :29).

**Spy pattern** (end_to_end:150-170, abridged):
```python
def test_the_entry_runs_all_21_controls_into_a_valid_package(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, real_records: dict
) -> None:
    real_acquire = acquisition.acquire_six_class_evidence
    def acquire_spy(*args, **kwargs):
        calls["acquire"] += 1
        return real_acquire(*args, **kwargs)
    monkeypatch.setattr(acquisition, "acquire_six_class_evidence", acquire_spy)
```
Copy: take `monkeypatch` as a parameter and capture the spy's return value into a dict; do not edit `src`.
Call `entry.build_document(fixture_directory=corpus.CLEAN_DIRECTORY, applicability_records=seam_records,
repository_root=REPO_ROOT)` with records from `demo3_fixture_run_driver.seam_records()` (:44) so `../ems` is
not needed (RESEARCH Q5). This test file imports `demo3_fixture_run_*` helpers by name, which is allowed; the
glob concern is on the new file's own name only.

**Schema pattern**: `Draft202012Validator(schema).iter_errors(...)` after a JSON round trip, because acquisition
output holds tuples (RESEARCH Q5, fixture_content:63-67). Schema file `docs/demo3/ACQUISITION_OUTPUT.schema.json`.

**Negative control**: `demo3_schema_checks.inject_at` (`tests/demo3_schema_checks.py:81-87`):
```python
def inject_at(document: dict, path: tuple[object, ...], key: str, value: object) -> dict:
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated
```
Copy: inject an undeclared key at the root and at a class entry; assert `iter_errors` reports it; assert the
unmodified output yields none. Do it for both `CLEAN_DIRECTORY` and `MISMATCH_DIRECTORY`.

---

### `tests/test_demo3_debt_closure_allowlist.py` (test, transform) - D39-06

**Analog:** `tests/test_aa4_launcher_purity.py`

**Allowlist + closure pattern** (lines 50, 104-151):
```python
ALLOWED_IMPORTS = frozenset({"__future__", "typing"})
def import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]: ...
def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    problems: list[str] = []
    if not tops <= ALLOWED_IMPORTS:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED_IMPORTS)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    assert not problems, f"{module_name}: " + "; ".join(problems)
```
The driving test is `test_launcher_import_closure_is_allowlisted()` at line 233
(`assert_pure(LAUNCHER, "hayes_verify.aa4_github_app_launcher")`).

**What to change (important)**: `import_closure` follows only `hayes_verify.*` (line 133), and its `tops` are
collected from every `ast.walk` including function-local imports. The Phase 38 builders are tests-side
(`tests/demo3_run_request_*.py`) and import siblings by bare name, so `import_closure` alone does not enter
them. Also the allowlist cannot be `{__future__, typing}`: the closure legitimately reaches `subprocess`,
`os`, `yaml`, `jsonschema`, `referencing` and others (RESEARCH Q4). Use an explicit frozenset of exact tops,
one per Phase 38 module or one for the closure.

**Tests-side walker to copy** - `tests/demo3_run_request_imports.py:25-57`:
```python
def _targets(tree: ast.AST) -> list[tuple[str, int]]:  # every dotted target, with relative level
    ...
def _resolve(dotted: str, level: int, here: Path, repository_root: Path) -> Path | None:
    parts = dotted.split(".")
    if level > 0:
        return here.parent / (parts[0] + ".py") if parts[0] else None
    if parts[0] == "hayes_verify":
        if len(parts) < 2:
            return None
        return repository_root / "src" / "hayes_verify" / (parts[1] + ".py")
    return repository_root / "tests" / (parts[0] + ".py")
```
This is the denylist predicate (NETWORK_HEADS at :13-27) being replaced; keep it as depth, write the allowlist
beside it. Do not import it if that would make the new test depend on the thing being superseded; copy the
`_targets`/`_resolve` shape.

**Negative control** (copy the planting style from seam_isolation:81-103 and the fixtures idiom in
launcher_purity:155-173): `_plant` writes a temp `.py`; plant `import urllib3`, `import ctypes`, a non-root
sibling with `__import__("socket")`, and a package `__init__` importing a forbidden top; each must be
reported. Build planted source from fragments. The five gaps are listed at `38-REVIEW.md:111` (CR38-W3).

---

### `tests/test_demo3_debt_closure_allowlist.py` (test, file-I/O) - D39-07 replace-ref guard

**Analog (partial):** `tests/test_stream_mutation_proof.py:131-150` and `:221-246`. There is no existing test
that plants `git replace`; the scratch-repo scaffolding is the analog and the replace step is new.

**Scratch git helper** (131-146):
```python
def _scratch_git(*args: str, repository_root: Path) -> subprocess.CompletedProcess:
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    return subprocess.run(
        ["git", "-C", str(repository_root), *config_args, *args],
        capture_output=True, check=False, env=_git_env(), timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
```
**Scratch repo** (221-246): `root = tmp_path / "..."`; `git init -q`; `git config user.email <assembled from
fragments>`; `git config user.name`; `git add -A`; `git commit -q -m`; assert each `returncode == 0`.
Copy: build under `tmp_path` only (T-1-11), assemble the author email from fragments (credential sweep), assert
each step's return code.

**New and not found in the tree (INFERRED)**: `git replace <orig> <other>` inside the scratch repo, then show
`reader.read_blob_bytes(orig)` returns the substituted bytes, and that a digest comparison refuses them.
RESEARCH Q6: the reader's `_git_env()` allowlist (`demo1a_git_reader.py:109-127,251-262`) has no
`GIT_NO_REPLACE_OBJECTS`, so only the "binds its blob digest" branch is testable; do not assert a no-replace
environment exists. The reader import is `from hayes_verify import demo1a_git_reader as reader`; the reader
is never edited.

**Caller table**: build `module -> binding check name` from the callers RESEARCH Q6 lists
(`src/hayes_verify/fixture_package_launcher.py:94-102` `_authority_bytes_bound`, which compares
`_git_blob_id(data) == BOUND_AUTHORITY_BLOB`; and tests-side `demo3_criteria_builder`, `demo3_field_measurement`,
`demo3_ruling_builder`, `demo3_run_request_ruling_builder`). Verify per module at plan time that bytes are
hashed before use (RESEARCH A2, INFERRED).

---

### `tests/test_demo3_debt_closure_allowlist.py` (test, transform) - D39-08 loopback and T-37-90

No code analog for "host stays loopback": write a small `ast` check over the two named files'
`host` defaults and literals (`test_demo3_fixture_run_seal.py:898,906,919,939,1036`;
`test_demo3_fixture_run_launcher.py:671`) with a planted `host="10.0.0.5"` source string as the control.
For T-37-90, compare blob ids of the four sweep files at the literal 40-char baseline
`0f6c249522905d32693e13e3340a49b24de2f599` (taken as `0f6c249522~1`; verify at plan time, RESEARCH says a
literal sha beats `~1`) to HEAD through `reader.blob_at_commit`/`read_blob_bytes`, with a one-byte-change
control. The superseded test it must outdo is `tests/test_demo3_fixture_run_file_hygiene.py:315`.

---

### `tests/test_demo3_debt_records.py` (test, batch) - D39-19, D39-25, D39-22, D39-15, D39-04

**Analog 1 (record resolver): `tests/test_governance_coverage_phase_fourteen_debt_closure.py`**

Module docstring is long and states "what this gate proves / does not prove" - copy that honesty. Constants
(lines ~66-100):
```python
REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PHASE_FOURTEEN_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "14-v1-0-debt-triage"
CLOSURE_PATH: Final[Path] = PHASE_FOURTEEN_DIR / "14-DEBT-CLOSURE.md"
_ROW_LINE_PATTERN = re.compile(r"^\| V1-\d\d \|.*\|\s*$")
_ROW_CANDIDATE_PATTERN = re.compile(r"^\|\s*V1-[\w-]+\s*\|")        # mistyped ids diagnosed, not dropped
_UNESCAPED_PIPE_PATTERN = re.compile(r"(?<!\\)\|")
_CITATION_PATTERN = re.compile(r"tests/[\w./-]+\.py::test_[A-Za-z0-9_]+")
```
Helpers to copy by behaviour (the file says "declared fresh, never imported"): `_closure_document_text`
(raises `AssertionError` naming the path if absent), `_split_row` (split on unescaped `|`), `_fenced_line_mask`
(a row-shaped line in a code fence is never a row), `_resolve_citation` (open the named test file, `ast.parse`,
require a module-level `FunctionDef` of that name). Change: ids `TD33-01`..`TDMS-04` instead of `V1-NN`;
dispositions `closed / ruled / NOT YET RULED` instead of `already-closed-deliberately / discharged / accept /
requires-developer-disposition` (`_ALLOWED_DISPOSITIONS` at ~line 66); the id list is derived from the committed
audit YAML, not retyped (RESEARCH pitfall 7); assert count 43 and order, refuse a duplicate. Keep the
"a malformed row raises rather than being dropped" rule (CR-03).

**Analog 2 (record row format): `14-DEBT-CLOSURE.md`** rows 42-44:
```
| V1-01 | Boundary 5 | accept | Developer's verbatim ruling (`14-02-SUMMARY.md` ...): "V1-01: accept". ...
| V1-02 | W1 | discharged | `tests/test_aa4_run_orchestration.py::test_every_sealed_record_passed_through_the_single_validation_site` (plan `14-06` Task 1).
```
Pipe-delimited `| id | item | disposition | evidence |`. Closed rows carry a `tests/<file>.py::<test>`
citation, ruled rows carry source file + commit + the quoted answer.

**Analog 3 (census header + fixed ids + supersede-not-edit): `14-DEBT-TRIAGE.md:1-30`**:
> "Stable row IDs `V1-01`..`V1-19` are assigned below in the audit's own YAML order ... so the census can be
> counted programmatically" and "**It supersedes that block; it does not edit it.**"

Copy: a "Row-ID map (fixed, so a later reader can check nothing was dropped or reordered)" section, and a
statement per superseded shipped record. A new row-label vocabulary needs a short note on why, as D14-01 did.
No test counts `14-DEBT-TRIAGE.md` directly; the closure-record test is the counter.

**Analog 4 (cited commit and quoted bytes): `tests/test_demo3_run_request_ruling_record.py`**
- Constants (34-38): full-sha `RULING_COMMIT_R`, `PACKET_COMMIT_K`.
- Blob at commit, not working tree (61-62): `rb.blob_bytes_at(commit, path).decode("utf-8")`; the builder's
  `blob_bytes_at(commit, relative_path, repository_root=root)` is the helper to reuse.
- Ancestry (77): `reader.is_ancestor(RULING_COMMIT_R, _head(), repository_root=root)`. Use this, not
  `git merge-base` (denied).
- Planted refusal style (88-93, 108-111): deep-copy the record, alter one field, assert `binding_problems != []`.
Copy: for every cited `(file, commit, quote)` assert `is_ancestor`, assert `quote in blob_at_commit.decode()`,
and add a planted altered quote and a planted non-ancestor commit that are each refused. A row whose verbatim
cannot be located must say "not found" and cannot be `ruled` (RESEARCH Q10).

**D39-15 untracked-set pin**: copy `_git_ls_files` from `tests/test_lint_line_length_regression.py:103-130`
(argv list, `cwd=str(REPO_ROOT)`, `capture_output=True`, `check=True`, `timeout=30`, env with every `GIT_*`
variable dropped, decode bytes explicitly). Compute manifest files minus tracked files; pin the 13 Wave 2D names
(RESEARCH Q9); planted control = a manifest copy with one tracked file renamed. Failure message: "update the
pin deliberately".

**D39-04 section digest**: pattern is `draft.claude_prefix_problems` (`tests/demo3_run_request_draft.py:248`,
INFERRED from RESEARCH, not re-read) widened to a section slice; the draft code is in RESEARCH "Code Examples".
Em dash caveat: CLAUDE.md heading uses U+2014, the request spells `--`; normalise before comparing.
Pin from the blob at `de26f2aedd`, not a literal typed by hand.

**D39-22 shipped records unchanged**: `git diff --quiet <full BASE sha> HEAD -- <pathspec>` as a named command in
the plan; for `tests/suite_shards.json` compare the parsed figures to the blob at BASE (the plain diff fails
once `files` lists change).

---

### `tests/test_demo3_debt_suite_measurement.py` (test, batch) - D39-14

**Analog:** `tests/test_suite_shard_partition.py`

Constants (lines 20-30):
```python
ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "tests" / "suite_shards.json"
TOOLS_PATH = ROOT / "scripts" / "suite_shard_tools.py"
TOOLS = runpy.run_path(str(TOOLS_PATH))
CEILING_SECONDS = 3600
```
`TOOLS = runpy.run_path(...)` is how tests reach `suite_shard_tools` (`parse_run_output`, `summarize`) without
importing it. Pure-function problems list style (`partition_problems(manifest, disk_files)`, lines 118-135;
`ceiling_problems` :141) returns a list of strings; the test asserts `== []` and a planted manifest copy
asserts non-empty. Copy: `measurement_problems(record)` returns a list; assert every shard seconds `< 7200`;
report (print or `pytest` warning, never fail) shards `> 3600`; planted control with a 7300 s shard.
Change: it reads the new sibling record, not the manifest; the existing 3600 ceiling test is untouched.
Ancestry: the record binds the run commit, so assert `reader.is_ancestor(run_commit, head)`, not equality.
**Creation order**: this file, the record and its manifest `files` row land in one commit after the close run.

---

### `tests/demo3_run_request_ruling_builder.py:623-625` (tests-side builder, transform) - D39-05

**Analog:** `tests/test_demo1a_phase27_governance.py:543-575`, `_crlf_pin_control_problems`.

**Current code to change** (builder 623-625):
```python
    on_disk = root / g.CHECKPOINT_RELATIVE_PATH
    if not on_disk.is_file() or on_disk.read_bytes() != at_ruling:
        problems.append("the checkpoint file on disk differs from the blob at the ruling commit")
```
**Analog excerpt** (governance 556-575): synthesize CRLF from the LF blob, never from the working tree:
```python
    lf_bytes = _git_bytes(["cat-file", "blob", f"{V3_0_TAG_COMMIT}:{path}"])
    if b"\r" in lf_bytes:
        problems.append(f"{path}: the v3.0 blob already carries CR"); return problems
    crlf_bytes = lf_bytes.replace(b"\n", b"\r\n")
    if b"\r" not in crlf_bytes:
        problems.append(f"vacuous: {path}"); return problems
    ...
    changed_bytes = b" " + crlf_bytes
```
**What to copy**: extract a pure `_on_disk_equals_blob(on_disk_bytes, blob_bytes)` that maps `\r\n` to `\n`
in the on-disk bytes only (valid because the blob has 0 CR, MEASURED in RESEARCH Q3); test it with
CRLF-of-blob accepted, one-byte change refused under LF and CRLF, and the real file accepted. Include the
"requires `b'\r'` in the synthesized bytes" vacuity guard. RED-first: the new test fails against the current
inline comparison.
**What to change / watch**: edit constraints are tight. The builder is in `PHASE_38_FILES`; its LF-only, no-tab,
<= 100 column shape is checked by `_one_file_shape_holds` (`test_demo3_run_request_hygiene.py:133-140`).
`docs/demo3/RUN_REQUEST_RULING_RECORD.json` must still hash to `38074b89...49bf0`. The finding behind
CR38R3-W1 also covers `gate._skeleton_header` (`demo3_run_request_gate.py:978-980`); existing assertions at
`test_demo3_run_request_ruling_record.py:85,91,100` also read the working-tree checkpoint and cannot be
changed without a developer stop (RESEARCH Q3, open question 2). Where to put the new test: in a Phase 39 file
(not a `*run_request*` name), importing the builder as `import demo3_run_request_ruling_builder as rb`.

---

### `tests/test_demo3_debt_*` D39-03 (no new file)

**Analog = the closing evidence itself**: `tests/test_demo3_run_request_ruling_record.py:283-327`, the
`test_each_history_limb_of_the_binding_check_is_load_bearing` test (3 parametrized nodes) and
`_history_without`, which exec-edits `_history_problems` source in memory:
```python
def _history_without(monkeypatch, condition: str, replacement: str) -> None:
    source = inspect.getsource(rb._history_problems)
    assert source.count(condition) == 1
    namespace = dict(vars(rb))
    exec(source.replace(condition, replacement), namespace)  # noqa: S102
    monkeypatch.setattr(rb, "_history_problems", namespace["_history_problems"])
```
This is the house load-bearing leg. If the planner adds the four residual limbs (`:590`, `:597`, `:647`, `:649`),
copy this shape and the `LIMBS` tuple (`(message, plant, condition, replacement)`, 294-308). The plants are
`monkeypatch.setattr(reader, "<fn>", stub)` wrappers around the real function (259-280). The disposition row
TD38-05 names this test and `tests/test_demo3_run_request_ruling_builder.py::test_the_changed_path_comparison_is_load_bearing`.

---

### `39-DISPOSITION.md` and `39-CHECKPOINT-DEBT-ACCEPTANCE.md` (records)

**Disposition**: format of `14-DEBT-CLOSURE.md` (pipe table, fixed ids) plus the header habit of
`14-DEBT-TRIAGE.md`. Id scheme `TD{phase}-{nn}` and `TDMS-nn` in the audit's YAML order (RESEARCH Q1).
**Checkpoint record**: per-item block shape in `38-CHECKPOINT-RUN-REQUEST-GATE.md` (read only; never edit or
re-rule it):
```
## CARRIED_RESHARD -- The 3600 s re-sharding threshold
**Presented in:** ...
**Question as asked:** CARRIED_RESHARD (D38-14): ...
**Options offered, in order:** `Let stand`; `Not ruling now`
### Developer Ruling
**Option selected (verbatim):** "Let stand"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.
```
Its preamble paragraphs are the model for the house wording: "Written by an agent; every unasked or unruled field
is unruled on purpose", "Only the orchestrator writes a ruling field, and only verbatim", "Committed alone,
before any tracking write", "A partial ruling closes only what it covers", "Never auto-approvable". Phase 39
changes: no 11-item grammar, no JSON record, no K/R binding test (D39-17); one question per group naming every
id (D39-18); options `Accept`, `Not ruling now`, Other, with no recommendation label. A skeleton with `NOT YET
ASKED` fields is committed first, then the ruled file committed alone. The only test is structural
(`test_the_checkpoint_record_states_its_own_status`): it cannot be satisfied by agent text.

---

### Checkpoint task in the 39 plan

**Analog:** `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-10-PLAN.md:181-215`.
```xml
<task type="checkpoint:human-verify" gate="blocking">
  <name>Task 2: BLOCKING HUMAN CHECKPOINT - ...</name>
  <files>...-CHECKPOINT-....md (written by the orchestrator only)</files>
  <read_first> ... CLAUDE.md, sections "Human checkpoints", "Never re-open a genuinely-performed checkpoint" ...
  <action> ... **An executor does nothing here but return `## CHECKPOINT REACHED`** ... No agent authors,
    pre-fills, infers, answers or relays any ruling; the checkpoint is never auto-approved ...
  <verify><automated>./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/...</automated></verify>
  <acceptance_criteria> ... `git show --name-status --format= HEAD` lists exactly `M	<the record>`; one parent ...
```
The plan is `autonomous: false`. Threat row for it (38-10-PLAN:355, T-38-100) names the task and the verify
command that proves all items unruled and unasked immediately before the gate. Copy this wording; change the
file name, the item list, and the verify to Phase 39's structural test. Do not read the performed record as
anything but a model.

---

### Phase 39 `<threat_model>` superseding rows

**Analog:** `22-12-PLAN.md:586-589` and `27-21-PLAN.md` T-27-148..153.
```
| T-27-148 | Tampering | <what> ... This row supersedes W-3 of `27-SECURITY.md` as it bears on T-27-88 and
T-27-117; `27-SECURITY.md` itself is not edited, and a later audit re-reads it | medium | mitigate |
`tests/test_demo1a_phase27_governance.py::test_the_pinned_clean_filter_is_load_bearing_for_the_demo0_tree`
via `_crlf_pin_control_problems` (Task 2 replaces line 383), ..., and `::test_the_false_pinned_...`
(created in Task 1) ... |
```
Columns: `Threat ID | Category | Component | Severity | Disposition | Mitigation Plan`. Each Mitigation cell
names `file::test_name` and, if new, "created in Task N". Each superseding row says "This row supersedes ...
cell (NN-PLAN.md), which is not edited". For Phase 39: seven rows superseding T-38-10, T-38-19, T-38-27,
T-38-43, T-38-66, T-38-89, T-38-94 (name the new allowlist test); rows for the loopback flag and T-37-90 (name
the new loopback and sweep-file tests); a row for the checkpoint (T-38-100 shape). Include a plan-end audit
command on the model of `22-12-PLAN.md:555`: parse the **last** `<threat_model>` block
(`.rsplit("<threat_model>", 1)[1]`), regex `::(test_[a-z0-9_]+)`, parse each named test file with `ast`, assert
the row count (13 there) and that missing names are `[]`. Do not use a first-match parse.

---

### `tests/suite_shards.json` (config) - adding files

Shape (read): `{"manifest_version": 1, "measured": true, "unsharded_collected": 4995, "shards": [{"name":
"shard-1", "files": ["tests/test_aa4_...py", ...], "collected": ..., "seconds": ...}, ...]}`. Phase 38 added
`tests/test_demo3_run_request*.py` rows in commits `c275b8ac85`, `d340c3ba13`, `92723e957c`; they sit in
alphabetically sorted order (lines 144-151 show `test_demo3_run_request*.py` consecutive). Copy: insert each
new path in its shard's sorted position. Change: shard 1 or 3 only; do not touch `unsharded_collected`,
`collected` or `seconds`. Partition test requirements: `files == sorted(files)`, unique, every on-disk
`tests/test_*.py` listed once (`partition_problems`, `test_suite_shard_partition.py:118-135`). A test file
that is untracked still counts as "on disk", so add the row in the same commit as the file.

## Shared Patterns

### Reading a committed record at a commit (never the working tree)
**Source:** `tests/test_demo3_run_request_ruling_record.py:61-66`
```python
def _text_at(commit: str) -> str:
    return rb.blob_bytes_at(commit, g.CHECKPOINT_RELATIVE_PATH).decode("utf-8")
def _parent_of_r() -> str:
    return reader.read_commit(RULING_COMMIT_R, repository_root=g.REPO_ROOT)["parents"][0]
```
**Apply to:** all record, ruling-citation, section-digest and sweep-file tests.

### Ancestry without `git merge-base`
**Source:** `reader.is_ancestor(a, b, repository_root=root)` (ruling_record:77). Command form:
`git rev-list HEAD | grep -cx <full sha>`. **Apply to:** every cited-commit check.

### Closed-schema negative control
**Source:** `tests/demo3_schema_checks.py:81-87` (`inject_at`), plus `open_object_problems`,
`schema_object_nodes`. **Apply to:** D39-02, any JSON record chosen for the disposition or measurement.

### Planted control built in `tmp_path` outside the repo
**Source:** seam_isolation:81-84 `_plant`; stream_mutation_proof:221-246 `_scratch_repository`.
**Apply to:** D39-01, D39-06, D39-07, D39-08, D39-15. Never write under `evidence/` or edit `.gitignore`.

### In-memory load-bearing leg
**Source:** ruling_record:283-327. Plant, assert message, `monkeypatch.undo()`, assert clean, plant again,
exec the function source with one limb removed, assert the message is gone. **Apply to:** every new rule.

### Hardened `git` read inside a test
**Source:** `tests/test_lint_line_length_regression.py:103-130`: argv list, `cwd=str(REPO_ROOT)`,
`capture_output=True`, `check=True`, `timeout=30`, `GIT_*` env vars dropped. **Apply to:** D39-15.

### Threat-row discipline (CLAUDE.md)
**Source:** 22-12-PLAN rows and 27-21-PLAN T-27-148..153. Each `mitigate` row names a test or command; a human
checkpoint is a mitigation only when performed. **Apply to:** every Phase 39 plan.

## No Analog Found

| File | Role | Data Flow | Reason |
|------|------|-----------|--------|
| `git replace` planted ref (D39-07 control) | test | file-I/O | no test in the tree plants a replace ref; only the scratch-repo scaffolding exists. The reader has no no-replace environment, so only the digest-binding branch is testable (RESEARCH Q6) |
| `39-HANDOFF-CR38R3-W3.md` | record | n/a | no hand-off file of this kind exists; model the prose on `14-DEBT-TRIAGE.md` "supersede, never edit" and name the "draft authorizes nothing" test and the next milestone's step. The test itself was not read in this session (INFERRED location: a Phase 38 draft/hygiene test) |
| "host stays loopback" check | test | transform | no existing assertion; the superseded tests are listed in 37-SECURITY (`:252-261`) |
| Sibling measurement record | record | batch | no sibling record exists; shape it from `suite_shard_tools.py summarize` output (`{"counts":..., "seconds":...}`) per RESEARCH Q9 |

## Metadata

**Analog search scope:** `tests/`, `.planning/phases/14-*`, `22-*`, `27-*`, `38-*`, `scripts/`, `src/hayes_verify/` (via RESEARCH).
**Files read directly this session:** 39-CONTEXT, 39-RESEARCH, test_aa4_launcher_purity (1-175),
test_demo3_seam_isolation (1-150), test_demo3_run_request_ruling_record (1-120, 255-355),
demo3_run_request_ruling_builder (560-670), test_demo1a_phase27_governance (543-600), 27-21-PLAN excerpts,
22-12-PLAN excerpts, 14-DEBT-TRIAGE (1-60), 14-DEBT-CLOSURE rows, test_governance_coverage_phase_fourteen_debt_closure (1-140),
38-10-PLAN (181-215), 38-CHECKPOINT-RUN-REQUEST-GATE (1-40, 99-115), test_stream_mutation_proof (125-250),
test_demo3_fixture_run_end_to_end (150-175), demo3_schema_checks (`inject_at`), test_lint_line_length_regression (git helper),
test_suite_shard_partition (20-135), demo3_run_request_imports (1-60), suite_shards.json head.
**Not read (INFERRED from RESEARCH):** `tests/demo3_run_request_draft.py:248`, `fixture_package_launcher.py:94-102`,
the per-module digest binding of tests-side callers, the "draft authorizes nothing" test.
**Pattern extraction date:** 2026-10-12
