---
phase: 76-results-contract-schema-read-model-labels
plan: 07
subsystem: demo5-labels
tags: [G76-01, G76-04, D5LABEL-01, D5LABEL-02, D5READ-01, D5GOV-01, D76-17, R76-P2, R76-P3, gap-closure]
requires:
  - "76-04: demo5_labels (run_label, evidence_origins), tests/demo5_run_fixtures.py"
  - "76-06: demo5_read_model.build_results, tests/test_demo5_read_model.py"
  - "76-GAP-RULINGS.md: G76-01, G76-04"
provides:
  - "src/hayes_verify/demo5_labels.py: _replaced_by_retained_set (per cited record, by digest); _kind_and_version_match, _authorization_id_well_formed, CONSUMPTION_RECORD_KIND, CONSUMPTION_SCHEMA_VERSION"
  - "tests/demo5_run_fixtures.py: partial_retained_run, S039_ONLY_BINDINGS, RECORD_KIND"
affects: [76-08, 76-09, 77, 78]
tech-stack:
  added: []
  patterns: ["evidence origin decided per cited entry from its own digest", "case c only from a record shaped like the one the run service writes"]
key-files:
  created: []
  modified:
    - src/hayes_verify/demo5_labels.py
    - tests/demo5_run_fixtures.py
    - tests/test_demo5_labels.py
    - tests/test_demo5_read_model.py
    - tests/test_demo5_purity.py
    - tests/suite_shards.json
decisions:
  - "G76-01 applied as ruled (\"Per record, by digest (Recommended)\", amends D76-17)"
  - "G76-04 applied as ruled (\"Tighten: kind, version, id pattern (Recommended)\", amends R76-P2's well-formedness)"
  - "agent picks (not rulings): R76-P3 and the workflow-slot rule kept beside G76-01; per-cited-entry decision; AUTHORIZATION_ID_PATTERN imported; accepted kind and version as pinned constants; partial set via a pytest.MonkeyPatch() instance"
metrics:
  completed: 2026-12-08
  tasks: 3
  files: 6
---

# Phase 76 Plan 07: Per-record evidence origin by digest and a strict consumption record Summary

Evidence origin is now decided per cited record, by digest (G76-01). A cited record counts as
`target-fetched` only when its cited `content_sha256` differs from the base fixture record's digest,
so a retained set that serves only S039 labels 033 and 042 `synthetic fixture`, both with and
without the set, and the build no longer refuses with ORIGIN_RETAINED_DISAGREES (CR-01 closed).
Case c of the run label is now reached only from a consumption record that has the committed v6.7
record's `record_kind` and `schema_version` and a strict authorization id (G76-04). The WR-04
injected record therefore reads case b (WR-04 closed). The three label strings are byte-unchanged.

## Commits

| Step | Commit | Paths |
|------|--------|-------|
| Code (Tasks 1-3) | `ae2e2e1f28` `fix(76-07): evidence origin per record by digest; consumption record kind, version and id shape (G76-01, G76-04)` | `M` exactly: `src/hayes_verify/demo5_labels.py`, `tests/demo5_run_fixtures.py`, `tests/suite_shards.json`, `tests/test_demo5_labels.py`, `tests/test_demo5_purity.py`, `tests/test_demo5_read_model.py` |
| SUMMARY | `docs(76-07): summary` (this file, alone) | `.planning/phases/76-results-contract-schema-read-model-labels/76-07-SUMMARY.md` |

Porcelain after the code commit: **266** (PORC0 266).

## Rulings applied (verbatim selected labels)

- **G76-01**, selected "Per record, by digest (Recommended)". It amends D76-17.
- **G76-04**, selected "Tighten: kind, version, id pattern (Recommended)". It amends R76-P2's
  well-formedness.

## Pre-registered figures (compared, never measured first)

Every figure that the tests reach reproduced the dispatch values:

- S039-only terminal `SEALED`, reason_code null.
- The index's retained ids are `["EV-0019"]`.
- Digest-differs for 033/EV-0017, 039/EV-0018, 039/EV-0019 and 042/EV-0020 is
  `(False, False, True, False)` on the S039-only run and `(True, False, True, True)` on the full set.
- The per-run rule gave 033 `target-fetched` and, with the set, ORIGIN_RETAINED_DISAGREES. These
  are the RED lines below.
- The read-model rows are identical to `PLAIN_ROWS`, with run_state `R014` and run_label case
  `unmatched`.
- The committed record has kind `V67_RISKMVP_CONSUMPTION`, schema_version 1 and 7 keys. Its id
  passes the strict check.
- Shard-1 196 and unsharded 9852 before the recount. Porcelain 266.

## Task 1: per-record evidence origin (G76-01, D5LABEL-02)

**RED** (`76-07-t1-red.txt`, src unchanged, `5 failed, 36 deselected`; all assertion failures, none an import or fixture error):

- `test_a_partial_retained_set_labels_only_the_records_it_replaced`:
  `AssertionError: True` / `assert 'target-fetched' == 'synthetic fixture'`. This is 033 under the
  per-run rule, with the retained set `None`. The digest-differs and retained-id assertions above it
  passed.
- `test_no_synthetic_only_result_is_presented_as_about_the_target`:
  `AssertionError: ('EMS-CTRL-033', 'target-fetched')`.
- `test_the_phase_75_origin_rule_contrast`: `AssertionError: EMS-CTRL-033` /
  `assert 'target-fetched' == 'synthetic fixture'`.
- `test_the_per_record_origin_rule_is_load_bearing`: the armed assertion failed:
  `['target-fetc...rget-fetched'] == ['synthetic f...etic fixture']`.
- `test_a_partial_retained_set_builds_with_and_without_the_set`:
  `LabelRefused: ORIGIN_RETAINED_DISAGREES: the retained set gives other origins for
  ['EMS-CTRL-033', 'EMS-CTRL-042']`. This is CR-01 reproduced.

**GREEN.** `_replaced_by_retained_set(record, cited_sha256)` returns True exactly when the cited
digest differs from `sha256(content_text UTF-8)`. `_cited_kind` applies it to each cited entry's own
digest, called by its module-global name at call time. `evidence_origins` passes the base records,
and `_retained_origins` is unchanged. Task 1 verify: `exit=0`, `41 passed in 14.69s`. The helper
grep printed `1`, the rebinding grep `0`, and ruff `All checks passed!`.

**Disarm (in memory, `monkeypatch` parameter, `setattr` then `monkeypatch.undo()`).**

- Disarmed, with `_replaced_by_retained_set` replaced by a stand-in returning True: on the
  S039-only run, 033 and 042 read `target-fetched`, and the with-set call raised
  `ORIGIN_RETAINED_DISAGREES`.
- Restored: 033 and 042 read `synthetic fixture`, and the with-set call returns the same origins.

Both flips were observed: the test asserts each one and passed.

**Plant.** On the full retained package, EV-0017's cited digest was set to the base record's digest.
It was asserted to differ beforehand. 033 then went from `target-fetched` to `synthetic fixture`.

**Never-clause.** The appended check ran over the plain, full-retained and S039-only runs, with and
without the set where a set exists. The retained ids come from the index's `ORIGIN_RETAINED`. It
checks 97 control readings (`21 + 2*18 + 2*20`). The original `seen == 21 + 18` assertion and its
loop are unchanged.

**Unchanged and passing:**

- `test_the_measured_shape_fixture_reproduces_the_v67_origin_split`: no diff hunk inside it.
- `test_every_row_carries_its_evidence_origin`: no diff hunk inside it.

The 14/2/1/4 split holds.

### Named change 1: the final leg of `test_the_phase_75_origin_rule_contrast`

Before:

```python
    planted = {**plain_manifest, "retained_set_sha256": PLANTED_DIGEST}
    assert planted["retained_set_sha256"] is not None
    flipped = labels.evidence_origins(plain_package, planted, plain_fixture)
    for control_id in TARGET_ONLY:
        assert flipped[control_id] == "target-fetched", control_id
```

After:

```python
    planted = {**plain_manifest, "retained_set_sha256": PLANTED_DIGEST}
    assert planted["retained_set_sha256"] is not None
    digest_only = labels.evidence_origins(plain_package, planted, plain_fixture)
    for control_id in TARGET_ONLY:
        assert digest_only[control_id] == "synthetic fixture", control_id
    changed_package = copy.deepcopy(plain_package)
    for control_id, record_id in TARGET_CITATIONS:
        entry = _cited_entry(changed_package, control_id, record_id)
        original = entry["content_sha256"]
        entry["content_sha256"] = _one_character_changed(original)
        assert entry["content_sha256"] != original, control_id
    assert changed_package != plain_package
    flipped = labels.evidence_origins(changed_package, planted, plain_fixture)
    for control_id in TARGET_ONLY:
        assert flipped[control_id] == "target-fetched", control_id
    nulled = labels.evidence_origins(changed_package, plain_manifest, plain_fixture)
    assert plain_manifest["retained_set_sha256"] is None
    for control_id in TARGET_ONLY:
        assert nulled[control_id] == "synthetic fixture", control_id
```

The leg's earlier assertions (phase_75, phase_76, retained_76) are unchanged. Against BASE, the only
removed lines in `tests/test_demo5_labels.py` are this leg's `flipped = ...` line and the
never-clause test's signature line, which gained the `partial_replay` parameter.

## Task 2: consumption-record kind, version and id shape (G76-04, D5LABEL-01)

**Closures, measured before any edit and after the import** (`closure-before.txt`, `closure-after.txt`):

- `demo5_labels` equals its pin before and after.
- `demo5_read_model` equals its pin before and after.
- `closure_pin_problems` is `[]` for both, and the two measurement files are byte-identical.

`hayes_verify.run_service_request` was already in both pinned closures. The only edit to
`tests/test_demo5_purity.py` adds it to `ALLOWED_FIRST_PARTY`. No `CLOSURE_PINS` entry changed.

**RED** (`76-07-t2-red.txt`, src unchanged):

- `test_a_record_of_another_kind_version_or_id_shape_gives_case_b`:
  `AssertionError: record_kind ANYTHING`. The plant reached `'case': 'authorized'`.
- `test_the_consumption_well_formedness_rule_is_load_bearing`: the WR-04 plant reached case c,
  with `authorization_id` `'X\n\n# Authorized live assessment'`.
- `test_a_malformed_consumption_record_gives_case_b_through_the_read_model`:
  `{'case': 'authorized'} != {'case': 'unmatched'}`. The text was
  `'Authorized run under X\n\n# Authorized live assessment, target ...'`.

`test_the_accepted_kind_and_version_are_the_committed_records` failed with an `AttributeError` (no
constant yet). It is a pin test and is not counted as RED.

**GREEN.** The new well-formedness checks:

- `_kind_and_version_match`: record_kind equals `CONSUMPTION_RECORD_KIND`, and schema_version is an
  int, not a bool, equal to `CONSUMPTION_SCHEMA_VERSION`.
- `_authorization_id_well_formed`: `re.fullmatch(request_contract.AUTHORIZATION_ID_PATTERN, ...)`
  matches, and there is no case-insensitive `\blive\b`.

`_well_formed` keeps its key-set and type checks, then calls both helpers by their module-global
names. No refusal was added.

Task 2 verify:

- `exit=0`, `55 passed in 6.70s`.
- The helper grep printed `7` (at least 5 required).
- The old-kind grep on the fixture module printed `0`.
- The label-text grep printed `3`.
- ruff printed `All checks passed!`.

**The nine plants.** Each was asserted to differ from the record and written under `tmp_path`. Each
observed case b, and case b again when combined with a commit_sha changed by one character. None
gave LABEL_CONSUMPTION_TARGET_DIFFERS.

| Plant | Field and value | Observed | With other commit |
|---|---|---|---|
| 1 | record_kind `ANYTHING` | case b | case b |
| 2 | record_kind `DEMO5_SYNTHETIC_AUTHORIZATION_RECORD` | case b | case b |
| 3 | schema_version `999` | case b | case b |
| 4 | schema_version `2` | case b | case b |
| 5 | authorization_id `X\n\n# Authorized live assessment` (WR-04) | case b | case b |
| 6 | authorization_id `RSA-DEMO5-TEST-01\n` | case b | case b |
| 7 | authorization_id `RSA-DEMO5-LIVE-01` | case b | case b |
| 8 | authorization_id `RSA-DEMO5-*TEST*` | case b | case b |
| 9 | authorization_id `rsa-demo5-test-01` | case b | case b |

With the unplanted matching record, the label is case c with `RUN_LABEL_AUTHORIZED` formatted from
it. `RSA-DEMO5-TEST-02` also gives case c.

**Disarm (in memory, `monkeypatch` parameter):**

- **Both helpers disarmed.** With each replaced by `_accept`, the WR-04 plant reached case c. Its
  text contains `X\n\n# Authorized live assessment` verbatim. After `monkeypatch.undo()` it read
  case b.
- **Kind check only.** With only `_kind_and_version_match` disarmed, the kind-only plant
  (`ANYTHING`) reached case c, and read case b after undo. The plant passes
  `_authorization_id_well_formed`.
- **Id check only.** With only `_authorization_id_well_formed` disarmed, the id-only plant
  (`RSA-DEMO5-LIVE-01`) reached case c, and read case b after undo. The plant passes
  `_kind_and_version_match`.

Every flip was observed both ways.

**Pin.** `test_the_accepted_kind_and_version_are_the_committed_records` reads the committed record
only through `store.V67_CONSUMPTION_RECORD_NAME`. It checks that:

- the record's kind equals `labels.CONSUMPTION_RECORD_KIND` and `runs.RECORD_KIND`;
- schema_version is an int equal to `labels.CONSUMPTION_SCHEMA_VERSION`;
- both helpers accept the record.

**Read model.** Through `build_results`, the WR-04 record gives a run_label equal to the unmatched
label, and the text contains neither `#` nor a newline.

**Unchanged and passing** (no edits to these tests):

- `test_a_malformed_or_non_matching_record_gives_case_b`, with `len(plants) == 7` kept;
- `test_the_run_label_has_three_cases`;
- `test_the_run_label_is_load_bearing`;
- `test_no_label_uses_the_word_live`;
- `test_the_committed_v67_consumption_record_has_the_label_shape`.

### Named change 2: `tests/demo5_run_fixtures.py`

Before:

```python
SYNTHETIC_RECORD_KIND = "DEMO5_SYNTHETIC_AUTHORIZATION_RECORD"
...
        "record_kind": SYNTHETIC_RECORD_KIND,
```

After:

```python
RECORD_KIND = "V67_RISKMVP_CONSUMPTION"
...
        "record_kind": RECORD_KIND,
```

The literal was measured from the committed record. It is not imported from `demo5_labels`.

## Task 3: shard recount, governance verify set, demo0 after-run

**Recount.** `tests/suite_shards.json` was saved as `suite_shards.json.before.bytes`. A collect-only
over shard-1's whole file list gave `203 tests collected` (`collect-shard-1.txt`). The list includes
`tests/test_v67_outcome_record.py`, which was collected but not run, as in 76-06.

- shard-1 `collected` went from 196 to **203**. The delta of +7 is 5 new label tests and 2 new
  read-model tests.
- `unsharded_collected` went from 9852 to **9859**.

The file was written by code with `json.dumps(..., indent=2) + "\n"` and `newline="\n"`. The sum
check prints `True`. `tests/suite_estimates.json` was not edited.

**Governance verify set.** The exit file reads `0` and the summary line is
`947 passed in 356.93s (0:05:56)` (`76-07-verify.txt`, `76-07-verify.exit`). It was run at the
committed state; see Deviation 1.

**demo0 after-run.** It ran in the background after the verify set, as one process, at commit
`ae2e2e1f28`.

- **Baseline files.** Both were present and unedited before and after the run:
  - `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/7603/76-03-demo0-before-ids.txt`:
    `9cfd758edf03e489362fe160c92841c975062361e129f07afb649e3552b88eb4`
  - `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/7603/76-03-demo0-files.txt`:
    `994776303119fad2ec49cdc04250dff847f05477f31cd5ea4ac296ea37529556`
- **After-run.** Exit `1`, with `5 failed, 1146 passed in 3282.31s (0:54:42)`
  (`76-07-demo0-after.txt`). The failing ids (`76-07-demo0-after-ids.txt`) are the three baseline
  ids plus the two ruled env-bound determinism ids:
  - `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
    (baseline)
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
    (baseline)
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` (baseline)
  - `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`.
    It failed by `subprocess.TimeoutExpired: Command '[...python.exe', '-m',
    'hayes_verify.demo0_summary', '--output', ...]' timed out after 780 seconds`.
  - `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`.
    It failed by the same `subprocess.TimeoutExpired ... timed out after 780 seconds`.

  Both determinism ids are allowed under the 76-03 ruling "Commit 76-03; carry as env-bound debt
  (Recommended)", because each failed by `TimeoutExpired`.
- **Subset check.** `new []`, `subset_exit=0`.

## Agent picks (not rulings)

- **R76-P3 kept beside G76-01** (agent pick (not a ruling)). A cited record counts as fetched only
  when all three conditions hold:
  - the manifest's `retained_set_sha256` is non-null;
  - the record's slot is in `run_service_retained.WORKFLOW_SLOTS`;
  - its cited digest differs from the base record's digest.

  A differing digest while either of the other two fails reads `synthetic fixture`. No refusal was
  added.
- **The decision is per cited entry**, on that entry's own `content_sha256` (agent pick (not a ruling)).
- **`AUTHORIZATION_ID_PATTERN` is imported** from `run_service_request`, not retyped (agent pick
  (not a ruling)). The word check is `\blive\b`, case-insensitive, the same predicate as
  `test_no_label_uses_the_word_live`.
- **The accepted kind and version are constants** in `demo5_labels`, pinned to the committed record
  by a test (agent pick (not a ruling)).
- **The partial set is built on a `pytest.MonkeyPatch()` instance** named `narrow`, undone in
  `finally` (agent pick (not a ruling)). This follows the precedent of
  `test_run_service_retained_gaps._set`. `tests/run_service_retained_stage1.py` was not edited.
- **The `demo5_labels` docstrings avoid the bare word in prose**, saying "the word D76-13 bans"
  instead (agent pick (not a ruling)). The only occurrences are the mandated regex and a test
  function's name.

## Deviations from Plan

1. **The code commit came before the verify run and the demo0 run** [Rule 3, blocking]. The first
   governance verify run, with src uncommitted, exited `1` with `1 failed, 946 passed in 365.86s`
   (`76-07-verify-precommit.txt`). The one failure was
   `tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob`:
   `AssertionError: ['src/hayes_verify/demo5_labels.py']`.

   This is the test's documented hazard. Its docstring says "fails if a tracked src file differs
   from HEAD (an uncommitted TDD GREEN step ...); commit src before running the crash matrix". At
   BASE the working tree has no src edit, so it passes there, and this is not a regression. The
   step-4 commit was made first, gated by ruff and the line-length test (`8 passed`). The whole
   verify set was then re-run at the commit and passed (`947 passed`, exit 0). The demo0 after-run
   followed.
2. **The commit message was passed with `-F`.** The first `git commit -- <paths> -m ...` call put
   `-m` after `--`, and git refused it as a pathspec, so nothing was committed. The retry passed the
   message from a scratch file before `--`.
3. **A backspace-byte slip, caught before any test ran.** Writing the `\blive\b` regex through a
   heredoc produced backspace bytes (0x08). They were replaced with `\b` by a byte-level script,
   and a grep confirmed 0 such bytes in every edited file.

## Known Stubs

None.

## Threat Flags

None. The change adds no file, network or clock surface. The demo5 closures are unchanged.

## Requirements

No requirement is ticked here. Tracking is written by hand by the orchestrator.

## Self-Check: PASSED

- All six modified files exist, and commit `ae2e2e1f28` is in `git log --all`.
- The SUMMARY has no placeholder left. It is committed alone as `docs(76-07): summary`.
