---
phase: 37-fixture-end-to-end-package
reviewed: 2026-10-10T09:38:54Z
head: 5436f413a3
depth: deep
finding_id_prefix: CR37-
files_reviewed: 17
files_reviewed_list:
  - src/hayes_verify/demo3_fixture_run.py
  - src/hayes_verify/fixture_package_launcher.py
  - tests/demo3_fixture_run_corpus.py
  - tests/demo3_fixture_run_hygiene.py
  - tests/demo3_fixture_run_schema_builder.py
  - tests/demo3_fixture_run_driver.py
  - tests/demo3_fixture_run_comparison_builder.py
  - tests/test_demo3_fixture_run_corpus.py
  - tests/test_demo3_fixture_run_schemas.py
  - tests/test_demo3_fixture_run_entry.py
  - tests/test_demo3_fixture_run_seal.py
  - tests/test_demo3_fixture_run_end_to_end.py
  - tests/test_demo3_fixture_run_launcher.py
  - tests/test_demo3_fixture_run_goldens.py
  - tests/test_demo3_fixture_run_replay.py
  - tests/test_demo3_fixture_run_comparison.py
  - tests/test_demo3_fixture_run_file_hygiene.py
findings:
  critical: 2
  warning: 8
  info: 10
  total: 20
status: issues_found
---

# Phase 37: Code Review Report

**Reviewed:** 2026-10-10T09:38:54Z
**HEAD:** 5436f413a3
**Depth:** deep
**Files Reviewed:** 17 (2 primary, 15 secondary)
**Status:** issues_found

## Summary

Two Criticals, eight Warnings, ten Info. Both Criticals were reproduced by probe.

- **CR37-C1** The protected-tree check compares path text. A UNC spelling of the same directory
  (`\\localhost\C$\...`) is not recognised, and `run_fixture` wrote a file under a protected tree.
- **CR37-C2** The launcher sealed a schema-valid package, all 21 results stamped `EMS_AUTHORITY` and
  citing the confirmed pin, from a scratch git repository that does not contain the pin commit. A
  `refs/replace/<pin>` ref was enough.

The assembly chain itself held up well against wrong types, missing keys, `None`, empty containers
and mixed stamps: every stamp variant I tried was refused, and the package schema is a real backstop
when it is the committed one. The weak points are at the edges: the output location, the identity of
the EMS repository, the caller-supplied repository root, and inputs that leave as a bare exception
instead of a refusal code.

No pytest was run. No source file was edited. Nothing was committed.

## Scope and method

Scope was the explicit file list in the request. No git-diff or commit-message fallback was used.

Read line by line: both `src` modules; `tests/demo3_fixture_run_comparison_builder.py`,
`demo3_fixture_run_driver.py`, `demo3_fixture_run_hygiene.py`, `demo3_fixture_run_schema_builder.py`;
`tests/test_demo3_fixture_run_entry.py`, `_seal.py`, `_launcher.py`.

Read in part (the sections that pin the primary files' behaviour): `test_demo3_fixture_run_comparison.py`
(lines 95-364, 480-635), `_replay.py` (60-309), `_end_to_end.py` (225-358), `_goldens.py` (196-399).

Test names and patch points only (grep, not a line read): `tests/demo3_fixture_run_corpus.py`,
`test_demo3_fixture_run_corpus.py`, `_schemas.py`, `_file_hygiene.py`. No finding below rests on
these four, and I make no adequacy claim about them.

Context read, no findings raised against them: `demo3_control_collectors.py`,
`demo3_control_evaluators.py`, `demo2_evidence_acquisition.py`, `demo2_supplied_artifact_seam.py`,
`demo1a_assessment_package_writer.py`, and parts of `demo1a_applicability_resolution.py` and
`demo1a_git_reader.py`.

Probes: two scripts run as `./.venv/Scripts/python.exe <script>` from the repository root, both
under one minute. Scripts, fake repository roots and all output directories are in
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\178bdea5-11d0-48ba-b0c8-fac0f10ab8cc\scratchpad\cr37\`
(`probe1.py`, `probe2.py`, `work1\`, `work2\`), outside the repository. Every protected-tree probe
used a fake root there with its own `evidence` directory. The real `evidence/` and `generated/` were
never named as an output location. Probe 2 ran `git init`, `add`, `commit` and `update-ref` inside
its own scratch repository only. Porcelain line count before the review was 266; the only path this
review adds is this file.

## Critical Issues

### CR37-C1: A UNC spelling of a protected directory passes the output check and is written to

**File:** `src/hayes_verify/demo3_fixture_run.py:572-593` (`_folded_parts`,
`_output_outside_protected_trees`); same comparison at `:620-627`
**Reproduced:** yes

**Issue:** `_output_outside_protected_trees` resolves both paths with `os.path.realpath` and compares
case-folded path parts. That decides sameness by spelling. `realpath` does not map a UNC path back
to a drive letter, so `\\localhost\C$\<root>\evidence\x` and `C:\<root>\evidence\x` are the same
directory with different parts. The check returns "outside", `is_dir()` is true, the directory is
not a link, and `run_fixture` writes there. The launcher passes `Path(args.out_dir)` straight into
this predicate, so `--out-dir \\localhost\C$\temp\standars\hayes-verify\evidence\demo1a_runs` reaches
the digest-pinned tree D37-11 and D37-12 forbid. Any share or mapped network drive that covers the
repository has the same effect; the administrative share is just the one that needs no setup on
this machine.

Probe 1, section F (fake root, its own `evidence\x`):

```
  plain                        is_dir=True  outside_protected=False refusal=OUTPUT_UNDER_PROTECTED_TREE
  extended \\?\                is_dir=True  outside_protected=False refusal=OUTPUT_UNDER_PROTECTED_TREE
  UNC localhost admin share    is_dir=True  outside_protected=True  refusal=None
  UNC 127.0.0.1 admin share    is_dir=True  outside_protected=True  refusal=None
  extended UNC                 is_dir=True  outside_protected=True  refusal=None
  8.3 short                    is_dir=True  outside_protected=False refusal=OUTPUT_UNDER_PROTECTED_TREE
  WRITE via UNC localhost admin share: completed kind=DEMO3_FIXTURE_RUN_TEST_ONLY_ARTIFACT; fake evidence/x now holds ['FIXTURE_RUN_TEST_ONLY_ARTIFACT.json']
  WRITE via UNC 127.0.0.1 admin share: completed ...; fake evidence/x now holds ['FIXTURE_RUN_TEST_ONLY_ARTIFACT.json']
  WRITE via extended UNC: completed ...; fake evidence/x now holds ['FIXTURE_RUN_TEST_ONLY_ARTIFACT.json']
```

Relative, `..`, case, trailing separator, trailing dot or space, forward slashes, the `\\?\` and
`\\.\` prefixes and the 8.3 short form were all refused correctly. `subst` drives were not tested
(that would change machine state).

The same gap exists on the other argument: a `repository_root` spelled through the share makes a
plain protected output read as outside (`root via UNC admin share: refusal ... = None`). The
launcher's root is a constant, so that half is reachable only by a library caller.

**Test gap:** `PROTECTED_VARIANTS` in `tests/test_demo3_fixture_run_seal.py:232-243` has ten
spellings, all drive-letter forms. None is a share form.

**Fix:** decide by identity, not by spelling, and refuse what cannot be decided.

```python
def _same_directory(left: Path, right: Path) -> bool:
    try:
        return os.path.samefile(left, right)   # volume serial + file index
    except OSError:
        return False

# in _output_outside_protected_trees, after the parts comparison:
resolved = writer._normalised(Path(output_directory))
if str(resolved).startswith("\\\\"):           # UNC or any remote form: cannot be decided
    return False
for name in PROTECTED_DIRECTORY_NAMES:
    protected = Path(repository_root) / name
    for held in (resolved, *resolved.parents):
        if _same_directory(held, protected):
            return False
```

`os` is in the entry's banned-import set (`BANNED_CLOCK_IMPORTS`, seal test line 48), so the helper
may have to sit beside `_normalised` or use `Path.samefile`. Add share-form variants to
`PROTECTED_VARIANTS` with a skip only when the share is unreachable, and say so in the test output.

### CR37-C2: The launcher stamps `EMS_AUTHORITY` on records read from a repository that does not hold the pin

**File:** `src/hayes_verify/fixture_package_launcher.py:47-51` (`--ems-repository-root`), `:60-77`
(`resolve_real_applicability`), `:92-98`
**Reproduced:** yes

**Issue:** The launcher's claim (module docstring, lines 8-9) is that the only applicability it can
supply is the one resolved at the confirmed EMS pin. Its only anchor is the commit id. It hands a
caller-chosen directory to the certified resolver, and the git reader runs `cat-file` with neither
`--no-replace-objects` nor `core.useReplaceRefs=false` (`demo1a_git_reader.py:135-143`,
`GIT_CONFIG_OVERRIDES`). Git therefore honours `refs/replace/<pin>`. A scratch repository holding
one unrelated commit and one such ref is accepted as the EMS repository at the pin.

Probe 2:

```
scratch commit: bb5dde97c589c9d5f4c3b89fdd6d29849df13074 != pin: True
pin object exists in scratch repo before replace: False

=== empty directory as --ems-repository-root (control) ===
(2, '', '{"refusal": "EMS_AUTHORITY_UNREADABLE"}\n')

=== scratch repo with refs/replace/<pin> as --ems-repository-root ===
status: 0 | stdout: {"byte_count": 34427, "file_name": "FIXTURE_RUN_PACKAGE.json", "record_kind": "DEMO3_FIXTURE_RUN_PACKAGE", "sha256": "fbd3451b..."} | stderr:
record_kind: DEMO3_FIXTURE_RUN_PACKAGE | bindings.ems_pin: 62a8955dc28d9458cd1167fad314926e057c31fc
stamps: ['EMS_AUTHORITY']
codes (first control): ['EVALUATOR_NOT_INVOKED', 'EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED']
citations (first control): [{'blob': '82b32974...', 'ems_commit': '62a8955d...', 'path': 'registry/archive_assessment_applicability_authority.json'}]
cited blob is the scratch blob: True
bytes equal the committed golden: False
```

The sealed file is called a package, validates under the committed package schema, carries the real
pin in `bindings.ems_pin` and in every citation, and cites a blob that is not in EMS. The authority
document it was built from was `{"forged": true}`.

**What bounds it.** I am stating these so the severity can be judged, not to soften it:

- The launcher passes `target_classification=None`, and the resolver returns
  `TARGET_CLASSIFICATION_UNKNOWN` for any recognised rule in that case. So by my reading a forged
  document can change the refusal code and the cited blob, but cannot get a control past
  applicability. `live_reachable` stays 0. I did not probe that path; it is reasoned from
  `demo1a_applicability_resolution.py:973-978`.
- The forged bytes differ from the committed golden, so a comparison against
  `docs/demo3/FIXTURE_RUN_PACKAGE.json` or its digest catches it after the fact. The launcher itself
  reports success and prints a digest.
- It needs a doctored local checkout at the path the operator names, or at the default sibling path.

I rate it Critical because it is squarely "a document that misstates its authority" and the
`EMS_AUTHORITY_UNREADABLE` refusal fails open for a repository that is not EMS. If the orchestrator
weighs the bounds above differently, Warning is the alternative; the defect is the same.

**Root cause is in a certified file.** `demo1a_git_reader.py` is out of scope for findings and an
edit to it is a developer stop (D37-17). The finding is the new launcher's reliance on it.

**Test gap:** `test_the_ems_authority_refusal_is_load_bearing`
(`tests/test_demo3_fixture_run_launcher.py:490-517`) arms the refusal with an empty directory only.
No test offers a git repository that is not EMS.

**Fix:** additive, in the launcher: verify the object chain itself instead of trusting the name.
Recompute the id of the commit read for the pin (`sha1(b"commit <len>\0" + raw)`), of each tree
walked to the authority path, and of the blob, and refuse `EMS_AUTHORITY_UNREADABLE` on any
mismatch. Add a test that builds a scratch repository with a replace ref and requires the refusal,
with a disarm and restore leg. Separately, put to the developer whether `core.useReplaceRefs=false`
should join `GIT_CONFIG_OVERRIDES`; that closes it at the source but edits a certified module.

## Warnings

### CR37-W1: `seal_document` has no location check, and `run_fixture` does not re-check before the write

**File:** `src/hayes_verify/demo3_fixture_run.py:657-679`, `:691-705`
**Reproduced:** yes (the second half with a simulated swap, not a real race)

**Issue:** The three output predicates run once, at the top of `run_fixture`. `seal_document` is a
public function that takes a `repository_root` and uses it only for the schema. Called directly it
writes under a protected tree:

```
output_refusal for it: OUTPUT_UNDER_PROTECTED_TREE
seal_document into <fake root>/evidence/demo1a_runs: completed kind=DEMO3_FIXTURE_RUN_TEST_ONLY_ARTIFACT
  files now under fake evidence: ['FIXTURE_RUN_TEST_ONLY_ARTIFACT.json']
```

Inside `run_fixture` the whole of `build_document` sits between the check and the write. If the
checked directory is replaced by a junction into a protected tree in that window, the write follows
it: `_confined_target` confines to the root it is given and knows nothing of protected trees.

```
run_fixture with the out dir swapped for a junction after the check: completed kind=DEMO3_FIXTURE_RUN_TEST_ONLY_ARTIFACT
  files now under fake evidence: ['FIXTURE_RUN_TEST_ONLY_ARTIFACT.json']
```

The certified writer discloses a swap window of one call. This one is a full acquisition, collection
and evaluation long.

**Fix:** run `_first_output_refusal` inside `seal_document`, on the same `root`, immediately before
`_confined_target`, and raise the same `FixtureRunRefusedError`. That closes the direct-call hole and
shrinks the window to the writer's own disclosed one. Add the swap as a named test.

### CR37-W2: A package is sealed over an acquisition run that was refused

**File:** `src/hayes_verify/demo3_fixture_run.py:226-231`, `:178-181`, `:533-538`
**Reproduced:** yes

**Issue:** `_manifest_shape_usable` requires each minimum count to be an `int` and nothing more.
Acquisition requires at least 1 and otherwise refuses the whole run
(`EVIDENCE_MINIMUM_COUNTS_UNUSABLE`). The entry never reads `acquisition_output["run"]`, and
`observation_binding_problems` is trivially clean when every class is empty. So the run completes:

```
zero ems run_fixture: completed kind=DEMO3_FIXTURE_RUN_PACKAGE {'run': ('RUN_REFUSED', 'EVIDENCE_MINIMUM_COUNTS_UNUSABLE'), 'statuses': ['CLASS_NOT_WALKED_RUN_REFUSED']} files: ['FIXTURE_RUN_PACKAGE.json']
negative ems run_fixture: completed kind=DEMO3_FIXTURE_RUN_PACKAGE {... 'RUN_REFUSED' ...} files: ['FIXTURE_RUN_PACKAGE.json']
```

The same shape exists on the bound inputs: `_read_bound_inputs` checks that `rows` is a list, so an
empty `rows` passes, the profile is unusable, the run is refused, and a document is still returned
(`design rows empty list: completed`). Under real authority nothing in the package shows it, because
every result stops at applicability before evidence is read; the only trace is a different
`fixture_corpus_sha256`. `FIXTURE_MANIFEST_UNUSABLE` and `BOUND_INPUT_UNREADABLE` both answered
"fine" for an input the next layer rejects outright.

**Fix:** add a chain position after acquisition that refuses unless
`acquisition_output["run"]["state"]` is the accepted state (read the constant from the acquisition
module), with its own code, driver and leg. Tighten the manifest check to `value >= 1`, and require
`rows` to hold exactly the 21 bound control ids.

### CR37-W3: The slot-naming check and the collector disagree on a case-variant `slot_id`

**File:** `src/hayes_verify/demo3_fixture_run.py:286-303`;
test `tests/test_demo3_fixture_run_entry.py:514-541`
**Reproduced:** yes

**Issue:** The entry lower-cases both sides (`named == {slot_id.lower()}`). The collector compares the
design slot id exactly (`named_slots == {slot_id}`, collectors line 457) and selects injected content
by exact slot id. A manifest whose `slot_id` is `s009_branch_protection` passes D37-06 and is then
unbound in the collector:

```
manifest slot_id: s009_branch_protection source: fixture:synthetic/s009_branch_protection/EV-0001
entry.source_slot_problems: []
collectors._slot_is_bound(manifest slot_id): False
build_document completed; 009: UNSUPPORTED ['EVIDENCE_MISSING']
```

The control fails closed, so this is not a fail-open. It is the check D37-06 was written to make
(refuse the run when a record does not name its own slot) answering "fine" where the collector says
otherwise. Every other `source` shape I tried agreed with the collector: non-string, `None`, list,
upper-case prefix, backslash separators, slot twice, slot only, empty after the prefix.

The agreement loop in the test varies `source` five ways but always takes `slot_id` from the clean
manifest and always calls the collector with that same value, so it cannot see this.

**Fix:** require `slot_id` to be a design slot id exactly (`slot_id in design_ids_exact`) before the
case-insensitive segment comparison, and add a case-variant `slot_id` row to the agreement loop.

### CR37-W4: Several inputs leave as a bare exception, not a refusal code

**File:** `src/hayes_verify/demo3_fixture_run.py:248-261`, `:385-397`;
`src/hayes_verify/fixture_package_launcher.py:73`, `:105`
**Reproduced:** yes for the first three; the last two are reasoned from reading

**Issue:** Each of these fails closed (nothing is written) but escapes the refusal vocabulary. In the
launcher that means a traceback with absolute paths on stderr and exit status 1, against the module
docstring's "Only a refusal code is ever printed: never a detail and never a path".

```
deeply nested manifest: RAISED:builtins.RecursionError
deeply nested criteria record: RAISED:builtins.RecursionError
design rows not objects: RAISED:builtins.TypeError: "'int' object is not subscriptable"
fixture_directory=None: RAISED:builtins.TypeError
launcher.main on the nested manifest: RAISED RecursionError ...; files in out2: []
```

- `_manifest_usable` and `_bound_inputs_readable` catch `ValueError` and friends but not
  `RecursionError`. The certified resolver's own parser lists it (`_DOCUMENT_PARSE_FAILURES`).
- `_bound_inputs_readable` checks that `rows` is a list, then `_acquire` indexes each row.
- Unreproduced: `resolve_real_applicability` catches `ValueError`, `RuntimeError` and `OSError`. A
  git call that exceeds the reader's 30 s limit raises `subprocess.TimeoutExpired`, which is none of
  those.
- Unreproduced: `seal_document` does not wrap an `OSError` from `_confined_target` or
  `target.exists()`; the certified `seal_package` maps both to `PACKAGE_WRITE_FAILED`.

**Fix:** add `RecursionError` to both predicates' `except` tuples; validate each design row's shape
inside `_read_bound_inputs`; in the launcher's `main`, catch `Exception` last and print a fixed
`{"refusal": "UNEXPECTED_FAILURE"}` line with `EXIT_REFUSED`, never the message.

### CR37-W5: The schema that enforces stamp discipline is whatever the caller's root holds

**File:** `src/hayes_verify/demo3_fixture_run.py:176-177`, `:324-338`, `:663`
**Reproduced:** yes

**Issue:** `_read_bound_inputs` only checks that the two schema files parse as JSON.
`_document_valid` then validates against whatever was parsed, read from `repository_root`, which is
an argument. A schema of `true` accepts everything:

```
_bound_inputs_readable with package schema == true: True
seal a seam-stamped document as PACKAGE_KIND under that root: completed kind=DEMO3_FIXTURE_RUN_PACKAGE
  same document under the real schema: refused:DOCUMENT_SCHEMA_INVALID
```

The result is a file named `FIXTURE_RUN_PACKAGE.json` whose 21 results are stamped `TEST_ONLY_SEAM`.
The launcher and the driver both pass the real root, so this needs a library caller with a doctored
root. It matters because `DOCUMENT_SCHEMA_INVALID` is the last line behind T-36-48, and here it is
compared against something the same caller supplies. The package schema and the three bound records
are hashed into the document, but the schema's own digest is not.

**Fix:** either pin the two schema digests as module constants and refuse `BOUND_INPUT_UNREADABLE` on
a mismatch, or enforce the one invariant in code as well: in `seal_document`, refuse unless every
`applicability_source` in the document agrees with `record_kind` and with the file name.

### CR37-W6: `Path.is_junction` does not exist on a supported interpreter

**File:** `src/hayes_verify/demo3_fixture_run.py:606-607`
**Reproduced:** no (the venv is 3.12.10; reasoned from reading)

**Issue:** `pyproject.toml:10` declares `requires-python = ">=3.11"`. `Path.is_junction` was added in
3.12. On 3.11 `_is_link` raises `AttributeError`, which `_output_root_unlinked` does not catch
(`OSError`, `ValueError` only), so every run and every `output_refusal` call ends in a traceback.
The certified writer's docstring (lines 23-27) records that this exact helper was avoided for this
reason and uses the reparse tag instead.

**Fix:** call `writer._is_reparse_link(path)`, which already covers symlinks and junctions on both
versions, and drop `_is_link`.

### CR37-W7: The comparison counts a result stopped at applicability as `live_reachable`

**File:** `tests/demo3_fixture_run_comparison_builder.py:171-178`
**Reproduced:** yes

**Issue:** D37-13 defines `live_reachable` as a result that got past applicability under EMS
authority. `observed_reason` infers that from the absence of one code, `EVALUATOR_NOT_INVOKED`. Three
of the four applicability stops do not carry that code, and neither does the misbound stop
(evaluators lines 363-375, 1021-1025):

```
  rule absent (expected content)   codes=['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] ... -> {'value': False, ...}
  malformed, stamped               codes=['APPLICABILITY_RECORD_MALFORMED'] source=EMS_AUTHORITY -> {'value': True, 'reason': 'APPLICABILITY_RECORD_MALFORMED'}
  misbound, stamped                codes=['APPLICABILITY_RECORD_MALFORMED'] source=EMS_AUTHORITY -> {'value': True, ...}
  extra key, stamped               codes=['APPLICABILITY_RECORD_MALFORMED'] source=EMS_AUTHORITY -> {'value': True, ...}
```

Such a result can reach a sealed package: probe 1 built one
(`misbound record under EMS stamp -> DEMO3_FIXTURE_RUN_PACKAGE EMS_AUTHORITY UNSUPPORTED ['APPLICABILITY_RECORD_MALFORMED']`).
Today the error is in the safe direction, because the expectation is 0 and any over-count trips the
D37-14 halt. The rule itself is wrong, and Phase 38 inherits it. The rule's test table
(`test_demo3_fixture_run_comparison.py:259-293`) has no row for an applicability stop without that
code, and `_planted_sources` (line 157) encodes the same inference.

**Fix:** count a result as reached only when the stamp is `EMS_AUTHORITY` and no code is a member of
`evaluators.APPLICABILITY_CODES`. Add the three rows above to the table.

### CR37-W8: The launcher's protected-tree refusal has no test

**File:** `tests/test_demo3_fixture_run_launcher.py:437-482`, `:520-571`
**Reproduced:** no (reasoned from reading; no test was run)

**Issue:** The launcher tests reach `OUTPUT_ROOT_ABSENT`, `OUTPUT_ROOT_IS_A_LINK`,
`PACKAGE_ALREADY_SEALED`, `FIXTURE_MANIFEST_UNUSABLE`, `EMS_AUTHORITY_UNREADABLE` and
`APPLICABILITY_STAMPS_NOT_UNIFORM`. None reaches `OUTPUT_UNDER_PROTECTED_TREE` through `main`. The
reason is sound (no test may name the real trees) but the effect is that the one refusal D37-12 names
first is proven only for the entry with a fake root, never for the command with its real constant.
A launcher that passed a different `repository_root` to `run_fixture` than to `output_refusal` would
pass every test in the file.

**Fix:** in one test, `monkeypatch.setattr(launcher, "REPOSITORY_ROOT", fake_root)` with the bound
files copied in, and drive `main` at `fake_root / "evidence" / "x"`, absent and present, with a
disarm leg on `entry._output_outside_protected_trees`.

## Info

### CR37-I1: A refusal detail carries manifest-controlled text

**File:** `src/hayes_verify/demo3_fixture_run.py:302`, `:529`
**Issue:** The slot refusal interpolates `evidence_record_id`, which the shape check only requires to
be text. Reproduced: `detail='record C:\\Users\\someone\\secret\\path.txt source does not name
exactly its own slot (1 in all)'`. The class docstring says a detail never carries a path.
`test_no_refusal_detail_carries_a_filesystem_path` checks only its own plants. The launcher prints
codes only, so nothing leaks today.
**Fix:** interpolate the id only when `collectors._record_id_is_well_formed(record_id)`, else a count.

### CR37-I2: The kind is decided from the 21 bound ids, not from exactly 21 records

**File:** `src/hayes_verify/demo3_fixture_run.py:264-279`
**Issue:** Extra entries are ignored. Reproduced: 21 real-stamped records plus a twenty-second stamped
`TEST_ONLY_SEAM` plus a junk key gives `DEMO3_FIXTURE_RUN_PACKAGE`. The evaluators read the same 21,
so no result is affected. Every stamp variant on a bound id was refused (lower case, list, `None`,
missing, mixed). Related, by design under D37-02 and recorded only so it is visible: the stamp is a
string a caller writes. Caller-authored records with `control_id`, `EMS_AUTHORITY` and
`RESOLVED_APPLICABLE` give a package with 10 PASS and 6 HUMAN_REVIEW_REQUIRED. The seam-isolation
sweep and the launcher's fixed argument surface are what stand behind that, not the entry.
**Fix:** `if set(applicability_records) != set(bound ids): return None`.

### CR37-I3: The manifest reader is lenient and the inputs are read twice

**File:** `src/hayes_verify/demo3_fixture_run.py:149-157`, `:250`/`:524`, `:258`/`:531`, `:334`/`:663`
**Issue:** `load_fixture` uses plain `json.loads`: a repeated member name is read last-wins and `NaN`
parses (reproduced: `provenance NaN: completed`). The corpus digest is over the parsed form, so two
different files can share one digest. The certified resolver refuses both for its own document (plan
22-10). Separately, the manifest, the three records and the schema are each read once for the check
and again for use. The digests themselves are sound: each is computed from the same bytes that are
parsed and used (`_read_bound_inputs`, one read per file), which is what D37-08 needs.
**Fix:** parse with `object_pairs_hook` and `parse_constant` refusals; read once and pass the result on.

### CR37-I4: `_acquire` silently drops a plain record filed under a supplied or unknown class

**File:** `src/hayes_verify/demo3_fixture_run.py:389-391`, `:408-421`
**Issue:** `_record_entry_usable` does not check `evidence_source_class`. `plain.setdefault(...)` adds
any class, and the loop then uses the supplied seam for the four supplied classes and never visits an
unknown one. The record still enters the corpus digest and `_observed_content`. Unreproduced; by
reading, the collector then reports an unknown or duplicated record for that slot, so it fails closed
per control. Also `zip(classes, _PROVIDER_KEYWORDS)` is not strict and `index == 0` couples the
repository envelope to tuple position.
**Fix:** require a plain record's class to be one of the first two classes in the shape check; use
`zip(..., strict=True)` and compare by class name.

### CR37-I5: `bindings.ems_pin` is not tied to the commit the applicability was read at

**File:** `src/hayes_verify/demo3_fixture_run.py:491`
**Issue:** The pin comes from the design record. The launcher resolves at
`resolution.CONFIRMED_EMS_PIN`. Nothing in `src` compares the two, or compares either with the
`ems_commit` in the citations; the schema only requires 40 hex characters. Equality holds today and
is pinned by `test_every_binding_digest_is_recomputed_from_the_committed_files`. Unreproduced.
**Fix:** in the launcher, refuse when any citation's `ems_commit` differs from the sealed `ems_pin`.

### CR37-I6: The matrix is driven by the package's rows; a missing control produces no `DIFFER`

**File:** `tests/demo3_fixture_run_comparison_builder.py:182-199`, `:206-220`, `:323`
**Issue:** `observed_matrix` iterates the package; a control only in the artifact is dropped, and
`compare_rows` marks only observed rows, so an expected control with no observation gets no mark.
`control_total` is the literal 21. If the dropped control is one of the five unsupported ones every
count still agrees and the D37-14 halt does not fire; the write is then stopped by the schema's
`minItems: 21`, not by the halt. The seam regime also never checks the artifact's stamp or kind.
Both sealed schemas pin 21 controls in order, so this cannot happen from the committed goldens.
Unreproduced. The halt itself does fire before any write
(`test_a_post_criteria_difference_halts_before_any_write`), and the derivation reads only the two
parsed documents.
**Fix:** refuse unless both documents list exactly `driver.CONTROL_IDS` in order, before deriving.

### CR37-I7: The wording sweep has gaps

**File:** `tests/demo3_fixture_run_comparison_builder.py:130-133`
**Issue:** Reproduced, each returning no problem: "The run complies with the standard",
"conformance achieved", "fully conformant", "scorecard", "ranked in the 90th percentile", "ratings",
"16 out of 21 controls passed", "an A+ result", "audit-ready", "pass rate 76". `\bscore\b` does not
match "scorecard", `percent(age)?\b` does not match "percentile", and `compl(y|ies|ied)` and
`conform\w*` are absent.
**Fix:** add `compl(y|ies|ied)`, `conform\w*`, `scorecard`, `percentile`, `ratings?`, `rank(ed|ing)?`,
`pass(ed)? rate`.

### CR37-I8: The launcher's argument surface is looser than its docstring

**File:** `src/hayes_verify/fixture_package_launcher.py:38-52`, `:86-87`
**Issue:** Reproduced: an unknown option exits 2 with a four-line usage message that echoes the
caller's argv (`argv echoed: True`), which is not "only a refusal code". Prefix abbreviations are
accepted (`--fixture`, `--out`, `--ems`). `--out-dir ""` becomes `Path(".")`, the working directory.
None of these admits applicability or a stamp.
**Fix:** `allow_abbrev=False`; override `parser.error` to print the fixed refusal line; refuse an
empty `--out-dir`.

### CR37-I9: `source_slot_problems` is not total and reads a missing `records` key as clean

**File:** `src/hayes_verify/demo3_fixture_run.py:293`
**Issue:** Reproduced: `{}` gives `[]` (no problems), and `{"records": None}` raises `TypeError`.
Neither is reachable through `build_document`, because the shape check runs first; it matters only if
that order changes or the public function is called alone.
**Fix:** `records = manifest.get("records") if isinstance(manifest, dict) else None`; return one
problem when it is not a list.

### CR37-I10: Small leftovers

**File:** `src/hayes_verify/demo3_fixture_run.py:596`, `:623-628`;
`src/hayes_verify/fixture_package_launcher.py:35`
**Issue:** `_output_root_exists` takes a `repository_root` it never uses (kept for a uniform
signature). The parents loop in `_output_root_unlinked` cannot refuse anything the first predicate
has not already refused, since a parent link into a protected tree makes the resolved output lie
under it. `EMS_AUTHORITY_UNREADABLE` is in no exported code tuple, so the launcher's refusal
vocabulary (entry codes, writer codes, its own) is not enumerable from one name.
**Fix:** export a `LAUNCHER_REFUSAL_CODES` tuple; note or drop the redundant loop.

## Known items

- **Launcher stdout ends in CRLF on Windows.** Handling is acceptable. `stdout_problems` admits
  exactly one carriage return and only in the final terminator, and has planted controls for a stray
  one. The sealed files are written in binary mode and are LF-only. Writing through
  `sys.stdout.buffer` would remove the special case; that is a preference, not a defect.
- **All 21 results refused at applicability under real authority.** Confirmed as the content of the
  golden (`['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT']`). Not a defect. CR37-C2 shows
  that code is not guaranteed to come from the real document.
- **Clean fixture content for 013 and 042 authored to the ruled values.** Disclosed as limitation
  `CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042`, pinned in the record and schema. I have no
  objection to the handling.

## What was probed and held

Recorded so a later reader knows these were tried, not skipped.

- Stamps: one flipped, one missing, one unrecognised, one lower case, one list, one `None`, a
  non-mapping record, 20 records, a list instead of a mapping, all unrecognised, an empty mapping.
  All refused `APPLICABILITY_STAMPS_NOT_UNIFORM` or returned `None` from `document_kind_of`.
- Output location: relative, `..`, case variants, trailing separator, trailing dot, trailing space,
  forward slashes, `\\?\` and `\\.\` prefixes, an alternate-data-stream suffix, the 8.3 short form.
  All refused `OUTPUT_UNDER_PROTECTED_TREE`.
- Determinism: the serialiser is `json.dumps(indent=2, sort_keys=True)` with ASCII escaping, written
  in binary mode. I found no clock, path, locale, listing-order or set-order input to the sealed
  bytes. Not probed beyond reading; the replay tests cover two hash seeds.
- Nothing is written before validation: `seal_document` validates first, and the certified writer
  refuses an existing target atomically at publish.

---

_Reviewed: 2026-10-10T09:38:54Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
