---
phase: 43-terminal-records-the-run-entry
reviewed: 2026-10-23T00:00:00Z
depth: deep
review_kind: round-4 confirmation re-review of 43-REVIEW-GAPCLOSURE-2.md (GC43B-WR-01, GC43B-WR-02, GC43B-IN-03, GC43B-IN-04) and R43-29
diff_range: a03954fd43..88c06a90b6
commits: [88c06a90b6]
finding_prefix: GC43C-
files_reviewed: 5
files_reviewed_list:
  - src/hayes_verify/run_service_entry.py
  - tests/test_run_service_entry.py
  - tests/test_run_service_replay.py
  - tests/test_run_service_command.py
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 1
  info: 3
  total: 4
status: issues_found
---

# Phase 43: Gap-Closure Code Review Report, Round 4

**Reviewed:** 2026-10-23
**Depth:** deep
**Files Reviewed:** 5
**Status:** issues_found
**Finding prefix:** `GC43C-` (`GC43C-CR-NN` critical, `GC43C-WR-NN` warning, `GC43C-IN-NN` info).
`43-REVIEW.md` (`CR43-`), `43-REVIEW-GAPCLOSURE.md` (`GC43-`) and `43-REVIEW-GAPCLOSURE-2.md`
(`GC43B-`) are not modified.

## Summary

**Scope.** I reviewed `git diff a03954fd43 88c06a90b6` over the five files above, with no
commit-message fallback. `git diff --stat 88c06a90b6 HEAD -- src tests` is empty, so HEAD has the
same bytes. Outside the diff I read `run`, `replay` and the predicates of `run_service_entry.py`.
From `demo3_fixture_run.py` I read `_read_bound_inputs` (:169-187), `_bound_inputs_readable`
(:256-261), `_document_valid` (:324-339), `_assemble` (:476-492) and `build_document` (:509-560).
I also read the SC1 driver rows in `tests/test_run_service_entry.py:406-408`, and the last
`<threat_model>` block of `43-13-PLAN.md` (:1307-1341).

**Rulings.** R43-25..R43-29 are binding. I do not reopen the following:
- the bindings-check method or its code (R43-25);
- the handler-recheck method (R43-26);
- the four inserted disarm lines (R43-29).

GC43B-IN-01 and GC43B-IN-02 are deferred and unruled. They are noted only.

**Probes.** These ran only under `./.venv/Scripts/python.exe`. Every store and repository was
written under
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad\43-review-r4\work\`.
The script is `...\43-review-r4\probes.py`. Every rebinding is an in-memory attribute swap that is
restored in `finally`. No tracked file was touched.

I ran one pytest, foreground, by node only. It covered the three new tests and the four R43-29
legs: `7 passed in 15.48s` (`...\43-review-r4\pytest7.txt`). No other venv Python was running
before it. The porcelain count was 268 before; after this file it is 269.

**Result.**
- GC43B-WR-01: **CLOSED as ruled.**
- GC43B-WR-02: **CLOSED as ruled**, with one new residual (GC43C-WR-01).
- GC43B-IN-03 and GC43B-IN-04: **CLOSED.**
- R43-29: **complied with exactly.**

The bindings predicate cannot be made to raise or fail open by any shape I planted. Every new
check has an in-memory `monkeypatch.setattr` disarm leg, and none uses `with ... as monkeypatch:`.

There is one new Warning. When a bound file is changed and then restored inside the build, and the
change makes demo3 *refuse*, the run still seals `SVC_FIXTURE_ASSEMBLY_REFUSED`. That record
replays `REPLAY_STOP_DIFFERS` over every tree. This is the GC43B-WR-02 repudiation reached through
the GC43B-WR-01 window. Neither a test nor an `accept` row in the 43-13 threat register covers it.

## Round-3 closure table

| ID | Verdict | Evidence | Attack tried and result |
|----|---------|----------|-------------------------|
| GC43B-WR-01 | **CLOSED as ruled (R43-25)** | `_BINDING_OF_BOUND_FILE` `run_service_entry.py:180-186` (three records, pinned paths); `_document_bindings_pinned` :366-380 reads `PINNED_BOUND_FILE_SHA256S` at call time and compares `bindings[key]["sha256"]`; wired at :756-759 as `_bound_files_unchanged(root) and _document_bindings_pinned(document)`, before `_sealed_record_for` (:767), `publish_package` (:771) and `_seal(SEALED)` (:780). demo3's binding digests are of the exact bytes the second `_read_bound_inputs` parsed (`demo3_fixture_run.py:174-175`, copied at :476-490), which are the bytes the document was built from. Test `test_run_service_entry.py:886` (`test_the_document_bindings_check_is_load_bearing`): 4 restored changes FAILED with tree reading pinned (`_bound_files_pinned(root)` asserted True, so only the bindings check can have fired); disarm gives `[09f45171…, 17f6aa3b…]`; restore; schema-ABA residual pinned to the clean golden (T-43-86); predicate shape leg. Replay: `test_run_service_replay.py:485` gives `()` pinned, with `build_document` uncalled, and `REPLAY_STOP_DIFFERS` changed. | **Predicate shapes** (probe): `sha256` int / None / upper-case hex, binding a str or list, `PINNED_BOUND_FILE_SHA256S` `{}` or `None` all give False. None raised. An extra binding key or a wrong `path` gives True; that is harmless, because demo3 writes the path constant. Setting `_BINDING_OF_BOUND_FILE = ()` makes the predicate vacuously True, but leg 5's per-key plants (:983-987) would then go RED, so the tuple's coverage is pinned. **Mutations, reasoned against the legs:** dropping `_document_bindings_pinned` makes new-test leg 1 RED. `and`→`or` makes new-test leg 1 RED (ABA) and recheck-test leg 1 RED (persisting schema). Dropping `_bound_files_unchanged` from :757 makes recheck-test leg 1's three schema variants RED, because bindings cannot see schemas. **Sealing once:** the new branch returns one `_seal` (:760-766); the R43-25 FAILED terminal is `0007-FAILED.json` with `_checker(state) == ()` (asserted). |
| GC43B-WR-02 | **CLOSED as ruled (R43-26). Residual: GC43C-WR-01** | Handler `run_service_entry.py:739-755`: `_bound_files_unchanged(root)` runs first; False seals FAILED `SVC_BOUND_FILES_CHANGED_DURING_RUN`, cause None, no package; otherwise the old assembly refusal with `exc.code`. The test is `test_run_service_replay.py:522`. Leg 1 checks 4 persisting variants (criteria `{}` / `not json` / deleted, package schema `{"type":"array"}`) → new code, exit 31, `0007-FAILED.json`, replay `STOP_DIFFERS` changed and `()` pinned with `counting.refusals == []`. Leg 2 (disarm) reproduces round 3's table. Leg 3 restores. Leg 4: an unchanged-tree demo3 refusal (`FIXTURE_MANIFEST_UNUSABLE`) is still ASSEMBLY_REFUSED and replays `()`. | **ABA through the refusal path** (probe): the change is made inside each `_read_bound_inputs` call (or inside `_document_valid` for the schema) and restored in `finally`. In all 4/4 variants demo3 refuses, the handler sees a pinned tree, and the run seals `SVC_FIXTURE_ASSEMBLY_REFUSED` (cause `BOUND_INPUT_UNREADABLE` ×3, `DOCUMENT_SCHEMA_INVALID` ×1). Replay over the pinned tree gives `('REPLAY_STOP_DIFFERS',)`. → GC43C-WR-01. **TOCTOU between demo3's readable check and its second read** (criteria valid for `_bound_inputs_readable`, `{}` for the second `_read_bound_inputs`): `SVC_RUN_RAISED_UNEXPECTEDLY`. Replay gives `()` pinned (restored or never restored), and `STOP_DIFFERS` over the changed tree. That is the T-43-89 accept row's class, and its measured claim holds. |
| GC43B-IN-03 | **CLOSED (R43-28)** | `run_service_entry.py:76-78` now reads "a relative root is opened against the caller's working directory by this module's own reads, by demo3 and by the store". :265 reads "the one fixture read seam of this module". `grep -c "made absolute against"` = 0. | `awk 'length > 100'` over the three edited Python files = 0. |
| GC43B-IN-04 | **CLOSED (R43-28)** | `("FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json", b"{}")` added to both lists (`test_run_service_entry.py:839`, `test_run_service_replay.py:399`); `len(variants) == 8` in both. | Both pass in my node run. |
| GC43B-IN-01, GC43B-IN-02 | **Deferred, unruled. Unchanged** | `tests/test_run_service_entry_gates.py` is not in the diff. | Not re-probed. |
| R43-29 | **Complied with exactly** | `git diff -U0` shows exactly one added line, `monkeypatch.setattr(entry, "_document_bindings_pinned", lambda *_arguments: True)`, directly after the existing disarm in each of: `test_run_service_entry.py:803` (run bound-file leg), `:867` (recheck leg 2), `test_run_service_replay.py:436` (sealed-replay leg 4) and `test_run_service_command.py:641`. Numstat is `45 4`, `116 2`, `127 1`, `1 0` (T-43-90's figures). The 7 removed Python lines are: 2 docstring lines (IN-03), 1 `_fixture_manifest` docstring (IN-03), the old `if not _bound_files_unchanged` (R43-25), 2× `assert len(variants) == 7` (IN-04) and 1 leg comment. None is an assertion or expected value of the four legs. | Each leg still proves its old check: `before` ≠ `follow_on` for the predicate legs, and SEALED `09f45171…` only with the check off. See GC43C-IN-03 for the one wording caveat ("in isolation"). |

## Warnings

### GC43C-WR-01 (Warning): a bound file changed and restored inside the build so that demo3 refuses still seals SVC_FIXTURE_ASSEMBLY_REFUSED, and that record replays REPLAY_STOP_DIFFERS over every tree; no test or accept row covers it

**File:** `src/hayes_verify/run_service_entry.py:739-755` (handler) and `:933-941` (FAILED
ASSEMBLY_REFUSED replay branch), with `demo3_fixture_run.py:256-261`, `:169-187` and `:324-339`.
Threat register: `43-13-PLAN.md:1307-1341` (T-43-85 covers only the *returned* path, T-43-87 only a
*persisting* change).

**Issue.** R43-26's recheck runs after demo3 has refused. It reads the tree as it is at that
moment. A record that is altered just before demo3's read and restored just after it makes demo3
refuse. The handler then sees a pinned tree and seals the assembly refusal with demo3's cause.

R43-25 closed the same window on the success path by reading the document's bindings. On the
refusal path there is no document. `FixtureRunRefusedError` carries only a code and a detail.

The resulting record cannot be confirmed on any tree:
- over the changed tree, the bound-file chain fires first (:922-925), so the result is `STOP_DIFFERS`;
- over the pinned tree, `build_document` succeeds (:933-941), so the result is `STOP_DIFFERS` again.

This is exactly the repudiation GC43B-WR-02 described, and T-43-87 claims to mitigate, reached
through the GC43B-WR-01 window.

Reproduced (`probes.py`, `probe_aba_refusal` and `probe_aba_schema_refusal`):

| Change inside the build, restored in `finally` | Sealed as | Tree at handler | Replay, pinned tree |
|---|---|---|---|
| criteria → `{}` | FAILED ASSEMBLY_REFUSED, cause BOUND_INPUT_UNREADABLE | pinned | `('REPLAY_STOP_DIFFERS',)` |
| criteria → `not json` | the same | pinned | `('REPLAY_STOP_DIFFERS',)` |
| design record → `{}` | the same | pinned | `('REPLAY_STOP_DIFFERS',)` |
| package schema → `{"type": "array"}` only while `_document_valid` reads it | FAILED ASSEMBLY_REFUSED, cause DOCUMENT_SCHEMA_INVALID | pinned | `('REPLAY_STOP_DIFFERS',)` |

**A non-adversarial trigger also reaches this.** After R43-26, a pinned tree (guaranteed by the
pre-run chain at :700) can make demo3 refuse `BOUND_INPUT_UNREADABLE` only through a read that
differs from the pinned bytes. A *transient* read failure is such a read: for example, a Windows
sharing violation from an indexer or AV scanner briefly locking one of the five files. demo3's
`_bound_inputs_readable` (:256-261) turns that `OSError` into the refusal. The tree is unchanged,
so the handler seals ASSEMBLY_REFUSED / BOUND_INPUT_UNREADABLE. Replay over the same, now-readable
tree rebuilds and reports `STOP_DIFFERS`.

So, today, no ASSEMBLY_REFUSED record with cause `BOUND_INPUT_UNREADABLE` can ever replay `()`. The
replay branch at :933-938 is unreachable-to-success for that cause.

The run fails closed (exit 31, no package). However:
- T-43-87's Mitigation Plan describes the class as closed;
- under CLAUDE.md, a residual that is taken needs an `accept` row with its rationale, and none exists;
- the SC1 row cited by T-43-88 does not exercise this path (see GC43C-IN-02).

**Fix (needs a developer ruling; both options are additive).**
- Option A, an accept row plus a pinning test, as T-43-86 does for the schema ABA. Add T-43-9x:
  "a bound file changed and restored inside the build so that demo3 refuses, or a transient read
  failure, seals ASSEMBLY_REFUSED that replays STOP_DIFFERS over every tree; accept, no package,
  exit 31". Add a leg to `test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`
  that asserts the measured outcome, so a behaviour change is seen:
  ```python
  # Leg 5: ABA inside demo3's reads is the ruled residual (T-43-9x): the assembly refusal.
  store_root, repository_root = _case(tmp_path)
  criteria = repository_root / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
  pinned = criteria.read_bytes()
  original_read = fixture_run._read_bound_inputs

  def restoring(root: object) -> dict:
      criteria.write_bytes(b"{}")
      try:
          return original_read(root)
      finally:
          criteria.write_bytes(pinned)

  monkeypatch.setattr(fixture_run, "_read_bound_inputs", restoring)
  envelope = _run(store_root, repository_root)
  monkeypatch.undo()
  assert envelope["reason_code"] == "SVC_FIXTURE_ASSEMBLY_REFUSED", envelope
  assert _replay(store_root, repository_root, envelope["run_id"]) == ("REPLAY_STOP_DIFFERS",)
  ```
- Option B, a code change, which widens R43-26 again. The pre-run chain proved the tree pinned, and
  a pinned tree cannot make demo3 refuse `BOUND_INPUT_UNREADABLE`. So in the handler, treat
  `exc.code == fixture_run.BOUND_INPUT_UNREADABLE` as `SVC_BOUND_FILES_CHANGED_DURING_RUN` even when
  the recheck passes. That record replays `()` over the pinned tree. This does not cover the
  `DOCUMENT_SCHEMA_INVALID` schema-ABA row, because a fixture can legitimately produce that cause;
  that row would still need Option A's accept.

## Info

### GC43C-IN-01 (Info): the predicate's shape leg leaves four of its guard branches unpinned

**File:** `tests/test_run_service_entry.py:979-989`, against `run_service_entry.py:370-379`

**Issue.** Leg 5 plants three things: a wrong sha256 string, a missing key, and five top-level
shapes. It never plants these:
- a non-dict binding (`isinstance(held, dict)`, :375);
- a non-string `sha256` value;
- a table missing a record (`relative not in table`, :375);
- a non-dict table (`type(table) is not dict`, :371).

All four return False today; my probe planted each and none raised. But a mutation that drops
`relative not in table` would make the predicate raise `KeyError` under an in-memory table edit,
and no test would notice. That contradicts the docstring's "Never raises". A raise would be caught
by `except Exception` as `SVC_RUN_RAISED_UNEXPECTEDLY`, so it fails closed.

**Fix.** In leg 5, add `planted["bindings"][key] = "x"`, `planted["bindings"][key]["sha256"] = 0`,
and a `monkeypatch.setattr(entry, "PINNED_BOUND_FILE_SHA256S", {})` call, each asserting False.

### GC43C-IN-02 (Info): T-43-88 cites an SC1 row that cannot show what the row claims

**File:** `tests/test_run_service_entry.py:406-408` (driver of `failed_assembly_bound_input_unreadable`)
and `43-13-PLAN.md` T-43-88.

**Issue.** T-43-88's threat is that "the reordered handler re-codes a demo3 refusal over unchanged
bound files". It cites the SC1 row `failed_assembly_bound_input_unreadable` as a mitigation. But
that row deletes the criteria file and disarms `_bound_files_pinned`. The tree is changed, not
unchanged. The row still yields ASSEMBLY_REFUSED only because the disarm also blinds R43-26's
handler recheck, since `_bound_files_unchanged` goes through `_bound_files_pinned`.

The genuine unchanged-tree evidence is leg 4 of the R43-26 test (`FIXTURE_MANIFEST_UNUSABLE`), so
the mitigation holds. The SC1 row now documents a stop that, without a disarm, is reachable only
through GC43C-WR-01's paths.

**Fix.** Correct T-43-88's cell to name leg 4 of
`test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run` as the enforcing check.
Optionally, note on the SC1 row that it is disarm-driven.

### GC43C-IN-03 (Info): after R43-29, recheck-test leg 2 proves the pair, not the recheck in isolation

**File:** `tests/test_run_service_entry.py:864-873`

**Issue.** R43-29's option text says the legs "keep proving the old check is load-bearing in
isolation". Leg 2 now disarms both `_bound_files_unchanged` and `_document_bindings_pinned`, so it
shows only that the *conjunction* is load-bearing. For the three records, a persisting change is
now caught by either check.

The recheck's isolated load-bearing evidence is leg 1's three schema variants (:836-839), which the
bindings cannot see. A mutation that deletes `_bound_files_unchanged` from :757 turns those RED.
There is no coverage gap; only the description is stronger than the leg. The assertions are
unchanged, as ruled.

**Fix.** No code change is needed. When the leg's docstring or comment is next edited (after a
ruling), say that the recheck's isolation is carried by leg 1's schema variants.

## Status changes to earlier unruled findings

Noted only where 88c06a90b6 changed them.

- **CR43-07: widened by one more site.** The R43-26 seal (:742-748) sits inside both the
  `except FixtureRunRefusedError` handler and the outer `except Exception` (:789). A non-store
  failure inside that `_seal` is re-sealed as RAISED_UNEXPECTEDLY, or ends exit 33 on the second
  publish. The same is true of the R43-25 branch, which reuses the existing site at :760.
- **CR43-08: unchanged.** R43-25 closed the bound-record twin. The fixture-corpus binding is still
  unchecked before SEALED.
- **CR43-11: unchanged in kind.** The new FAILED paths are exit 31 like the existing one.
- **GC43-IN-08: further stale.** The replay file now has 11 tests (`suite_estimates.json`).
  `suite_estimates.json` counts match the files:
  - entry: 20 plain plus 17 MATRIX rows = 37;
  - replay: 11 `def test_`;
  - command: 15.

## Narrative notes on what holds

- `_document_bindings_pinned` and the handler recheck are both looked up through `globals()` at
  call time (:742, :757-758). Their disarm legs are in-memory `monkeypatch.setattr`, undone with
  `monkeypatch.undo()`. A full grep of the three test files shows no
  `with ... as monkeypatch:` anywhere. The only `MonkeyPatch.context()` is the pre-existing
  `as working_directory` at `test_run_service_command.py:796`, which is outside the diff.
- Short-circuit order at :756-759: the recheck runs first, and both branches seal the same code, so
  the order cannot change any outcome.
- The goldens cannot drift from this commit:
  - `A2_PACKAGE_SHA256` depends on `json.dumps(record, indent=2)` bytes, because the criteria
    binding hashes the altered bytes. That serialisation is deterministic, and it matches round 3's
    independently measured `17f6aa3b…`.
  - Leg 4 pins the clean package golden.
  - No golden file, schema, `run_service_terminal.py` or `demo3_fixture_run.py` is in the commit
    (`git show --name-status` lists only the five reviewed paths).
- No new reason code, replay code or exit code is introduced. R43-25 and R43-26 reuse
  `SVC_BOUND_FILES_CHANGED_DURING_RUN`, whose cause `_cause_ok` forces to null.

---

_Reviewed: 2026-10-23_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
