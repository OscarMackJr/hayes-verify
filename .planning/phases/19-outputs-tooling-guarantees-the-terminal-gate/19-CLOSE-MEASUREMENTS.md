# Phase 19 -- Close Measurements

Date: 2026-09-14. HEAD at measurement start: `5b3aa3744c983e0a17a3b6b8c340e5d20b5cec60`. Sections are
appended in order as each is measured; nothing here is carried forward from an earlier plan's
SUMMARY.

## A. D17-03 and D17-02 re-runs at Phase 19 close (D19-11)

Command 1, verbatim:

```
$ ./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check; echo "EXIT=$?"
{"added": [], "changed": [], "checked_at_head_commit": "5b3aa3744c983e0a17a3b6b8c340e5d20b5cec60", "claim_scope": "unchanged since the Phase 17 snapshot at 735d7fc77717357ac3d7ff8101e6606cbe42d7c2; identity to pre-milestone state remains UNRESOLVED (D17-01)", "file_count_now": 11, "file_count_recorded": 11, "manifest_recorded_at_head_commit": "735d7fc77717357ac3d7ff8101e6606cbe42d7c2", "removed": [], "status": "MATCH"}
EXIT=0
```

Command 2, with the path list printed from the constant rather than retyped:

```
$ ./.venv/Scripts/python.exe -c "import hayes_verify.demo0_execution_path_reconciliation as m; print('\n'.join(m.EVALUATE_CLOSURE_PATHS))"
src/hayes_verify/__init__.py
src/hayes_verify/cli.py
src/hayes_verify/collectors.py
src/hayes_verify/contracts.py
src/hayes_verify/evaluators.py
src/hayes_verify/orchestration.py
src/hayes_verify/provenance.py

$ git diff --quiet 85ddb92825ec5f6484c425fdd9d34ec68057b6d9 -- src/hayes_verify/__init__.py src/hayes_verify/cli.py src/hayes_verify/collectors.py src/hayes_verify/contracts.py src/hayes_verify/evaluators.py src/hayes_verify/orchestration.py src/hayes_verify/provenance.py; echo "EXIT=$?"
EXIT=0
```

Result, as measured: the committed `demo_0_evaluator_code_manifest.json` matches the live tree
(`status: MATCH`), and the tracked `evaluate` closure is byte-identical to `v2.1`'s
`85ddb92825ec5f6484c425fdd9d34ec68057b6d9` (`git diff --quiet` exits 0). Neither check reports a
difference, so there is nothing to record as `found` and nothing further was done to the tree.

MANIFEST_CHECK_STATUS: MATCH
MANIFEST_CHECK_EXIT: 0
CLOSURE_DIFF_EXIT: 0

## B. Regeneration at close

1. The committed `generated/demo/demo_0_summary.json` and
   `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` were copied to a scratch directory
   before either CLI ran.
2. `./.venv/Scripts/python.exe -m hayes_verify.demo0_summary` (`EXIT=0`), then
   `./.venv/Scripts/python.exe -m hayes_verify.demo0_report` (`EXIT=0`).
3. The old and new summaries were compared through `strip_volatile_fields`, additionally ignoring
   `hayes_verify_commit`, `reconciliation_evidence.hayes_identity.commit`, and the matching
   `key_provenance` citation (none of the `key_provenance` entries embed the commit value itself,
   only a pointer/command string naming where it is read from, so no further entry needed removal).
4. The old and new reports were compared through `mask_volatile_claims`, additionally masking the
   rendered Hayes commit claim (`generated/demo/demo_0_summary.json#/hayes_verify_commit`).

Differing pointers, verbatim (summary comparison):

```
/reconciliation_evidence/counter_evidence/2/commands/0/command
/reconciliation_evidence/counter_evidence/3/commands/0/command
```

Both are the `MERGES` and `PUSHES` counters' own `commands[0].command` narration strings, which
embed the live `head_commit` and the resulting walked-commit count
(`hayes_verify.demo0_summary`'s `measure_pushes`/`measure_merges`, per `19-07-SUMMARY.md`'s "the
PUSHES/MERGES commit walk this plan's real seeded builds re-run each time"). HEAD moved from
`de218c681ae74095f1c22fa4670e35a5a15a91d8` (the committed summary's build-time HEAD, itself already
stale relative to the intervening `19-07` commits) to
`5b3aa3744c983e0a17a3b6b8c340e5d20b5cec60` between the two builds; the walked-commit count moved
from 378 to 384 accordingly (0 merge commits in both). This is the same field the
`VOLATILE_FIELD_POINTERS` allowlist exists to cover in kind -- a build-time-dependent narration
string -- but the allowlist is pinned to exact JSON pointers under `reconciliation_evidence` for
`built_at_utc` and the EMS dirty-path fields, and does not currently name
`counter_evidence[*].commands[*].command`. This difference is recorded here as required rather
than absorbed into the allowlist or treated as a fix target: this plan's prohibitions forbid
fixing a byte-identity or manifest difference, and widening the volatile allowlist is a Task 1
finding to disclose, not an in-scope code change under this plan's file list. Both counters'
`value` (0) and `rung` (2) are identical between builds; only the narration text moved. The
report shows the identical drift as plain diffed text at the same two command lines (not a
`(source: ...)` citation, so `mask_volatile_claims` does not touch it, and it was not additionally
masked).

New terminal block, as regenerated:

- `DEMO_0_STATUS`: `BLOCKED`
- `BLOCKING_REASON`: `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`
- `SOURCE_CONTROL_SEMANTICS_CHANGED`: `0` (rung 1)
- `LIVE_ASSESSMENTS_EXECUTED`: `UNRESOLVED` (rung 3)
- `EXTERNAL_REPOSITORIES_MODIFIED`: `0` (rung 2)
- `PUSHES`: `0` (rung 2)
- `MERGES`: `0` (rung 2)

Existing evaluator and control semantics unchanged: yes. Derived from § A's two exit statuses
(`MANIFEST_CHECK_EXIT=0`, `CLOSURE_DIFF_EXIT=0`, `MANIFEST_CHECK_STATUS=MATCH`) and the
regenerated `SOURCE_CONTROL_SEMANTICS_CHANGED` counter (`0`).

SEMANTICS_UNCHANGED: yes

## Task 1 third verify (T-19-50) -- re-run and porcelain check

`PHASE19_CLOSURE_COMMITS` (`git log --format='%h' 1f1d46ed45..HEAD -- <EVALUATE_CLOSURE_PATHS>`):
empty -- no Phase 19 commit touched the tracked evaluate closure.
