---
phase: 28-w1-diagnosis-blocking-ruling
reviewed: 2026-09-28T00:15:39Z
depth: standard
round: 2
review_of: 28-REVIEW.md findings as fixed by 28-REVIEW-FIX.md (c831bf3958..7a59928ddc) plus 3ce37f562f
files_reviewed: 5
files_reviewed_list:
  - tests/test_demo1a_phase28_governance.py
  - tests/test_demo1a_w1_diagnosis.py
  - tests/test_demo1a_w1_gate_record.py
  - docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md
  - docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json
findings:
  critical: 2
  warning: 5
  info: 5
  total: 12
status: issues_found
---

# Phase 28: Code Review Report (Round 2)

**Reviewed:** 2026-09-28T00:15:39Z
**Depth:** standard
**Files Reviewed:** 5
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

This round reviews the 12 `fix(28)` commits `c831bf3958..7a59928ddc` against the round 1 findings, and the supersession record `3ce37f562f`. It is read-only:
- I did not run pytest.
- The only code I executed was two probe scripts in the session scratchpad. Each ran with `./.venv/Scripts/python.exe -B`, imported `test_demo1a_phase28_governance` and called `scan_source` on in-memory strings. Nothing was written to the tree; the porcelain count was 265 before and after.
- Git use was limited to `rev-parse`, `log`, `show`, `diff` and `config --list`.
- `28-CHECKPOINT-W1-GATE.md` was not assessed. DI-28-SUITE-01 is not a finding here.

**Headline.** The fix closes every specific shape round 1 listed. The no-write sweep is still fail-open, though. Its no-write check is a denylist over syntax, and the fix added one new allowlist entry that is wider than needed: `readonly_proof.subprocess`, admitted for any use. I fed 22 bypass sources to `scan_source`, and all 22 returned `[]`. Five of them also defeat `_throwaway_git`'s runtime guard, and so would run `git hash-object -w` / `mktree` / `commit-tree` inside `../ems`. That guard refuses the EMS root only relative to whatever `tmp_path` it is handed. The diagnosis record's no-write paragraph (`DEMO_1B_W1_DIAGNOSIS.md:145-150`) is therefore still false as written.

### Round 1 disposition

| Finding | Verdict | Evidence |
|---|---|---|
| CR-01 | **PARTIAL** | All 7 listed shapes and the 27 new controls now fire. The same class of hole remains, with no runtime backstop: R2-CR-01, R2-CR-02, R2-WR-01. |
| WR-01 | **PARTIAL** | The ancestry function is declared, and the history-derived surface fires on its control. But "Phase 28 commit" means "subject matches `^[a-z]+\(28(?:-\d{2})?\): `". A Phase 28 edit under any other subject is invisible (R2-WR-03). It holds today: all 34 commits in `3e39b43f9e..HEAD` match. |
| WR-02 | **CLOSED** | `commits_touching` diffs every commit after P, including merged side branches, against its first parent. The edit-then-revert control goes through the real function and asserts both E and R. |
| WR-03 | **CLOSED** | Position is checked by index plus uniqueness against `_return_names(r._entry_refusal)`. The check path and name, the profile path, and the target (with CLAUDE.md verbatim) are all pinned. |
| WR-04 | **CLOSED** | `golden_binding_problems` checks pin, digest and id set, and fails closed on a missing `authority_binding`. There are three single-defect controls. |
| WR-05 | **CLOSED** | There is an AST ownership check over the three tests, with a control. Caveats are in R2-IN-02; `_admitted_document` re-parses on every call, so a leak was never possible. |
| WR-06 | **CLOSED** | The new test routes whole ruled records through `_record_shape_problems`. The `if body.strip(): continue` mutant yields `[]` for the `ruled` variant, so each `any(...)` goes red. |
| WR-07 | **PARTIAL** | `Other` with `none` is caught. `Other` with empty quoted notes `""` is not (R2-WR-04). |
| WR-08 | **CLOSED** | Whole-line equality, one line per prefix, and the header cap on the presented packet. Minor residue is in R2-IN-05. |
| WR-09 | **CLOSED (by narrowing)** | `RESOLVED_OUTCOME_TOKENS` is pinned, and the record now says no single test asserts all three. `_drive_fixture_run` does use `_approved_profile()`, so "over the same approved profile" is accurate. |
| WR-10 | **CLOSED** | `ENTRY_REFUSAL_GUARDS` is pinned against unparsed source, and the table is checked row by row. The predicate match is a substring match (R2-IN-01). |
| WR-11 | **PARTIAL** | Subject-scoped, like WR-01 (R2-WR-03). No commit in the window touches `docs/demo1a/` today. |

## Critical Issues

### R2-CR-01: A `tmp_path` routed through a nested def, `partial`, `map` or a method defeats both the static rule and `_throwaway_git`'s runtime guard. The result is a git write inside `../ems`

**File:** `tests/test_demo1a_phase28_governance.py:674-678, 720-733` (only top-level defs are checked); `:737-745` (a `tmp_path` parameter is an `ast.arg`, never a rebinding); `tests/test_demo1a_readonly_proof.py:133-139` (runtime guard); `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:147-150`

**Issue:** `imported_surface_problems` checks the `tmp_path` argument only at calls whose callee is a direct `Name` bound to a top-level def (`local_defs` is built from `module_tree.body`). Inside any other function that takes a parameter named `tmp_path`, the helper call binds the bare name `tmp_path`, so it passes. The repository argument `tmp_path / "ems"` names no `ROOT_NAMES`, so it passes too.

At run time, `_throwaway_git` asserts `resolved != REPO_ROOT` and `resolved.is_relative_to(tmp_path)`. With `tmp_path = EMS_ROOT.parent` (`C:\temp\standars`), `EMS_ROOT` satisfies both assertions. `_commit_files_in_throwaway` then runs `hash-object -w`, `mktree` and `commit-tree` inside `../ems`.

Each of these returned `[]` from `scan_source` (probe 2):
```python
def test_x():
    def inner(tmp_path):
        _commit_files_in_throwaway(tmp_path / "ems", {"a": "b"}, tmp_path=tmp_path, message="m")
    inner(EMS_ROOT.parent)
```
The other variants that returned `[]`:
- the same with `_throwaway_git(tmp_path / "ems", "hash-object", "-w", ...)`;
- a top-level `helper(tmp_path)` reached via `functools.partial(helper, EMS_ROOT.parent)()`;
- the same helper reached via `list(map(helper, [EMS_ROOT.parent]))`;
- a class method `H().go(EMS_ROOT.parent)`.

Two statements the fix makes are false as a result:
- The record's "hands a sanctioned throwaway-git helper anything but the test's own `tmp_path`".
- "`_throwaway_git`, which refuses both roots at run time". `test_no_write_every_write_capable_helper_refuses_this_repository_and_the_ems_root` proves the EMS refusal only with the fixture `tmp_path`.

This is D28-06's own named case ("subprocess git write verbs") reaching the EMS root.

**Fix:**
```python
# 1. Any FunctionDef/AsyncFunctionDef/Lambda/method with a parameter named tmp_path must be a
#    top-level def; report every nested or class-level one.
# 2. A top-level def taking tmp_path may be referenced only as the callee of a direct call
#    (the same rule WRITE_CAPABLE_TEST_HELPERS already gets in _name_use_problems).
# 3. Only a top-level test_* function may receive tmp_path from outside; its tmp_path must be a
#    fixture parameter.
```
Add negative controls for the five shapes above. Separately, harden the runtime guard in the three helpers' callers, or through a wrapper the scanned files must use. Assert that the resolved repository is not relative to `EMS_ROOT.resolve()`, independently of `tmp_path`. Until that is done, reword the record so the runtime refusal is conditional on the fixture `tmp_path`.

### R2-CR-02: `subprocess` is still reachable without tripping any sweep, including through an allowlist entry the fix added

**File:** `tests/test_demo1a_phase28_governance.py:329-331` (`TEST_MODULE_ATTRIBUTE_READS`), `:749-759`, `:366-390`, `:178-186`

**Issue:** Each of the following returned `[]` from `scan_source` (probe 1):
- `readonly_proof.subprocess.getoutput("git -C ../ems commit")`. `getoutput`/`getstatusoutput` are shell executors and are in no set. The alias read is allowlisted, and the grandparent is an `Attribute`, not a `Call`, so the "never called through the module alias" rule does not fire.
- `sp = readonly_proof.subprocess` followed by `sp.run(["git", "commit"])`. The receiver name `sp` is not `subprocess`.
- `pytest.importorskip("subprocess").run(["git", "-C", str(EMS_ROOT), "commit"])`. `pytest` is imported by every scanned file. The callee root is `pytest`, which is not a forbidden root.
- `reader.walk_blobs.__globals__["subprocess"].run([...])`. `walk_blobs` is an allowlisted attribute, and nothing inspects dunder attributes.

`TEST_MODULE_ATTRIBUTE_READS = {"test_demo1a_readonly_proof": {"subprocess"}}` exists for one use: the first argument of `monkeypatch.setattr(readonly_proof.subprocess, "run", ...)`. It admits the `subprocess` module object for every use. That is an allowlist wider than needed, introduced by this fix, on exactly the D28-06 shape ("subprocess git write verbs").

**Fix:**
```python
# Admit readonly_proof.subprocess only as args[0] of a monkeypatch.setattr call:
if parent.attr == "subprocess" and not (
    isinstance(grandparent, ast.Call)
    and ast.unparse(grandparent.func) == "monkeypatch.setattr"
    and grandparent.args and grandparent.args[0] is parent):
    return [f"{line}: readonly_proof.subprocess used other than as a monkeypatch target"]
# Report any Attribute whose attr starts and ends with "__" (__globals__, __dict__,
# __builtins__, __class__, __subclasses__, __code__), and any call named importorskip.
```
Also add `getoutput` and `getstatusoutput` to `SUBPROCESS_RUN_NAMES`, or better to a separate extra set, since the 28-03 set is pinned. Add the four sources above as `_FORBIDDEN_INDIRECT_SOURCES`.

## Warnings

### R2-WR-01: Plain Python file writes still escape the denylist; "spells a write-capable call" overclaims

**File:** `tests/test_demo1a_phase28_governance.py:144-187, 366-390, 420-423`; `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:145-147`

**Issue:** Each of the following returned `[]`:
- `w = (EMS_ROOT / "x").write_text` followed by `w("y")`: a bound-method alias. Only calls are inspected, never attribute references.
- `list(map(Path.write_text, [EMS_ROOT / "x"], ["y"]))`.
- `p.replace(EMS_ROOT / "y", *())`: `len(node.args) == 2`, so the one-argument rule misses it.
- `type(p).replace(p, EMS_ROOT / "y")`.
- `from pathlib import Path as P` followed by `P.replace(p, ...)`: `PATH_CLASS_NAMES` is matched by spelling.
- `zipfile.ZipFile(EMS_ROOT / "x.zip", "w")`, `sqlite3.connect(str(EMS_ROOT / "x.db"))`, `logging.FileHandler(EMS_ROOT / "x.log")`.

`_is_governed_module` governs only `hayes_verify` and `test_*`, so every other import is unrestricted. That includes the `tests/aa4_suite_*.py` and `tests/d8_closure_structural_map.py` helpers, which are not `test_`-prefixed.

None of these has a runtime backstop. The record says no scanned file "spells a write-capable call or import", but `write_text` above is spelled and not caught.

**Fix:** Invert to an import allowlist. Every `import`/`from` root in a scanned file must be in a pinned set, for example `{"__future__", "ast", "copy", "functools", "hashlib", "inspect", "json", "re", "textwrap", "typing", "pathlib", "pytest"}`, plus the governed modules. Report any `Attribute` reference, not only a call, whose `attr` is in the forbidden call sets. Replace the `replace` rule with "reported unless exactly two non-starred positional arguments and no keywords". Add each shape above as a negative control.

### R2-WR-02: The static root-derivation rule misses module-level aliases and fresh derivations; the probe exemption is presence-only

**File:** `tests/test_demo1a_phase28_governance.py:534-562, 701-703, 565-578`

**Issue:**
- `derived_by_scope[function] = _root_derived_names(function or root)` computes derivations inside the enclosing function only. So module-level `EMS = EMS_ROOT` followed by `_commit_files_in_throwaway(EMS, ...)` inside a test returns `[]` (probe 1, `module_level_root_alias`).
- `Path(__file__).parents[1]` names no `ROOT_NAMES` and returns `[]` (`fresh_repo_root`).
- `_is_monkeypatched_refusal_probe` needs only a `monkeypatch.setattr(readonly_proof.subprocess, "run", ...)` somewhere in the function. A following `monkeypatch.undo()` still exempts every root-derived call inside `pytest.raises(AssertionError)` (`probe_exempt_body_other_call` returned `[]`).

The runtime guard catches `REPO_ROOT` in all three cases. It catches `EMS_ROOT` only when `tmp_path` is the fixture (R2-CR-01), so these are warnings, not independent blockers.

**Fix:**
- Seed `_root_derived_names` with the module-level derivations (run it over `module_tree` once, then union).
- Treat `__file__`, `Path.cwd`, `"../ems"`/`"ems"` string constants and `.parent`/`.parents` chains as root-derived.
- Require the probe's `setattr` to precede the call, with no `monkeypatch.undo` in between.

### R2-WR-03: The WR-01 and WR-11 history checks define "Phase 28" by commit subject, so they are fail-open by commit message

**File:** `tests/test_demo1a_phase28_governance.py:909-911, 1004, 1832`; `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:152-154`

**Issue:** `test_no_write_every_phase_twenty_eight_python_change_is_scanned` and `test_no_phase_twenty_eight_commit_touches_the_ems_request_register` both `continue` past any commit whose subject does not match `^[a-z]+\(28(?:-\d{2})?\): `. Any of these would skip both checks:
- a Phase 28 edit committed as `chore: tidy`, `Fix(28): ...` or `fix(28-review): ...`;
- a commit whose first non-blank message line is not the conventional subject.

Today all 34 commits in `3e39b43f9e..HEAD` match, so the invariant holds, but nothing enforces the scoping itself.

Two further gaps in `unscanned_python_changes`:
- A changed module-level statement is checked only by `write_capable_sites`/`indirect_write_sites`, not by `imported_surface_problems`. So a new module-level `from test_x import writer`, or a rebinding of a name an unchanged declared function uses, is not reported.
- `_same_module_closure` (`:780-798`) follows only top-level `def`s, never a module-level `NAME = <callable>` a declared function references.

**Fix:** Add an assertion that every commit in `commits_after(PHASE_TWENTY_EIGHT_BASE_COMMIT, head)` either matches the Phase 28 regex or a pinned list of later-phase prefixes, so an unrecognised subject goes red rather than being skipped. Once Phase 28 closes, bound the window by a pinned close commit instead. Run `imported_surface_problems` over changed module-level statements, and extend the closure to module-level assignments the declared function loads.

### R2-WR-04: WR-07 partial: `Other` with an empty quoted note passes

**File:** `tests/test_demo1a_w1_gate_record.py:237`; `tests/test_demo1a_certification_gate_record.py:159-161, 322`

**Issue:** `_NOTES_LINE_RE` accepts `"(?:[^"]*)"`, so `**Free-text notes (verbatim):** ""` is a valid notes line. `ruled_notes` returns `raw[1:-1] == ""`, which is not `None`, so an `Other` selection with empty or whitespace-only notes raises no problem. That loses the developer's free-text answer, which is exactly the loss WR-07 described.

**Fix:** `if selected == "Other" and not (notes.get(item_id) or "").strip():`. Add a negative control with `""` and `" "`.

### R2-WR-05: The supersession record misstates the file count and says Phase 28 "wrote nothing under .git"

**File:** `docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json` (`what_moved.scope`, `timing.reading`); commit message of `3ce37f562f`

**Issue:** What the record gets right:
- `git rev-parse origin/main` is `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` (matches).
- `origin/main`'s reflog is 0 bytes, mtime `13:40:06.8819117` (matches).
- The mtime range `13:40:06.8168797`..`13:40:06.8819117` matches.
- `3e39b43f9e` is at `2026-09-27 13:40:06 -0400` with the stated subject (matches).
- `29f47a91e6` is at `15:00:35` (matches).
- The pinned old/new/timestamp/message equal `PINNED_ORIGIN_MAIN_NEWEST_REFLOG` in `src/hayes_verify/demo1a_readonly_proof.py:102-107`.
- No `src/` or test change is made, no reflog line is recreated, and no test reads the record.

Two claims are wrong:
1. **Count.** `.git/logs/refs/remotes/` holds **47** files, all 0 bytes: `discourse-governed/main`, `origin/HEAD`, `origin/main` and **44** other `origin/*`. The record says "46 files … 43 other origin/* branches". The commit message repeats "all 46".
2. **"Phase 28 … wrote nothing under .git".** Every Phase 28 commit writes `.git/objects`, `.git/refs/heads/…` and `.git/logs/HEAD`. The coinciding commit `3e39b43f9e` is itself a `docs(28)` commit. The record's own `cause.orchestrator_inference_not_ruled` names that commit's housekeeping as the likeliest cause, so the sentence contradicts the record it sits in.

**Fix:** Do not rewrite silently. Add a dated erratum field, or a follow-up record, that corrects the count to 47/44 and narrows the sentence. For example: "No Phase 28 execution commit or test rewrote a reflog; the truncation shares its second with a Phase 28 plan-phase commit."

## Info

### R2-IN-01: The WR-10 predicate match is a substring match

**File:** `tests/test_demo1a_w1_diagnosis.py:275, 298`
**Issue:** `names[0] not in guard` accepts truncations. For example, `_control_entry` passes at position 1, and `_not_applicable_authority` passes at 7 or 8. A duplicated row number silently overwrites the earlier row in `rows`.
**Fix:** Extract the called names from the guard (`re.findall(r"\b(_\w+)\(", guard)`) and require `names[0]` to be one of them. Report duplicate position numbers.

### R2-IN-02: The WR-05 ownership check is flow-insensitive

**File:** `tests/test_demo1a_w1_diagnosis.py:550-566`
**Issue:** A name is "owned" if any assignment to it is a `copy.deepcopy`, so a later rebinding to `_admitted_document()` still counts as owned. `operator.setitem`/`setattr` and mutations inside called helpers are not seen. This is harmless because `_admitted_document` re-parses from the blob on every call (`:133-143`, no cache).
**Fix:** Report a name assigned from both a deep copy and anything else. Optionally add `setitem`/`setattr` to the checked calls.

### R2-IN-03: `test_no_write_the_hayes_allowlist_admits_no_writer` is a name regex only

**File:** `tests/test_demo1a_phase28_governance.py:1329-1336`
**Issue:** It proves no allowlisted name is spelled like a writer, not that the allowlisted functions are read-only. The admitted `_read_admitted_authority`, `resolve_control_applicability`, `walk_blobs` and `load_approved_profile` all run git subprocesses. The record correctly says the check does not trace `hayes_verify`, so do not cite this test as evidence of read-only behaviour.
**Fix:** Optionally pin the `_run_git` verb set in `demo1a_git_reader` to read verbs by AST.

### R2-IN-04: The supersession record's cause inference is loosely reasoned

**File:** `docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json` (`cause`, `still_measured.reading`)
**Issue:**
- "No fetch is indicated: the ref value is unchanged" contradicts `still_measured.reading`, which says an unchanged value cannot rule out a fetch.
- The inference is correctly labelled as not ruled. Useful measurements are unrecorded, though. `.git/logs/refs/heads/` directory mtimes also read `13:40:06.79`, yet the branch reflog `planning/aa4-d8-milestone` is intact. The lost entry is 31 days old, which is under git's default 90-day `gc.reflogExpire` for reachable entries.
**Fix:** Drop the "no fetch is indicated" clause, or add these measurements beside the inference.

### R2-IN-05: WR-08's whole-line check sees only column-0 lines inside item sections

**File:** `tests/test_demo1a_w1_gate_record.py:367-382`
**Issue:** An extra indented or block-quoted `> **Header:** …` line, or a header outside the `_question_item_sections` bodies, is not seen.
**Fix:** Match `^\s*(?:>\s*)?\*\*Header:\*\*` over the whole packet.

---

_Reviewed: 2026-09-28T00:15:39Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
