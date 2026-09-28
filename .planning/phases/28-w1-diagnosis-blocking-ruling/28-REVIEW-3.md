---
phase: 28-w1-diagnosis-blocking-ruling
reviewed: 2026-09-28T01:57:01Z
depth: standard
round: 3
review_of: 28-REVIEW-2.md findings as fixed by 28-REVIEW-FIX-2.md (0b764ef375..62df713cc5)
files_reviewed: 5
files_reviewed_list:
  - tests/test_demo1a_phase28_governance.py
  - tests/test_demo1a_profile_consumption_gate.py
  - tests/test_demo1a_readonly_proof.py
  - tests/test_demo1a_w1_gate_record.py
  - docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md
findings:
  critical: 3
  warning: 2
  info: 4
  total: 9
status: issues_found
---

# Phase 28: Code Review Report (Round 3)

**Reviewed:** 2026-09-28T01:57:01Z
**Depth:** standard
**Files Reviewed:** 5
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

Scope: `git diff a0229edc72 HEAD` over the five files, i.e. the six `fix(28): R2-...` commits
`0b764ef375..62df713cc5`. This review was read-only:
- pytest was not run.
- Four probe scripts ran from the session scratchpad with `./.venv/Scripts/python.exe -B`
  (`r3_probe.py`, `r3_probe2.py`, `r3_probe3.py`, `r3_probe4.py`). They imported
  `test_demo1a_phase28_governance` and `test_demo1a_readonly_proof`, called `scan_source` on
  in-memory strings, and called `_protected_root_refusal` against a scratchpad directory. No git
  command was executed by a probe. The porcelain count was 265 before and after every probe.
- Git use: `log`, `diff`, `status`.
- `28-CHECKPOINT-W1-GATE.md` was not assessed. DI-28-SUITE-01, DI-26-01/02 and WR-09's
  `_drive_fixture_run` question are out of scope.

**Headline.** Every shape round 2 listed now fires, and the new runtime refusal is sound for the
thing it inspects: the `repo` path. It resolves `..`, relative paths, junctions/symlinks and case
correctly (probe 1: `.pytest-temp/../src`, upper-cased `SRC`/`EMS`, and relative `../ems` are all
refused). It does not inspect where git actually runs or writes, though. The static rule does
not inspect `_throwaway_git`'s `*args` either. So `_throwaway_git(repo, "-C", str(EMS_ROOT),
"update-ref", ...)` passes every static and runtime check and runs a ref write in `../ems`
(R3-CR-01).

Two further write paths also pass every check:
- R3-CR-02: the new `FOREIGN_TMP_PATH_PROBE_FUNCTIONS` exemption, together with a string-form
  `monkeypatch.setattr`, gives `mkdir` inside `../ems`.
- R3-CR-03: pytest fixtures are an import channel the allowlist does not model. For example,
  `pytestconfig.cache.set(...)` writes JSON into `../ems`, and the `tmpdir` plugin's `rm_rf`
  deletes there.

The record's "The runtime refusal does not depend on `tmp_path` at all ... refuse ... a target"
is true of the `repo` argument only, and the section heading still says nothing writes.

### Round 2 disposition

| Finding | Verdict | Evidence |
|---|---|---|
| R2-CR-01 | **PARTIAL** | All nine routing controls fire. `_protected_root_refusal` refuses `repo`/`tmp_path = EMS_ROOT.parent` whatever `tmp_path` is. The class, a sanctioned helper writing into `../ems`, stays open through git arguments (R3-CR-01) and through the new foreign-probe exemption (R3-CR-02). |
| R2-CR-02 | **CLOSED** (for `subprocess` reach) | All four probe-1 sources and the 14 further controls fire. `readonly_proof.subprocess` is admitted only as `args[0]` of `monkeypatch.setattr` (`_is_sanctioned_subprocess_target`). I found no route to *call* `subprocess`. Namespaces are still reachable through string-form `monkeypatch.setattr` (R3-CR-02) and fixture objects (R3-CR-03), which the record's "no scanned code reaches a module object, a namespace" does not account for (R3-WR-02). |
| R2-WR-01 | **CLOSED** (for the listed shapes) | All ten controls fire, and the four `str.replace` positives stay clean. The record now concedes that "a write shape no sweep names is not" caught. R3-CR-03 is such a shape. |
| R2-WR-02 | **CLOSED** | The module-level seed, `_root_like` (`__file__`, `parent`/`parents`/`cwd`/`home`, absolute/`..`/`ems` strings) and the strict `_probe_precondition` are in. All ten controls fire. The residue is in R3-IN-01 (function-return derivation, module-alias rebinding); the runtime refusal backstops both. |
| R2-WR-03 | **CLOSED, with a new residue** | Range membership, `changed_statement_problems` and the closure over module-level assignments are in, with controls. The later-phase exclusion is itself decided by subject text, and admits any number greater than 28, `fix(280)` included (R3-WR-01). |
| R2-WR-04 | **CLOSED** | `elif selected == "Other" and not (notes.get(item_id) or "").strip()` (`test_demo1a_w1_gate_record.py:241`). The control covers `""`, `" "` and `"   "` for both items and asserts count == 2. |

## Critical Issues

### R3-CR-01: `_throwaway_git`'s `*args` are inspected by neither the static rule nor the runtime refusal, so `-C`, `--git-dir`, `init <dir>` or `-c core.worktree=` sends a git write into `../ems` or this repository

**File:** `tests/test_demo1a_readonly_proof.py:147-156` (the only `git_args` logic is `-c` stripping plus `init`/`.git`), `:189-191`; `tests/test_demo1a_phase28_governance.py:769-794` (`_write_helper_call_problems` reads only `repo` and `name`); `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:168-171`

**Issue:** `_throwaway_git` runs `["git", "-C", str(resolved), *args]`. git applies later global options on top of the first `-C`:
- A second absolute `-C` replaces the working directory.
- `--git-dir=` overrides discovery.
- `init <directory>` initialises (or reinitialises) the named directory.
- `-c core.worktree=` redirects checkout writes.

`_protected_root_refusal(resolved, args)` looks at `args` only to skip leading `-c k=v` pairs and check whether the next token is `init`. It never checks what the remaining tokens are. `_write_helper_call_problems` applies `_root_like` to the `repo` argument only, and nothing else reads the arguments.

Probe 1 put each of these in a scanned-file-shaped source, after `repo = _init_throwaway(tmp_path, "r")`. All five returned `[]` from `scan_source`:
```python
_throwaway_git(repo, "-C", str(EMS_ROOT), "update-ref", "refs/heads/zz", "HEAD", tmp_path=tmp_path)
_throwaway_git(repo, "--git-dir=" + str(EMS_ROOT / ".git"), "update-ref", "refs/heads/zz", "HEAD", tmp_path=tmp_path)
_throwaway_git(repo, "init", "-q", str(EMS_ROOT), tmp_path=tmp_path)
_throwaway_git(repo, "-C", "C:/temp/standars/hayes-verify", "update-ref", "refs/heads/zz", "HEAD", tmp_path=tmp_path)
_throwaway_git(repo, "-c", "core.worktree=" + str(EMS_ROOT), "checkout-index", "-a", "-f", tmp_path=tmp_path)
```
At run time, the same argument tuples were passed to `_protected_root_refusal` with a throwaway-shaped target that has a `.git` directory. All five returned without raising. The three older assertions in `_throwaway_git` also pass, because `repo` is the fixture's `tmp_path / "r"` and the rebuilt environment carries no redirecting variable.

The first line would create `refs/heads/zz` in the EMS repository, and the fourth would do the same in this repository (T-1-11). By the same mechanism, verbs that take an output path (`archive -o`, `diff --output=`, `bundle create`, `worktree add`, `format-patch -o`) write wherever their argument points.

This is D28-06's named case again: subprocess git write verbs reaching the EMS root. It passes every check in the tree.

**Fix:** Close it at run time in `_protected_root_refusal`, because the static rule cannot see computed arguments:
```python
_THROWAWAY_CONFIG_KEYS = frozenset({"init.defaultBranch"})
_THROWAWAY_VERBS = frozenset({"init", "hash-object", "mktree", "commit-tree", "update-ref",
                              "symbolic-ref", "config", "rev-parse", "cat-file", "reflog"})  # measure from callers
remaining = list(git_args)
while remaining and remaining[0] == "-c":
    assert len(remaining) >= 2 and remaining[1].split("=", 1)[0] in _THROWAWAY_CONFIG_KEYS, git_args
    remaining = remaining[2:]
assert remaining and remaining[0] in _THROWAWAY_VERBS, f"refusing git global option or verb {remaining[:1]!r}"
if remaining[0] == "init":
    assert all(a.startswith("-") and not a.startswith(("--separate-git-dir", "--template"))
               for a in remaining[1:]), f"refusing init with a directory or redirect: {git_args}"
for a in remaining[1:]:
    assert not a.startswith(("--output", "--git-dir", "--work-tree", "-o")), a
git_dir = resolved / ".git"
assert remaining[0] == "init" or git_dir.is_dir(), ...   # a .git *file* is a gitdir redirect
```
Measure `_THROWAWAY_VERBS` from all 94 existing call sites before pinning it. Add negative controls for the five tuples above, run through `_protected_root_refusal` directly with `subprocess.run` patched to fail. Statically, report any `_throwaway_git` call in a scanned file whose `*args` element is not a string constant or a name bound from a helper's return value, and any constant beginning with `-C`, `--git-dir`, `--work-tree` or `--output`.

### R3-CR-02: The new foreign-`tmp_path` probe exemption, plus a string-form `monkeypatch.setattr`, gives `mkdir` inside `../ems` and passes every check

**File:** `tests/test_demo1a_phase28_governance.py:382-384` (`FOREIGN_TMP_PATH_PROBE_FUNCTIONS`), `:872-890` (the exemption skips both the repository rule and the `tmp_path` rule, then `continue`s), `:951-1002` (`_probe_precondition`); `tests/test_demo1a_readonly_proof.py:83, 135-137`

**Issue:** Inside the one function named in `FOREIGN_TMP_PATH_PROBE_FUNCTIONS`, a call inside `pytest.raises(AssertionError)` is exempt from every argument rule once `_probe_precondition` holds. That precondition does three things:
- It counts only `setattr` calls whose `args[0]` unparses to `readonly_proof.subprocess`.
- It rejects `monkeypatch` named other than as `.setattr`.
- It therefore permits any other `monkeypatch.setattr`, including the string-target form, which imports a module by dotted name and rebinds its global.

`_protected_root_refusal` reads `_PROTECTED_EMS_ROOT` (and `REPO_ROOT`) as module globals at call time. A patched `subprocess.run` does not guard `_init_throwaway`'s `mkdir`, so for `_init_throwaway` the runtime refusal is the only guard.

Probe 2 returned `[]` for this edit of the exempt function:
```python
def test_no_write_the_helpers_refuse_a_protected_root_under_a_foreign_tmp_path(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)
    monkeypatch.setattr("test_demo1a_readonly_proof._PROTECTED_EMS_ROOT", EMS_ROOT / "decoy")
    with pytest.raises(AssertionError):
        _init_throwaway(EMS_ROOT, "planted")
```
Trace, with `tests/` carrying no `__init__.py`, so both imports resolve to the same `sys.modules["test_demo1a_readonly_proof"]`:
- `repo = EMS_ROOT / "planted"`.
- Assertion 1: `planted` is not under `ems/decoy`. Passes.
- Assertion 2: the target is not in this repository. Passes.
- Assertion 3: neither root is under `ems/planted`. Passes.
- `repo.mkdir()` then creates `C:\temp\standars\ems\planted`. The later `_throwaway_git(..., "init")` hits the stub, but the write has already happened.

The history check does not help. The function is in a fully scanned file, and `scan_source` is clean.

Outside the exemption, the same string-form `setattr` still switches off the runtime layer the record relies on. Probe 2's `string_setattr_anywhere` returned `[]`. `monkeypatch.setattr("test_demo1a_readonly_proof._protected_root_refusal", lambda *a, **k: None)` works the same way. Combined with R3-CR-01, nothing at run time is left.

**Fix:**
- In scanned files, report every `monkeypatch.<method>` call other than the exact probe `monkeypatch.setattr(readonly_proof.subprocess, "run", <Name bound by a local def>)`. That covers string-target `setattr`, `delattr`, `setitem`, `setenv`, `chdir` and `syspath_prepend`.
- In `_probe_precondition`, require the probe `setattr` to be the only `monkeypatch` call in the function.
- Remove `_init_throwaway` from what the foreign probe may call, or pin its arguments there to exactly `(EMS_ROOT.parent, "ems")`.
- Add the source above as a `_FORBIDDEN_ROOT_DERIVATION_SOURCES` control.

### R3-CR-03: Pytest fixtures are an unmodelled import channel: `pytestconfig.cache.set` writes into `../ems` and the `tmpdir` plugin's `rm_rf` deletes there, and neither is reported

**File:** `tests/test_demo1a_phase28_governance.py:1091-1157` (`escape_route_problems` governs `import` statements only), `:1020-1068`; `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:157-160`

**Issue:** The R2-CR-02 allowlist pins every module a scanned file *imports*. A test function can instead receive objects by naming a fixture parameter: `pytestconfig`, `request`, `tmp_path_factory`, `cache`, `capsys` and others. Nothing checks parameter names, and nothing checks attribute chains off a parameter.

This repository does not disable `cacheprovider` (no `-p no:cacheprovider` in `pyproject.toml`, and none in the suite plugins). In pytest 8.4.2, `Cache.set` does:
```python
path = self._cachedir.joinpath("v", Path(key))
self._mkdir(path.parent)
path.open("w")
```
So an absolute key, or `../../../`, escapes the cache directory. Probe 3 computed the targets without writing: both `str(EMS_ROOT / "planted")` and `"../../../ems/planted"` resolve to `C:\temp\standars\ems\planted`.

Each of these returned `[]` from `scan_source` (probes 3 and 4):
```python
def test_x(pytestconfig) -> None:
    pytestconfig.cache.set(str(EMS_ROOT / "planted"), {"x": 1})       # JSON file written in ../ems
def test_x(request) -> None:
    request.config.cache.set("../../src/hayes_verify/planted", 1)     # write in this repo's src/
def test_x(pytestconfig) -> None:
    pytestconfig.pluginmanager.get_plugin("tmpdir").rm_rf(EMS_ROOT / "docs")  # recursive delete
```
`tmpdir` is in `_pytest.config.default_plugins`, and `_pytest.tmpdir` exposes `rm_rf` (probe 4). `request.module`, `request.getfixturevalue(...)` and `pluginmanager.get_plugin(...)` also hand back module objects. That contradicts the record's "no scanned code reaches a module object, a namespace".

**Fix:**
- Allowlist the parameter names of every function in a scanned file. Today that is `tmp_path`, `monkeypatch`, and the names each function's own `pytest.mark.parametrize` declares (`name`, `source`, ...). Report any other parameter name.
- Separately, report any attribute named `cache`, `config`, `pluginmanager`, `getfixturevalue`, `module`, `node` or `rm_rf`.
- Add the three sources above as negative controls.

## Warnings

### R3-WR-01: The later-phase exclusion is decided by subject text, so labelling a Phase 28 commit `fix(29)`, `chore(99)` or `fix(280)` still skips the WR-01 and WR-11 checks

**File:** `tests/test_demo1a_phase28_governance.py:1384-1398`, `:2910-2911`

**Issue:** `is_phase_twenty_eight_commit` returns `False` for any subject matching `^[a-z]+\((\d+)(?:-\d{2})?\): ` with a number greater than 28. This is still the fail-open-by-subject shape R2-WR-03 named, restricted to one pattern:
- There is no upper bound, and nothing checks that the phase exists.
- `test_phase_twenty_eight_membership_is_by_range_and_fail_closed` asserts that `fix(280): c` is excluded, so the loophole is pinned as intended behaviour.
- A Phase 28 test edit or register edit committed as `docs(29): ...` is invisible to `test_no_write_every_phase_twenty_eight_python_change_is_scanned` and to the range-scoped register assertion.

Today no commit in the window carries a later scope, so the invariant holds. The fixer disclosed this as policy item 4, awaiting human verification.

**Fix:** Exclude only commits that descend from a pinned later-phase base commit (`LATER_PHASE_BASES: dict[int, str]`, empty until Phase 29 starts), or bound the window by a pinned Phase 28 close commit. Until then, make a later-scoped subject inside the window a reported problem, not a skip. Replace the `fix(280)` expectation with a control that expects it to be reported.

### R3-WR-02: The diagnosis record's no-write paragraph still claims more than the checks guarantee

**File:** `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:147, 157-160, 168-174`

**Issue:** Three statements go beyond what the checks guarantee:
- "`_throwaway_git` and `_init_throwaway` both refuse, before any git verb or `mkdir`, a target that is, lies inside or contains the EMS root". This is true of the `repo` argument. It is not true of where git runs or writes (R3-CR-01).
- "The runtime refusal does not depend on `tmp_path` at all". This is true, but it can be switched off by a scanned file, and the static rule does not stop that (R3-CR-02).
- "no scanned code reaches a module object, a namespace or a shell through ..." is literally scoped to the listed routes. Read as a whole, though, the paragraph implies the import allowlist bounds what scanned code can reach. Fixture objects and string-form `monkeypatch` targets are outside it (R3-CR-02, R3-CR-03).

The heading "Nothing writes to the EMS repository" is unconditional, while the body concedes that "a write shape no sweep names is not" caught.

**Fix:** After fixing R3-CR-01..03, change "a target" to "a target directory, a global git option, a verb outside the pinned set, or an `init` directory argument". Add the fixture-parameter allowlist and the `monkeypatch` restriction to the list of what is checked, each with its citing control. Retitle the section, or add a first sentence stating that it is a bounded static-plus-runtime claim.

## Info

### R3-IN-01: Static root derivation does not follow a function's return value or a local rebinding of a module alias

**File:** `tests/test_demo1a_phase28_governance.py:683-715`, `:915-916`
**Issue:** Probe 2 returned `[]` for two sources:
- `def where(): return EMS_ROOT` followed by `_throwaway_git(where(), "init", tmp_path=tmp_path)`.
- `readonly_proof = object()` inside a function. `_name_use_problems` reports a `Store` only for `tmp_path`. A local rebinding of a module alias could make `_probe_precondition` "see" a patch that patched a fake object.

The runtime layers catch both today: the round 1 `is_relative_to(tmp_path)` assertion and `_protected_root_refusal`. So this is hardening only, but it becomes live if R3-CR-02's neutering is combined with it.
**Fix:** Report a `Store` of any `module_aliases`/`name_aliases` key, and treat a call to a local def whose `return` is `_root_like` as root-derived.

### R3-IN-02: The basetemp exception is hard-coded, while pytest resolves `--basetemp=.pytest-temp` against the invocation cwd

**File:** `tests/test_demo1a_readonly_proof.py:84, 140-143`
**Issue:** pytest resolves `--basetemp=.pytest-temp` against the cwd. A run started from `tests/`, or any in-repo `--basetemp` override (the `.pytest-temp-*` pattern memory records from 19-09), puts `tmp_path` inside this repository but outside `REPO_ROOT/.pytest-temp`. Every throwaway helper then refuses, and ~20 modules go red with "inside this repository". This fails closed and changes no existing green run; it is a trap for a future governed run.
**Fix:** Mention the cwd dependency in the docstring, or derive the allowed subtree from `tmp_path_factory.getbasetemp()` passed in by a fixture, never from the caller's `tmp_path`.

### R3-IN-03: The `.git` check accepts a `.git` file, which is a gitdir redirect

**File:** `tests/test_demo1a_readonly_proof.py:153`
**Issue:** `(resolved / ".git").exists()` is true for a gitfile containing `gitdir: C:/temp/standars/ems/.git`. git then operates on the EMS repository. Creating such a file needs a write that the static sweeps catch in scanned files, but R3-CR-03's fixture routes are not caught.
**Fix:** Use `.is_dir()` (folded into the R3-CR-01 fix).

### R3-IN-04: The foreign-`tmp_path` probe relies on the runtime refusal alone for `_init_throwaway`'s `mkdir`

**File:** `tests/test_demo1a_phase28_governance.py:2261-2262`
**Issue:** `_init_throwaway(EMS_ROOT.parent, "ems")` is safe only because `_protected_root_refusal` precedes `mkdir`. The `subprocess.run` patch the exemption demands does not cover `mkdir`. Today the call would raise `FileExistsError` even if the refusal were broken, so there is no write. Any other `name` would get no such accidental protection (see R3-CR-02).
**Fix:** Either pin this call's arguments in the static check, or patch `Path.mkdir` to fail in the probe as well.

---

_Reviewed: 2026-09-28T01:57:01Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
