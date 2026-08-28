---
phase: quick-260828-cvw
plan: 01
type: execute
wave: 1
depends_on: []
files_modified:
  - tests/test_aa4_launcher_purity.py
  - .planning/phases/01-github-app-launcher/01-06-SUMMARY.md
  - .planning/phases/01-github-app-launcher/01-SECURITY.md
autonomous: true
requirements: [T-1-19, T-1-22, T-1-29]
must_haves:
  truths:
    - "A reviewer running the phase suite gets a FAILING test if OscarMackJr/bluto, the target SHA prefix, or CONTROLLED_NON_PRODUCTION is reintroduced into the launcher module source."
    - "That same gate stays GREEN while tests/test_aa4_github_app_launcher.py keeps its scope-refusal slug parameter -- the gate reads the launcher module only, never the test files."
    - "A reviewer gets a FAILING test if any phase test or fixture function signature declares a capsys parameter."
    - "That same gate stays GREEN while the two explanatory comments naming capsys at tests/test_aa4_launcher_purity.py:517-518 remain in place -- the gate inspects AST signatures, not source text."
    - "Both gates are proven non-vacuous against synthetic positive controls, in the idiom of the neighbouring test_no_key_material_in_repository."
    - "01-06-SUMMARY.md's phase-file enumeration reads fourteen and lists violator_uninstalled_package.py; its recorded suite count matches a live re-run."
    - "01-SECURITY.md records T-1-19, T-1-22, and T-1-29 as CLOSED with file:line evidence, and T-1-07 as still OPEN with the phase still blocked."
  artifacts:
    - path: "tests/test_aa4_launcher_purity.py"
      provides: "T-1-19 launcher-scoped literal gate and T-1-22 AST capsys signature gate"
      contains: "_PHASE_TWO_TARGET_LITERALS"
    - path: ".planning/phases/01-github-app-launcher/01-06-SUMMARY.md"
      provides: "Corrected 14-file enumeration and non-stale suite count"
      contains: "violator_uninstalled_package.py"
    - path: ".planning/phases/01-github-app-launcher/01-SECURITY.md"
      provides: "Updated threat register: 30 closed, 1 open"
      contains: "threats_open: 1"
  key_links:
    - from: "tests/test_aa4_launcher_purity.py"
      to: "src/hayes_verify/aa4_github_app_launcher.py"
      via: "LAUNCHER.read_text() scoped to the module only"
      pattern: "LAUNCHER\\.read_text"
    - from: "tests/test_aa4_launcher_purity.py"
      to: "PHASE_FILES_OWNED"
      via: "read-only derivation of _PHASE_TEST_SOURCES for the capsys gate scope"
      pattern: "PHASE_FILES_OWNED"
---

<objective>
Close three of the four threats left OPEN by `01-SECURITY.md`: two declared-but-nonexistent
enforcement gates (T-1-19, T-1-22) and one stale record (T-1-29).

Purpose: two Phase-1 invariants currently hold *by coincidence* -- nothing in the codebase enforces
them. Plan 01-03 claimed a grep gate that was never written; plan 01-05 claimed an AST gate that was
never written. Both claims are, as written today, false assurance crossing the
`verification claim -> verification evidence` trust boundary. This plan makes the claims true.

Output: two new tests in `tests/test_aa4_launcher_purity.py`, a corrected `01-06-SUMMARY.md`
enumeration and suite count, and an updated `01-SECURITY.md` register.

Explicitly NOT in scope: T-1-07 (needs a real human ruling, closable by no code change) and the
D-10 governance question. The phase stays BLOCKED after this plan.
</objective>

<execution_context>
@$HOME/.claude/get-shit-done/workflows/execute-plan.md
@$HOME/.claude/get-shit-done/templates/summary.md
</execution_context>

<context>
@.planning/STATE.md
@.planning/phases/01-github-app-launcher/01-SECURITY.md
@tests/test_aa4_launcher_purity.py
</context>

<shell_conventions>
Every Python invocation MUST be `./.venv/Scripts/python.exe`. Bare `python` resolves `hayes_verify`
into `C:\temp\standars\hayes-aa4-runtime-promotion\src` and silently validates the wrong repository
(T-1-28). This is measured, not hypothetical.

**Forbidden in this working tree (T-1-11):** `git clean`, `git reset`, `git stash`,
`git checkout --`, `ruff check --fix`, and repo-wide `ruff check src tests`. The tree carries 7
modified tracked paths and 248 untracked paths of unrelated Wave 2D user work. Lint only the one
source file this plan edits.

**Forbidden (T-1-25 / T-1-SC):** any edit to `pyproject.toml` or `.github/workflows/`; any install;
any new dependency. `ast` and `pathlib.Path` are already imported by the file being edited -- this
plan adds no import and creates no `conftest.py`.

**Forbidden (T-1-27):** live run, network call, GitHub App use, subprocess against a live endpoint,
result persistence.

**Forbidden:** any edit to `src/hayes_verify/aa4_github_app_launcher.py`. This plan adds test gates
and corrects documents; it changes no implementation.

`ruff` `line-length` is 100. Keep every added line within it.
</shell_conventions>

<measured_facts>
Established by direct inspection during planning. Do not re-derive these, but DO re-verify where a
task says to.

- `grep -in "bluto\|CONTROLLED_NON_PRODUCTION\|OscarMackJr" src/hayes_verify/aa4_github_app_launcher.py`
  returns 0 matches. The invariant holds today; nothing enforces it.
- The slug appears at `tests/test_aa4_github_app_launcher.py:260,264` (the T-1-20 scope-refusal
  proof, whose removal plan 01-04 forbids) **and** in two unrelated pre-existing test files,
  `tests/test_default_branch_discovery.py` and `tests/test_github_api_invocation.py`. A gate that
  swept `tests/` would fail immediately and for the wrong reason. Scope it to the launcher module.
- The target SHA is recorded phase-wide only as the elided prefix `7d3e12a2...`
  (`01-06-PLAN.md:351`). The full SHA is Phase-2 material (RUNTIME-01/03 reconstruct it from
  committed Git objects). Do not source, guess, or introduce the full SHA.
- `capsys` appears nowhere as a fixture parameter; only in two comments at
  `tests/test_aa4_launcher_purity.py:517-518`. `capfd` is used exclusively.
- `PHASE_FILES_OWNED` (`tests/test_aa4_launcher_purity.py:303-318`) has 13 entries and is
  **correct**: it includes the CR-04 fixture and deliberately excludes
  `tests/test_aa4_github_app_launcher.py`, documented at lines 347-350 with fixture-directory set
  equality asserted at line 365. The wrong 13 is the one in `01-06-SUMMARY.md`.
- `./.venv/Scripts/python.exe -m pytest -q` reports 135 passed as of 2026-08-28.
</measured_facts>

<tasks>

<task type="auto">
  <name>Task 1: Add the T-1-19 launcher-literal gate and the T-1-22 AST capsys-signature gate</name>
  <files>tests/test_aa4_launcher_purity.py</files>
  <action>
Append both gates to the end of `tests/test_aa4_launcher_purity.py`, each under its own section
banner comment matching the file's existing `# ---- ... ----` style. Add no imports. Do not touch
any existing test. Do not modify `PHASE_FILES_OWNED`.

**Gate A -- T-1-19, Phase-2 target material absent from the launcher source.**

Define a module-level tuple `_PHASE_TWO_TARGET_LITERALS` holding exactly four lowercase needle
fragments: the owner fragment, the repository-name fragment, the environment-designation string
lowercased, and the eight-character target-SHA prefix `7d3e12a2`. Two deliberate properties of this
shape, both of which must be recorded in a comment above the tuple:

  1. The owner and repository-name fragments are stored *separately* and are never composed into the
     `owner/name` slug. This preserves 01-03's threat-model prose that the assembled slug has
     exactly one permitted phase-wide occurrence (plan 01-04's scope-refusal parameter) while giving
     a strictly stronger detector -- either fragment alone trips the gate.
  2. Only the SHA *prefix* is carried. The full SHA is Phase-2 material; reproducing it here in
     order to detect it would import the very thing the gate exists to keep out. A prefix is a
     strictly sufficient substring detector: any occurrence of the full SHA contains its prefix.

Define a helper `_contains_phase_two_target_material(text)` returning a `list[str]` of the needles
found, matched case-insensitively (lowercase the input once, then test each needle) and preserving
tuple order. Returning the found list rather than a bool is what lets the non-vacuity control below
prove each needle individually.

Define `test_no_phase_two_target_material_in_launcher`. It reads `LAUNCHER` -- the launcher module
source and nothing else -- and asserts the helper returns an empty list, with the found list
interpolated into the assertion message. Two points that must appear in the docstring:

  - **Scoping.** This gate deliberately does NOT sweep the test files. The slug legitimately lives
    at `tests/test_aa4_github_app_launcher.py:264` as T-1-20's only executable proof that a GitHub
    slug is refused rather than accepted as `REPO-001`, and in two unrelated pre-existing test
    files. A `tests/`-wide sweep would fail for the wrong reason and would pressure the removal of a
    proof plan 01-04 explicitly forbids removing.
  - **Raw source, not comment-stripped.** Unlike the neighbouring `test_no_token_artifacts`, do NOT
    strip comment lines before matching. A Phase-2 identifier copied into a launcher comment is
    precisely the narrative-sourced duplicate RUNTIME-03 forbids, so a comment occurrence must trip
    the gate rather than be excused by it.

Non-vacuity, mandatory, in the idiom of `test_no_key_material_in_repository`'s synthetic PEM
control: build a synthetic control string by joining one fake assignment line per needle, with each
needle emitted **uppercased** and interpolated from `_PHASE_TWO_TARGET_LITERALS` itself rather than
retyped. Assert the helper returns `list(_PHASE_TWO_TARGET_LITERALS)` against it. That one assertion
proves three things at once: every needle is individually detectable, matching is genuinely
case-insensitive, and no new verbatim Phase-2 literal was introduced by the control.

**Gate B -- T-1-22, no test or fixture signature requests `capsys`.**

Define a module-level tuple `_PHASE_TEST_SOURCES` derived read-only from the existing
`PHASE_FILES_OWNED`: take its `tests/`-prefixed entries as a set, union in
`tests/test_aa4_github_app_launcher.py` (plan 01-04's same-wave sibling, deliberately outside
`PHASE_FILES_OWNED`), and sort. Assert its length is 12 immediately below the definition, mirroring
the existing `assert len(PHASE_FILES_OWNED) == 13` idiom. Add a comment noting that 12 test-side
files plus the launcher plus the schema is the phase's true fourteen -- the count Task 2 corrects in
the SUMMARY. `PHASE_FILES_OWNED` itself must remain byte-identical.

Define a helper `_capsys_requesting_signatures(source, filename)` returning a `list[str]` of the
names of every function in `source` whose **signature** declares a `capsys` parameter. Parse with
`ast.parse(source, filename=filename)` and walk the tree. For each `ast.FunctionDef`,
`ast.AsyncFunctionDef`, and `ast.Lambda`, collect parameter names from `posonlyargs`, `args`, and
`kwonlyargs`, plus `vararg.arg` and `kwarg.arg` when present; if `capsys` is among them, append the
node's `name`, using the literal `<lambda>` for an `ast.Lambda`, which has no `name` attribute.

The mechanism is load-bearing and must be justified in the helper docstring: this inspects AST
parameter names, never raw source text, so prose, comments, and string literals naming `capsys` are
structurally invisible to it. That is the entire point of plan 01-05's wording -- the prose stays
free to explain why `capfd` was chosen over `capsys` while no test may request `capsys` as a
fixture. A substring grep would flag the two explanatory comments at lines 517-518 and would be the
wrong mechanism.

Define `test_no_test_signature_requests_capsys`. For each entry in `_PHASE_TEST_SOURCES`, assert the
file exists (a silently-vanished file must not read as a pass), read it, and collect any offenders
into a dict keyed by repo-relative path. Assert the dict is empty, with its contents in the message.

Then two controls, both mandatory:

  - *Positive control:* run the helper over a synthetic source string defining a function that takes
    `capsys` alongside `monkeypatch`, and assert the returned list is exactly that function's name.
  - *Negative / mechanism control:* run the helper over a synthetic source string that names
    `capsys` in a comment, again in a string-literal assignment, and defines a function taking
    `capfd`; assert the returned list is empty. This is the assertion that proves the gate is
    signature-scoped and that a grep-based gate would be wrong.

Note in the test docstring that this file's own positive-control string literal is invisible to the
gate when the gate scans this file -- the same property the negative control demonstrates. The gate
is self-consistent by construction, which is why no exclusion entry (unlike `_THIS_FILE_ENTRY` for
the key-material sweep) is needed here.
  </action>
  <verify>
    <automated>./.venv/Scripts/python.exe -m pytest tests/test_aa4_launcher_purity.py -q</automated>
    <automated>./.venv/Scripts/python.exe -m ruff check tests/test_aa4_launcher_purity.py</automated>
    <automated>./.venv/Scripts/python.exe -m pytest -q</automated>
    <automated>git diff --quiet -- pyproject.toml .github/workflows/ src/hayes_verify/aa4_github_app_launcher.py &amp;&amp; echo NO_FORBIDDEN_DRIFT</automated>
    <automated>grep -n 'assert len(PHASE_FILES_OWNED) == 13' tests/test_aa4_launcher_purity.py</automated>
  </verify>
  <done>
Both new tests pass. Scoped `ruff check` on the one edited file reports "All checks passed!". Full
suite reports 137 passed, 0 failed, 0 errors (135 baseline plus the 2 new tests); if the number
differs, reconcile it before proceeding rather than recording an unexplained count.
`git diff --quiet` over `pyproject.toml`, `.github/workflows/`, and the launcher module exits 0.
`PHASE_FILES_OWNED` still has 13 entries with its `assert len(...) == 13` intact.
  </done>
</task>

<task type="auto">
  <name>Task 2: Correct 01-06-SUMMARY.md's phase-file enumeration and stale suite count (T-1-29)</name>
  <files>.planning/phases/01-github-app-launcher/01-06-SUMMARY.md</files>
  <action>
Re-run 01-06 Task 1's sweep against current source and correct the record. Run these first and use
their actual output -- do not copy numbers from this plan:

  - `./.venv/Scripts/python.exe -m pytest -q` for the live suite count.
  - `ls tests/fixtures/aa4_purity/*.py` to confirm the fixture count is 9.

Then edit two places:

1. **Line ~58, gate outcome 1.** The recorded "**123 passed**" is stale by 12 tests (the CR-01,
   CR-03, and CR-04 fixes in commits `9da287dc4f` and `c09bd7b4f1` landed after the sweep was
   recorded) plus whatever Task 1 added. Replace the figure with the live count from the re-run
   above and append a bracketed correction note naming today's date, stating that the original sweep
   recorded 123, that the delta is accounted for by the post-sweep CR fixes plus this remediation's
   two new gates, and that the figure is as of the re-run.

2. **Lines ~81-96, the file enumeration.** Change the heading "**Thirteen new phase files**" to
   "**Fourteen new phase files**" and insert the omitted
   `tests/fixtures/aa4_purity/violator_uninstalled_package.py` into the bullet list, keeping the
   list's existing alphabetical ordering within the fixture group (it sorts after
   `violator_transitive_first_party.py`). Append to the heading a parenthetical recording the
   composition -- 1 launcher + 1 schema + 3 test files + 9 fixtures -- and a bracketed correction
   note naming today's date and T-1-29, stating that the original enumeration omitted the CR-04
   fixture.

**Do NOT touch `PHASE_FILES_OWNED` in `tests/test_aa4_launcher_purity.py`.** Its 13 entries are
correct and current: it includes the CR-04 fixture and deliberately excludes
`tests/test_aa4_github_app_launcher.py` as plan 01-04's same-wave sibling output, documented in that
test's docstring at lines ~347-350 with fixture-directory set equality asserted at line ~365. These
are two different 13s and only the SUMMARY's is wrong. Editing the test's tuple would break the
passing `test_no_key_material_in_repository` gate and Task 1's `_PHASE_TEST_SOURCES` length
assertion.

Do not alter Task 2's Correction Notice or its "OPEN -- awaiting a real developer" status. T-1-07
stays open and the phase stays blocked.
  </action>
  <verify>
    <automated>grep -c 'violator_uninstalled_package.py' .planning/phases/01-github-app-launcher/01-06-SUMMARY.md</automated>
    <automated>grep -q 'Fourteen new phase files' .planning/phases/01-github-app-launcher/01-06-SUMMARY.md &amp;&amp; ! grep -q 'Thirteen new phase files' .planning/phases/01-github-app-launcher/01-06-SUMMARY.md &amp;&amp; echo ENUMERATION_OK</automated>
    <automated>grep -q 'awaiting a real developer' .planning/phases/01-github-app-launcher/01-06-SUMMARY.md &amp;&amp; echo T107_STILL_OPEN</automated>
    <automated>./.venv/Scripts/python.exe -m pytest tests/test_aa4_launcher_purity.py -q</automated>
  </verify>
  <done>
The SUMMARY's fixture bullet list has 9 entries for a stated total of 14 phase files, the heading
reads "Fourteen", the stale "123 passed" figure is replaced by the live re-run count with a dated
correction note, and Task 2's OPEN status is untouched. The purity suite still passes.
  </done>
</task>

<task type="auto">
  <name>Task 3: Flip T-1-19, T-1-22, T-1-29 to CLOSED in 01-SECURITY.md</name>
  <files>.planning/phases/01-github-app-launcher/01-SECURITY.md</files>
  <action>
Update the threat register to reflect Tasks 1 and 2. Cite real, current line numbers: read the
edited files and take the actual line numbers of the new tests. Do not invent or approximate them.

1. **Frontmatter.** `threats_closed: 27` becomes `30`. `threats_open: 4` becomes `1`. Leave
   `threats_total: 31` and `status: OPEN_THREATS` unchanged -- one threat remains open, so the
   status is still accurate and the phase is still blocked.

2. **T-1-19 row.** Status becomes `CLOSED`. Replace the evidence cell: cite
   `tests/test_aa4_launcher_purity.py:<lines>` for `test_no_phase_two_target_material_in_launcher`;
   record that the gate is scoped to the launcher module source only and why (the slug's legitimate
   occurrences at `tests/test_aa4_github_app_launcher.py:264` and in two unrelated pre-existing test
   files); that it scans raw, un-comment-stripped source; that the SHA is carried as its `7d3e12a2`
   prefix by design; and that non-vacuity is proven by an uppercased synthetic control asserting all
   four needles are individually detected.

3. **T-1-22 row.** Status becomes `CLOSED`. Cite `tests/test_aa4_launcher_purity.py:<lines>` for
   `_capsys_requesting_signatures` and `test_no_test_signature_requests_capsys`; record that it
   inspects AST parameter names across the phase's 3 test files and 9 fixtures, that it is proven
   non-vacuous by a synthetic `capsys`-requesting signature, and that a negative control proves the
   two explanatory comments at lines ~517-518 are correctly NOT flagged -- the property a substring
   grep could not deliver.

4. **T-1-29 row.** Status becomes `CLOSED`. Cite the corrected `01-06-SUMMARY.md:~81-96` fourteen-
   file enumeration including `violator_uninstalled_package.py`, and the refreshed suite count from
   Task 2's live re-run.

5. **Open Threat Remediation section.** Delete the T-1-19, T-1-22, and T-1-29 rows, leaving only
   T-1-07. Keep the "Note on the two different 13s" paragraph and add a sentence recording that the
   SUMMARY side was corrected on today's date and that `PHASE_FILES_OWNED` was correctly left
   untouched.

6. **Security Audit Trail.** Append one row: today's date, `31`, `30`, `1`, run by
   `gsd quick 260828-cvw (T-1-19/T-1-22/T-1-29 remediation)`.

7. **Sign-Off.** Update the `threats_open: 0` bullet to read "**1 open (T-1-07)**", still unchecked.
   Leave `status: verified` unchecked. Leave the Approval line as pending.

8. **Closing paragraph.** Rewrite so it no longer describes two missing gates and a stale record as
   outstanding: it should state that one open threat (T-1-07) requires a human ruling, cannot be
   closed by any code change, and that the phase remains blocked.

Do not weaken, re-score, or annotate T-1-07. Do not touch the D-10 governance caveat on the T-1-05
row. Do not set `status: verified`. Do not edit `STATE.md`, `ROADMAP.md`, or `01-VERIFICATION.md` --
the phase status they record is unchanged by this plan.
  </action>
  <verify>
    <automated>grep -q 'threats_closed: 30' .planning/phases/01-github-app-launcher/01-SECURITY.md &amp;&amp; grep -q 'threats_open: 1' .planning/phases/01-github-app-launcher/01-SECURITY.md &amp;&amp; grep -q 'status: OPEN_THREATS' .planning/phases/01-github-app-launcher/01-SECURITY.md &amp;&amp; echo FRONTMATTER_OK</automated>
    <automated>grep -c '| \*\*OPEN\*\* |' .planning/phases/01-github-app-launcher/01-SECURITY.md</automated>
    <automated>grep -q 'T-1-07' .planning/phases/01-github-app-launcher/01-SECURITY.md &amp;&amp; ! grep -q 'status: verified' .planning/phases/01-github-app-launcher/01-SECURITY.md &amp;&amp; echo T107_OPEN_PHASE_BLOCKED</automated>
    <automated>./.venv/Scripts/python.exe -m pytest -q</automated>
    <automated>git status --short | grep -v '^?? ' | grep -vc '\.planning/'</automated>
  </verify>
  <done>
Frontmatter reads `threats_closed: 30` / `threats_open: 1` / `status: OPEN_THREATS`. Exactly one
table row carries `| **OPEN** |`, and it is T-1-07. The Open Threat Remediation table has one row.
The Audit Trail has a second row. `status: verified` is not set and Approval is still pending.
Full suite still passes with the Task 1 count. `git status --short` still shows exactly 7 modified
tracked paths outside `.planning/` -- the same 7 protected Wave 2D paths, unchanged.
  </done>
</task>

</tasks>

<threat_model>
## Trust Boundaries

| Boundary | Description |
|----------|-------------|
| verification claim -> verification evidence | A gate that cannot fail, or one that fails for the wrong reason, is false assurance. This is the boundary the whole plan exists to repair. |
| remediation edit -> protected Wave 2D worktree | 7 modified tracked paths and 248 untracked paths of unrelated user work sit alongside the files being edited. |
| detector constant -> Phase-2 material | The T-1-19 gate must carry the strings it detects, creating a route by which Phase-2 target material could be imported into Phase 1. |

## STRIDE Threat Register

| Threat ID | Category | Component | Disposition | Mitigation Plan |
|-----------|----------|-----------|-------------|-----------------|
| T-Q1-01 | Tampering | New T-1-19 gate | mitigate | Non-vacuity control asserts all four needles are individually detected, uppercased, from the tuple itself -- a gate with an empty or unreachable needle set cannot pass. |
| T-Q1-02 | Tampering | New T-1-22 gate | mitigate | Positive control (synthetic `capsys` signature) plus negative control (comment + string literal naming `capsys`) prove the gate fires and fires for the AST reason, not a text reason. |
| T-Q1-03 | Repudiation | T-1-19 gate scope | mitigate | Gate reads `LAUNCHER` only. A `tests/`-wide sweep would fail on the legitimate T-1-20 proof at `test_aa4_github_app_launcher.py:264` and on two unrelated pre-existing test files, pressuring removal of evidence plan 01-04 forbids removing. Scoping is asserted by construction and documented in the docstring. |
| T-Q1-04 | Info Disclosure | `_PHASE_TWO_TARGET_LITERALS` | mitigate | Owner and repo-name fragments stored separately so the assembled slug never appears; SHA carried as the 8-hex prefix only, never the full Phase-2 value. Detector strength is unaffected (any full occurrence contains the fragment). |
| T-Q1-05 | Tampering | `PHASE_FILES_OWNED` | mitigate | Task 1 derives `_PHASE_TEST_SOURCES` read-only from it; Task 1's verify greps for the intact `assert len(PHASE_FILES_OWNED) == 13`. Both the plan action and Task 2's action state explicitly that only the SUMMARY's 13 is wrong. |
| T-Q1-06 | Tampering | Protected worktree | mitigate | No `git clean`/`reset`/`stash`/`checkout --`, no `ruff --fix`, no repo-wide `ruff`. Task 3 verify counts modified tracked paths outside `.planning/` and requires exactly 7. |
| T-Q1-07 | Spoofing | Interpreter resolution | mitigate | Every command uses `./.venv/Scripts/python.exe`; bare `python` resolves into the foreign sibling worktree. Already pinned in-suite by `test_first_party_origin_outside_repo_is_rejected`. |
| T-Q1-08 | Repudiation | Suite-count freshness | mitigate | Task 2 runs after Task 1, so the recorded count includes the new gates and does not go stale on write; the correction note records the re-run date. |
| T-Q1-09 | EoP | T-1-07 / D-10 | accept | Out of scope by explicit instruction. Task 3 forbids re-scoring T-1-07 or touching the D-10 caveat; `status: verified` stays unset and the phase stays blocked. |
| T-Q1-SC | Tampering | Dependency surface | mitigate | No package-manager install occurs. `ast` and `pathlib` are stdlib and already imported. `git diff --quiet -- pyproject.toml .github/workflows/` is asserted in Task 1's verify. |
</threat_model>

<verification>
Run after all three tasks, using `./.venv/Scripts/python.exe` throughout:

1. `-m pytest -q` -> 137 passed (135 baseline + 2 new), 0 failed, 0 errors.
2. `-m ruff check tests/test_aa4_launcher_purity.py` -> All checks passed.
3. `git diff --quiet -- pyproject.toml .github/workflows/ src/hayes_verify/aa4_github_app_launcher.py`
   -> exit 0.
4. `git status --short` -> exactly 7 modified tracked paths outside `.planning/`; the 248 untracked
   Wave 2D paths untouched.
5. Both gates fail-for-the-right-reason spot check (temporary, reverted by hand -- never with
   `git checkout --`): the T-1-19 gate's own non-vacuity control and the T-1-22 gate's positive and
   negative controls are asserted in-test, so no manual mutation of the launcher or a test file is
   required or permitted.
</verification>

<success_criteria>
- `tests/test_aa4_launcher_purity.py` contains `test_no_phase_two_target_material_in_launcher` and
  `test_no_test_signature_requests_capsys`, both passing, both with in-test non-vacuity controls.
- The T-1-19 gate reads the launcher module only; `tests/test_aa4_github_app_launcher.py:264` keeps
  its scope-refusal slug parameter and the suite stays green.
- The T-1-22 gate inspects AST parameter names; the two `capsys` comments at lines 517-518 remain
  and are not flagged.
- `PHASE_FILES_OWNED` is byte-unchanged with 13 entries.
- `01-06-SUMMARY.md` reads "Fourteen new phase files", lists
  `tests/fixtures/aa4_purity/violator_uninstalled_package.py`, and records a live, dated suite count.
- `01-SECURITY.md` frontmatter reads `threats_closed: 30`, `threats_open: 1`,
  `status: OPEN_THREATS`; exactly one table row carries `| **OPEN** |` and it is T-1-07; the Audit
  Trail has a new row; `status: verified` is not set.
- Full suite: 137 passed, 0 failed. Protected worktree: 7 modified tracked paths outside
  `.planning/`, unchanged.
</success_criteria>

<output>
Create `.planning/quick/260828-cvw-add-the-missing-t-1-19-grep-gate-and-t-1/260828-cvw-SUMMARY.md`
when done. Record: the actual line numbers of both new tests, the actual full-suite count, and an
explicit statement that T-1-07 remains OPEN and Phase 1 remains BLOCKED.
</output>
