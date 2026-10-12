---
phase: 38-closing-gate-run-request-blocking-ruling
reviewed: 2026-10-12
depth: deep (focused, round 3)
findings:
  critical: 0
  warning: 3
  info: 3
  total: 6
status: issues_found
---

# Phase 38: Code Review Report, Round 3 (post-ruling files)

Scope: `tests/test_demo3_run_request_ruling_record.py`, `docs/demo3/RUN_REQUEST_RULING_RECORD.json`
and `.schema.json`, the diff `728b4d5aa4..HEAD` of `.planning/REQUIREMENTS.md` and
`tests/suite_shards.json`, with `tests/demo3_run_request_ruling_builder.py` and
`tests/demo3_run_request_gate.py` in context. HEAD at review: `1a5b234582`. R = `d667f67bda`,
K = `565dd1c750`. No pytest was run; probes were in-memory scripts under the OS temp directory.
Nothing in the repository was modified except this file.

## Answers to the questions

**1. Fidelity: faithful, no Critical.** I extracted question, options, selection, notes and
provenance for all 11 sections from `git show d667f67bda:<checkpoint>` with an independent regex
(not the gate parser) and compared them with the record: 11 of 11 sections match on all five
fields. The sha256 in the record (`6655ae5c...6eae`) equals the sha256 of the blob at R and of the
working-tree file. Kinds are all `OFFERED_OPTION`; ruled values are the label mapping of the
selections. OWNER: `Decline to give approval`, `APPROVAL_DECLINED`, slot `UNBOUND` with value
`<OWNER as ruled>`; no approval words are bound anywhere. The words "approv", "authoriz" and
"permit" appear in the record only as the OWNER question text, the `APPROVAL_DECLINED` and
`NO_RUN_AUTHORIZED` values, and the draft's own negations/`Would permit` heading (see IN-02).
`authorization_status` is `NO_RUN_AUTHORIZED`; `bound_draft.status` is `NOT_APPLIED`; the
statements say no run is authorized and the draft is not applied. Schema probe: setting
`status=APPLIED`, or binding the OWNER slot while declined, is rejected (1 schema error each).

**2. Binding: the code is real, the tests prove only part of it.** `binding_problems` in-memory
probes (all against the committed record):

| Altered input | Output |
|---|---|
| none | `[]` |
| ruling commit = K | other paths changed (ROADMAP, STATE), did not change checkpoint, sha differs, HEAD blob differs, disk differs, rebuild fails |
| ruling = HEAD | changed another path (38-11-SUMMARY.md); did not change checkpoint |
| ruling = a merge commit (25d92e47) | "2 parents, not exactly one" plus other-path and unreadable-blob problems |
| ruling = a commit of a non-ancestor branch | "not an ancestor of HEAD" plus 2 parents, other paths |
| ruling = `0*40` | "ruling commit cannot be read" (early return) |
| digest altered | sha256 differs; record differs from rebuild |
| ruled_value / request sha / authorization_status altered | "differs from a rebuild" only |
| packet commit = R or HEAD | "not the ruling commit's parent or its ancestor" |
| skeleton commit as ruling (diff_tree_blobs patched to look checkpoint-only) | digest, disk, packet-ancestor and "carries no ruling; nothing is built" |

Per condition, whether the test file proves it:

- (a) not an ancestor: asserted only on the happy path (`is_ancestor(R, HEAD)`). No planted control.
- (b) more than one parent: only `len(parents) == 1` on R. No planted control.
- (c) other paths: only `sorted(changed) == [checkpoint]` on R. The K plant in test 3 trips it, but
  the test asserts `!= []` and does not say which condition fired.
- (d) digest: planted (`drifted`), asserted via `binding_problems != []`.
- (e) rebuild equality: asserted on the happy path (`raw == canonical_text(rebuilt)`); the drifted
  control fires both (d) and (e) and cannot isolate (e).
- (f) record present while not performed: planted with `build_from_commits(K)` and the parent of R
  raising `CheckpointNotPerformedError`; the `early` record is rejected, again for many reasons.

See WR-02: gutting `_history_problems` to return `([], parents)` leaves every test green.

**3. Rebuild stability (CR38R2-W1): NOT fixed; carried defect.** `build_from_commits` reads the
packet, request and draft from commit K. But it calls `build_ruling_record`, which calls
`g.record_problems`, which compares the checkpoint header with `render_checkpoint_skeleton()`, and
that embeds the sha256 of `REQUEST_PATH` and `draft.DRAFT_PATH` read from the working tree
(`gate:982-983`). Probe: appending one byte to a copy of the request, or of the draft, and pointing
the gate at it gives `["the record cannot be rebuilt from the named commits: record: header differs
from the skeleton's header"]`. Under any later edit (or line-ending change in a checkout) of
`docs/demo3/RUN_AUTHORIZATION_REQUEST.json` or `RUN_AUTHORIZATION_DRAFT_AMENDMENT.md`, the binding
test goes red. It is fail-closed (a false red, never a false green), but it ties a binding
statement about commits R and K to unrelated working-tree files. It is a defect, not accepted debt:
neither 38-10 nor 38-11 summary names CR38R2-W1. See WR-01.

**4. Schema: sound.** `schema == build_ruling_schema()` is True. `Draft202012Validator` on the
committed record: 0 errors. `open_object_problems(schema)` is `[]`; a walk found no object-with-
properties lacking `additionalProperties: false`. Injecting `undeclared_key` at all 21 dict nodes of
the record: all 21 rejected. Both JSON files: no CR byte, end with exactly one `\n`
(`git ls-files --eol`: i/lf w/lf).

**5. REQUIREMENTS.md: clean.** The diff is exactly four lines: the `GATE-01` and `GATE-02` list
lines (`[ ]` to `[x]`, continuation lines untouched) and their two traceability rows
(`Pending` to `Complete`). The file was all-LF before (0 CR at 728b4d5aa4) and is all-LF now. The
GATE-02 tick matches the plan's three conditions: REQUEST ruled (`REQUEST_RUN_A`), R exists
(single-parent, checkpoint-only), `binding_problems == []` (my probe: `[]`); the third condition
was run by the executor, I did not run pytest. `suite_shards.json` gains exactly one line, the new
test file, in the same shard group as its sibling ruling-builder test.

**6. Hygiene: clean.** No `monkeypatch` anywhere in the new test; no line over 100 columns; imports
are `copy hashlib json typing pytest jsonschema` and project modules, none network-capable; no
write of any kind (no `open`, `write_*`, `tmp_path`): the test only reads; file assigned in
`tests/suite_shards.json`.

## Critical Issues

None.

## Warnings

### CR38R3-W1: The binding rebuild still reads the working tree (CR38R2-W1 unfixed)

**File:** `tests/demo3_run_request_gate.py:978-983, 1078-1080` via
`tests/demo3_run_request_ruling_builder.py:212`
**Issue:** see answer 3. Triggering input: any byte change to the working-tree request record or
draft amendment. Observed: `binding_problems` reports "cannot be rebuilt ... header differs"; test
1 and its siblings that rebuild go red. Expected: the rebuild uses only the blobs at K and R.
Confirmed by probe. Fail-closed; no false pass.
**Fix:** in the build path, render the expected header from the shas of the request and draft
blobs just read at `packet_commit` (pass them into a variant of `record_problems`), or compare only
the unruled blocks there. Alternatively record it as accepted debt with the exact trigger.

### CR38R3-W2: The history conditions (a), (b), (c) of `binding_problems` have no negative control

**File:** `tests/test_demo3_run_request_ruling_record.py:69-93, 103-111`
**Issue:** the ROADMAP criterion is "any record built from it is bound to that ruling commit and
cannot exist without it". Conditions "ancestor of HEAD", "exactly one parent" and "changes only the
checkpoint path" are asserted directly on R (happy path) and inside `binding_problems`, but no test
plants a record that violates exactly one of them and sees `binding_problems` fire. The only plant
for the whole function (`early` = K, `drifted` digest) is overdetermined: K is rejected by the
digest, HEAD-blob, disk and rebuild checks as well. Reading: if `_history_problems` returned
`([], parents)`, no test would fail. My probes show the code is correct today; the test does not
prove it stays so.
**Fix:** add controls with an in-memory record citing (a) a non-ancestor commit, (b) a merge
commit, (c) a commit touching other paths whose checkpoint blob is also cited, and assert the
specific message ("not an ancestor", "parents, not exactly one", "changed a path other than"). Use
`monkeypatch`-free stubs of `reader` functions or commits already in history.

### CR38R3-W3: The "authorizes nothing" test will go red at the planned adoption step

**File:** `tests/test_demo3_run_request_ruling_record.py:222-235`
**Issue:** it reads the working-tree `CLAUDE.md` and asserts `applied_problems == []`. The draft
text itself says applying an adopted amendment belongs to "a later milestone's opening, append-only"
and SCOPE was ruled `DRAFT_ADOPTED_AS_DRAFTED`. When that append is made, this test (and the
sibling draft tests) fail. Fail-closed and arguably intended, but it is a known future red with no
note in the test saying which edit is legitimate, so the next milestone must edit or delete a test
to proceed. Triggering input: CLAUDE.md gaining any `APPLIED_MARKERS` string. Confirmed by reading.
**Fix:** add a docstring/comment naming this as the expected retirement point, or key the assertion
to the milestone (assert "not applied" only while no adoption record exists).

## Info

### CR38R3-I1: Planted controls that are true by construction

**File:** `tests/test_demo3_run_request_ruling_record.py:91-92, 135-138`
**Issue:** `raw != canonical_text(drifted)` and `canonical_text(altered) != canonical_text(record)`
hold for any altered copy; they prove nothing about the checks. Only the `binding_problems(drifted)
!= []` line is a real control. **Fix:** drop the tautologies or replace them with
the specific-message assertions of CR38R3-W2.

### CR38R3-I2: The rendered draft text reads close to a permission

**File:** `docs/demo3/RUN_REQUEST_RULING_RECORD.json:52`
**Issue:** `text_lines[6]` reads "Would permit, exactly once. One run of candidate Run A against
<target> at <sha>, owner approval evidenced by "<OWNER as ruled>"". Three of four slots are bound;
the owner slot stays literal. It is bracketed by the banner (`AGENT DRAFT -- NOT ADOPTED`),
`status: NOT_APPLIED`, `authorization_status: NO_RUN_AUTHORIZED` and the schema forbids binding
the OWNER slot unless typed text exists, so it is not an authorization. Noted only because a reader
who skips the header sees a one-slot-short permission sentence. **Fix:** none required.

### CR38R3-I3: Schema depends on the working-tree request; test imports sibling test modules

**File:** `tests/demo3_run_request_ruling_builder.py:512`; test file lines 28-29
**Issue:** `build_ruling_schema()` takes `target_proposal` from `g.load_request()` (working tree),
so test 6's `schema == build_ruling_schema()` shares the failure mode of CR38R3-W1. The test also
imports `test_demo3_run_request_hygiene` and `test_demo3_run_request_ruling_builder` as modules for
constants and helpers, coupling this file's collection to two other test files.
**Fix:** read the proposal from the blob at K for the schema, and move shared constants
(`RULING_JSON`, `CAP_BASIS`, `_check_text`) into a non-test helper module.

---

_Reviewed: 2026-10-12_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep, focused_
