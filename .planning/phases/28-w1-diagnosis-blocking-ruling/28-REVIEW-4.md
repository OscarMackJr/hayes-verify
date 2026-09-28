---
phase: 28-w1-diagnosis-blocking-ruling
reviewed: 2026-09-28T03:26:57Z
depth: standard
round: 4
review_of: 28-REVIEW-3.md findings as fixed by 28-REVIEW-FIX-3.md (64506cfac5..8c41119298), verification only
files_reviewed: 3
files_reviewed_list:
  - tests/test_demo1a_readonly_proof.py
  - tests/test_demo1a_phase28_governance.py
  - docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md
findings:
  critical: 0
  warning: 1
  info: 5
  total: 6
status: issues_found
---

# Phase 28: Code Review Report (Round 4, verification only)

**Reviewed:** 2026-09-28T03:26:57Z
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

**Scope.** `git diff 76e458324e HEAD` over the three files, which is the five `fix(28): R3-...`
commits `64506cfac5..8c41119298`. This is a verification-only round under the developer's "Fix 3,
then close" ruling. Deliberately adversarial evasion of the checks is an accepted residual
(T-28-48), so no new bypass class was hunted for or reported.

**How it was checked.** The review was read-only.
- pytest was not run.
- Two probe scripts ran from the session scratchpad with `./.venv/Scripts/python.exe -B`
  (`r4_probe.py` and `r4_probe2.py`). They imported the two test modules and did three things:
  - called `_git_argument_refusal`, `_protected_root_refusal`, `scan_source`,
    `monkeypatch_problems` and `fixture_parameter_problems` on in-memory inputs;
  - rebound `_PROTECTED_EMS_ROOT` in-process only;
  - called ten pure or read-only governance test functions directly. The history check reads git
    only through `demo1a_git_reader`.
- No git write verb ran, and no subprocess git ran against a throwaway.
- The porcelain count was 265 before and after each probe.
- The only git commands used were `log`, `diff` and `status`.

**Headline.** All five round-3 findings are closed in the enforcing code. Every named shape now
fails, either statically or at run time. There are no Critical regressions. One Warning remains:
the diagnosis record's reworded membership sentence still cites a test whose pinned assertion
shows a `docs(29)` commit being excluded, which contradicts the sentence it supports (R4-WR-01).

### Q1: Round 3 disposition

| Finding | Verdict | Evidence |
|---|---|---|
| R3-CR-01 | **CLOSED** | `_git_argument_refusal` (`test_demo1a_readonly_proof.py:201-263`) is called in `_throwaway_git` after `_protected_root_refusal` and before `subprocess.run` (`:299`). The probe refused all five probe-1 tuples. `-C <ems>`, `--git-dir=`, `-C <this repo>` and `-c core.worktree=` are refused by option or key. `init -q <ems>` is refused by the resolving-argument leg, and its positional leg would refuse it too. The review's output verbs are also refused: `archive -o`, `diff --output=`, `bundle create <ems>/x`, `worktree add <ems>/wt` and `format-patch -o`. `_allowlisted_git_env()` carries none of the five redirecting names. The governance control `test_no_write_the_throwaway_helper_refuses_each_redirecting_git_argument` covers 21 shapes at a real throwaway repository, with `subprocess.run` failing. The CR-01 fix is runtime only; the static `*args` rule the review also suggested was not added. Beyond the named shapes, that residue falls under T-28-48. |
| R3-IN-03 (folded into CR-01) | **CLOSED** | `.exists()` became `.is_dir()` (`:195`). `test_no_write_the_throwaway_helper_refuses_a_git_file_target` makes a real gitfile through `worktree add` and asserts it is refused. |
| R3-CR-02 | **CLOSED** | *Static:* for the review's exact probe-2 source (with `EMS_ROOT / "decoy"`), the scan now returns both the monkeypatch finding and `_init_throwaway is not handed the test's tmp_path`. The second shows that the foreign-probe exemption no longer applies, because `_probe_precondition` now demands exactly one `monkeypatch` call. The `string_setattr_anywhere` shape (`_protected_root_refusal` → lambda) is reported with the protected names it carries. The foreign probe's `_init_throwaway` is pinned to `(EMS_ROOT.parent, "ems")`. All 17 `_FORBIDDEN_PATCH_SOURCES` controls fire. *Runtime:* with `_PROTECTED_EMS_ROOT` rebound in-process to `ems/decoy`, `_protected_root_refusal(EMS/planted)` raised "a protected-root constant was rebound (R3-CR-02)". |
| R3-CR-03 | **CLOSED** | All three probe-3/4 sources (`pytestconfig.cache.set`, `request.config.cache.set`, `pluginmanager...rm_rf`) are reported, both by fixture name and by the parameter allowlist. All 17 `_FORBIDDEN_FIXTURE_SOURCES` controls fire. `test_no_write_the_scanned_surface_requests_only_the_pinned_fixtures` passes and asserts equality with the pins, so it is not vacuous. |
| R3-WR-01 | **CLOSED** (enforcing checks), with a record defect | `test_no_write_every_phase_twenty_eight_python_change_is_scanned` filters by `is_phase_twenty_eight_commit_by_sha` (`:1871`) and passes. It keeps its non-vacuity assertion on `seen`. The register test gains the SHA-only third assertion (`:3498-3506`). The in-memory and throwaway-history controls report `docs(29)`, `fix(280)` and `chore(99)`. The record sentence reworded in `aa6a24e937` still cites a test that pins the opposite (R4-WR-01). The held follow-on is R4-IN-01. |
| R3-WR-02 | **CLOSED** | See Q3. |

### Q2: Regressions

- **(a) Existing checks broken or made vacuous.** None found. Five whole-surface functions were
  called directly and pass:
  - `test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call`
  - `test_no_write_the_scanned_files_import_only_allowlisted_modules`
  - `test_no_write_each_edited_write_helper_refuses_before_any_write`, so the `len(guards) == 3`
    and write-shape pins hold with the added `_git_argument_refusal(...)` statement
  - `test_no_write_the_edited_write_helper_check_fires_on_a_late_missing_or_extra_write`
  - `test_no_write_every_phase_twenty_eight_python_change_is_scanned`

  The R2 and R3 pure-helper write-free tests and `..._makes_only_the_pinned_patch` also pass. The
  foreign probe (`:2538-2572`) makes exactly one `monkeypatch` call and calls
  `_init_throwaway(EMS_ROOT.parent, "ems")`, so its exemption still applies. Its
  `match="inside the EMS root"` expectations are unaffected, because `_protected_roots()` passes
  when no constant has been rebound.
- **(b) Behaviour change for legitimate callers.** None found. Every argument shape the current
  callers use passed `_git_argument_refusal` in the probe:
  - `-c init.defaultBranch=main init -q`
  - `config user.name "Throwaway Author"`
  - `hash-object -w --stdin` and `hash-object -w -- <abs path under tmp_path>`
  - `mktree`
  - `commit-tree <t> -p <p> -m <msg>` with colon-bearing subjects such as
    `fetch origin main: fast-forward` and `docs(29): relabelled`
  - `update-ref`, `rev-parse`, and `log --oneline A..B`, where `A..B` is not a `..` segment

  A grep of every `_throwaway_git` call site in the repository found:
  - no `init`/`clone` with a positional argument;
  - no `-o*`, `-C*` or `--output*` argument;
  - no linked-worktree or bare-repository target, which the `.is_dir()` change would now refuse.

  `test_demo0_summary.py:909` uses its own local `_throwaway_git`, which is unaffected. The fixer's
  22-module run is consistent with this. The prefix refusals are broader than needed
  (R4-IN-04), but no current caller hits them.
- **(c) Checks that fail open on their own input.** None found.
  - `_parametrize_names` returns `None` for a keyword-form or computed argnames, and the caller
    reports it. The probe confirmed this for `parametrize(argnames="source", ...)`.
  - `_probe_precondition` returns `False` when the `monkeypatch` count is not 1, and also for
    `function=None`. Losing the exemption re-applies the ordinary rules, so it fails closed.
  - `monkeypatch_problems` reports any call it cannot match to the pinned probe, including one
    whose target text is empty.
  - `_git_argument_refusal` refuses a bare trailing `-c`, whose empty key is refused.
  - `_protected_roots` compares all three roots as a tuple.

  One forward-looking fail-closed trap is noted as R4-IN-02.

### Q3: Diagnosis record, no-write section

Checked line by line against the code (`DEMO_1B_W1_DIAGNOSIS.md:149-227`):
- **Heading.** "No-write checks against the EMS repository: what is enforced" is no longer
  unconditional.
- **Bound.** The opening paragraph states the accidental-vs-adversarial bound in terms consistent
  with the T-28-48 row: accidental writes are guarded, deliberately adversarial test code is an
  accepted residual, and a write shape neither layer names is not caught.
- **Static sweep.** The bullets match `monkeypatch_problems` and `fixture_parameter_problems`,
  including the concession that "the rule reads the `repo` argument only".
- **Runtime refusal.** The list matches `_git_argument_refusal` and `_protected_root_refusal`
  item for item. It ends with "inspects only what these helpers are handed, and covers only these
  helpers".
- **History.** "excluding only a pinned SHA" matches `:1871`.

Two points are imprecise but not wrong:
- The paragraph says the disposition is "recorded with the Phase 28 code review" without naming
  T-28-48 or `deferred-items.md` (R4-IN-05).
- The root-recomputation claim is cited to a structural AST test only (R4-IN-03). The behaviour
  itself was confirmed at run time by this review's probe.

The one real defect is outside the no-write section, in the register paragraph (R4-WR-01).

## Warnings

### R4-WR-01: The record's reworded membership sentence cites a test whose pinned assertion excludes a `docs(29)` commit, which contradicts the sentence

**File:** `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:124-130`. The contradicting pin is at
`tests/test_demo1a_phase28_governance.py:3656-3677`.

**Issue:** `aa6a24e937` rewrote the sentence to say:

> no subject, including one scoped to a later phase such as `docs(29)` or `fix(280)`, admits or
> excludes a commit

It cites three tests. The third, `test_a_phase_twenty_eight_register_edit_under_any_subject_is_reported`,
builds a `later` commit with the subject `docs(29): a later phase's reviewed change`. It then pins
`{finding["commit"] for finding in by_range} == {tidy, restore, review}`, which asserts that
`docs(29)` **is** excluded by subject. The fixer removed the other contradicting citation
(`..._membership_is_by_range_and_fail_closed`) but left this one.

The enforcing checks do behave as the sentence says, through the SHA-only third assertion and the
first two citations. But a reader who follows the third citation finds the opposite behaviour
pinned. In this repository a citation is treated as the enforcing check, so a citation that
contradicts its claim is a defect.

A grep shows the citation is not a required one: no test pins it, so removing it changes no
assertion.

**Fix:** Either drop the third citation from this sentence, or scope it to what it proves:
```markdown
excludes a commit
(`tests/test_demo1a_phase28_governance.py::test_phase_twenty_eight_membership_by_sha_reads_no_subject`,
`tests/test_demo1a_phase28_governance.py::test_a_later_scoped_register_edit_inside_the_window_is_reported`).
```
If the developer applies the held R3-WR-01 follow-on (R4-IN-01), the pin becomes
`{tidy, restore, review, later}`. The citation can then be restored.

## Info

### R4-IN-01: Held R3-WR-01 follow-on: the unused subject-aware membership and its pinned loose-rule tests (held for the developer)

**File:** `tests/test_demo1a_phase28_governance.py:1676-1690`, `:3468-3471`, `:3608-3677`

**Issue:** No enforcing check uses `is_phase_twenty_eight_commit` and `_SCOPED_SUBJECT_RE` any
more. Two tests still pin their later-phase exclusion. The register test's first two assertions
still filter by subject, and its docstring still says "Scoped by subject so a later phase's
reviewed register change is not attributed here". The added third assertion contradicts that.
This is recorded as held in `28-REVIEW-FIX-3.md` § Held and in `deferred-items.md`, and is
noted here only for completeness.

**Fix:** This is the developer's decision. The proposed change is in `28-REVIEW-FIX-3.md`. When
it is applied, update the WR-11 test docstring too.

### R4-IN-02: The SHA-only window has no upper bound, so the first Phase 29 `.py` or register commit turns Phase 28's WR-01 and WR-11 checks red

**File:** `tests/test_demo1a_phase28_governance.py:1693-1704`, `:1868-1888`, `:3498-3506`

**Issue:** `commits_after(..., head_commit=HEAD)` together with an empty per-SHA exclusion list
means every future commit on this branch counts as a Phase 28 commit. This fails closed, which is
the review's "until then" behaviour, so it is not a defect today. But a per-SHA exclusion does not
scale to a whole later phase. The review's other option, a pinned Phase 28 close commit bounding
the window, has not been added.

**Fix:** At the Phase 28 close, pin `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` and pass it as
`head_commit` in both history checks, instead of HEAD.

### R4-IN-03: The root-recomputation control is structural only and does not pin what the assertion compares

**File:** `tests/test_demo1a_phase28_governance.py:2948-2964`

**Issue:** The test asserts three things:
- `_protected_roots` loads `__file__` and the three constants;
- its body contains *some* `ast.Assert`;
- neither refusal names a constant directly.

It would not fail if that assertion stopped comparing the pinned roots with the recomputed ones.
One example is an unrelated `assert repo_root.is_absolute()`, with the constants still loaded
elsewhere. This review confirmed the runtime behaviour with an in-process rebinding, but no
committed check does. The record cites this test for "refuse if a module constant no longer
matches".

**Fix:** Pin the assertion's shape, as below. Alternatively, drive `_protected_roots` at run time
from a non-scanned helper module.
```python
asserts = [n for n in roots.body if isinstance(n, ast.Assert)]
assert any(isinstance(a.test, ast.Compare) and isinstance(a.test.ops[0], ast.Eq)
           and {ast.unparse(a.test.left), *map(ast.unparse, a.test.comparators)}
               == {"pinned", "recomputed"} for a in asserts)
```

### R4-IN-04: The `-C` and `-o` prefix refusals also match unrelated git flags

**File:** `tests/test_demo1a_readonly_proof.py:90-100`, `:230-233`

**Issue:** `startswith(("-C", "-o"))` applies to every argument. It therefore also refuses:
- `diff -C` / `log -C` / `blame -C`, which are copy detection;
- `ls-files -o`, which lists untracked files;
- any `-m` value beginning with `-o` or `-C`.

This fails closed and no current caller is affected. A future legitimate caller would get a
misleading "moves where git runs" refusal.

**Fix:** None is needed now. If it bites, match `-C` only in global position, before the verb,
and match `-o` only as the exact token or `-o<path>` after `archive` or `format-patch`.

### R4-IN-05: The no-write section does not name the threat row that carries its accepted residual

**File:** `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:155-158`

**Issue:** The section says the residual's "disposition is recorded with the Phase 28 code review".
The T-28-48 row points to this record, but the record does not point back to T-28-48 or to
`deferred-items.md` § D28-06 review loop closure. The text is consistent with the row; only the
traceability runs one way.

**Fix:** Append "(T-28-48, `.planning/phases/28-w1-diagnosis-blocking-ruling/deferred-items.md`)"
to that sentence, provided that no required-statement pin covers this wording.

---

_Reviewed: 2026-09-28T03:26:57Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
