---
phase: 24-target-resolution-fixture-acquisition
reviewed: 2026-09-21T00:00:00Z
depth: deep
reviewer: gsd-code-reviewer (adversarial)
diff_base: d73c3c0a85
head: 965403f78a
files_reviewed: 16
files_reviewed_list:
  - src/hayes_verify/demo1a_target_resolution.py
  - src/hayes_verify/demo1a_platform_evidence_provider.py
  - src/hayes_verify/demo1a_repository_evidence_provider.py
  - src/hayes_verify/demo1a_evidence_acquisition.py
  - src/hayes_verify/demo1a_profile_ancestry.py
  - src/hayes_verify/demo1a_readonly_proof.py
  - tests/test_demo1a_target_resolution.py
  - tests/test_demo1a_target_allowlist_pins.py
  - tests/test_demo1a_platform_evidence_provider.py
  - tests/test_demo1a_repository_evidence_provider.py
  - tests/test_demo1a_evidence_acquisition.py
  - tests/test_demo1a_phase24_governance.py
  - tests/test_demo1a_phase_governance.py
  - tests/test_demo1a_profile_ancestry.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_demo1a_readonly_proof.py
findings:
  critical: 3
  warning: 8
  info: 8
  total: 19
status: issues_found
---

# Phase 24: Code Review Report

**Reviewed:** 2026-09-21
**Depth:** deep (cross-file, with executable probes)
**Scope:** the 16 files named in the dispatch, and nothing else. No commit-message grep, no git-diff
fallback, no derived surface.
**Status:** issues_found

## Summary

The phase's per-module work is unusually strong. Every refusal code in both chains is individually
driven and individually legged; the two providers' capability boundaries are each covered by two or
three controls that honestly name the channel they cover and the channel they do not; the purity
analyser is imported rather than re-implemented and there is a test that says so. I could not find
a single threat-register row in 115 rows across eight plans that names an enforcing check which does
not exist (§ What I checked and found clean).

**Every Critical finding is at the composition boundary, not inside a module.** Plan 24-06 built a
repository seam that reports an acquisition gap through `missing_paths` and wrote
`test_a_declared_path_absent_at_the_contracted_commit_is_reported_not_dropped` to prove "never
dropped". Plan 24-07's orchestrator then declares `missing_paths` in its own `Protocol` contract and
never reads it, and returns a dict with no `missing_paths` key. The property the phase proved at the
seam is lost one function call later, and nothing in the phase measures that. CR-01, CR-02 and CR-03
are all instances of the same shape: the orchestrator's guarantees were established against the
inputs its tests hand it, and are not total over the inputs its declared `Protocol`s permit.

All three Criticals were reproduced by running the shipped module, not inferred from reading it.

## Critical

### CR-01: the repository seam's acquisition-gap signal is discarded by the orchestrator

**File:** `src/hayes_verify/demo1a_evidence_acquisition.py:189` (declared),
`:486-491` (call), `:495-505` (state), `:521-533` (return)
**Also:** `src/hayes_verify/demo1a_repository_evidence_provider.py:40-45, 195-219`

`RepositoryEvidenceProvider`'s own contract block names three envelope members:

    records: sequence of evidence-record dicts
    missing_paths: sequence of str
    read_error: str | None

`missing_paths` is never read. It appears exactly once in the whole module — in that docstring.
`_repository_provider_answered` reads only `read_error` and `records`; the assembled `state` mapping
carries no `missing_paths` key; the returned dict has none either. Measured:

    result keys = ['acquired_classes', 'acquired_controls', 'checks', 'mode', 'module',
                   'primary_reason', 'reasons', 'records', 'schema_version', 'state',
                   'unacquired_controls']
    missing_paths surfaced? False

**Why it matters here.** `demo1a_repository_evidence_provider.py:40-45` states the rule this breaks
in its own words: *"A path in `acquisition_paths` that is not a key of the commit's own blob
inventory is appended to `missing_paths`; `read_error` stays `None`. Silently dropping such a path
is how an acquisition gap becomes an evaluation conclusion in a later phase."* The seam does not drop
it. The orchestrator does. A Phase 25 collector reading the acquisition report cannot tell fifteen
declared evidence paths read from fifteen declared evidence paths absent — the report is byte-for-byte
identical in the two cases except for the length of `records`, and CR-02 shows that length is not
checked either. This is the project's core value proposition inverted: a missing input produces a
`state` of `ACQUIRED`.

**Fix.** Carry the gap through, and make it governed rather than decorative:

```python
# in the assembled state
"repository_missing_paths": tuple(
    path for path in (repository_result.get("missing_paths") or ())
    if isinstance(path, str)
) if isinstance(repository_result, dict) else (),

# in the returned dict
"missing_paths": state["repository_missing_paths"],
```

and add an eighth chain position, `EVIDENCE_DECLARED_PATH_MISSING` /
`_every_declared_path_was_found`, with its own driver and its own load-bearing leg, so a gap is a
refusal and not a footnote. If a gap must instead be a non-refusing disclosure, that is a developer
ruling, not an orchestrator decision — record it as one, and still surface the key.

### CR-02: an acquisition that returned no evidence at all is reported `ACQUIRED`

**File:** `src/hayes_verify/demo1a_evidence_acquisition.py:316-357` (the three record predicates),
`:517-533` (the state assignment)

The three record-level predicates are `for` loops over `state["records"]`. Over an empty tuple all
three return `True` vacuously. No chain position asserts that any record came back at all:
`_repository_provider_answered` and `_platform_provider_answered` are satisfied by
`{"records": [], "read_error": None}`. Measured, with both seams answering cleanly and empty and the
repository seam reporting two missing declared paths:

    state            = ACQUIRED
    primary_reason   = None
    reasons          = ()
    acquired_classes = ()
    acquired_controls = ({'control_id': 'EMS-CTRL-001', ...,
                          'acquisition_attempted': True, 'evidence_record_ids': ()},)

So the report says, of a repository-evidence control, that acquisition **was** attempted and that
zero evidence records answer it — and calls the whole acquisition `ACQUIRED`. `acquired_classes` is
`()`, which is the only signal, and it is a bare measurement with no code and no check behind it.

**Why it matters here.** The three record predicates are the phase's own stated protection against a
record reaching a package unmarked or malformed. Over an empty set they protect nothing, and the
composed happy-path test knows this — `test_the_composed_acquisition_returns_every_fixture_marked_record`
asserts `expected_count > 0, "both seams returned nothing -- the proof would be vacuous"`. That
guard exists in the test and not in the module. Note also that this is *reachable through the
shipped code*, not only through a stub: a `RepositoryEvidenceSource` constructed against a commit
where every declared path is absent returns exactly this envelope with `read_error` of `None`.

**Fix.** Make non-emptiness a chain position rather than a test-local assertion:

```python
EVIDENCE_NOTHING_ACQUIRED: Final[str] = "EVIDENCE_NOTHING_ACQUIRED"

def _at_least_one_record_was_acquired(state: dict) -> bool:
    """An acquisition that returned no record at all is a governed stop, not an empty success."""
    return bool(state.get("records"))
```

placed after the two provider positions and before the record positions, with its own driver and
leg, exactly in the shape `_ACQUISITION_CODE_DRIVERS` and `_assert_check_is_load_bearing` already
establish.

### CR-03: a `TypeError` escapes the pure orchestrator on a malformed record identifier

**File:** `src/hayes_verify/demo1a_evidence_acquisition.py:348-357` (line 357 is the raise site)

```python
identifiers = [record.get("evidence_record_id") for record in state.get("records", ()) ...]
return len(identifiers) == len(set(identifiers))
```

`set()` over an unhashable identifier raises. Measured, with one platform record carrying
`"evidence_record_id": ["EV-0001"]`:

    File "...demo1a_evidence_acquisition.py", line 511, in acquire_repository_evidence
        answer = bool(namespace[predicate](state))
    File "...demo1a_evidence_acquisition.py", line 357, in _every_record_id_is_unique
        return len(identifiers) == len(set(identifiers))
    TypeError: unhashable type: 'list'

**Why it matters here.** Two claims in this file are false as written. The predicate block's own
header at `:234-238` says *"Every one is total: it is handed the same assembled `state` mapping and
returns a bool for any shape of input, so a later position can never raise because an earlier one
failed."* The entry point's docstring at `:468-469` says *"one dict return, and never a raise for a
governance-relevant condition."* `_call_seam` exists specifically to stop a provider exception
reaching the orchestrator — and it does, for exceptions *raised by the seam*. It does nothing about
the seam's *return value*, which the four `Protocol`s type only as `-> dict`. A malformed record
from a future live transport therefore crashes the pure module rather than producing a governed
stop, which is precisely the inversion this phase's design argument is built to prevent.

Note that all seven chain positions are evaluated on every call (the loop at `:510-514` does not
break at the first failure, so it can reach position 7 with garbage records already flagged by
positions 5 and 6). Ordering does not save this.

**Fix.** Make the predicate total, in the shape the block header already claims:

```python
def _every_record_id_is_unique(state: dict) -> bool:
    identifiers = [
        record.get("evidence_record_id")
        for record in state.get("records", ())
        if isinstance(record, dict)
    ]
    if not all(isinstance(identifier, str) for identifier in identifiers):
        return False          # a non-string identifier is not a unique one
    return len(identifiers) == len(set(identifiers))
```

and add a driver case for it. A matching sweep over the other six predicates for non-hashable and
non-comparable member types would close the class rather than the instance — `_every_record_is_well_formed`
at `:340-343` is safe only because the loop immediately above it has already proved
`content_sha256` a non-empty `str`, which is a coupling worth making explicit.

## Warnings

### WR-01: an out-of-scope evidence-source class passes the whole chain, and the report contradicts itself

**File:** `src/hayes_verify/demo1a_evidence_acquisition.py:316-357`, `:398-453`

No chain position checks that a returned record's `evidence_source_class` is a member of
`ACQUIRED_EVIDENCE_SOURCE_CLASSES`. Measured, with the platform seam returning one otherwise-valid
`fixture:`-marked record whose class is `EMS_SERVICE_EVIDENCE` and a profile carrying EMS-CTRL-030:

    state             = ACQUIRED
    acquired_classes  = ()
    records           = ['EMS_SERVICE_EVIDENCE']
    unacquired        = ({'control_id': 'EMS-CTRL-030',
                          'evidence_source_class': 'EMS_SERVICE_EVIDENCE',
                          'acquisition_attempted': False, ...},)

The same report says no acquisition was attempted for EMS-CTRL-030 **and** hands downstream a
record of exactly that control's class, attributed to nothing. `_classes_present_in` at `:442-453`
filters to the two in-scope classes, so the out-of-scope record is invisible in `acquired_classes`
while still present in `records`.

**Why it matters here.** `:25-35` states D24-06 as binding: *"The remaining four ... have **no
acquisition attempted** and **no refusal code of their own**"*, and
`test_the_four_other_class_controls_have_no_acquisition_attempted` asserts that against the real
profile. That test measures the *profile* side of the boundary. Nothing measures the *record* side,
so the binding holds by the providers' good behaviour rather than by the orchestrator's enforcement —
which is the same "the design makes it impossible" argument CLAUDE.md § Threat models rejects.

**Fix.** Extend `_every_record_is_well_formed` (or add position 5b) to require
`record["evidence_source_class"] in ACQUIRED_EVIDENCE_SOURCE_CLASSES`, and give it a driver and a
leg. That also makes `ACQUIRED_EVIDENCE_SOURCE_CLASSES` load-bearing rather than descriptive.

### WR-02: the no-fifth-allowlist scan cannot see the import form the codebase actually writes

**File:** `tests/test_demo1a_target_allowlist_pins.py:258-277` (the ImportFrom arm is `:274-276`),
claim at `:15-16` and `:294-297`, leg at `:342-349`

`_no_fifth_allowlist_problems` tests `module.rsplit(".", 1)[-1] in _FORBIDDEN_IMPORT_FROM_MODULES`,
where `module` is `node.module`. For `from hayes_verify import demo0_git_reader` the module is
`hayes_verify` and the reader name lives in `node.names`, which the function never inspects. The
`ast.Import` arm checks only `alias.name.split(".")[0]`, so `import hayes_verify.demo0_git_reader`
is missed too. Measured, by appending each form to the resolver's real source and re-running the
same function:

    from hayes_verify import demo0_git_reader          -> []
    import hayes_verify.demo0_git_reader               -> []
    from hayes_verify.demo0_git_reader import X        -> ['imports from ... an unsanctioned reader']
    from hayes_verify import aa4_git_object_provider   -> []

The first form is the idiom this repository uses everywhere — including at
`tests/test_demo1a_target_allowlist_pins.py:328` itself, where the *sibling* leg plants exactly
`from hayes_verify import demo0_git_reader`. So the file contains the counter-example to its own
scan, four lines apart from the scan, and the two never meet: that planted line is checked by
`assert_reach_only_sanctioned_subprocess_readers`, a different control.

**Why it matters here.** The module docstring (`:15-16`) and the test docstring (`:294-296`) both
assert that *no import of the three pinned legacy readers is reachable from the resolver's own
source* and attribute that to this AST scan. That arm has no leg (`test_the_no_allowlist_scan_fires_on_a_planted_allowlist`
plants only an `ALLOWED_GIT_VERBS` assignment) and cannot fire on the common case. 24-RED-OBSERVATIONS.md:604
already records that the named test passes even with `_no_fifth_allowlist_problems` neutralised to
`return []`; this finding is the other half of that observation — the arm is not merely unexercised,
it is partly incapable. The practical exposure is small, because
`test_the_target_resolver_reaches_subprocess_only_through_the_four_verb_reader` does catch the real
case; the defect is the claim, not the exposure.

**Fix.**

```python
elif isinstance(node, ast.ImportFrom):
    module = node.module or ""
    if module.split(".")[0] in _FORBIDDEN_IMPORT_MODULES:
        problems.append(f"imports from {module!r} directly")
    imported = {module.rsplit(".", 1)[-1]} | {alias.name for alias in node.names}
    for reader_name in sorted(imported & _FORBIDDEN_IMPORT_FROM_MODULES):
        problems.append(f"imports {reader_name!r}, an unsanctioned reader")
```

plus the matching `ast.Import` arm over `alias.name.split(".")[-1]`, and extend
`test_the_no_allowlist_scan_fires_on_a_planted_allowlist` (or add a sibling) to plant each of the
three import forms, assembling the module name from fragments as this file already does elsewhere.

### WR-03: the platform record's `source` is repository-relative although `fixture_dir` is a free parameter

**File:** `src/hayes_verify/demo1a_platform_evidence_provider.py:130`, with `:89-103` and `:124-130`

`_require_in_fixture_dir` takes `fixture_dir` as a parameter *specifically* so a caller may bind an
arbitrary directory — its own docstring at `:93-95` says so: *"the containing directory is a
**parameter**, resolved at call time, rather than a module-level constant — so a test can bind the
seam to a `tmp_path` directory without this guard contradicting it."* Two lines later,
`build_platform_evidence_record` computes

    source = FIXTURE_SOURCE_PREFIX + resolved.relative_to(REPOSITORY_ROOT).as_posix()

against the module constant `REPOSITORY_ROOT` (`:63`). Any `fixture_dir` outside the repository root
therefore raises `ValueError` from `relative_to`, which `__call__`'s broad `except` at `:184-185`
converts into `read_error`, which the orchestrator converts into
`EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE`. Measured against a directory under the system temp:

    read_error : ValueError: '...\\tmp0wjaqp2n\\platform\\platform_response_ems_ctrl_022.json'
                 is not in the subpath of 'C:\\temp\\standars\\hayes-verify'
    records    : 0
    builder raised: ValueError (same message)

**Why it matters here.** Three things. (1) The seam's documented capability and its actual capability
disagree. (2) The failure is a *misdiagnosis*: an out-of-tree fixture directory is reported as the
provider being unavailable, which is the code a caller would act on as a transport problem. (3) The
enforcing check for ACQUIRE-03's digest-recomputation control,
`test_the_declared_digest_field_is_never_read` (`tests/test_demo1a_platform_evidence_provider.py:166-192`),
binds `fixture_dir=tmp_path / "platform"` and asserts `result["read_error"] is None`. It passes only
because `pyproject.toml:28` sets `addopts = "--basetemp=.pytest-temp"`, putting `tmp_path` inside
the repository root. That coupling is nowhere stated in this provider or its test, and this
repository's own recorded history includes a phase taken to UNMET by a basetemp change.

**Fix.** Make `source` relative to the bound directory, with the repository-relative form as the
special case:

```python
try:
    relative = resolved.relative_to(REPOSITORY_ROOT).as_posix()
except ValueError:
    relative = resolved.relative_to(Path(fixture_dir).resolve()).as_posix()
source = FIXTURE_SOURCE_PREFIX + relative
```

and add a named test binding a fixture directory outside `REPOSITORY_ROOT` — using
`tempfile.TemporaryDirectory`, not `tmp_path`, so it is basetemp-independent — asserting
`read_error is None` and a `fixture:`-prefixed source.

### WR-04: `parse_reflog_line`'s docstring names three enforcing checks with no gate proving they exist

**File:** `src/hayes_verify/demo1a_readonly_proof.py:243-248`

The gap-closure fix added, to the parser's docstring, *"Enforced by, in
`tests/test_demo1a_readonly_proof.py`: `::test_a_message_less_ref_update_writes_a_tab_less_line`
... `::test_a_ref_update_with_a_reason_writes_the_tab`; and the refusal leg
`::test_a_malformed_reflog_line_is_refused`"*. All three exist today. Nothing checks that they
continue to. `test_every_layer_names_only_defined_enforcing_tests`
(`tests/test_demo1a_readonly_proof.py:854-873`) reads `layer["enforcing_tests"]` from the committed
record — i.e. `LAYER_ENFORCING_TESTS` — and the three new names are not layer tests and are not in
that dict.

**Why it matters here.** This is the exact shape CLAUDE.md § Threat models was written for, and the
same file already carries the remedy for it. Its own gate's docstring says *"A citation to a test
that does not exist reads exactly like a citation to one that does."* Three sibling modules in this
same phase (`demo1a_target_resolution`, both providers) carry a `CAPABILITY_CONTROL_GATES` tuple and
a `test_every_declared_capability_control_names_a_gate_that_exists`; the acquisition module carries
`test_the_module_docstring_names_both_enforcing_checks`. `demo1a_readonly_proof.parse_reflog_line`
got the prose and not the gate.

**Fix.** Either add the three names to a new module constant checked by the existing `ast` gate —

```python
PARSER_ENFORCING_TESTS: Final[tuple[str, ...]] = tuple(
    f"{_TEST_FILE}::{name}" for name in (
        "test_a_message_less_ref_update_writes_a_tab_less_line",
        "test_a_ref_update_with_a_reason_writes_the_tab",
        "test_a_malformed_reflog_line_is_refused",
    )
)
```

— and widen `test_every_layer_names_only_defined_enforcing_tests` to cover it; or add a
docstring-shaped gate in the acquisition module's style, asserting against `parse_reflog_line.__doc__`
rather than file text.

### WR-05: three divergent hand-written copies of the same git-hardening helper in one phase

**Files:** `tests/test_demo1a_target_allowlist_pins.py:104-116`,
`tests/test_demo1a_phase24_governance.py:334-347`,
`tests/test_demo1a_readonly_proof.py:97-109`

| Copy | Env allowlist source | `GIT_CONFIG_OVERRIDES` as `-c` | `GIT_OPTIONAL_LOCKS` | `LC_ALL=C` |
| --- | --- | --- | --- | --- |
| `test_demo1a_target_allowlist_pins._hardened_git_env` | local 4-name literal | no | forced | yes |
| `test_demo1a_phase24_governance._hardened_git_env` | `aa4_git_object_provider.ALLOWED_GIT_ENV_NAMES` | yes | forced | no |
| `test_demo1a_readonly_proof._allowlisted_git_env` | `demo1a_git_reader.ALLOWED_GIT_ENV_NAMES` | no | deliberately not forced | yes |

All three docstrings claim to mirror `demo1a_git_reader._git_env`. They do not mirror each other.
The first is the outlier: its `_GIT_ENV_ALLOWLIST` is a hand-typed `{"PATH", "SYSTEMROOT", "HOME",
"USERPROFILE"}`, four of the shipped allowlist's names, omitting `PATHEXT`, `COMSPEC`, `WINDIR`,
`TEMP`, `TMP` and the shipped constant's own case variants. It is also the only one that does not
pass `GIT_CONFIG_OVERRIDES`, so an injected `core.*` setting is bounded there by
`GIT_CONFIG_NOSYSTEM` alone.

**Why it matters here.** This phase states the rule for exactly this situation twice, in
`tests/test_demo1a_phase24_governance.py:27-31` and `:290-293`: *"A second regex written here would
drift from the shared one, and the drift would always be in the direction of passing."* Phase 24
then wrote a third env helper from a literal rather than from the shipped constant. This is not a
live vulnerability — every call site is a read-only verb against this repository with an explicit
`-C` — but the hand-typed allowlist is the drift, and it is already measurable.

**Fix.** Promote one helper to a shared test module (the `test_demo0_summary` /
`test_aa4_suite_credential_sweep` import-the-shared-entry precedent this phase follows everywhere
else), derive its allowlist from a shipped constant, and have all three import it, with an identity
assertion in the `test_the_purity_analyser_is_the_launcher_gates_analyser` style.

### WR-06: the byte-unchanged pin's leg cannot distinguish "difference found" from "git failed"

**File:** `tests/test_demo1a_target_allowlist_pins.py:211`, helper at `:119-147`

```python
assert _git_diff_quiet(parent, (target,)) != 0
```

`_git_diff_quiet` returns `completed.returncode` with `check=False`. `git diff --quiet` exits `1`
for a difference, but exits `128` for a bad revision, a missing object, or a repository it cannot
read — and `129` for a usage error. The leg treats all of these as "the control fired". If the
derivation of `parent` ever produced a revision git could not resolve, the leg would pass while
proving nothing, and `test_the_three_pinned_allowlists_are_byte_unchanged` (`:192`) would be
unlegged.

**Why it matters here.** The whole point of `PHASE_TWENTY_FOUR_PIN_REVISION` (`:26-32`) is that a
comparison which agrees with itself is not evidence. A leg that accepts an error exit as a positive
has the same defect one level up.

**Fix.** Assert the exact code, and reject the error range explicitly:

```python
returncode = _git_diff_quiet(parent, (target,))
assert returncode == 1, (
    f"expected exit 1 (difference detected), got {returncode} -- 128/129 mean git failed, "
    "which is not evidence that the control fires"
)
```

### WR-07: six of this phase's sixteen surface files are outside the ancestry walk's reach, and no phase record says so

**File:** `src/hayes_verify/demo1a_profile_ancestry.py:197-218` (the 13-path declared set),
`:248-277` (the predicate)

`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` holds the 13 paths Phase 24 *created*. Phase 24
also *edited* six paths that are pinned members of the Phase 20-23 union:
`src/hayes_verify/demo1a_profile_ancestry.py`, `src/hayes_verify/demo1a_readonly_proof.py`,
`tests/test_demo1a_profile_ancestry.py`, `tests/test_demo1a_profile_boundaries.py`,
`tests/test_demo1a_readonly_proof.py`, `tests/test_demo1a_phase_governance.py`.
`is_phase_twenty_four_to_twenty_seven_path` returns `False` for every one of them
(`:277`: `is_demo1a_artifact_path(path) and path not in pinned_paths`), so a commit whose only
Phase 24 content is an edit to one of them is invisible to
`test_no_phase_24_to_27_artifact_predates_the_profile_ruling`.

This is the Phase 21 walker's second stated limit — *"a pre-ruling edit to an already-pinned path"* —
inherited verbatim at `:31-32`. Until this phase it was hypothetical. Phase 24 is the first phase to
exercise it, and at scale: six of sixteen surface files, 37%.

**Why it matters here.** No live violation exists — the ruling commit `3c8e899f0c` predates every
Phase 24 commit, so the walk correctly returns `()`. The defect is that the ROADMAP criterion this
serves ("only a developer-approved profile can be consumed by Phase 24 onward") is now measurably
narrower in coverage than the phase's own records imply, and nothing in `24-08-SUMMARY.md` or the
module's own text records the transition from hypothetical to live.

**Fix.** Record the measurement in the module docstring beside the other stated limits, naming the
six paths and the fraction, and add a test that pins the intersection so it cannot grow silently:

```python
def test_the_pinned_paths_this_phase_edited_are_outside_the_walk_by_design() -> None:
    """The Phase 21 walker's second stated limit, made a measurement. Phase 24 edited six pinned
    paths; each is correctly excluded, and the count is pinned so a seventh is visible."""
    edited = frozenset({...})   # measured from the phase's own commit range
    assert edited <= ancestry.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS
    assert not any(ancestry.is_phase_twenty_four_to_twenty_seven_path(p) for p in edited)
    assert len(edited) == 6
```

### WR-08: a test mutates the real process environment with `clear()`/`update()` instead of `monkeypatch`

**File:** `tests/test_demo1a_phase24_governance.py:630-637`

```python
original = dict(os.environ)
os.environ["GIT_DIR"] = ...
os.environ["GIT_WORK_TREE"] = ...
try:
    env = _hardened_git_env()
finally:
    os.environ.clear()
    os.environ.update(original)
```

`os.environ.clear()` calls `unsetenv` for every variable in the process before restoring a snapshot
taken earlier. Any variable set between the snapshot and the clear is lost; on Windows the
restoration also re-imposes the snapshot's key casing. The `finally` covers the raise path, so the
window is small, but the file's own sibling at `tests/test_demo1a_readonly_proof.py:466-468` does
the same job with `monkeypatch.setenv`, which pytest unwinds per-test without touching anything it
did not set.

**Why it matters here.** The variable being planted is `GIT_DIR`, which is the exact mechanism
deferred item 3 records escaping a sandbox and reaching this repository's refs. Planting it into the
real process environment of a test session that elsewhere runs `git` subprocesses — including this
same file's `_git_check_ignore`, which passes `cwd=REPO_ROOT` — is the one variable least worth
handling by hand. The rebuild makes the planted value harmless *to this helper*; it does not make
the plant harmless to anything else running in that window.

**Fix.** Take `monkeypatch` as a fixture parameter and use `monkeypatch.setenv("GIT_DIR", ...)`,
matching `tests/test_demo1a_readonly_proof.py::test_the_throwaway_helper_rebuilds_its_environment`.

## Info

### IN-01: the two record-id ranges do not in fact avoid collision "by construction"

**File:** `src/hayes_verify/demo1a_repository_evidence_provider.py:87-90, 205`;
`src/hayes_verify/demo1a_platform_evidence_provider.py:71-74`

Both modules claim the 1-vs-1001 split *"keeps the two ranges from colliding by construction"*. The
repository seam allocates `EV-{start + len(records):04d}` with no upper bound, so 1000 or more
repository evidence paths collide into the platform range. Today's fifteen are far from it, and a
collision fails closed through `EVIDENCE_RECORD_ID_NOT_UNIQUE`. Reword to "by construction while the
repository seam emits fewer than 1000 records", or assert the bound where the ids are allocated.

### IN-02: the seams are called in an order that is not the chain's order, and nothing pins it

**File:** `src/hayes_verify/demo1a_evidence_acquisition.py:484-491`

The chain's first two positions are target, then profile. The calls are made profile, then target,
then repository, then platform. `test_the_seams_are_each_called_exactly_once` counts calls and does
not observe order. Harmless for fixture reads; for a future live transport the call order is the
observable one, and the docstring's ordering argument at `:106-112` reads as if it governs both.
Either pin the call order in that test or say in the docstring that the chain order is a diagnosis
order, not a call order.

### IN-03: an absent identity ref is diagnosed as a substituted repository

**File:** `src/hayes_verify/demo1a_target_resolution.py:228-232`

`_repository_identity_matches` returns `False` when `resolve_ref` returns `None`. A registration
whose `identity_refname` does not exist in the fixture repository therefore refuses with
`TARGET_REPOSITORY_SUBSTITUTED` — a stop, correctly, but under a code that asserts a substitution
nobody measured. D24-04's one-code-per-failure-mode principle, which the module invokes at `:46-52`
to justify coining `TARGET_REPOSITORY_NOT_REGISTERED`, applies equally here.

### IN-04: `RepositoryEvidenceSource` type-checks three of its five construction arguments

**File:** `src/hayes_verify/demo1a_repository_evidence_provider.py:155-183`

`repository_name` and `recorded_at_utc` are unchecked. `repository_name` is interpolated into the
record's `source` at `:124`, so a non-`str` is silently coerced into a `fixture:`-prefixed string;
`recorded_at_utc` goes into the record verbatim and would be caught downstream by
`_every_record_is_well_formed` only if it is not a non-empty string. Either check all five or say in
the error class's docstring (`:95-106`) which two are deliberately unchecked and why.

### IN-05: the third assertion in `_throwaway_git` cannot fire from the line above it

**File:** `tests/test_demo1a_readonly_proof.py:135-140`

`env = _allowlisted_git_env()` rebuilds from `ALLOWED_GIT_ENV_NAMES`, which contains none of
`GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_COMMON_DIR`; the very next statement asserts none
of them is in `env`. Given the rebuild, the assertion is unfalsifiable except by a change to the
shipped allowlist — which is a real, if remote, trigger, so this is defensible defence-in-depth. It
is recorded only because the docstring promotes it to *"Three assertions ... all are absolute"*,
which reads as three independent controls where there are two plus a tautology-with-a-tripwire. The
genuine control, `_allowlisted_git_env`, is properly legged by
`test_the_throwaway_helper_rebuilds_its_environment`.

### IN-06: `test_the_module_scope_figures_are_the_measured_set` carries stale figures in prose

**File:** `tests/test_demo1a_profile_boundaries.py:1023-1038`

The docstring ends *"Measured at plan-writing time: 46 modules excluding `__init__.py`, 11 in the
glob, 35 outside."* After this phase the tree reads 50 / 15 / 35. The docstring does explain, two
sentences earlier, that only the 35 is pinned and why — but a reader meeting the closing sentence
first will take 46 and 11 as current. Restate as "measured before Phase 24" or update both.

### IN-07: the acquisition module's docstring gate pins two of the four gates that docstring names

**File:** `tests/test_demo1a_evidence_acquisition.py:342-345`, gate at `:536-560`

`_NAMED_ENFORCING_CHECKS` holds two names. The module docstring also names
`test_every_acquisition_seam_call_signature_is_zero_argument` (`:23`) and
`test_the_four_other_class_controls_resolve_through_the_existing_authority_absent_fallback`
(`:33-34`). Both exist; neither is pinned by the gate that exists to stop a docstring naming a gate
that does not. Add them to the tuple.

### IN-08: `require_resolved_target` returns the caller's own mutable contract

**File:** `src/hayes_verify/demo1a_target_resolution.py:293-305`

`return contract` hands back the identical object, and
`test_a_registered_repository_at_the_contracted_sha_is_not_refused` asserts `result is contract`, so
the identity is intentional and pinned. Worth one sentence in the docstring saying the return is the
caller's object and not a defensive copy, since the mirrored
`demo1a_profile_approval_gate.require_approved_profile` sets the reader's expectation.

## On the three items the dispatch flagged as already recorded

**Deferred item 3 (`_git_text` still inherits ambient environment).** Confirmed still true at
`tests/test_demo1a_readonly_proof.py:86-95`. The disposition (open) is right, and the gap-closure
fix's own record is honest about it. No new finding.

**Deferred item 5 (line-length carve-out drift).** Confirmed; `ruff check` over all sixteen files in
scope reports `All checks passed!`, which is exactly the recorded reason the gate and ruff disagree.
The disposition (open, with a named remedy) is right.

**The five refusal-code legs in `tests/test_demo1a_target_resolution.py`.** I think the disclosure is
correct and the dispositions are right, with one qualification.

- `test_the_sha_too_short_refusal_is_load_bearing` (`:527-544`): neutralising check 1 surfaces
  `MalformedObjectNameError`. **Acceptable, and better than a code.** The module docstring at
  `:69-71` states this as a design decision *before* the test exists, and the test proves the stated
  behaviour rather than discovering it. A short SHA that reached check 4 would otherwise be swallowed
  by `except GitReadError`, and a silently-absorbed check-1 regression is worse than a loud raise.
- `test_the_not_registered_refusal_is_load_bearing` (`:547-566`): neutralising check 2 surfaces
  `KeyError` from the unguarded `registry[...]` in checks 3-5. **Acceptable but weaker**, and the
  test's own docstring makes the strongest available case for it: the `KeyError` is the proof that
  check 2 is what protects the later lookups, which is a real property and not merely an absence.
  The qualification: a bare `KeyError` is the one follow-on here that a reader could mistake for an
  unhandled defect rather than a designed consequence, and unlike the `MalformedObjectNameError` case
  it is *not* stated in the module docstring — only in the test's. One sentence in
  `demo1a_target_resolution.py`'s "Behaviour" paragraph, saying that checks 3 through 5 index the
  registry unguarded and why that is safe behind check 2, would put the two disclosures on equal
  footing. I would not hold the phase for it.
- The remaining three legs resolve to a clean follow-on code or to `None`, each named rather than
  merely "different". No concern.

## What I checked and found clean

Recorded so the absence of a finding is a measurement rather than silence.

- **Threat-register audit, all eight plans.** 115 rows parsed from each plan's *last*
  `<threat_model>` block; 108 dispositioned `mitigate`. Every `test_*` / `assert_*` identifier named
  in a Mitigation Plan cell resolves either to a real top-level `def` under `tests/` or `src/`, to a
  real test-file stem, or to a name template (`test_the_<code>_check_is_load_bearing`) satisfied by
  real tests. The 13 rows naming no identifier each name a specific command with its assertion,
  which CLAUDE.md § Threat models permits explicitly. **No CLAUDE.md § Threat models violation
  found.** (One cosmetic drift: 24-05's template says `_check_is_load_bearing` while the shipped
  names are `_refusal_is_load_bearing`; 24-08's template matches its shipped names exactly.)
- **D24-01 banned discovery tokens.** All five (`applicability_state`, `run_evaluation`,
  `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`) swept against all sixteen
  files: zero occurrences in any of them.
- **Lint.** `ruff check` over the sixteen files: `All checks passed!`
- **Worktree.** `git status --porcelain | wc -l` reads `265`, the phase baseline, at review start and
  at review end. No source file was modified; every probe ran from the scratchpad against the
  installed package, through `./.venv/Scripts/python.exe` only.
- **`CAPABILITY_CONTROL_GATES`.** All four declaring modules' tuples resolve, are cardinality-pinned,
  and each carries a planted-pair leg proving the resolver can report a missing gate.
- **Both refusal chains' derivations.** `TARGET_RESOLUTION_REFUSAL_CODES` and
  `ACQUISITION_REFUSAL_CODES` are comprehensions over their enforced chains, each with a
  rebind-the-tuple leg proving the chain is read at call time. Neither is a second literal.
- **The no-network arguments.** Both providers state the joint claim honestly, name the channel each
  control does *not* cover, and each control carries a firing leg. I found no case of two controls
  being presented as reinforcing when they cover different channels.

---

## Disposition — written by the orchestrator, 2026-09-21

Gap closure ran at `0f50e367a1`, `fix(24): close the orchestrator's four fail-open paths at the
composition boundary`, touching exactly two files. Every before/after below was measured by the
orchestrator against the shipped module, not taken from the executor's report.

| ID | Severity | Disposition | Evidence |
|---|---|---|---|
| CR-01 | Critical | **CLOSED** — as a disclosure, not a refusal (see the ruling note below) | `missing_paths` occurrences in the orchestrator went 1 (docstring only) → 14; surfaced on every path, refused or acquired. Driver `test_a_declared_path_missing_at_the_contracted_commit_is_surfaced`, leg `test_the_missing_path_disclosure_is_load_bearing` |
| CR-02 | Critical | **CLOSED** | New chain position 5, `EVIDENCE_NOTHING_ACQUIRED`. Both seams clean and empty: `ACQUIRED`/`None` → `REFUSED`/`EVIDENCE_NOTHING_ACQUIRED`. Driver + leg present |
| CR-03 | Critical | **CLOSED** | Orchestrator re-ran its own pre-fix reproduction: a `list`-valued `evidence_record_id` returned `TypeError: unhashable type: 'list'` before, returns `False` after, resolving `REFUSED`/`EVIDENCE_RECORD_MALFORMED`. Driver covers five shapes; leg rebinds to the shipped body and asserts the raise |
| WR-01 | Warning | **CLOSED** | New chain position 8, `EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE`. An `EMS_SERVICE_EVIDENCE` record: `ACQUIRED` → `REFUSED`, classes handed downstream `['EMS_SERVICE_EVIDENCE']` → `[]`. No code names any of the four controls or their classes |
| WR-02 | Warning | **OPEN** — deferred item 7 | `_no_fifth_allowlist_problems` cannot fire on two of three import forms and has no leg |
| WR-03 | Warning | **OPEN** — deferred item 8 | ACQUIRE-03's enforcing check passes only because `pyproject.toml` sets an in-repo `--basetemp` |
| WR-04..WR-08 | Warning | **OPEN** — carried | Recorded in this document; none blocks the phase |
| IN-01..IN-08 | Info | **OPEN** — carried | Recorded; informational |
| IN-07 | Info | **CLOSED as a side effect** | The gap closure added `test_every_check_the_orchestrator_cites_by_name_exists`, deriving every `test_*` cited by any docstring in the module and requiring each to resolve to a real top-level `def`; planted-citation leg present. This supersedes the hand-kept `_NAMED_ENFORCING_CHECKS`, which pinned only two of four cited names |

Orchestrator-verified after the fix: import closure still exactly `{'__future__', 'typing'}`; all
four seam signatures still `['self']`; porcelain 265; `refs/heads/main` still `c10105fd7f`;
STATE.md, ROADMAP.md and REQUIREMENTS.md byte-unchanged. Full glob **1277 passed, 0 failed,
0 errors** — 1267 before the pass plus its 10 new tests, so nothing was skipped to reach green.

### A ruling NOT given, recorded as such

CR-01 is closed as a **disclosure**: a partial acquisition gap (some declared paths absent at the
contracted commit, but at least one record acquired) surfaces `missing_paths` and still resolves
`ACQUIRED`. The whole-gap case — nothing acquired at all — does stop, under CR-02's new code.

Whether a *partial* gap should instead be a governed stop is a developer ruling. It has **not been
given**, and neither the executor nor the orchestrator may take it. It is recorded here and in the
module docstring as a ruling not given, in keeping with CLAUDE.md § Human checkpoints. If the
developer later rules it a stop, the position slots into the existing chain with a driver and a leg
in the shape the other nine already use.

_Disposition written by the orchestrator against commit `0f50e367a1`. The findings above were not
edited; only this section was appended._

---

_Reviewed: 2026-09-21_
_Reviewer: Claude (gsd-code-reviewer), adversarial stance_
_Depth: deep_
_Reproduction of every measured claim above: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`, one process at a time._
