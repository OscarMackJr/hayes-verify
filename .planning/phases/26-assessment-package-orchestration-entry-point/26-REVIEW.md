---
phase: 26-assessment-package-orchestration-entry-point
reviewed: 2026-09-24T12:00:00Z
depth: deep
files_reviewed: 16
files_reviewed_list:
  - .gitattributes
  - src/hayes_verify/demo1a_assessment_package_writer.py
  - src/hayes_verify/demo1a_profile_ancestry.py
  - src/hayes_verify/demo1a_run_entrypoint.py
  - tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json
  - tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json
  - tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json
  - tests/test_demo1a_assessment_package_writer.py
  - tests/test_demo1a_control_collectors.py
  - tests/test_demo1a_control_evaluators.py
  - tests/test_demo1a_golden_package_sweep_coverage.py
  - tests/test_demo1a_phase26_governance.py
  - tests/test_demo1a_phase_governance.py
  - tests/test_demo1a_profile_ancestry.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_demo1a_run_entrypoint.py
findings:
  critical: 5
  warning: 12
  info: 5
  total: 22
status: issues_found
---

# Phase 26: Code Review Report

**Reviewed:** 2026-09-24T12:00:00Z
**Depth:** deep
**Files Reviewed:** 16
**Status:** issues_found

## Narrative Findings (AI reviewer)

No structural (fallow) findings were supplied, so this report has no structural section.

**Method.** This was a read-only static review. No interpreter and no test runner was started,
because a timing measurement was running and a second concurrent test run is hook-denied. Every
reproduction below is a precise description. **None was executed.** The orchestrator needs to
reproduce each one before acting on it. Read-only git measurements that *were* taken are marked
"measured".

**Scope.** The scope is the 16 files in `git diff 2bca79e1a9 ffe6174c8e`. Call chains were
followed into:

- `demo1a_control_collectors.assemble_control_evidence`
- `demo1a_control_evaluators.evaluate_every_control` and `run_status_of`
- `demo1a_profile_approval_gate.require_approved_profile`
- `demo0_summary.strip_volatile_fields`
- `demo1a_contracts.canonical_json_bytes`, and through it `aa4_run_record_sink.serialize_record`
- the `_git_diff_quiet` helper in `tests/test_demo1a_target_allowlist_pins.py`

**Note for the orchestrator.** This file is itself a `26-*.md` document. Both the interpreter/runner
sweep and the raw-byte sweep in `tests/test_demo1a_phase26_governance.py` read it. It was written
with LF endings, and it avoids the interpreter/runner shapes those detectors flag. Run that
governance file once after committing this review to confirm.

## Summary

The composition is mostly sound where the tests look: a refusal at the target or profile stage
does short-circuit into a sealed, schema-valid package, and `run_id` follows D26-05. Every test
strips `run_id` rather than asserting two runs are equal. The only equality asserted is on the
8-hex digest suffix, which D26-05 permits.

Five defects are blocking:

1. **The profile the gate approves is not the profile the pipeline uses.** `run_assessment` and
   `replay_sealed_package` pass `profile` through the Phase 23 gate, but collection and evaluation
   use whatever the caller's separate `profile_provider` / `target_provider` return. The target
   side and `applicability_records` have the same gap (CR-01).
2. **The writer's temporary file is never confined.** A pre-planted hard link or symlink named
   `package.json.tmp` receives the write, outside the root (CR-02).
3. **A claimed control does not exist.** Two comments and the ffe6174c8e commit message say the
   append-only ledger keeps its raw-byte guarantee. The raw-byte test actually reads the filtered
   path list, so the ledger is excluded from it too (CR-03). This is the defect class CLAUDE.md
   exists to catch.
4. **Stdout is not byte-identical to the sealed file on Windows.** Stdout translates newlines on
   this platform, and the test that claims identity uses `capsys`, so it cannot see the
   difference (CR-04).
5. **The module-execution surface is not deterministic.** `main` stamps evidence records with the
   real clock, in a field outside the D3 allowlist. The "two real runs" acceptance test injects a
   fixed evidence timestamp, which hides this (CR-05).

---

## Critical Issues

### CR-01: The gate approves one profile and target, but the pipeline runs on the caller's

**File:** `src/hayes_verify/demo1a_run_entrypoint.py:402-428` and `:475-504`. Related:
`src/hayes_verify/demo1a_control_collectors.py:427-438`.

**Issue.** `_run_pipeline` gates two documents:

- `target_contract`, through `require_resolved_target`
- `profile`, through `require_approved_profile`

It never uses either to drive the pipeline. `collectors.assemble_control_evidence` calls the
caller-supplied `profile_provider()` and `target_provider()` instead:

- `assemble_control_evidence` builds each control's `profile_entry` from the `profile_provider`
  answer (collectors `:427-428`).
- It passes that answer into `acquire_repository_evidence` (`:430-438`).
- The evaluators then judge each bundle against that `profile_entry` and against
  `binding_problem`.

Nothing checks that the provider's answer equals the gated `profile`.

The package then records the wrong thing. `authority_binding.supported_control_profile` and
`supported_control_profile_sha256` name the **gated** profile, while `control_results` were
produced from the **provider's** profile. The same gap exists for three other inputs:

- `target_provider`: its `refusal`, `repository_name` and `commit_sha` can name a different
  repository than the `target_contract` that passed resolution.
- `repository_evidence_provider`: it can read any repository.
- `applicability_records`: caller-supplied and never checked against `profile.ems_pin`.

`replay_sealed_package` makes this worse. Its docstring says replay is "self-contained", reading
its inputs from the sealed package. In fact only the gated inputs come from the package; every
input that drives results comes from `**providers`.

This is the D23-18(a)/SEC-23-01 invariant ("consume a profile only through the Phase 23 gate")
satisfied at the name level but not in fact. `_consumes_a_profile` in
`tests/test_demo1a_profile_boundaries.py` cannot see it, because the entry point never names a
Phase 21 consumer. `main` happens to wire the providers consistently (`:626-636`). The library
function is the surface the phase says Phase 27 will cite and drive.

**Failure scenario (not executed).**

1. Call `entrypoint.run_assessment` with the real approved profile as `profile`.
2. Pass `profile_provider=lambda: altered`, where `altered` is a deep copy with one control's
   `collector_id`/`evaluator_id` changed, or with a control removed.
3. The gate passes because it checks `profile`. The sealed package's `authority_binding` carries
   the approved profile's sha256, but its `control_results` reflect `altered`.

For example, the removed control comes back with `COLLECTOR_PROFILE_ENTRY_ABSENT`-driven outcomes
that no approved profile produced. The equivalent target-side case: gate on a registered contract
while `target_provider` returns `{"refusal": None, "repository_name": "<other>", ...}`.

**Fix.** Build the two content seams inside `_run_pipeline` from the gated documents, and stop
accepting them from the caller:

```python
approved = profile_approval_gate.require_approved_profile(
    profile, repository_root=repository_root, reachable_from=hayes_commit
)
...
collected = collectors.assemble_control_evidence(
    profile_provider=lambda: approved,
    target_provider=lambda: {
        "refusal": None,  # already resolved above
        "repository_name": target_contract["repository"]["repository_name"],
        "commit_sha": target_contract["repository"]["commit_sha"],
    },
    repository_evidence_provider=repository_evidence_provider,
    platform_evidence_provider=platform_evidence_provider,
)
```

Also derive `applicability_records` inside the pipeline from the gated profile's `ems_pin`, or
refuse when a supplied record's control set or pin disagrees. Add a negative control: a
`profile_provider` that disagrees with `profile` must yield a governed refusal, never a sealed
result.

### CR-02: The `.tmp` sibling bypasses confinement, so a planted hard link or symlink redirects the write outside the root

**File:** `src/hayes_verify/demo1a_assessment_package_writer.py:208-225`, called at `:245-246`.

**Issue.** `_confined_target` walks and confines `target`. `_atomic_write_bytes` then derives
`tmp_path = output_path.with_name(output_path.name + ".tmp")` and runs
`tmp_path.open("wb")` on it. That path is never link-checked or confined, and it is opened with
ordinary truncate-and-follow semantics. Two cases follow:

- **Hard link.** If `<root>/package.json.tmp` already exists as a hard link to a file outside the
  root, the open truncates and overwrites that outside file. NTFS hard links need no elevation,
  only write access to the target. `os.replace` then renames the link name to `package.json`, so
  the outside file's inode now also holds the package.
- **File symlink.** If `package.json.tmp` is a file symlink, which this account can create per the
  writer tests' own `_make_symlink`, the bytes land at the symlink's target outside the root.

On the failure path, `tmp_path.unlink()` deletes whatever was planted there.

This is not the accepted T-26-21 race. It is a static, pre-planted path that the confinement walk
never examines, so it is a deterministic bypass of PACKAGE-01's confinement guarantee.

**Failure scenario (not executed).**

1. Create `root/`, and `outside/victim.txt` containing `ORIGINAL`.
2. Run `os.link(outside/victim.txt, root/package.json.tmp)`.
3. Call `seal_package(pkg, segments=("package.json",), root=root)`.
4. Expected: it returns `written: True`, and `outside/victim.txt` now contains the canonical
   package bytes.

**Fix.** Create the temporary file exclusively, with an unpredictable name, in the confined parent.
Check that parent's realpath is still confined immediately before creating it:

```python
parent = output_path.parent
parent.mkdir(parents=True, exist_ok=True)
_require_confined(_normalised(parent), root=normalised_root)
fd, tmp_name = tempfile.mkstemp(prefix=".package-", suffix=".tmp", dir=parent)
try:
    with os.fdopen(fd, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.link(tmp_name, output_path)   # fails if output_path exists (see WR-01)
finally:
    os.unlink(tmp_name)
```

`mkstemp` uses `O_CREAT|O_EXCL`, which refuses an existing name, link or not. Add a negative test
that plants a hard link at the old `.tmp` name and asserts the outside file is untouched.

### CR-03: The append-only ledger's raw-byte guarantee is claimed but not enforced

**File:** `tests/test_demo1a_phase26_governance.py:95-97`, `:290-293` and `:417-425`

**Issue.** Commit ffe6174c8e excluded `26-RED-OBSERVATIONS.md` from `_scanned_paths()`. Three places
then state that the ledger stays under the raw-byte check:

- the comment at `:95-97`
- the `_scanned_paths` docstring at `:290-293`
- the commit message: "The ledger keeps its raw-byte guarantee via
  test_no_phase_twenty_six_document_carries_a_raw_byte_offence, which reads the unfiltered glob
  deliberately"

That test does not read the unfiltered glob. Line 420 reads `paths = _scanned_paths()`, the same
filtered list. So the ledger is on **no** CR/NUL/U+2028/U+2029 check. Measured: the ledger
currently holds 0 CR bytes, so nothing is hidden today. But the documented control does not exist.

This is the Phase 1 defect class CLAUDE.md describes: "Prose asserting a control reads exactly like
a control until someone checks." DI-26-05 also cites this test as the durable check for T-26-03,
so the register now points at a check whose scope a comment misstates.

**Failure scenario (not executed).** Append `b"note\r\n"` to `26-RED-OBSERVATIONS.md` and run
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py`.
Expected: `test_no_phase_twenty_six_document_carries_a_raw_byte_offence` passes, despite the CR.

**Fix.** Make the raw-byte test read the unfiltered glob, and add a leg proving the ledger is in
it:

```python
def _raw_byte_paths() -> list[Path]:
    return sorted(_PHASE_TWENTY_SIX_DIR.glob(_DOCUMENT_GLOB))

def test_no_phase_twenty_six_document_carries_a_raw_byte_offence() -> None:
    paths = _raw_byte_paths()
    assert _PHASE_TWENTY_SIX_DIR / _APPEND_ONLY_LEDGER_NAME in paths
    ...
```

### CR-04: Stdout is not byte-identical to the sealed file on Windows, and the test that claims identity cannot see it

**File:** `src/hayes_verify/demo1a_run_entrypoint.py:666-667`. Test:
`tests/test_demo1a_run_entrypoint.py:234-275`.

**Issue.** `main` writes `canonical_json_bytes(package).decode("utf-8")` through `print(...,
end="")`, which goes to the text-mode `sys.stdout`. On win32, the interpreter's stdio
initialisation creates `sys.stdout` with `newline=None`, which translates every `"\n"` to
`"\r\n"` on write. The canonical form is `indent=2`, so it is almost entirely newlines. Launched
through the module-execution surface, a real process therefore emits CRLF on stdout, while
`package.json` on disk is LF.

The 26-03 SUMMARY states "JSON to stdout byte-identical to the sealed file", and D26-02 and Phase
27 rely on that surface. The claim is false on the only platform this repository runs on.
`test_the_stdout_json_and_the_sealed_file_are_byte_identical` calls `main()` in-process and reads
`capsys`, whose capture buffer does no newline translation. That makes the test vacuous for the
property its name asserts. (`test_the_module_is_runnable_as_python_dash_m` spawns a real process,
but only for `--help`, and it compares nothing.)

**Failure scenario (not executed).** Spawn `sys.executable` with the module-execution flag and
`hayes_verify.demo1a_run_entrypoint`, plus the same four arguments the in-process test builds.
Capture stdout as bytes (`capture_output=True`, no `text=True`), then compare with
`(run_root / "package.json").read_bytes()`. Expected: they are unequal, and `b"\r\n" in stdout`
holds.

**Fix.** Write bytes to the binary buffer, and test through a real subprocess:

```python
data = contracts.canonical_json_bytes(result["package"])
sys.stdout.flush()
sys.stdout.buffer.write(data)
sys.stdout.buffer.flush()
```

Replace, or add beside, the `capsys` test one that runs the subprocess and compares
`completed.stdout` (bytes) with the sealed file's bytes.

### CR-05: The module-execution surface stamps evidence records with the real clock, outside the allowlist, so two real runs disagree

**File:** `src/hayes_verify/demo1a_run_entrypoint.py:535-537` and `:645`. Test:
`tests/test_demo1a_run_entrypoint.py:525-542`.

**Issue.** `main` builds both evidence providers with
`recorded_at_utc=default_clock()["instant_utc"]`, a real clock read. That value is copied into
every evidence record's `recorded_at_utc`; the committed goldens show it at
`package.json:818-858`. It also feeds `build_input_digest`, so it changes `run_id`'s digest
suffix.

`/evidence_records/*/recorded_at_utc` is not one of D3's three pointers. Two real runs of the
module-execution surface over unchanged fixtures, started in different clock seconds, therefore
differ **outside** the allowlist. `packages_agree_except_volatile` returns `False` for them, and
the digest suffix differs, contradicting D26-04's residual claim.

PACKAGE-03 and ENTRY-02 are recorded as closed on the strength of
`test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist`. That test's docstring
calls them "two real invocations ... under the production clock". Only the run clock is real:
`_fixture_seams` pins both providers to `_FIXED_RECORDED_AT_UTC` (`:132-141`). The test therefore
fixes, by construction, the very input that would make the real surface disagree. This is a
golden-style comparison that normalises away the substance.

**Failure scenario (not executed).**

1. Run `main([...])` twice with the same contract, profile and registry, into two different
   `--run-root` directories, with a `time.sleep(1.1)` between the runs.
2. Load both sealed packages.
3. Expected: `packages_agree_except_volatile(a, b) is False`, and the first differing pointer is
   under `/evidence_records/`.

**Fix.** Choose one of these, deliberately:

- (a) Take the evidence `recorded_at_utc` from the same injected `ClockProvider` instant as
  `started_at_utc`, read once. Accept that it then varies with the run clock, and add its pointers
  to the comparison. This needs a ruling, because D3 is locked at exactly three pointers.
- (b) Derive `recorded_at_utc` from the evidence's own immutable source, such as the pinned
  commit's committer date.

Either way, rewrite the acceptance test to drive `main` (or `build_fixture_providers`) with no
injected evidence timestamp, so it exercises the surface the phase ships.

---

## Warnings

### WR-01: Check-then-replace silently overwrites under a race, and real packages do not disclose the residual

**File:** `src/hayes_verify/demo1a_assessment_package_writer.py:242-246` and `:219`

**Issue.** `target.exists()` followed by `os.replace` overwrites a package that appears between
the two calls. The module docstring promises the writer "never deletes or overwrites a package it
has already sealed". T-26-21 accepts the window, but the disclosure
(`PACKAGE_SEAL_TOCTOU_RESIDUAL_ACCEPTED`) is added only to the three goldens
(`tests/test_demo1a_golden_package_sweep_coverage.py:257`). No package that `run_assessment`
actually produces carries it. The window is also cheap to close, so accepting it is avoidable.

**Fix.** Publish with `os.link(tmp, target)`, which fails atomically with `FileExistsError` when
`target` exists. Map that error to `PACKAGE_ALREADY_SEALED`, then unlink the temporary file. This
removes the need for the accepted residual. If the residual is kept, emit the limitation from
`_BASE_KNOWN_LIMITATIONS` so every real package discloses it.

### WR-02: The "case-variant junction escape" test never varies case

**File:** `tests/test_demo1a_assessment_package_writer.py:150-173`

**Issue.** PACKAGE-01 names a *case-variant* junction escape. The test builds a *prefix-extension*
sibling (`confined_rootSIBLING`), which exercises the `.parents` membership test but never case
folding. Confinement currently holds because `os.path.realpath` returns the on-disk case and
`WindowsPath` equality is case-insensitive. But no test pins that. A regression that compares
`str(current)` with `str(root)`, or swaps in `PurePosixPath`, would still pass this test.

**Fix.** Add a leg where the caller passes `root` with different case (for example
`Path(str(root).upper())`). Assert that a junction to a real in-root directory is accepted and a
junction to an outside case-variant path (for example a sibling `CONFINED_ROOT2`) is refused as
`PATH_OUTSIDE_ROOT`.

### WR-03: `PATH_LINK_CYCLE` fires on paths that are not cycles, and a real cycle returns a different code

**File:** `src/hayes_verify/demo1a_assessment_package_writer.py:174` and `:177-205`. Tests:
`tests/test_demo1a_assessment_package_writer.py:79-97` and `:176-209`.

**Issue.** The `visited` set of `os.stat` identities covers the whole walk, across segments, and
`os.stat` follows the link to its *target*.

- **Not cycles.** `node_a/link/link/link/package.json` is a finite, resolvable path to
  `node_b/package.json`. It is refused as `PATH_LINK_CYCLE` only because the walk enters `node_b`
  twice through two different segments. Any legitimate path that reaches the same directory
  through two links, for example `l1/x/l2` where both point at `shared`, is refused the same way.
- **Real cycles.** A true resolution cycle, where link X points at link Y and Y back at X, makes
  `os.stat(X)` raise. That surfaces as `PATH_LINK_UNRESOLVABLE`, never as `PATH_LINK_CYCLE`.
  Separately, `_normalised(joined)` fully resolves a whole link chain through `realpath`, so the
  hop limit counts one hop per segment, not per link followed.

Every outcome is fail-closed, so nothing escapes. But the three-named-refusals claim ("symlink
cycle -> PATH_LINK_CYCLE") is proven only on a construct that is not a cycle, and the refusal
vocabulary misreports what actually happened.

**Fix.** Either rename the refusal to what it detects (a directory revisited through links), or
detect real cycles. For the latter, key `visited` on each link's own `os.lstat` identity, follow
`os.readlink` one level at a time without `realpath`, and treat `os.stat` failing with
`ERROR_CANT_RESOLVE_FILENAME` (winerror 1921) as `PATH_LINK_CYCLE`. Add a test with two links
pointing at each other: X to Y, Y to X.

### WR-04: `run_assessment` lets ungoverned exceptions escape, so no package is produced

**File:** `src/hayes_verify/demo1a_run_entrypoint.py:392-393`, `:432-437`, `:459-470`

**Issue.** The docstring says the function "never raises for a governed condition", and the phase
claims any refusal seals a governed package. Several paths raise instead:

- `OSError` from the writer's `mkdir`, open or replace, for example when an intermediate segment
  is a regular file, the disk is full, or a sharing violation occurs.
- `ValueError` from `build_run_id`, when the clock returns fractional seconds or an offset form.
- `AttributeError` when the clock returns a dict without `instant_utc`: `None.replace`.
- A git failure in `resolve_head_commit`.

All of these escape with no package and no exit code. They are fail-closed, but they produce
neither the governed record nor the named exit code the entry point advertises.

**Fix.** Validate `started_at_utc` and `finished_at_utc` against the frozen `utc_timestamp` shape
at the top, and turn a violation into a named refusal. In the writer, wrap filesystem `OSError`
in `PackageSealRefusedError(PACKAGE_WRITE_FAILED, ...)`. That adds a new code, so update
`SEAL_REFUSAL_CODES` and its cardinality pin. Document the git failure as a crash that happens
before any package.

### WR-05: A seal refusal overwrites the stage refusal's exit code, and the stage refusal is never sealed

**File:** `src/hayes_verify/demo1a_run_entrypoint.py:459-470` and `:668-671`

**Issue.** Take a target-refused run whose package then fails schema validation. For example, a
contract with no `target_id` yields `target_binding.target_id: None`. The run exits
`EXIT_SEAL_REFUSED` (8), not `EXIT_TARGET_REFUSED` (6). Nothing is sealed, so the refusal
recorded in `known_limitations` survives only on stdout, which prints the unsealed package with no
marker that it is unsealed. The exit code is keyed on the last failure, not on the governing one.

**Fix.** Keep the stage exit code, and report the seal failure separately. Either use a distinct
combined code, or put the stage code in the result dict and print a `"sealed": false` marker on
stderr. Do not print an unsealed package to stdout as if it were the sealed artifact. Add a test
where both refusals occur.

### WR-06: `input_problems` from the evaluator is dropped, so a malformed bundle vanishes from the package

**File:** `src/hayes_verify/demo1a_run_entrypoint.py:421-428`

**Issue.** `evaluate_every_control` reports bundles it cannot evaluate through `input_problems`,
and gives them no `control_result`. The entry point reads only `control_results` and
`unresolved_conditions`. Such a control therefore disappears. `per_state_counts` and `run_status`
are then computed over the remaining results, and could read `ALL_SCOPED_CONTROLS_RESOLVED` with a
control missing. This is the package-level form of the Phase 25 CR-01 lens the context names.
Today's collectors always emit well-formed bundles, so it is latent.

**Fix.** If `evaluated["input_problems"]` is non-empty, or `len(control_results)` differs from the
number of collected bundles, add a named `known_limitations` entry and treat the run as refused
with a new exit code. Never silently seal a short result set.

### WR-07: `--repository-root` lets the caller choose the authority trust anchor

**File:** `src/hayes_verify/demo1a_run_entrypoint.py:582-587`, `:599-601`, `:392`, `:404-406`

**Issue.** Two things come from `repository_root`:

- The Phase 23 gate authenticates the profile's ruling record by reading a blob from it.
- `reachable_from` is that repository's own HEAD (`hayes_commit`).

`main` exposes `repository_root` as a free CLI flag. Given a crafted repository that contains a
fabricated ruling record at a commit reachable from its HEAD, together with a matching `--profile`,
the gate returns "approved". The package records the foreign `hayes_commit`, but nothing refuses
the run.

**Fix.** Pin the authority anchor. Either drop `--repository-root` and always use
`REPOSITORY_ROOT`, or refuse unless the supplied root resolves to `REPOSITORY_ROOT`. Consider
reading the profile through `load_approved_profile` rather than from an arbitrary `--profile`
path.

### WR-08: The golden reproduction test strips the target identity binding

**File:** `tests/test_demo1a_golden_package_sweep_coverage.py:441-448` and `:467-477`

**Issue.** `_GOLDEN_REPRODUCTION_IGNORED_POINTERS` removes two pointers:

- `/target_binding/target_contract/repository/commit_sha`
- `/target_binding/target_contract_sha256`

After stripping, nothing in the comparison pins which commit the package was bound to, which is
the central identity fact of a target binding. The stated reason is that fixture rebuilds stamp
the real committer clock. That is a fixture defect to fix, not a pointer to strip. The same
unpinned clock also makes the committed goldens' commit SHAs unreproducible.

**Fix.** Set `GIT_AUTHOR_DATE` and `GIT_COMMITTER_DATE`, and the author and committer identity, to
fixed values in the throwaway-repository builder (`_commit_files_in_throwaway`). Fixture SHAs then
become deterministic. Regenerate the goldens, drop the two target pointers, and keep only
`/run_manifest/hayes_commit` as the documented cross-session widening.

### WR-09: Excluding the whole ledger from the interpreter sweep can hide a real unbound command

**File:** `tests/test_demo1a_phase26_governance.py:269-299`

**Issue.** The structural argument is correct: a content-pinned offender set cannot coexist with an
append-only file. But excluding the entire file means that a genuine unbound instruction appended
later is never flagged, for example a reproduction line with a bare interpreter. Executors do read
this ledger. Measured today: every reproduction line in it uses the bound
`./.venv/Scripts/python.exe` form, so nothing is currently hidden.

**Fix.** Scan the ledger in a way that respects append-only. Pin the byte length and sha256 of the
already-reviewed prefix. Assert the file still starts with that prefix, which also enforces
append-only. Then run the detectors over the suffix only. Each later reviewed append moves the pin
forward deliberately.

### WR-10: The 24-line exemption set covers runnable bare-runner commands and matches them anywhere, any number of times

**File:** `tests/test_demo1a_phase26_governance.py:11-25` and `:147-251`, especially `:190-219`

**Issue.**

- The docstring says every exempted line is prose "never a command a reader would actually run".
  Seven of the 24 are 26-RESEARCH.md table cells holding literal runnable commands with the bare
  runner as the first word, followed by a test path and flags. Those are exactly the T-1-28 hazard
  an executor copies.
- The set is keyed on stripped text alone, with no file or count. Any new `26-*.md` document can
  repeat any exempted line any number of times and stay green, for example `26-VERIFICATION.md`,
  a UAT file, or this review. Only the five plan files are held to zero.

**Fix.**

- Key exemptions on `(file name, stripped text)` with an occurrence count, and assert multiset
  equality.
- Correct the docstring so the seven runner lines are described as runnable commands, exempted
  only because 26-RESEARCH.md is byte-pinned.

### WR-11: The byte-unchanged pin's negative control always skips

**File:** `tests/test_demo1a_run_entrypoint.py:195-218`

**Issue.** Both `cli.py` and `orchestration.py` were created in the root commit, so
`test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed` always takes the
`pytest.skip` branch. This file never shows that `_git_diff_quiet(PHASE_TWENTY_SIX_PIN_REVISION,
...)` can report a difference. If `PHASE_TWENTY_SIX_PIN_REVISION` or the helper's `-C` root were
wrong in a way that always returned 0, both ENTRY-01's pin and T-26-57's four-document pin
(`tests/test_demo1a_phase26_governance.py:449-459`) would pass vacuously.

**Fix.** Prove discrimination with the same pin revision on a path known to have changed since it,
for example `src/hayes_verify/demo1a_profile_ancestry.py`, which this phase modified:
`assert _git_diff_quiet(PHASE_TWENTY_SIX_PIN_REVISION, ("src/hayes_verify/demo1a_profile_ancestry.py",)) != 0`.
Also add a `merge-base --is-ancestor` check for the pin.

### WR-12: `.gitattributes` was rewritten from LF to CRLF instead of appended to

**File:** `.gitattributes:1-58`, commit 3f6519465c

**Issue.** Measured:

- The blob at 2bca79e1a9 has 0 CR bytes. The blob at ffe6174c8e has 58, one per line.
- `git diff` reports 46 lines deleted and re-added unchanged, plus 12 new lines.

The plan and SUMMARY describe the edit as "three `-text` pins appended". It is actually a
whole-file line-ending conversion, and it is disclosed nowhere, including DI-26-04. This is the
tool-normalisation hazard recorded in project memory. The file still works: `git check-attr text`
reports `unset` for both a new golden and `schemas/aa4_d8_closure_record.json`, because git treats
a trailing CR as blank. But it is an undisclosed change to a governance file that documents
line-ending incidents, and it makes the DI-26-04 reconciliation re-measurement larger than
described.

**Fix.** Restore LF endings and keep only the 12 appended lines, writing the bytes by hand; never
use a git undo verb in this worktree. Then run `git update-index -q --refresh -- .gitattributes`.
Add a raw-byte assertion (`b"\r" not in Path(".gitattributes").read_bytes()`) to the phase
governance file.

---

## Info

### IN-01: The segment check ignores Win32 name normalisation

**File:** `src/hayes_verify/demo1a_assessment_package_writer.py:137-144`

**Issue.** The check does not reject:

- an embedded NUL, which makes `os` raise an ungoverned `ValueError`
- trailing dots or spaces (`"package.json."`)
- reserved device names (`NUL`, `CON`, `COM1`)

The entry point passes only the constant `("package.json",)`, so the risk is low.

**Fix.** Refuse `"\x00"`, a trailing `.` or space, and a stem that case-insensitively matches a
reserved device name, all as `PATH_TRAVERSAL_SEGMENT`.

### IN-02: No `fsync` before publishing

**File:** `src/hayes_verify/demo1a_assessment_package_writer.py:216-219`

**Issue.** Without `flush()` and `os.fsync()` before the rename, a power loss can leave a
zero-length `package.json` after the rename. That is weaker than the "atomic seal" the module
claims.

**Fix.** Call `handle.flush(); os.fsync(handle.fileno())` before publishing, as in CR-02's snippet.

### IN-03: Last-wins de-duplication silently drops data

**File:** `src/hayes_verify/demo1a_run_entrypoint.py:266-276` and `:297-301`

**Issue.**

- `_evidence_records_of` keeps the last record for a repeated `evidence_record_id`.
- `_split_conditions` keeps the last condition for a repeated `control_id`.

This is DI-25-04's shape at package level. It is harmless while the collectors draw from one
acquisition result.

**Fix.** Refuse, or record a limitation, when two different records share an id.

### IN-04: The D26-05 ruling record is not byte-pinned

**File:** `tests/test_demo1a_phase26_governance.py:441-459`

**Issue.** Only the four D26-02 source documents are pinned. `26-DECISION-RUN-ID.md` carries
D26-05's verbatim ruling, but no check detects an edit to it.

**Fix.** Pin it against the commit that recorded the ruling, using its own revision constant.

### IN-05: The run root is unconstrained, and `REPOSITORY_ROOT` assumes a source checkout

**File:** `src/hayes_verify/demo1a_run_entrypoint.py:81` and `:588-589`

**Issue.**

- `--run-root` can point anywhere, including the tracked tree, whereas D4 names
  `evidence/demo1a_runs/` as the run-output root.
- `Path(__file__).resolve().parents[2]` is not a repository when the package is installed.

**Fix.** Default `--run-root` under `evidence/demo1a_runs/<run_id>/`, and warn or refuse outside
it. Fail with a clear message when `REPOSITORY_ROOT` is not a git work tree.

---

_Reviewed: 2026-09-24T12:00:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
