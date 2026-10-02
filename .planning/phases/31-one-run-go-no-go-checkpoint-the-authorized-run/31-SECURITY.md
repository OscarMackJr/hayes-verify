---
phase: 31
slug: 31-one-run-go-no-go-checkpoint-the-authorized-run
status: verified
threats_total: 61
threats_closed: 61
closed_mitigate: 53
closed_accept: 8
threats_open: 0
residual_accepted_by_developer: "DI-31-SEC-02 (T-31-05, T-31-06): N2-N7 and B1-B9 of re-audit 3"
asvs_level: default
created: 2026-10-01
audited_at_head: c60b083310
re_audited: 2026-10-01 at HEAD 8c80d7da95
re_audited_2: 2026-10-02 at HEAD 31c7105844
re_audited_3: 2026-10-02 at HEAD 82baa65e4c
re_audited_4: 2026-10-02 at HEAD a7627edc95
---

# Phase 31 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
>
> Verified against the LAST `<threat_model>` block in each of 31-01-PLAN.md..31-06-PLAN.md at HEAD
> `c60b083310` (branch `planning/aa4-d8-milestone`), the ledger `31-RED-OBSERVATIONS.md`, the gate record
> `31-CHECKPOINT-GO-NO-GO-GATE.md`, the code-review cycle (31-REVIEW.md..31-REVIEW-6.md,
> 31-REVIEW-FIX.md..31-REVIEW-FIX-6.md) and the six SUMMARY files. The audit standard is CLAUDE.md
> § "Threat models: a mitigation must name what enforces it": a `mitigate` row is closed only if the
> executable check its Mitigation Plan cell names exists in the tree and enforces the stated invariant.
>
> **Read-only audit.** Nothing in the repository was modified: no source, test, schema, planning file,
> `evidence/` path or `.planning/v4.1-DEMO1B-CONSUMPTION.json`. `git status --porcelain | wc -l` was `265`
> before the first step and `265` after the last. **No pytest was run** (another agent held the one pytest
> slot); no network; `hayes_verify.demo1b_run` was never executed (only its pure functions
> `consumption_record` and `record_bytes` were called, through `./.venv/Scripts/python.exe -B`). The
> go/no-go gate record was read for shape and commit isolation only; it is not re-ruled, rewritten or
> treated as suspect (CLAUDE.md § Human checkpoints, § Never re-open a genuinely-performed checkpoint).
>
> **Result.** 61 rows. **60 closed, 1 open.** The open row is **T-31-05**: its named sweep test exists and
> passes, but it does not report the ordinary `pathlib` way of writing or deleting the real record
> (`demo1b_run.CONSUMPTION_RECORD_PATH.write_bytes(...)`, `.unlink()`, `.touch()`), nor a real `main()`
> reached by `from hayes_verify.demo1b_run import main`. The gap is in the regression gate, not in the
> tree: no test file at HEAD does any of these, and the real record is byte-identical to the blob committed
> at `a0117dfbeb`. See § Open threats.
>
> **Re-audit, HEAD `8c80d7da95`.** After the test-only fix `8c80d7da95` ("T-31-05 widen the real-record
> sweep to the ordinary pathlib and import forms"; one file, 135 added / 2 removed), T-31-05 and T-31-06
> were re-verified. **T-31-05 is closed for ordinary forms.** All seven first-audit bypasses and 27
> further ordinary write, delete, create and start forms are now reported; no existing rule, control or
> assertion was weakened; the widened helper reads clean over all 180 `tests/*.py` files; and
> `tests/test_demo1b_consumption_record.py` gives `23 passed`. **A residual of dynamic, aliased and
> string-built forms still passes** (20 probed). It is listed in § Re-audit for the developer's
> accept-or-fix decision; this audit does not accept it and no acceptance is assumed. T-31-06 stays closed
> with limits; one ordinary-style start form it does not report (`demo1b_run.RUN_COMMAND` handed to
> `os.system` or `subprocess`) is named there for the same decision. `threats_open: 0`. Only this file was
> modified; porcelain was `265` before and after.
>
> **Re-audit 2, HEAD `31c7105844`.** The developer ruled "Fix further" on the residual (DI-31-SEC-01,
> ledger commit `d7a050aad4`): more hardening, nothing accepted. Two test-only commits followed, `7fb7863ce4`
> (rule i, the run command constant) and `31c7105844` (rules j-q in a second helper, a recursive `tests/**`
> surface, a new control test). T-31-05 and T-31-06 were re-verified. All three (i-b) forms and 18 of the
> 20 list-(ii) forms are now reported; no existing rule, control or assertion was weakened; both rule sets
> read clean over all 189 `.py` files under `tests/`; the file gives `24 passed`. **Both rows are reported
> OPEN** under the criterion this round was asked to apply (a form that a further cheap rule could close
> keeps a row open): nine such groups still pass, listed in § Re-audit 2 list (A) with the rule that would
> close each. Two of them are forms a test author could plausibly write (importing a sibling test
> module's `_REAL_*` capture; rebuilding the path from a capture's `.name` or `.as_posix()`); the rest are
> deliberate. List (B) is what no static source sweep settles. Sixteen in-memory mutants that widen a
> rule also pass every control (§ Re-audit 2, control quality). `status: draft`, `threats_open: 2`: the
> status depends on list (A) being closed (or ruled on) and on the developer's ruling on list (B); no
> acceptance has been given and none is assumed. At HEAD the tree holds none of these forms, the record is
> intact, and every start refuses with exit 21. Only this file was modified; porcelain `265` throughout.
>
> **Re-audit 3, HEAD `82baa65e4c`.** One more test-only commit (`82baa65e4c`, 470 added / 6 removed):
> a third helper with rules (r)-(x), a sha256 pin on the two readers, and controls for the condition-level
> survivors. **Every item of re-audit 2's list (A), the reader-canon item and all sixteen mutant survivors
> are closed.** Nothing was weakened; the three removed conditions are each implied by their neighbours;
> all three rule sets read clean over 189 files; the file gives `25 passed`; no helper holds a stray
> `pass` or a silenced report. **Both rows are still reported OPEN under the cheap-rule criterion:**
> seven new groups pass the round-3 rules (§ Re-audit 3, list A). One is mildly plausible (a sibling
> test module imported as `tests.<module>`); the other six are deliberate. **Convergence, stated plainly:
> for forms an author would write by accident the sweep has converged; under the cheap-rule criterion it
> has not and will not**, because each round's exemptions and pinned homes are the next round's surface
> (9 groups, then 7, each found inside the previous fix). That judgement and the full list (B) are for
> the developer. `status: draft`, `threats_open: 2`; no acceptance is assumed.
>
> **Re-audit 4, HEAD `a7627edc95`.** The developer ruled "Close on accidental forms (Recommended)"
> (DI-31-SEC-02, ledger commit `66da9de60e`): for T-31-05 and T-31-06, the residual N2-N7 and B1-B9 as
> re-audit 3 states them is accepted, once N1 and the four control gaps are fixed. **That condition holds
> at `a7627edc95`**: all three N1 forms are reported; G1, G2, G3 and G5 each have a planted control and
> all eleven corresponding mutants are killed; the one removed line was replaced by a superset check;
> nothing was weakened; the sweep reads clean over 189 files. **T-31-05 and T-31-06 are closed for
> accidental forms, the deliberate-author residual accepted by the developer under DI-31-SEC-02**
> (not by this audit). One form found in this pass is outside the ruled lists and is reported separately
> as not covered: deliberate, and not functional in the tree as it stands. `status: verified`,
> `threats_open: 0`, 61 of 61 closed (mitigate 53, accept 8). No pytest was run in this pass. Only this
> file was modified; porcelain `265`.

---

## Parse confirmation

Each plan carries exactly one literal `<threat_model>` tag and one closing tag (measured, not assumed);
the block was taken from the last occurrence (`rfind`) to its closing tag, and rows were counted by the
`| T-31-` row prefix. A zero row count for any plan was an assertion failure.

| Plan | Block starts | Rows | IDs | mitigate | accept |
|------|--------------|------|-----|----------|--------|
| 31-01 | line 394 | 10 | T-31-01..T-31-10 | 10 | 0 |
| 31-02 | line 328 | 12 | T-31-11..T-31-21, T-31-57 | 12 | 0 |
| 31-03 | line 191 | 9 | T-31-22..T-31-27, T-31-58, T-31-59, T-31-60 | 7 | 2 (T-31-27, -60) |
| 31-04 | line 380 | 10 | T-31-29..T-31-36, T-31-61, T-31-37 | 9 | 1 (T-31-37) |
| 31-05 | line 243 | 11 | T-31-28, T-31-38..T-31-47 | 8 | 3 (T-31-28, -46, -47) |
| 31-06 | line 254 | 9 | T-31-48..T-31-56 | 7 | 2 (T-31-55, -56) |
| **Total** | | **61** | T-31-01..T-31-61, 61 distinct, contiguous | **53** | **8** |

**61 rows, the same figure as the planning-time audit.** No `transfer` rows. Three rows split into more
than five cells under a naive `|` split (T-31-09, T-31-51, T-31-53) because their commands contain an
escaped `\|`; they are one row each.

Every `tests/<file>.py::<function>` a row names (78 references, 55 distinct pairs) was resolved by `ast`
against the file at HEAD, never against plan text: **all 55 exist**. None was renamed or removed by the
three post-run test commits (see § Review and fix history).

---

## Method

- **Existence.** Every named test located by `ast` in its test file (file and line in the register).
- **Enforcement.** Every named test body was read and judged on one question: would it fail if the
  mitigation were removed, i.e. does it drive the refusal or absence path and not only a happy value.
- **Green evidence (quoted, not re-run).** The orchestrator's full suite at `f0712c56ef`:
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` →
  `9 failed, 4866 passed, 1 skipped in 5988.56s (1:39:48)`, `EXIT=1`
  (`<scratchpad>/suite_31_close_2.txt`). The nine `FAILED` lines were read from that file: three carried
  DEMO-1A certification tests (DI-31-SUITE-01) and the known six (DI-26-01, DI-26-02, DI-28-SUITE-01's
  four). **None of the nine is one of the 55 cited tests**, so every cited test passed in that run.
  `git diff --stat f0712c56ef HEAD -- src tests schemas docs` shows one file,
  `tests/test_aa4_run_record_sink.py` (`09f495ebde`, 56 added lines, cited by no row), so that run covers
  `src/` at HEAD and every cited test file at HEAD.
- **Re-derived by read-only command at HEAD** (each value below is this audit's own output):
  - P31-H9, all four commands: `EXIT=0`, `EXIT=0`, `EXIT=0`, and the modified-test list is exactly
    `tests/test_demo1a_profile_boundaries.py` and `tests/test_demo1b_phase30_governance.py`. Untracked
    paths inside those pathspecs: `0`.
  - Commit hygiene over all 85 commits in `642820d67d..HEAD`: the union of touched paths outside
    `.planning/` is `.gitignore` (touched by `3440472770`, restored by `37ff956ca3`;
    `git diff --quiet 642820d67d HEAD -- .gitignore` → `EXIT=0`), `src/hayes_verify/demo1b_run.py`,
    and the test files `test_demo1b_consumption_record.py`, `test_demo1b_run.py`,
    `test_demo1b_go_no_go_gate_record.py`, `test_demo1b_phase30_governance.py`,
    `test_demo1a_profile_boundaries.py` and `test_aa4_run_record_sink.py`. No Wave 2D path.
  - Gate isolation: `git show --name-status --format= 7e0c5e413e` → exactly
    `M .../31-CHECKPOINT-GO-NO-GO-GATE.md`. Between K `bed4e5075d` and R `7e0c5e413e` there is one other
    commit (`3fbb9459c0`), touching only `31-RED-OBSERVATIONS.md`.
    `T=$(git log -1 --format=%H R^ -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md)`
    → `3c1e38f7ba`; `git rev-list --count K..T` → `0`.
    `git diff --quiet K R^ -- src tests schemas docs <packet> <record>` → `EXIT=0`. No commit after R
    touches the packet or the record.
  - Unruled before the gate: the record at K has three `**Question as asked:** NOT YET ASKED` lines, and
    `src/hayes_verify/demo1b_run.py` at K and at `R^` reads `STARTED_POINT: Final[str | None] = None`.
  - The one ruled line: `git diff --numstat 016d0e73d8~1 016d0e73d8 -- src/hayes_verify/demo1b_run.py` →
    `1	1`; the diff is `None` → `STARTED_BEFORE_ANY_REQUEST`. `src/` is unchanged from `016d0e73d8` to HEAD.
  - The record commit: `git show --name-status --format= a0117dfbeb` → exactly
    `A	.planning/v4.1-DEMO1B-CONSUMPTION.json`. Working-tree sha256 and the blob at `a0117dfbeb` are both
    `5804471d90df0c979951f5487a355e69dbd885b4b38f9ba3f4d761d0ec803dec`; the file is unmodified in porcelain.
  - Evidence: `git ls-files evidence | wc -l` → `0`;
    `git check-ignore -q evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json` → `EXIT=0`;
    `git status --porcelain --untracked-files=all -- evidence | wc -l` → `0`;
    `ls -A evidence/demo1a_runs` → one entry, `demo1b-riskmvp-42aa362c7698`; `ls -A evidence` →
    `demo1a_runs`; `package.json` sha256 `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`
    (equal to the developer's printed digest in the ledger).
  - Token sweep over the record and all 25 files under the run directory (26 files: `package.json` and
    `RESP-0001..0012` as `.json` and `.body`; no link among them):
    `github_pat_[A-Za-z0-9_]{20,}|ghp_[A-Za-z0-9]{20,}` → `0` hits. A wider pattern (`gh[opusr]_…`,
    `Bearer <value>`, `Authorization`) hits only the JSON key `authorization` in the record and in
    `package.json`; no retained response carries a request header.
  - Record fields: kind `DEMO1B_ONE_RUN_AUTHORIZATION_CONSUMPTION`, repository id `1147623580`, commit
    `42aa362c…b0b7`, `started_point` `BEFORE_ANY_REQUEST` (equal to `demo1b_run.STARTED_POINT`),
    `started_at_utc` `2026-10-01T22:22:30Z` (pinned shape), run directory
    `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698`, ruling-record commit `e92a5c7ad6…` (a commit that
    touches exactly `27-CHECKPOINT-DEMO1B-GATE.md`). 0 CR bytes, trailing LF. The file is byte-equal to
    `record_bytes(consumption_record(started_point=…, started_at_utc=…))`, so it carries nothing the
    pure function does not produce. `hayes_verify` resolved to this repository's `src/` (T-1-28 checked).
  - The 12 retained responses are all `GET`, status `200`, under
    `https://api.github.com/repos/oscarmackjr-twg/RiskMVP`.
- **Static probe of one helper (scratch only, no pytest).** For T-31-05/-06 the sweep's pure helper
  `_real_record_reach_problems` and its three helpers were extracted from
  `tests/test_demo1b_consumption_record.py` by `ast` and executed alone in a scratch namespace over planted
  source strings held in memory. Script: `<scratchpad>/sec31/probe_sweep.py`. Results under T-31-05.

File abbreviations: **CR** `tests/test_demo1b_consumption_record.py`, **RN** `tests/test_demo1b_run.py`,
**GR** `tests/test_demo1b_go_no_go_gate_record.py`, **GV** `tests/test_demo1b_phase30_governance.py`,
**PB** `tests/test_demo1a_profile_boundaries.py`, **CS** `tests/test_aa4_suite_credential_sweep.py`,
**RUN** `src/hayes_verify/demo1b_run.py`, **LEDGER** `31-RED-OBSERVATIONS.md`.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| developer's shell -> the run entry | Only the developer starts the run, with `!`; the credential lives in the developer's environment | Bearer token (secret), read once in `main` |
| Hayes process -> api.github.com | Crossed once, by the developer's run; never by a test or an agent | 12 GETs to one repository |
| test process -> the real record, marker and run directory | Tests must reach only redirected paths under `tmp_path` | Record bytes, marker, run directory |
| agent -> the gate record | Only the orchestrator writes a ruling field, verbatim, after its own AskUserQuestion | The three rulings |
| gate ruling -> source | One pinned line, `STARTED_POINT`, set after the gate | The ruled started point |
| run directory -> git | The package and retained responses stay gitignored, untracked, unpromoted | Package, 12 retained responses |
| system interpreter -> this repository | A sibling worktree shadows `hayes_verify` on bare `python` (T-1-28) | Module resolution |

---

## Threat Register

| Threat ID | Category | Component | Disposition | Mitigation (verified evidence) | Status |
|-----------|----------|-----------|-------------|------------|--------|
| T-31-01 | Elevation of Privilege | A second start under the same authorization | mitigate | CR:185 plants a record and drives both started points: `consume_before_any_request` and a `consuming_fetch` call each raise `CONSUMPTION_RECORD_ALREADY_EXISTS` with `__cause__ is None` (refused by the start check, not the publish backstop), planted bytes unchanged, `spy.urls == []`, no temporary. CR:245 drives the backstop itself: `write_consumption_record` over an existing file raises with a `FileExistsError` cause and never overwrites. Both probe the refusal path | closed |
| T-31-02 | Elevation of Privilege | A start after v4.1 closes | mitigate | CR:212 plants the marker: both points raise `AUTHORIZATION_EXPIRED`, no record, no request. CR:235 is the negative control (absent marker → `None`). Strengthened by P31-WR-03/-04: CR:353 and RN:1618 (root and archived marker), CR:599 (dangling link), CR:630 (marker checked before the record) | closed |
| T-31-03 | Tampering | A partial or truncated record | mitigate | CR:260 fails `os.link`: `CONSUMPTION_RECORD_WRITE_FAILED`, detail names the type and not the message, no record, no `.consumption-*.tmp`. CR:171: written bytes equal `record_bytes(record)`, no CR, trailing LF, round-trips. Strengthened by CR:664 (fsync before link). Confirmed on the real artifact: the committed record equals `record_bytes(consumption_record(…))` byte for byte | closed |
| T-31-04 | Repudiation | A request with no record under the first-request point | mitigate | CR:288: the spy fetch reads the record file at each call; `record_seen[0]` is the written record with `AT_FIRST_REQUEST`. CR:310: with the publish failing, two calls each raise and `spy.urls == []`. At entry level RN:669/RN:686 observe the record at the first request through the real `make_fetch` | closed |
| T-31-05 | Tampering | A test writes the real record or plants the real marker, pre-empting the real run | mitigate | CR:533 `test_no_test_writes_the_real_consumption_record` exists, derives the test-file set two ways, is non-vacuous and passes; CR:548 fires on 11 planted sources; the autouse fixtures (CR:81, RN:113) snapshot the real record, both markers and the run directory and compare at teardown. **But the sweep does not enforce the row for the ordinary write idiom.** Static probe of the helper: `demo1b_run.CONSUMPTION_RECORD_PATH.write_bytes(b'x')`, `.unlink()`, `demo1b_run.V41_CLOSE_MARKER_PATH.touch()`, a module-level capture then `.write_bytes`, `from hayes_verify.demo1b_run import main` then `main()` with no fixture, and `touch(demo1b_run.V41_ARCHIVED_CLOSE_MARKER_PATH)` each return **no problem**. Rule (b) sees a real-path attribute only as a call *argument*; rule (c) sees only `<module>.main()`; `V41_ARCHIVED_CLOSE_MARKER_PATH` (P31-WR-03) is not in `_REAL_PATH_ATTRIBUTES`. The autouse guard is in two files only and detects after the write. The tree at HEAD holds none of these forms (grep: 0), and the record is intact. **Re-audit (HEAD `8c80d7da95`):** the fix adds rules (e)-(h) and the archived marker to `_REAL_PATH_ATTRIBUTES` (CR:406). (e) reports a real-path attribute anywhere but as a comparison operand or the whole value of a single-name module-level capture; (f) reports a capture used other than in a comparison, as the sole argument of `_state_of`/`_tree_state`, or through `exists`/`is_symlink`/`name`/`relative_to`; (g) reports any import from the run module; (h) reports `main` referenced and not called, and `getattr` on the run module. All seven first-audit bypasses are now reported, as are 27 further ordinary forms; CR:649 plants 24 new controls; the helper reads clean over 180 `tests/*.py`; `23 passed`. A residual of dynamic, aliased and string-built forms still passes (§ Re-audit, list ii). **Re-audit 2 (HEAD `31c7105844`):** rules (j)-(q) report 18 of the 20 list-(ii) forms and the surface is now recursive. Still unreported, each closable by a cheap rule (§ Re-audit 2, list A): a sibling test module's `_REAL_*` capture imported and written; the path rebuilt from a capture's `.name` or `.relative_to(x).as_posix()`; a reader name rebound without a `def`; a name bound to a fragment-built path in a home file and then written **Re-audit 3 (HEAD `82baa65e4c`):** rules (r), (s), (u), (v) and (x) close A1, A2, A5, A8 and the reader canon. Still unreported, each closable by a cheap rule (§ Re-audit 3, list A): a sibling module imported as `tests.<module>`; a walrus inside a comparison, or the unpacked statement tuple, yielding the path in a home file; a reader rebound through `vars()` or a dotted-string `monkeypatch.setattr` | first audit: **open**. Re-audit: closed for ordinary forms. Re-audit 2: open on list (A). Re-audit 3: open on a new list (A). **Re-audit 4 (HEAD `a7627edc95`): closed for accidental forms**; N1 fixed; residual N2, N4, N6 and B1-B9 accepted by the developer under DI-31-SEC-02 (§ Re-audit 4) |
| T-31-06 | Elevation of Privilege | A test or agent starts the run through `-m`, `runpy` or a subprocess | mitigate | Rule (a) of CR:533 forbids the string `hayes_verify.demo1b_run` in any non-docstring constant of any `tests/*.py`; CR:548 fires on a `-m` argv and a `runpy.run_module` plant. Limits, recorded and not hidden: a module string built from fragments, `demo1b_run.RUN_COMMAND.split()`, `demo1b_run.__name__` and `getattr(demo1b_run, "main")` pass the sweep helper. The subprocess forms need `import subprocess`, which no file importing `demo1b_run` is sanctioned for (GV:604 and `tests/test_aa4_suite_offline.py:559` pin the offender map by equality; argued statically, not run). Every in-process form reaches the real `main`, which at HEAD refuses at step 1 (exit 21) because the record exists (RN:573). Closure therefore also rests on the record staying in place (T-31-05). **Re-audit (HEAD `8c80d7da95`):** `getattr(demo1b_run, "main")()`, `start = demo1b_run.main` and `from hayes_verify.demo1b_run import main` are now reported (rules h, g). Still unreported: `demo1b_run.RUN_COMMAND` handed to `os.system` or `subprocess`, `demo1b_run.__name__` with `runpy`, and fragment-built module strings. **Correction to the first audit's argument:** the import gates catch `import subprocess` but not `os.system`, which needs only `os`. So for that form the one control standing is the consumed-record refusal at step 1 (RN:573), which holds for every start because every start goes through `main`. See § Re-audit. **Re-audit 2 (HEAD `31c7105844`):** rule (i) reports all three `RUN_COMMAND` forms, and (j)/(l) report `demo1b_run.__name__` and the fragment-built `runpy` string. Still unreported, each closable by a cheap rule (§ Re-audit 2, list A): a fake `redirected_run_paths` (by `parametrize`, by `@pytest.fixture(name=…)` or by assignment) and `monkeypatch.undo()` before `main()`; the run module bound by `from test_demo1b_run import demo1b_run` or `from hayes_verify import *`; rule (l) evaded by an import alias; a code string naming the module handed to `timeit` or `cProfile.run`. Each is an in-process start, which at HEAD refuses with exit 21 **Re-audit 3 (HEAD `82baa65e4c`):** rules (r), (t), (u) and (w) close A3, A4, A5, A6, A7 and A9. Still unreported, each closable by a cheap rule (§ Re-audit 3, list A): code carried in a docstring and run by `exec(__doc__)` or `doctest`; the fixture argument supplied by `pytest_generate_tests`, by `redirected_run_paths.__name__`, or by the string in its own home file; `monkeypatch` as a parameter of a helper; `getattr(os, <built name>)` and unlisted process modules | first audit and re-audit: closed (with limits). Re-audit 2: open on list (A). Re-audit 3: open on a new list (A). **Re-audit 4 (HEAD `a7627edc95`): closed for accidental forms**; residual N3, N4, N5, N7 and B1-B9 accepted by the developer under DI-31-SEC-02 (§ Re-audit 4) |
| T-31-07 | Tampering | The new module widens the demo1b surface | mitigate | PB:1048 pins `len(outside) == 44`, the nine-name set incl. `demo1b_run.py`, and `35` others. GV:683 requires rows == landed tuple == on-disk modules and zero import problems; the `demo1b_run.py` row (GV:200) pins five plain imports, six `from` modules and five `hayes_verify` submodules with exact attribute sets, stale-attribute detection included. GV:734 requires the environment offender map to equal exactly `{demo1b_run.py: (environ, print, os)}`; GV:750 shows a second `print`, an added `logging` import or a second reader breaks the equality | closed |
| T-31-08 | Tampering | The new module assigns a control outcome outside the gated route | mitigate | PB:1039: set equality against `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` and `len == 9`. LEDGER § 31-04 Task 3 records the one-liner printing `44` and `9`; RUN holds no outcome constant (read) | closed |
| T-31-09 | Tampering | Unrelated Wave 2D paths swept into a commit (T-1-11) | mitigate | P31-H8 re-measured, not relied on: the six plan commits (`6a6d54f67d`, `8633d37d0f`, `c055369432`, `460ce8c491`, `faaa5ca633`, `1f749b3785`) each list only their task's paths; the union over all 85 phase commits contains no path outside `.planning/`, RUN, six test files and a net-zero `.gitignore`. Porcelain `265` now. Not verifiable after the fact: that porcelain read `265` after *each* commit | closed |
| T-31-10 | Tampering | Phase 30 code, the frozen contract or corpus edited | mitigate | The four P31-H9 commands re-run at HEAD: `EXIT=0`, `EXIT=0`, `EXIT=0`, and exactly the two permitted test files | closed |
| T-31-11 | Information Disclosure | The token printed, logged or written on any exit path | mitigate | RN:823, nine ids (two successes and seven refusals): stdout, stderr, the record and every file under the run directory are swept for the literal token and both token shapes; the two success ids assert a request did carry `Bearer <synthetic>` (positive control). RN:851 proves the sweep fires. RN:870: a raised exception's `str`, `repr` and traceback are clean. Paths added after planning carry their own sweep: malformed credential RN:1310 (also sweeps the malformed value), exit-25 detail (P31R2-IN-01) | closed |
| T-31-12 | Information Disclosure | The token read anywhere but the entry module, or twice | mitigate | RN:508: exactly one `environ` attribute in RUN, inside `main`, as `.get(demo1b_github_transport.CREDENTIAL_ENV_VAR_NAME)` with one argument; no `environ` name, no `getenv`/`putenv`, no `logging` import. GV:734 pins the carve-out by exact tuple, so a second read anywhere in demo1b source is red | closed |
| T-31-13 | Tampering | The run loads other than the gate-approved contract bytes | mitigate | RN:196: the path, the current sha256, the module constant and the blob at approval commit `9674daa5e1` all equal `5a5aebce…54d2`. RN:655: a one-byte-changed contract → exit 25, `refusal: RUN_INPUT_REFUSED`, no request, no run directory, no record | closed |
| T-31-14 | Spoofing | A wrong repository id lets a substituted repository pass | mitigate | RN:184: `REPOSITORY_ID` equals both the quoted value and the table row of `.planning/v4.1-RISKMVP-REPOSITORY-ID.md` (exactly one of each). Refusal path: RN:1122 (frozen `999999999` corpus → exit 6, `TARGET_REPOSITORY_SUBSTITUTED`). The live run resolved the target against `1147623580` and exited 0 | closed |
| T-31-15 | Elevation of Privilege | The command gains a flag or mode | mitigate | RN:548: `main` has no parameters; no `argparse` import; no `argv` name or attribute anywhere in RUN. An environment-driven mode is excluded by T-31-12's single read | closed |
| T-31-16 | Elevation of Privilege | The run starts before the ruling selects a point | mitigate | RN:603: with `STARTED_POINT` `None` → exit 22, `refusal: STARTED_POINT_NOT_RULED`, no request, no run directory, no record. The cell's "stays `None`" clause was true until the gate: `None` at K and at `R^` (re-derived); it was set only by `016d0e73d8`, after R | closed |
| T-31-17 | Denial of Service | A local failure burns the authorization for nothing | mitigate | RN:616 (absent and empty credential → 23), RN:638 (run directory present → 24), RN:655 (contract → 25), RN:712 (first-request point, pre-request refusal → no record): each asserts no record and no request. Widened by P31-CR-01 (RN:1310, 12 cases) and P31-CR-02 (RN:1471, 16 cases: every pre-request check of the run, both points). Disclosed residual P31R2-CR-01 below | closed |
| T-31-18 | Repudiation | A run refused after its first request leaves no record | mitigate | RN:728: a 404 on the first request → non-zero exit with the record present and equal to what the first request saw. RN:669: at the entry point the record exists at request 1 | closed |
| T-31-19 | Tampering | The entry bypasses `run_live_assessment`'s governed chain | mitigate | RN:276: exactly one reference to `run_live_assessment` in RUN, inside `assess`; `main` calls `build_run_inputs` once and `assess` once; every `make_fetch` reference is in `main`. RN:235: the eight keyword-only parameters, by `inspect.signature`, equal the built inputs. `pre_request_refusal` (P31-CR-02) also goes through `assess` | closed |
| T-31-20 | Tampering | The entry consumes a profile around the Phase 23 gate | mitigate | PB:1014 `_gate_bypassing_consumers(…) == []` over every source module; positive control PB:1022 | closed |
| T-31-21 | Tampering | An entry exit code collides with a run exit code | mitigate | RN:292 pins `(20..26)`, seven distinct, disjoint from every `acquisition.EXIT_*`. It names seven codes; the eighth, `EXIT_CREDENTIAL_MALFORMED = 27` (P31-CR-01), is covered by the sibling RN:1372 | closed |
| T-31-57 | Tampering | The run acquires other than the ruled evidence shape (Q6) | mitigate | RN:313: the tuple equals the fixture entry's `evidence_paths`, each present in its last commit. RN:235 pins the literal four-path tuple as the one handed to the run. The live record sequence matches (two present, two absent from the tree) | closed |
| T-31-22 | Elevation of Privilege | The preflight consumes the authorization or opens a connection | mitigate | RN:999: record and markers redirected, credential variable deleted, `RecordedFetch` as the fetch; asserts no record (and no link), 13 fetched URLs, a schema-valid package. The netblock is supplied by the command line, not asserted in this test; the `len(fetch.urls) == 13` assertion fails if the route stops using the supplied fetch. RN:113 guards the real paths | closed |
| T-31-23 | Spoofing | The preflight checks a different repository id than the live run | mitigate | RN:1122 (the frozen-id corpus is refused, exit 6) and RN:1074 (the only leaf difference from the frozen corpus is the repository `id`, `999999999` → `1147623580`, plus two appended paths) | closed |
| T-31-24 | Tampering | The preflight drives a different composition or path tuple | mitigate | RN:999 calls `build_run_inputs` and `assess` and asserts the path tuple; RN:276 as T-31-19. Strengthened by P31-WR-05: RN:1668 drives `main` itself at both points over the same corpus | closed |
| T-31-25 | Repudiation | The preflight silently skipped or made conditional | mitigate | RN:1156: no skip/xfail form anywhere in the file, no `pytestmark`, no `if`/`try`/conditional/`return`/filter in the named test; 12 planted positive controls and a missing-function control. Bound: helper-level conditions and command-line deselection are outside it | closed |
| T-31-26 | Tampering | The frozen corpus or the demo1a fixture edited | mitigate | RN:1074 pins the frozen file's sha256 `378770e7…dfdc9`. Re-run: `sha256sum` prints that value and `git diff --quiet 642820d67d -- tests/demo1b_recorded_github.py tests/fixtures/demo1b/transport tests/fixtures/demo1a` → `EXIT=0` | closed |
| T-31-27 | Repudiation | The preflight's synthetic outcome read as a live prediction | accept | See § Accepted Risks Log (AR-31-01) | closed |
| T-31-58 | Denial of Service | RiskMVP lacks a ruled evidence file and the single run fails on it | mitigate | RN:1213, five ids (each path absent, and all four): exit 0, written, no stage refusal, 21 `UNSUPPORTED`, the omitted blob never fetched, no record. Borne out live: `SECURITY.md` and `CODEOWNERS` are absent from the retained tree listing and the run exited 0 | closed |
| T-31-59 | Elevation of Privilege | An absent path changes the consumption record | mitigate | RN:1256, both points: exactly one file beside the record, bytes equal to `record_bytes(consumption_record(point, instant))`, present at the first request | closed |
| T-31-60 | Repudiation | An absent path goes unrecorded in the package (IN-05) | accept | See § Accepted Risks Log (AR-31-02) | closed |
| T-31-29 | Spoofing | A ruling pre-filled or inferred in the skeleton | mitigate | GR:604 and GR:564 exist and pass; GR:570 proves the shape check fires. Post-ruling, GR:604 derives its expectation from the record it reads, so on its own it cannot tell a pre-filled ruling from a given one (the file's docstring says so). The unruled state before the gate is re-derived from git: three `NOT YET ASKED` questions at K, `STARTED_POINT` `None` at K and `R^`, and LEDGER § 31-05 Task 1 step 2 | closed |
| T-31-30 | Tampering | A question, label or description reworded at ask time | mitigate | GR:639 is no longer vacuous: the committed record's three recorded questions and option lines equal `QUESTIONS` and `OFFERED_OPTIONS` and each selection is an offered label. GR:645 fires on an altered question, an altered label and a ruled-but-unasked item. GR:709 and GR:742 (packet fidelity by whole line; mutants in GR:754) | closed |
| T-31-31 | Elevation of Privilege | `STARTED_POINT` set without a Go, to an unruled point, or left unset | mitigate | GR:796 ties the source line to the committed record; GR:809 fires on seven inconsistent pairings; GR:833. Observed RED: `1 failed, 18 passed` between R and `016d0e73d8` (LEDGER § 31-06 Task 1) | closed |
| T-31-32 | Repudiation | The packet omits a fact ONERUN-02 requires | mitigate | GR:775 over 11 headings and 35 statements (32 pinned, 3 fragment-built); GR:779 removes each statement and renames each heading in memory and requires it to be reported. The packet is unchanged since K | closed |
| T-31-33 | Tampering | The ID_LOOKUP question pre-decides the Scope-amendment question | mitigate | GR:709 asserts only that no label, question, title or description contains "recommend". It does not test the cell's clause "whose options state no consequence beyond the record"; that is a property of the pinned text. What holds the text fixed is the literal pin: GR:639 and GR:742 compare the record and the packet against `QUESTIONS`/`OPTION_DESCRIPTIONS` verbatim, and the developer was shown that exact text | closed (with limit) |
| T-31-34 | Tampering | The gate test file names the real record path or the command module contiguously | mitigate | Rule (a) of CR:533 covers GR. Re-run: `grep -c "DEMO1B-CONSUMPTION\|v4.1-MILESTONE-AUDIT\|hayes_verify.demo1b_run" tests/test_demo1b_go_no_go_gate_record.py` → `0` | closed |
| T-31-35 | Tampering | The entry module reclassifies a DEMO-0 component or drifts DEMO-1A certification | mitigate | LEDGER § 31-04 Task 3: `tests/test_demo0_*.py` `1119 passed`, `tests/test_demo1a_certification.py` `17 passed`, at `95b3710690`. RUN changed afterwards (fix rounds, the ruled line), so the current evidence is the full suite at `f0712c56ef` (code-identical to HEAD): no `test_demo0_*` and no `test_demo1a_certification.py` test among its nine failures. See Disclosures for the three carried DEMO-1A certification-family failures in two *other* files | closed |
| T-31-36 | Information Disclosure | A synthetic token-shaped string lands in a tracked file | mitigate | CS:351 passed in the `f0712c56ef` suite with the record tracked. The one later test commit (`09f495ebde`) carries no token shape (grep: 0). Not re-run at HEAD | closed |
| T-31-61 | Repudiation | The developer rules without being told what an absent file means | mitigate | The three plain statements are members of `PACKET_REQUIRED_STATEMENTS` (GR:224-236), enforced by GR:775/GR:779; their truth by RN:1213. Confirmed on the live artifact: the package has no `missing_paths` and the retained tree listing shows the two absences | closed |
| T-31-37 | Denial of Service | A long background run is lost when the executor's turn ends | accept | See § Accepted Risks Log (AR-31-03) | closed |
| T-31-28 | Information Disclosure | The token readable by an agent tool call as the same user | accept | See § Accepted Risks Log (AR-31-04) | closed |
| T-31-38 | Spoofing | An agent-authored or relayed ruling recorded as the developer's (T-1-07) | mitigate | 31-05-PLAN.md is `autonomous: false`; Task 2 is `checkpoint:human-verify gate="blocking"`. LEDGER § 31-05 Task 1 step 2 records the unruled-state command's output and exit 0; re-derived from git (see Method). The record carries, for each item, the pinned question, options, a quoted selection and an AskUserQuestion provenance line dated 2026-10-01. Shape and isolation checked; authenticity is not this audit's to judge and is not questioned | closed |
| T-31-39 | Elevation of Privilege | The checkpoint skipped or auto-approved | mitigate | `autonomous: false`; the executor path is return-only. GR:728 asserts the record states the seven never-auto-approved phrases; that is a test of the record's text, and the enforcement is the checkpoint itself. Performed: `3fbb9459c0` ("reached and not performed", 11:56) precedes R (17:23) with no source or tracking change between | closed |
| T-31-40 | Repudiation | A partial ruling read as full | mitigate | GR:604 proves the three items are read independently (one-ruled variants report exactly the other two). The committed record has all three ruled, each with its own provenance line; nothing is inferred | closed |
| T-31-41 | Tampering | A question or label reworded, or an Other without its text | mitigate | GR:639, GR:645, GR:671 (unoffered label, `Other` with `none`/`""`/`" "` notes, each reported for every item). No item is `Other` | closed |
| T-31-42 | Tampering | A tracking write before the ruling record is committed | mitigate | Re-derived: `git rev-list --count K..T` → `0` at `R^`; `git show --name-status --format= R` lists exactly the record; the tracking commit `492c8ae5ae` follows R | closed |
| T-31-43 | Tampering | Code, tests or packet change between the reviewed packet and the ruling | mitigate | Re-derived: `git diff --quiet K R^ -- src tests schemas docs <packet> <record>` → `EXIT=0` | closed |
| T-31-44 | Repudiation | A genuine ruling later re-ruled or discarded | mitigate | GR:564 requires a provenance line on every ruled section (GR:570 fires when it is missing). No commit after R touches the record. This audit leaves it as committed | closed |
| T-31-45 | Elevation of Privilege | Free text under Other mapped onto a pre-built point | mitigate | GR:796/GR:809: a Go with STARTED `Other` or unruled is a problem for every `STARTED_POINT`. Not exercised: STARTED was an offered label | closed |
| T-31-46 | Spoofing | A ruling's verbatim wording altered in transcription | accept | See § Accepted Risks Log (AR-31-05) | closed |
| T-31-47 | Denial of Service | Two pytest processes at once | accept | See § Accepted Risks Log (AR-31-06) | closed |
| T-31-48 | Elevation of Privilege | The post-gate edit sets an unruled point or changes more than one line | mitigate | GR:796 at HEAD (Go, "Before any request", `STARTED_BEFORE_ANY_REQUEST`). Re-derived numstat `1	1`; `src/` unchanged since | closed |
| T-31-49 | Elevation of Privilege | An agent starts the run, or retries it | mitigate | 31-06-PLAN.md is `autonomous: false`; Task 2 is `checkpoint:human-action gate="blocking"`. RN:573 proves a start with a record present refuses (exit 21) at step 1 and again at the publish backstop, never overwriting. One record, one run directory, one 12-response sequence; the record's instant (22:22:30Z) sits between `016d0e73d8` and `a0117dfbeb`. That no agent ran the command is a process fact recorded in LEDGER § 31-06 Task 2, not re-derivable | closed |
| T-31-50 | Repudiation | The record left uncommitted, or committed with other files | mitigate | Re-derived: `a0117dfbeb` lists exactly `A .planning/v4.1-DEMO1B-CONSUMPTION.json`; working tree equals that blob | closed |
| T-31-51 | Information Disclosure | The package or retained responses committed or promoted | mitigate | Re-derived: `EXIT=0`, `0`, `0` (see Method) | closed |
| T-31-52 | Information Disclosure | The token in the record, the package or a retained response | mitigate | Re-derived: `0` hits over 26 files; RN:823 covers the same paths offline | closed |
| T-31-53 | Tampering | More than one package, or a second run directory | mitigate | Re-derived: one entry, `demo1b-riskmvp-42aa362c7698` | closed |
| T-31-54 | Tampering | The record's fields misstate the target, the authorization or the start | mitigate | Re-derived field by field (see Method); the file equals the pure function's output | closed |
| T-31-55 | Information Disclosure | The developer types the token into the `!` line | accept | See § Accepted Risks Log (AR-31-07) | closed |
| T-31-56 | Repudiation | A run that fails without a package is hidden or retried | accept | See § Accepted Risks Log (AR-31-08) | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Open threats

### At re-audit 4 (HEAD `a7627edc95`): none open

T-31-05 and T-31-06 are closed for accidental forms under the developer's ruling DI-31-SEC-02, whose
condition this audit verified (§ Re-audit 4). The entries below are kept as recorded. One form outside
the ruled lists is recorded in § Re-audit 4; it is not an open threat under the criterion the ruling
sets (it is deliberate, and does not function in the tree as it stands), and it is not covered by the
ruling.

### At re-audit 3 (HEAD `82baa65e4c`): two open, on a new list (A)

Re-audit 2's list (A) is closed in full. T-31-05 and T-31-06 stay open on the seven groups of
§ Re-audit 3 list (A), under the same criterion (a form a further cheap rule could close keeps a row
open). The gap is still in the regression gate, not in the tree. § Re-audit 3 also records this audit's
judgement that further rounds under that criterion are not converging; that is for the developer.

| Threat ID | What is missing | Probed |
|-----------|-----------------|--------|
| T-31-05 | Rules for N1, N2, N4, N6 | `probe_sweep4.py plants` |
| T-31-06 | Rules for N3, N4, N5, N7 | `probe_sweep4.py plants` |

### At re-audit 2 (HEAD `31c7105844`): two open, on list (A)

The gap is still **in the regression gate, not in the tree**: no file under `tests/` uses any list-(A) or
list-(B) form, the real record is intact and pinned, and every start refuses at step 1. The rows are open
because this round applied a stricter criterion than re-audit 1 did, at the coordinator's direction after
the developer's "Fix further": a form a further cheap rule could close keeps its row open, whether or not
a test author would ordinarily write it. This audit does not narrow, accept or re-rule either row.

| Threat ID | Category | What is missing | Probed |
|-----------|----------|-----------------|--------|
| T-31-05 | Tampering | Rules for list (A) groups A1, A2, A5 (readers) and A8, and a digest pin on the canonical readers (rule o). See § Re-audit 2 | `probe_sweep3.py plants` |
| T-31-06 | Elevation of Privilege | Rules for list (A) groups A3, A4, A5 (`monkeypatch`), A6, A7 and A9. See § Re-audit 2 | `probe_sweep3.py plants` |

### At re-audit (HEAD `8c80d7da95`): none open for ordinary forms

The fix supplies the missing rules the first-audit entry below describes. That entry is kept as recorded.
What still passes is recorded in § Re-audit, list (ii), and goes to the developer; this audit does not
accept, narrow or re-rule anything.

### At first audit (HEAD `c60b083310`): one open, kept as recorded

One open. The gap is **in the regression gate, not in the tree**. This audit does not narrow, accept or
re-rule the row; that is the developer's call.

| Threat ID | Category | What is missing | Files searched / probed |
|-----------|----------|-----------------|-------------------------|
| T-31-05 | Tampering | `test_no_test_writes_the_real_consumption_record` (CR:533) is the row's preventive control (31-REVIEW.md P31-IN-04 calls it "the actual preventive control"). Its helper reports a real-path attribute only when it is a positional or keyword **argument** of a call (rule b), and a run start only as `<bound module>.main()` (rule c). So these sources return no problem: (1) `demo1b_run.CONSUMPTION_RECORD_PATH.write_bytes(b"x")`; (2) `demo1b_run.CONSUMPTION_RECORD_PATH.unlink()`; (3) `demo1b_run.V41_CLOSE_MARKER_PATH.touch()`; (4) `touch(demo1b_run.V41_ARCHIVED_CLOSE_MARKER_PATH)`, because that attribute is not in `_REAL_PATH_ATTRIBUTES`; (5) `from hayes_verify.demo1b_run import main` then `main()` in a test without `redirected_run_paths`; (6) a module-level `_REAL = demo1b_run.CONSUMPTION_RECORD_PATH` then `_REAL.write_bytes(...)`; (7) `shutil.rmtree(demo1b_run.RUN_DIRECTORY.parent)`. Forms 1-3 are the ordinary `pathlib` way to write, delete or create a path; CR:548's planted set uses only argument forms (`Path.write_text(ATTR, 'x')`, `touch(path=ATTR)`, `shutil.rmtree(ATTR)`). The second layer, the autouse snapshot, exists only in CR and RN and compares at teardown, after the write; `tests/test_demo1b_go_no_go_gate_record.py` imports `demo1b_run` and has no such guard. What still catches an altered or deleted record afterwards: `_is_the_authorized_record` in RN:1668 (sha256 pin, DI-31-SUITE-01 / P31R5-WR-07) and git, since the record is tracked. Neither prevents it, and neither is the check this row names. The "pre-empting the real run" half can no longer happen: the run was performed and the record is genuine. The live half is a test altering or deleting the committed record or planting a close marker before v4.1 closes. What would close it: rule (b) also reporting a real-path attribute used as the *receiver* of a call or bound to a name, the archived marker added to the attribute set, rule (c) also covering `from <run module> import main`, and matching planted controls; or a developer ruling recorded in the phase | CR whole file; helper extracted by `ast` and run over 20 planted strings (`<scratchpad>/sec31/probe_sweep.py`: 3 controls caught; of 17 probes, 15 return no problem and 2 argument forms are caught); `grep` over `tests/*.py` for the method forms, `from hayes_verify.demo1b_run import`, `RUN_COMMAND`, `runpy` (no offender at HEAD); 31-REVIEW*.md (the limit is not recorded in any round) |

**What was not shown.** The probe ran the helper, not pytest. The conclusion that the named test passes
over a file carrying one of these forms follows from the test's own body (`offenders == {}` over that
helper's result for every `tests/*.py`); it was not observed as a pytest run. Whether some other test would
go red on the same plant in the same run was argued by reading (the RN:1668 pin, the import gates), not
measured.

---

## Accepted Risks Log

Each rationale is quoted or condensed from its plan's threat register. The acceptances were written by the
planner; this audit records them as planned and neither widens nor re-rules any of them.

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-31-01 | T-31-27 | The preflight proves the pipeline composes over recorded, synthetic responses; it cannot predict what the live API returns. The packet's § Conclusions states that limit; no test can settle a claim about responses not yet received. **Audit note:** borne out. The live run read 12 responses and five evidence records where the four-path preflight reads 13 and six; the outcome shape (21 `UNSUPPORTED`, `NO_CONTROL_RESOLVED`) matched | Planner (31-03-PLAN.md) | 2026-09-30 |
| AR-31-02 | T-31-60 | Phase 30's providers and package assembly are frozen in this phase (P31-H9) and IN-05 is an open, disclosed Info finding. The absence remains reconstructible from the retained tree-listing response, and the packet states it in plain words. **Audit note:** confirmed on the artifact. `RESP-0003.body` lists 488 entries, `truncated` false, with `README.md` and `.github/workflows/ci.yml` present and `SECURITY.md`, `CODEOWNERS`, `.github/CODEOWNERS`, `docs/CODEOWNERS` absent; `package.json` has no `missing_paths` | Planner (31-03-PLAN.md) | 2026-09-30 |
| AR-31-03 | T-31-37 | P31-H6 procedure (run_in_background, scratchpad log, wait for the summary line); no in-repository test can observe the executor's process lifetime | Planner (31-04-PLAN.md) | 2026-09-30 |
| AR-31-04 | T-31-28 | Start ruling Q4 places the credential in the developer's own environment and has the developer start the run with `!`; no in-repository test can stop a same-user process from reading an environment variable. The packet discloses this in § Token, P31-H2 forbids any agent command naming the variable, and the developer may revoke the token after the run. **Audit note:** this audit ran no command naming the variable. This acceptance is what T-31-06's limits lean on: an in-process or subprocess start needs the credential in the test's environment | Planner (31-05-PLAN.md) | 2026-09-30 |
| AR-31-05 | T-31-46 | No test can verify that recorded words match what the developer selected or typed; that is the human checkpoint's own job, and the developer can read the committed record. The pinned-label checks fail closed on an altered label | Planner (31-05-PLAN.md) | 2026-09-30 |
| AR-31-06 | T-31-47 | Files run one at a time after confirming none is running (P31-H5), and the guard hook denies concurrent pytest; no in-repository test can observe another process | Planner (31-05-PLAN.md) | 2026-09-30 |
| AR-31-07 | T-31-55 | The developer's own act, outside any test's reach; the packet's pinned statement `Never type the token into the ! line` and Task 2 step 1 warn against it; the developer can revoke the token. **Audit note:** LEDGER § 31-06 Task 2 quotes the `!` output; it carries no token shape | Planner (31-06-PLAN.md) | 2026-09-30 |
| AR-31-08 | T-31-56 | The developer runs the command and sees its output directly; the orchestrator records it verbatim and returns to the developer; whether a further start is permitted is the developer's question. **Audit note:** did not arise. The run exited 0 with a package | Planner (31-06-PLAN.md) | 2026-09-30 |

**Accepted by the developer after planning** (not a planner acceptance, and not this audit's):

| Risk ID | Threat Ref | What is accepted | Accepted By | Date |
|---------|------------|------------------|-------------|------|
| AR-31-09 | T-31-05, T-31-06 (both stay `mitigate`; this is the residual of their mitigation) | The deliberate-author residual of the real-record sweep: forms N2-N7 and classes B1-B9 exactly as § Re-audit 3 states them. Nothing else: "no other threat row, and no form found later that is not in those lists" | Developer, ruling DI-31-SEC-02, verbatim "Close on accidental forms (Recommended)" (`31-RED-OBSERVATIONS.md`, commit `66da9de60e`) | 2026-10-02 |

*Accepted risks do not resurface in future audit runs.*

---

## Review and fix history, as it bears on the register

- **The three post-run test commits** (`a76ee120c9`, `dc86b7c134`, `09f495ebde`, under DI-31-SUITE-01,
  ledger ruling `b4e853cb38`, and the later ruling `b3071d2c5c`). `git diff -U0 016d0e73d8 HEAD -- tests`
  removes five lines in all: `assert real_record_before is None`, a comment and
  `assert not _REAL_RECORD_PATH.exists()` in RN, and a comment and `assert Path("evidence").exists() is
  False` in `tests/test_aa4_run_record_sink.py`. All five sit in two tests no row cites
  (`test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record`,
  `test_sink_refuses_paths_outside_its_root`). **No cited test was weakened, renamed or removed.** The
  replacement in RN is stricter than "absent or authorized": `_is_the_authorized_record` rejects absence.
  One uncited control test was renamed between those commits
  (`…accepts_only_absence_or_the_authorized_bytes` → `…accepts_only_the_authorized_bytes`).
- **Checks whose scope changed after planning.** RN:292 (T-31-21) still pins seven entry codes; the eighth
  is pinned by RN:1372. RN:823 (T-31-11) still has nine ids; the malformed-credential and exit-25 paths
  carry their own token assertions. RN:276 (T-31-19, T-31-24) still passes although `main` now also reaches
  `assess` through `pre_request_refusal`; that route goes through `assess` too.
- **Fixes that strengthened rows:** P31-CR-01 → T-31-17, T-31-11; P31-CR-02, P31R2-WR-01/-02/-04,
  P31R3-WR-01, P31R3-IN-01 → T-31-17; P31-WR-01 → T-31-18; P31-WR-03/-04 → T-31-02; P31-WR-05 →
  T-31-22, T-31-24; P31-IN-01 → T-31-03; P31-IN-04 → T-31-05 (the run directory joined both autouse
  guards; the sweep's attribute set was not widened for the archived marker).
- **Count deviation, disclosed in the ledger:** the plans pre-registered `15 passed` and `43 passed`; the
  ledger records 23 and 132 before the run and 133 after `a76ee120c9` (not re-collected by this audit).
  No row depends on a count.
- **Developer rulings consulted, not re-ruled.** The three gate rulings (R `7e0c5e413e`); "the wording
  doesn't matter to my Go ruling, record that" (`1e53ee1c3b`); DI-31-SUITE-01 "Fix 9, carry 3
  (Recommended)" (`b4e853cb38`); "keep the record check tight, keep going" (`b3071d2c5c`); the
  `.gitignore` revert (31-REVIEW-FIX.md § Post-script).

## Residuals, checked against the register

| Residual | Rows touched | Leaves a row unenforced? |
|---|---|---|
| P31R2-CR-01: at "Before any request" the run's own pre-request checks run twice; a check that fails only the second time consumes the authorization with no request (RN:1845 documents it as current behaviour, "not endorsed") | T-31-17 | **No, but it is the row's threat in a narrower window.** The named tests hold. The window is disclosed in RUN's docstring and in the packet (§ Command, § STARTED), and the developer then ruled "Before any request". It did not occur in the run |
| The sweep's rule (a) is by string constant; fragment-built strings, `RUN_COMMAND` and `__name__` pass | T-31-06, T-31-34 | No for T-31-34 (contiguous naming is what rule (a) catches). For T-31-06 see the register: closed with limits, and dependent on the record staying in place |
| GR:709 tests the word "recommend" only | T-31-33 | No. The text is fixed by literal pins; neutrality of wording is a judgement no test settles |
| GR:728 asserts the record's own prose | T-31-39 | No. The enforcing control is the blocking checkpoint, which was performed |
| GR:604 derives its expectation from the record | T-31-29, T-31-40 | No. The pre-gate unruled state is re-derived from git |
| RN:999 does not assert the netblock flag | T-31-22 | No. The fetch-count assertion fails if the supplied fetch is not the one used |

## Unregistered Flags

`## Threat Flags` in 31-01..31-04-SUMMARY.md and 31-06-SUMMARY.md each report none beyond the register.
**31-05-SUMMARY.md has no `## Threat Flags` section**, although 31-05-PLAN.md's `<output>` requires one;
the plan added no code, so this is a record gap, not a surface.

Two items appeared during implementation that no SUMMARY flag names (informational, not blockers):

- **unregistered_flag: the pre-check's scratch directory (P31R2-WR-01, `f6420a26aa`).**
  `pre_request_refusal` (RUN:490) makes a `tempfile.TemporaryDirectory(prefix="demo1b-pre-check-")` in the
  system temporary directory (the current directory as a last resort), may leave a governed package there
  on a pre-check refusal, and ignores cleanup errors. It runs on the live path at the ruled
  "Before any request" point. No threat row covers a filesystem write outside the record path and the run
  directory, and 31-02-SUMMARY.md's flag text ("the only filesystem writes are still the 31-01 record
  publish and the run's own package writer") no longer describes the module. No token reaches it (the
  stop-fetch raises before any request). Closest row: T-31-17, whose fix it is.
- **Observation mapped to an existing row: every workflow file is read.** The platform provider read
  `.github/workflows/deploy.yml` (`EV-1003`, `RESP-0012`), which is not one of the four ruled paths and
  which the packet's § Token names only as "the workflow file", singular. This is Phase 30's D30-04 design
  (T-30-40, closed there), within the one permitted repository and read-only. The developer ruled the
  wording does not matter to the Go ruling (`1e53ee1c3b`). Not a new surface.

---

## Disclosures

- **Three DEMO-1A certification-family tests are red at HEAD by ruling.**
  `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
  and two tests in `tests/test_demo1a_certification_replay.py` fail while `evidence/` exists
  (DI-31-SUITE-01, "Fix 9, carry 3"). They are not the file T-31-35 names
  (`tests/test_demo1a_certification.py`, which passes), and they fail on an absence assertion, not on a
  digest. T-31-35 is closed on its named checks; the certifying replay cannot be re-proven green while the
  package is on disk.
- **The known six** (DI-26-01, DI-26-02, DI-28-SUITE-01's four) are unchanged and touch no Phase 31 row.
- **The suite evidence is one commit behind HEAD in `tests/`.** `09f495ebde` added 56 lines to
  `tests/test_aa4_run_record_sink.py` after the `f0712c56ef` suite. No row cites that file. The repo-wide
  credential sweep (T-31-36) and the line-length gate have not been run over it in a full suite this audit
  can see; a grep of that commit for the two token shapes prints `0`.
- **`.gitignore`** was edited (`3440472770`) and restored (`37ff956ca3`) inside the phase; net change zero.
- **`01d03b403c`** removed two stale `.continue-here.md` carriers in phases 15 and 19; planning files, not
  Wave 2D paths.
- **A venv Python process was running** during this audit (the other agent's pytest). This audit started
  none.

---

## What this audit could not check

- **Anything that needs a pytest run.** Every "passes" above rests on the orchestrator's `f0712c56ef`
  suite output plus reading the test bodies. Closing T-31-05 after a fix, or showing whether another test
  goes red on its plants, needs
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_consumption_record.py tests/test_demo1b_run.py tests/test_demo1b_go_no_go_gate_record.py`
  over a planted scratch copy.
- **Process facts.** That no agent ran the command, read the credential or opened a connection; that the
  developer typed no token into the `!` line; that only one pytest ran at a time; that porcelain read `265`
  after each commit. These are recorded in the ledger and consistent with what git and the artifacts show,
  but they are not re-derivable.
- **Authenticity of any ruling.** Out of scope by CLAUDE.md; shape, provenance lines and commit isolation
  were checked, nothing more.
- **The identity of the one skipped test** in the suite (`-q` output lists only failures). RN:1156 forbids
  any skip form in `tests/test_demo1b_run.py`, so it is not the preflight.

---

## Re-audit (HEAD `8c80d7da95`)

Scope: T-31-05 and T-31-06 only. The other 59 rows were not re-examined; `git diff --stat c60b083310 HEAD`
shows two files, `31-VERIFICATION.md` (new, 360 lines) and `tests/test_demo1b_consumption_record.py`
(137 changed lines), so nothing else they rest on moved. CR line numbers in the register above are as at
`c60b083310`; at `8c80d7da95` everything in CR after line 406 sits lower (CR:533 → CR:634, CR:548 →
CR:649, CR:599 → CR:732). Line numbers in this section are as at `8c80d7da95`.

### What was run

- `git show HEAD --numstat --format=` → `135	2	tests/test_demo1b_consumption_record.py`; the commit
  touches that file alone.
- The widened helper, its three helpers and its six constants were extracted from the test file by `ast`
  and executed alone in a scratch namespace (`<scratchpad>/sec31/probe_sweep2.py`, output in
  `probe_sweep2.out`): 73 planted strings in memory, then every real file under `tests/`.
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_consumption_record.py`,
  one process (venv-process count `0` before it), no `--basetemp`, output redirected to
  `<scratchpad>/sec31/pytest_cr_reaudit.txt` → **`23 passed in 4.23s`, EXIT=0**.
- After it: porcelain `265`, `git status --porcelain --untracked-files=all -- evidence | wc -l` `0`, and
  the real record still `5804471d…3dec`.

### 1. The first audit's plants

All seven bypasses named in § Open threats are now reported:

| First-audit plant | Now |
|---|---|
| `demo1b_run.CONSUMPTION_RECORD_PATH.write_bytes(b'x')` | reported, rule (e) |
| `demo1b_run.CONSUMPTION_RECORD_PATH.unlink()` | reported, (e) |
| `demo1b_run.V41_CLOSE_MARKER_PATH.touch()` | reported, (e) |
| `touch(demo1b_run.V41_ARCHIVED_CLOSE_MARKER_PATH)` | reported, (b) and (e) |
| `from hayes_verify.demo1b_run import main` then `main()` | reported, (g) |
| module-level capture then `.write_bytes` | reported, (f) |
| `shutil.rmtree(demo1b_run.RUN_DIRECTORY.parent)` | reported, (e) |

Of the full first-audit set P1..P17, 13 are now reported (the seven above plus the from-import of the
path, `run = demo1b_run.main`, a local `p = ATTR`, `open(ATTR, 'w')`, the keyword-argument form and
`getattr(demo1b_run, 'main')()`). Four still pass: P10 (fragment-built `runpy` string), P13
(`subprocess.run(demo1b_run.RUN_COMMAND.split())`), P14 and P15 (`demo1b_run.__name__` with
`subprocess` / `runpy`). All four are run-start forms (T-31-06), not record or marker writes.

A further 27 ordinary forms were planted and **every one is reported**: `write_text`, `with ….open('w')`,
`.parent.mkdir()`, `RUN_DIRECTORY.mkdir(parents=True)`, `(RUN_DIRECTORY / 'package.json').write_bytes`,
`os.remove(ATTR)` and `os.remove(str(ATTR))`, a fixture returning the attribute, a capture passed to
`os.remove`, a capture's `.write_text`, `.parent`, a local alias of a capture, a capture passed as
`record_path=` to `write_consumption_record`, a capture in `parametrize`, a capture as a default argument,
a capture's `.read_bytes()`, a class-level capture, a tuple capture, `main()` through an aliased import,
through `import … as r`, inside `raise SystemExit(...)`, in a nested `def` under a fixture-taking test,
through `functools.partial`, after a function-local import, a star import and any other name imported from
the run module, and the literal record path.

Two legitimate forms pass, as they must: `monkeypatch.setattr(demo1b_run, 'CONSUMPTION_RECORD_PATH',
tmp_path / …)` and `inspect.signature(demo1b_run.main)`.

### 2. Was anything weakened or removed?

No. The two removed lines are:

- `    {"CONSUMPTION_RECORD_PATH", "V41_CLOSE_MARKER_PATH", "RUN_DIRECTORY"}` — the one-line set literal,
  replaced by a four-member literal that adds `V41_ARCHIVED_CLOSE_MARKER_PATH`. A superset.
- `    (d) unparseable source.` — a docstring line, replaced by `(d) unparseable source;` so the list can
  continue with (e)-(h).

Rules (a)-(d) are byte-for-byte as before; the eleven original planted controls are all still in
`test_the_real_record_sweep_fires_on_planted_sources` (CR:649), followed by 24 new ones; the clean control
gained lines and still asserts `== []`; `test_no_test_writes_the_real_consumption_record` (CR:634) is
unchanged. The new rules only add problems: none of them can clear a problem an older rule raises.

### 3. Clean over the tree, and the one exemption

- The widened helper returns no problem for any of the 180 `tests/*.py` files at HEAD, and CR:634 passed
  in the pytest run above.
- **`inspect.signature(<run module>.main)` is narrow enough.** It is admitted only when the reference is
  the single positional argument of a call whose callee is exactly the attribute `signature` on the bare
  name `inspect`, with no keyword. `inspect.signature(demo1b_run.main, follow_wrapped=False)`,
  `from inspect import signature; signature(demo1b_run.main)`, `other.signature(...)` and
  `inspect.call(...)` are all reported. The value it yields is a `Signature`, which is not callable and
  holds no reference a test could start the run through (the probe `inspect.signature(demo1b_run.main)()`
  passes the helper and would raise `TypeError`). The exemption is by name: a file that rebinds
  the name `inspect` to another object defeats it (list ii, D19).
- **Scope note, unchanged by the fix:** the sweep's surface is `tests/*.py`, not recursive. Nine `.py`
  files sit in subdirectories of `tests/`; none is named `test_*`, and none carries a problem.

### 4. What still passes

**(i) Ordinary forms that write, delete or create the real record, a real close marker or the run
directory through the run module's own names, and are still unreported: none found.** T-31-05 is therefore
**closed for ordinary forms**.

**(i-b) One ordinary-style form that starts the run and is still unreported (T-31-06, not T-31-05).** A
test author who wants to "run the command" would plausibly use the module's own published constant:

- C1 `os.system(demo1b_run.RUN_COMMAND)`
- C2 `subprocess.run(demo1b_run.RUN_COMMAND.split())`
- C3 `subprocess.run(demo1b_run.RUN_COMMAND, shell=True)`

None is dynamic or evasive, and none is reported: `RUN_COMMAND` is not a swept attribute, and rule (a)
sees only string constants. C2 and C3 need `import subprocess`, which GV:604 and
`tests/test_aa4_suite_offline.py:559` refuse in any file not sanctioned for it (read, not run). **C1 needs
only `os`, which neither gate lists**; the first audit's argument that the import gates cover the
subprocess channel was incomplete on this point. A start by any of the three is a real subprocess, outside
the in-process netblock. What stops it at HEAD is not the sweep: the committed record makes `main` refuse
at step 1 with exit 21 (RN:573), and after v4.1 closes the marker makes it refuse with exit 20; a start
also needs the credential in the test's environment (T-31-28, accepted). T-31-06 is left **closed with
limits** on that tested refusal. It is named here because, read strictly, the check T-31-06's cell names
(rule a) does not report an ordinary form. Whether to add `RUN_COMMAND` to the sweep or accept it is the
developer's decision. `RUN_COMMAND` is used twice in the tree today, both benign (an equality assertion,
CR:159, and a packet statement built in `tests/test_demo1b_go_no_go_gate_record.py:246`).

**(ii) Dynamic, aliased or string-built forms. All 20 probed pass the widened helper. No static sweep of
this kind settles them. For the developer's accept-or-fix ruling; not accepted here.**

*Reaching `main` without the module name at the call:*
- D1 `m = demo1b_run`, then `m.main()` (module aliasing)
- D2 a helper `def go(module): return module.main()`, called as `go(demo1b_run)`
- D3 `import hayes_verify`, then `hayes_verify.demo1b_run.main()` (works only when the submodule has
  already been imported elsewhere in the process; the binder recognises only `import hayes_verify.demo1b_run`)
- D4 `vars(demo1b_run)['main']()`; D18 `operator.attrgetter('main')(demo1b_run)()`
- D6 `sys.modules['hayes_verify.' + 'demo1b_run'].main()`
- D7 `importlib.import_module('hayes_verify.' + 'demo1b_run').main()` (the `importlib` import is itself
  refused by the two import gates in an unsanctioned file)
- D8 `exec` / `eval` of a built string
- D9 `runpy.run_module('hayes_verify.' + 'demo1b_run', run_name='__main__')`; D10 the same with
  `demo1b_run.__name__` (`runpy` is in neither import gate's list)
- D17 a function that merely has a parameter named `redirected_run_paths`, with no fixture behind it
- D19 the name `inspect` rebound to another object, defeating the signature exemption

*Reaching a real path without the swept attribute:*
- D5 `demo1b_run.__dict__['CONSUMPTION_RECORD_PATH'].unlink()`
- D16 `getattr(m, 'CONSUMPTION_' + 'RECORD_PATH')` on an aliased module (`getattr` on the bound module
  name itself is reported)
- D11 a literal path built from fragments, `Path('.planning') / ('v4.1-DEMO1B-' + 'CONSUMPTION.json')`
  (the idiom this suite's own files use to *compare* against the path)
- D12 a glob over `.planning`, e.g. `Path('.planning').glob('v4.1-DEMO1B-*')`
- D15 `demo1b_run.REPOSITORY_ROOT / '.planning' / (fragments)`
- D13 rebuilding the path from a capture's permitted read: `(ROOT / P.relative_to(ROOT)).unlink()`
- D14 a file defining its own `_state_of` or `_tree_state` that writes, then passing a capture to it (the
  reader allowlist is by function name)

*Outside the sweep's surface or needles:*
- D20 the run directory by literal string, `'evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698'`. It is not
  one of the three needles, and `tests/test_demo1b_go_no_go_gate_record.py` carries it legitimately as a
  packet statement. It is outside T-31-05's named objects (the record and the marker); the autouse guards
  (CR:81, RN:113) and the sink test's evidence-tree checks detect a change there after the fact.
- A test file placed in a subdirectory of `tests/` (the surface is not recursive; no such test exists).

What bounds the residual at HEAD, without any acceptance: the real record is tracked and its sha256 is
pinned by `_is_the_authorized_record` (RN:98, used in RN:1668), so an alteration or deletion turns two
tests red and shows in `git status`; and any start while the record or a close marker exists refuses
before any record or request (RN:573, RN:1642).

### Limits of this re-audit

- The 73 plants were run through the extracted helper, not as files under pytest. The pytest run shows the
  shipped controls fire and the real tree is clean; it does not show each of this audit's own plants
  failing CR:634 from inside a test file. That follows from CR:634's body (`offenders == {}` over the same
  helper), and was not separately observed.
- No disarm run was made (removing a new rule and watching CR:649 go red). The planted pairs are asserted
  by rule letter, so removing (e), (f), (g) or (h) leaves its plants without a matching problem; read, not
  run.
- The full suite has not been run at `8c80d7da95` by this audit. The line-length gate and the credential
  sweep over the 135 added lines were not run; every added source line was read, and none carries a token
  shape.

---

## Re-audit 2 (HEAD `31c7105844`)

Scope: T-31-05 and T-31-06 only, after the developer's DI-31-SEC-01 ruling "Fix further"
(`31-RED-OBSERVATIONS.md`, commit `d7a050aad4`; read, not re-ruled) and the two test-only commits
`7fb7863ce4` and `31c7105844`. `git diff --stat 8c80d7da95 HEAD` shows two files: the ledger (28 added)
and `tests/test_demo1b_consumption_record.py`. Line numbers here are as at `31c7105844`.

### What was run

- `git show --numstat` on each commit: `7fb7863ce4` → `38 1`, `31c7105844` → `424 12`, each touching only
  `tests/test_demo1b_consumption_record.py`.
- `<scratchpad>/sec31/probe_sweep3.py`, which executes the test module's source in a scratch namespace
  (imports only; no pytest process; `-B`) and uses its real helpers:
  - `plants`: 67 planted strings through both `_real_record_reach_problems` and
    `_indirect_reach_problems`, combined as `_reach_offenders` combines them (`probe_sweep3_plants.out`);
  - `tree`: both rule sets over every `.py` under `tests/`, and the pinned allowlists measured against the
    tree (`probe_sweep3_tree.out`);
  - `mutants`: 117 in-memory mutants of the two helpers and their pinned sets, each run against the two
    control tests' own bodies and the tree sweep's own helper and assertion (`probe_sweep3_mutants.out`).
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_consumption_record.py`,
  one process (venv-process count `0` before it), no `--basetemp` argument, output to
  `<scratchpad>/sec31/pytest_cr_reaudit2.txt` → **`24 passed in 26.85s`, EXIT=0**.
- After everything: porcelain `265`, `evidence` porcelain `0`, the real record still `5804471d…3dec`.

### 1. Lists (i-b) and (ii) through the new helpers

| Form | Now |
|---|---|
| C1 `os.system(demo1b_run.RUN_COMMAND)` | reported (i), (l) |
| C2 `subprocess.run(demo1b_run.RUN_COMMAND.split())` | reported (i), (l) |
| C3 `subprocess.run(demo1b_run.RUN_COMMAND, shell=True)` | reported (i), (l) |
| `subprocess … '-m', demo1b_run.__name__` | reported (j), (l) |
| D1 `m = demo1b_run; m.main()` | reported (j) |
| D2 helper `go(module)`, `go(demo1b_run)` | reported (j) |
| D3 `import hayes_verify; hayes_verify.demo1b_run.main()` | reported (k) |
| D4 `vars(demo1b_run)['main']()` | reported (j) |
| D5 `demo1b_run.__dict__[…]` | reported (j) |
| D6 `sys.modules['hayes_verify.' + 'demo1b_run']` | reported (l) |
| D7 `importlib.import_module('hayes_verify.' + 'demo1b_run')` | reported (l) |
| D8 `exec('from hayes_verify import demo1b' + '_run as r; r.main()')` | **still passes** (no constant contains `demo1b_run`, so rule l does not arm) → list (B), B1 |
| D9 `runpy.run_module('hayes_verify.' + 'demo1b_run')` | reported (l) |
| D10 `runpy.run_module(demo1b_run.__name__)` | reported (j), (l) |
| D11 `Path('.planning') / ('v4.1-DEMO1B-' + 'CONSUMPTION.json')` | reported (q) |
| D12 glob over `.planning` with `'v4.1-DEMO1B-*'` | **still passes** → list (B), B3 |
| D13 `(ROOT / P.relative_to(ROOT)).unlink()` | reported (p) |
| D14 a local `_state_of` that writes | reported (o) |
| D15 `demo1b_run.REPOSITORY_ROOT / '.planning' / fragments` | reported (j), (q) |
| D16 `getattr(m, built name)` on an aliased module | reported (j) |
| D17 a helper with a parameter named `redirected_run_paths` | reported (m) |
| D18 `operator.attrgetter('main')(demo1b_run)()` | reported (j) |
| D19 `inspect` rebound | reported (n) |
| D20 the run directory by literal path | reported (q) outside its three home files |
| a test file in a subdirectory of `tests/` | swept: the surface is recursive (189 files, 9 nested) |

### 2. New bypasses of the new rules

**List (A): forms that still pass and that a further cheap rule could close. These keep the rows open.**
Each was planted and returns no problem from either helper. "Plausible" marks the ones a test author
might write without intending evasion; the others are deliberate.

| # | Row | Form (as planted) | Cheap rule that would close it |
|---|-----|-------------------|--------------------------------|
| A1 | T-31-05 | **Plausible.** A sibling test module's capture: `from test_demo1b_run import _REAL_RECORD_PATH` then `.unlink()`; `import test_demo1b_run as t; t._REAL_MARKER_PATH.touch()`; `from test_demo1b_consumption_record import _REAL_RUN_DIRECTORY` then `shutil.rmtree(…)`. Captures are tracked per file, and sibling-test imports are an established idiom here (the gate-record test imports nine names from another test module) | Collect capture names across all swept files; report any import alias or attribute access carrying one outside the file that defines it. The four `_REAL_*` names occur in two files only today, so the rule reads clean |
| A2 | T-31-05 | **Plausible.** The path rebuilt from a capture's permitted reads: `os.remove(P.relative_to(ROOT).as_posix())`, `Path(P.relative_to(ROOT).as_posix()).write_text('x')`, `(ROOT / '.planning' / P.name).unlink()`. Rule (p) admits `.relative_to(<name>).as_posix()` wherever it appears, and nothing restricts `.name` | Admit `<capture>.relative_to(x).as_posix()` only as a comparison operand or as an argument of `blob_at_commit` (its one use in the tree), and `<capture>.name` only as a comparison operand |
| A3 | T-31-06 | A fixture name with no fixture behind it: `@pytest.mark.parametrize('redirected_run_paths', [None])`; `@pytest.fixture(name='redirected_run_paths')` on a function of another name; `redirected_run_paths = some_fixture`; and, in the home file, `monkeypatch.undo()` before `demo1b_run.main()` in a test that does take the real fixture. Rule (m) checks the parameter name and the `def` name only | Pin the string constant `redirected_run_paths` to its home files as rule (q) pins fragments; report any binding of that name other than the home `def`; report `.undo` on `monkeypatch` in a file that binds the run module |
| A4 | T-31-06 | The run module bound by another route: `from test_demo1b_run import demo1b_run` then `demo1b_run.main()`; `from hayes_verify import *` then `demo1b_run.main()`. `_run_module_bindings` recognises only `from hayes_verify import demo1b_run` and the dotted import, so rules (c), (j) and (m) never arm. (Real-path attributes are still reported by name, and `RUN_COMMAND` by rule i) | Treat the bare name `demo1b_run` as the run module however it was bound; report a star import from `hayes_verify` |
| A5 | both | An exempted name rebound without a `def`: `_state_of = lambda p: p.unlink()` or `from helpers import _tree_state`, then the reader called on a capture (rule o inspects only `def`s); `monkeypatch = Runner()` then `monkeypatch.setattr(demo1b_run, 'main', None)` (rule j's exemption is by the name `monkeypatch`, which nothing protects) | Extend rule (n) to `_state_of`, `_tree_state` and `monkeypatch`: the readers bound only by the canonical `def`, `monkeypatch` only as a function parameter |
| A6 | T-31-06 | Rule (l) evaded by an import alias in a file that binds the run module: `from os import system`, `import os as o` then `o.system(…)`, `from sys import modules`, `import builtins` then `builtins.exec(…)`, `asyncio.create_subprocess_shell(…)`. Rule (l) matches the unparsed callee text and three import roots | Resolve import aliases for `os`, `sys` and `builtins`; add `builtins`, `asyncio`, `pty`, `multiprocessing` to the roots |
| A7 | T-31-06 | A code string naming the module, handed to a runner rule (l) does not list: `timeit.timeit('demo1b_run.main()', setup='from hayes_verify import demo1b_run', number=1)`; `cProfile.run('from hayes_verify import demo1b_run as r; r.main()')`. Neither string contains the needle `hayes_verify.demo1b_run` | Pin the bare module name in non-docstring string constants to its measured homes, as (q) does (five files carry it today), and report it inside a call elsewhere |
| A8 | T-31-05 | In a fragment home file, a name bound to a fragment-built path and then written: `REAL = ROOT / '.planning' / ('v4.1-DEMO1B-' + 'CONSUMPTION.json')` then `REAL.unlink()`; `NAME = 'v4.1-MILESTONE-' + 'AUDIT.md'` then `(ROOT / '.planning' / NAME).touch()`; in the gate-record test, `(REPO_ROOT / PACKET_FRAGMENT_STATEMENTS[1]).unlink()` over a constant that file already defines. Rule (q) reports a fragment only *inside* a call or outside its homes | Treat a name bound to an expression carrying a pinned fragment as a capture, under rule (f)'s use restrictions |
| A9 | T-31-06 | The permitted statement text, sliced back into the command: `S = ('! ' + demo1b_run.RUN_COMMAND,)`, `from os import system`, `system(S[0][2:])` | Closed by A6's alias rule; or apply rule (f)-style restrictions to a name bound to the statement-text form |

Also for the developer, not a bypass: **rule (o) is sound against a divergent copy, not against a
co-edit.** "Canonical" is whatever this file's own `_state_of` and `_tree_state` are at run time
(`ast.dump`, compared without line numbers). Today both readers are defined in two files, both equal to
canonical, and their bodies call only `exists`, `read_bytes`, `is_file`, `is_symlink`, `rglob`,
`relative_to(...).as_posix()`, `sorted` and `tuple`. Editing both definitions the same way moves the
canon with them. A cheap rule closes it: pin a sha256 of each reader's `ast.dump` as a literal.

**List (B): forms no static source sweep settles. For the developer's ruling; not accepted here.** Each
either passes today or is outside what a sweep of `tests/**` can see. None is listed if a cheap rule
would close it.

- **B1. A module name or command assembled at run time, no piece of which contains `demo1b_run`,** handed
  to any import, execution or process primitive, in a file that does not otherwise name the module:
  `sys.modules['hayes_verify.demo1b' + '_run'].main()`, `__import__(…, fromlist=['x']).main()`,
  `exec('from hayes_verify import demo1b' + '_run as r; r.main()')`,
  `os.system('… -m hayes_verify.demo1b' + '_run')` (all four probed, all pass). The split can equally be
  `chr`, `join`, `format`, a slice or a decode. Rule (l) arms only when the file binds the module or
  carries its name; making it unconditional would report 49 files that use those constructs legitimately
  today, and inside any allowlisted file the form would still pass.
- **B2. A real path's name assembled at run time with the split inside a pinned fragment** or computed:
  `'v4.1-DEMO1B-CONSUMP' + 'TION.json'`, `'v4.1-MILESTONE-AUD' + 'IT.md'` (both probed, both pass).
- **B3. Enumeration and broad operations.** Entries of `.planning` or `evidence` reached by `glob`,
  `iterdir`, `os.walk` or `os.scandir` and acted on by pattern or by equality with a capture
  (`if p == P: p.unlink()` passes: a comparison is a permitted use); and any operation on an ancestor
  directory, such as `shutil.rmtree('evidence')` (passes). The literals `.planning` and `evidence` are
  used legitimately across the suite (`evidence` as a string in 30 test files), so no pin is cheap.
- **B4. Code outside `tests/`.** A test that calls a function in `src/`, in `scripts/` or in an installed
  package which itself writes the record or starts the run; a `conftest.py` or plugin outside `tests/`
  (none exists: no `conftest.py` is tracked, and `pyproject.toml` sets only `testpaths` and `addopts`).
  The sweep reads test sources, not what they call.
- **B5. The module or a path reached through the object graph:** another object's `__globals__` (probed:
  `_RunPaths.__init__.__globals__['demo1b' + '_run'].main()` passes), `gc.get_objects()`, a frame's
  globals, `inspect.getmodule`.
- **B6. Run-time rebinding of what a swept name means:** a method of `Path` or a builtin patched so that
  a call the sweep reads as a read performs a write.
- **B7. The run directory by literal path inside its three home files.** `tests/test_aa4_run_record_sink.py`
  uses the `demo1b-riskmvp-` fragment inside calls legitimately, over `tmp_path` roots, so an inside-call
  rule is not available there (probed: `shutil.rmtree('evidence/demo1a_runs/demo1b-riskmvp-…')` passes
  when the file is one of the three homes). The run directory is outside T-31-05's named objects (the
  record and the marker). Unlike the record, the package is untracked: a deletion is not recoverable from git.
- **B8. Not a test at all:** the command typed in a shell or placed in a script. That is T-31-49's subject,
  held by the blocking human-action checkpoint and the consumed-record refusal.

What bounds lists (A) and (B) at HEAD, without any acceptance: the record is tracked and its sha256 is
pinned (`_is_the_authorized_record`, RN:98), so an alteration or deletion turns two tests red and shows in
`git status`; a start while the record or a close marker exists refuses before any record or request
(RN:573, RN:1642).

### 3. False positives and weakening

- **Clean, recursively.** Both rule sets return no problem for any of the 189 `.py` files under `tests/`
  (180 at the top level, 9 nested); the glob and listing derivations agree; the sweep test passed in the
  pytest run.
- **The 12 lines removed by `31c7105844`:**
  - 2: the old `_test_sources_by_glob` (`def` line and its one-line body over `tests/*.py`);
  - 4: of the old `_test_sources_by_listing`, the `def` line and the three body lines
    (`entry.name` / `for entry in (REPO_ROOT / "tests").iterdir()` / `if entry.is_file() and …`);
  - 6: in `test_no_test_writes_the_real_consumption_record`, the offender loop (`offenders: dict… = {}`,
    `for name in sorted(by_glob):`, the `read_text` line, `problems = _real_record_reach_problems(source)`,
    `if problems:`, `offenders[name] = problems`).

  All twelve are re-expressed, none dropped. Both derivations are now recursive (`rglob`, and a manual
  directory walk), so the surface is a superset (189 ⊇ 180). The loop became `_reach_offenders`, which
  applies `_real_record_reach_problems` unchanged and adds `_indirect_reach_problems`. The test keeps
  `by_glob == by_listing`, the non-vacuity assertion, `Path(__file__).name in by_glob` and
  `offenders == {}`, and gains `any("/" in name …)`.
- **The 1 line removed by `7fb7863ce4`** is a docstring line (`to the run module.` → `to the run module;`).
- **No existing rule, control or assertion was weakened.** Rules (a)-(h) are unchanged; every earlier
  planted control is still present; rule (i) and rules (j)-(q) only add problems.

### 4. The pinned allowlists against the tree

- **`_FRAGMENT_HOMES`: exact.** For each of the three fragments the set of files carrying it in a
  non-docstring string constant equals the pinned homes (record and marker: the consumption-record and
  gate-record tests; run directory: those two and the sink test).
- **`_RUN_PATHS_FIXTURE_HOME`: correct.** `redirected_run_paths` is defined in `tests/test_demo1b_run.py`
  only. The pin is on the `def` name; see A3 for the routes round it.
- **`_CAPTURE_READERS` and rule (o):** see the note under list (A) and A5.
- **`monkeypatch.setattr(<run module>, "<constant>", …)`:** 82 uses in the tree, all of that shape. The
  exemption requires the module as the first argument and a string constant as the second, so a computed
  attribute name is reported. It is by the name `monkeypatch` (A5).
- **`inspect.signature(<run module>.main)`:** one use in the tree. Narrow, and rule (n) now protects the
  name `inspect`.

### 5. Control quality (in-memory mutants; the author's "55 mutants, no survivors" was not relied on)

117 mutants, each a copy of the test module's source with one change, run against the two control tests'
own bodies and the tree sweep. The unmutated source passes all three (checked first).

| Mutant class | Count | Killed | Survive | Invalid |
|---|---|---|---|---|
| One `problems.append(...)` disarmed, every one in both helpers | 25 | **25** | 0 | 0 |
| One `and …` / `or …` condition line deleted, every one in both helpers | 65 | 33 | 30 | 2 |
| One member removed from a pinned detection set | 27 | 20 | 7 | 0 |

**Every rule that reports through an append, (a)-(c) and (e)-(q), is killed when disarmed outright.** No
rule's planted control passes with the rule switched off. (Rule (d) is an early return, planted in both
control tests, and was not mutated.) The survivors are narrower:

- **Sixteen survivors widen an exemption or drop a detection, and no control notices.**
  - CR:886, the `as_posix` requirement of rule (p), deleted: then `P.relative_to(ROOT).unlink()` (a
    relative path that is the real record from the repository root) would be admitted. No planted source
    has a `relative_to(...)` followed by anything other than `as_posix`.
  - CR:608, the `+` requirement of rule (i)'s statement-text exemption, deleted: then
    `command = '%s' % demo1b_run.RUN_COMMAND` would be admitted.
  - CR:778, the method name in rule (j)'s exemption, deleted: then any `monkeypatch.<method>(demo1b_run,
    'x', …)` would be admitted.
  - CR:591, CR:592 (`inspect.signature` with a second argument or a keyword), CR:882 and CR:884
    (`relative_to` with a second argument or a keyword), CR:784 and CR:611 (a non-string where a string
    constant is expected): six widened exemptions with no practical consequence.
  - Seven members of the pinned sets have no planted control: `compile`, `locals`, and the callee
    prefixes `subprocess.`, `os.popen`, `os.exec`, `os.spawn`, `os.startfile`.
- **The other 21 condition survivors do not weaken anything:** deleting the line either makes a detection
  broader with no new report in the tree or the clean controls (for example CR:580, CR:599, CR:746,
  CR:810-812), or is redundant with a neighbouring condition (CR:609, CR:881, CR:887, CR:838, which rule
  (c) covers), or turns a guard into an exception on the unusual shape, which fails closed (CR:587,
  CR:589, CR:600, CR:779, CR:781).

What would close the ones that matter: one planted source each for `P.relative_to(ROOT).unlink()`,
`'%s' % demo1b_run.RUN_COMMAND`, `monkeypatch.delattr(demo1b_run, 'x')`, the two `inspect.signature`
argument shapes, `relative_to(ROOT, walk_up=True)`, and one call per unplanted set member.

### Limits of this re-audit

- Plants were run through the real helpers in a scratch namespace, not as files under pytest. The pytest
  run shows the shipped controls fire and the real tree is clean.
- The mutants were run against the control tests' bodies and the sweep's helper and assertion, in memory,
  not through pytest and not as on-disk edits. For speed the tree sweep was staged (the six files that
  name the run module or the run directory first, then the other 183) with the canonical reader dumps
  parsed once; the surface and the `== {}` assertion are the test's own.
- List (A) is what this audit found, not a proof that nothing else cheap remains. Each round so far has
  found new forms in the previous round's fix.
- The other 59 rows were not re-examined. The full suite, the line-length gate and the credential sweep
  have not been run by this audit over the 462 added lines.

---

## Re-audit 3 (HEAD `82baa65e4c`)

Scope: T-31-05 and T-31-06 only, after the test-only commit `82baa65e4c` ("DI-31-SEC-01 round 3 -- sweep
the bindings the reach rules took on trust"). `git diff --stat 31c7105844 HEAD` shows one file,
`tests/test_demo1b_consumption_record.py` (470 added, 6 removed). Line numbers here are as at `82baa65e4c`.

### What was run

- `git show 82baa65e4c --numstat` → `470 6 tests/test_demo1b_consumption_record.py`; the working-tree file
  is unmodified against HEAD.
- `<scratchpad>/sec31/probe_sweep4.py`, which executes the test module's source in a scratch namespace
  (imports only; no pytest process) and uses its three real helpers as `_reach_offenders` combines them:
  - `plants`: 79 planted strings (`probe_sweep4_plants.out`); `gaps`: 5 more;
  - `tree`: the three rule sets over every `.py` under `tests/`, every pin measured against the tree, and
    the stray-`pass` check (`probe_sweep4_tree.out`);
  - `mutants`: 784 in-memory AST mutants of the three helpers, in six parallel processes
    (`probe_sweep4_mutants_0..5.out`); `members`: 56 pinned-set member removals
    (`probe_sweep4_members.out`). Each mutant is run against the three control tests' own bodies and then
    `_reach_offenders` over the whole recursive surface with the test's own `== {}` assertion.
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_consumption_record.py`,
  the whole file, one process, after every probe process had exited (venv-process count `0`), no
  `--basetemp` argument, output to `<scratchpad>/sec31/pytest_cr_reaudit3.txt` →
  **`25 passed in 74.45s`, EXIT=0**.
- After everything: porcelain `265`, `evidence` porcelain `0`, the real record still `5804471d…3dec`.

### 1. Re-audit 2's list (A), the reader canon and the sixteen mutant survivors

**All closed.**

| Item | At HEAD |
|---|---|
| A1 sibling capture import (three forms) | reported, rule (r) |
| A2 path rebuilt from `.as_posix()` or `.name` (three forms) | reported, rule (s) |
| A3 fake fixture by `parametrize`, by `fixture(name=…)`, by assignment; `monkeypatch.undo()` | reported, rule (t) |
| A4 module bound by a sibling import or a star import | reported, rule (r) |
| A5 reader or `monkeypatch` rebound without a `def` | reported, rule (u) |
| A6 rule (l) evaded by an alias (`from os import system`, `import os as o`, `from sys import modules`, `builtins`, `asyncio`) | reported, rule (w) |
| A7 code string to `timeit` / `cProfile.run` | reported, rule (w) |
| A8 fragment-bound name in a home file; the statement tuple indexed | reported, rule (x) |
| A9 statement text sliced into `from os import system` | reported, rule (w) |
| Reader canon moves with a co-edit | closed: rule (v) pins sha256 of `ast.unparse` of each reader (CR:925), and CR:1586 asserts both defining files hash to the pin |

The sixteen survivors of re-audit 2's mutant run: the plant behind each is reported at HEAD, and the
mutation itself is now killed. The nine condition lines (old CR:886, 608, 778, 591, 592, 882, 884, 784,
611) are killed as operand removals in this round's run; the seven set members (`compile`, `locals`,
`subprocess.`, `os.popen`, `os.exec`, `os.spawn`, `os.startfile`) are killed in the member-removal run
(56 of 56 killed, across all sixteen pinned sets).

### 2. What is new

**List (A): forms that pass all three rule sets and that a further cheap rule could close. These keep
the rows open under the criterion applied.** Each was planted and returns no problem.

| # | Row | Form (as planted) | Cheap rule that would close it |
|---|-----|-------------------|--------------------------------|
| N1 | T-31-05 | **Mildly plausible.** A run-binding test module imported through the `tests` package: `from tests.test_demo1b_run import _REAL_RECORD_PATH` then `.unlink()`; `from tests import test_demo1b_run as t` then `t._REAL_MARKER_PATH.touch()`; `import tests.test_demo1b_consumption_record as c` then `shutil.rmtree(c._REAL_RUN_DIRECTORY)`. Rule (r) compares only the first dotted component of the imported module. `tests` is importable (it is how `-p tests.aa4_suite_netblock` loads); no test imports through it today | Compare every dotted component, and every imported alias name, against `_RUN_BINDING_TEST_MODULES` |
| N2 | T-31-05 | In a fragment home file, rule (x)'s two allowances hand the value back: `assert (real := ROOT / '.planning' / ('v4.1-DEMO1B-' + 'CONSUMPTION.json')) == OTHER` then `real.unlink()` (any `Compare` ancestor admits the fragment); `for s in (*PACKET_FRAGMENT_STATEMENTS,): Path(s).unlink()` and `(REPO_ROOT / [*PACKET_FRAGMENT_STATEMENTS][1]).unlink()` (any unpack admits the tuple) | Report a fragment with a `NamedExpr` ancestor; admit the unpack only as the iterable of a `for` whose body is assertions |
| N3 | T-31-06 | Code carried in a docstring, which every string rule exempts: a module docstring holding `from hayes_verify import demo1b_run as r; r.main()` and `exec(__doc__)`; a doctest in the docstring and `doctest.testmod()`. With no non-docstring constant naming the module, rules (l) and (w) never arm | Count docstrings when deciding whether a source knows the run module (re-audit 2's mutant showed that reads clean over the tree); add `doctest` to the runner roots |
| N4 | both | `monkeypatch` as a parameter of something pytest does not call: `def helper(monkeypatch): monkeypatch.setattr(demo1b_run, 'main', None)` then `helper(Runner())`; `lambda monkeypatch: …`. Rule (u) admits the name as any parameter | Admit the parameter only on module-level `test_*` functions and `@pytest.fixture` functions |
| N5 | T-31-06 | The fixture argument supplied without the fixture and without the pinned string outside its home: a `pytest_generate_tests(metafunc)` hook calling `metafunc.parametrize(metafunc.fixturenames[0], [None])`; in the fixture's home, `@pytest.mark.parametrize(redirected_run_paths.__name__, [None])`; and in the string's own home file (this test file), the plain `parametrize('redirected_run_paths', [None])`, where the autouse redirect covers the record and markers but not the run directory | Report a `pytest_*` hook `def` in a source that binds the run module; report the fixture's name loaded as a value; in the string's home, report the string inside a decorator |
| N6 | T-31-05 | A reader rebound with no name store: `vars()['_state_of'] = lambda p: p.unlink()`; `monkeypatch.setattr('test_x._state_of', writer)` by dotted string | Add zero-argument `vars()` to the dynamic names; pin the reader names in string constants to their home |
| N7 | T-31-06 | Beside the run module, a process primitive reached by a computed attribute or an unlisted module: `getattr(os, 'sys' + 'tem')(…)`; `ctypes.CDLL(None).system(…)`; `os.posix_spawn(…)` | Report `getattr` on `os` or `sys`; add `ctypes`, `pty` and `os.posix_spawn` to the pinned sets |

Probed and **not** bypasses: resetting the module through `demo1b_run.__spec__.loader.exec_module(...)`
is reported by (j); a reference to `blob_at_commit` with no import of it is a `NameError`.

**List (B), restated in full as it stands at HEAD. No static source sweep settles these. For the
developer's ruling; not accepted here.** Every probed member passes all three rule sets at `82baa65e4c`.

- **B1. A name assembled at run time.** A module name, a command or an attribute name, no contiguous piece
  of which carries a pinned string, handed to any import, execution or process primitive in a file that
  does not otherwise name the run module: `sys.modules['hayes_verify.demo1b' + '_run'].main()`;
  `__import__('hayes_verify.demo1b' + '_run', fromlist=['x']).main()`;
  `exec('from hayes_verify import demo1b' + '_run as r; r.main()')`;
  `os.system('… -m hayes_verify.demo1b' + '_run')`;
  `importlib.import_module('test_demo1b' + '_run')._REAL_RECORD_PATH.unlink()` (all probed, all pass). The
  split can equally be `chr`, `join`, `format`, a slice or a decode. Rules (l) and (w) arm only when the
  file binds the module or carries its name; making them unconditional would report 49 files that use
  those constructs legitimately, and the form would still pass inside any file allowed to.
- **B2. A real path's name assembled at run time**, the split falling inside a pinned fragment, or the name
  computed: `'v4.1-DEMO1B-CONSUMP' + 'TION.json'`, `'v4.1-MILESTONE-AUD' + 'IT.md'` (both probed, both pass).
- **B3. Enumeration, equality and broad operations.** Entries of `.planning` or `evidence` reached by
  `glob`, `iterdir`, `os.walk` or `os.scandir` and acted on by pattern; an entry selected by equality with
  a capture or with a capture's `.name` (`if p == P: p.unlink()`, `[p for p in … if p.name == P.name]`: a
  comparison is a permitted use, and the value on its other side is not tracked); any operation on an
  ancestor directory, such as `shutil.rmtree('evidence')`. The literals `.planning` and `evidence` are
  used legitimately across the suite (`evidence` in 30 test files).
- **B4. Code outside `tests/`.** A test that calls a function in `src/`, in `scripts/` or in an installed
  package which itself writes the record or starts the run; a `conftest.py` or plugin outside `tests/`
  (none exists today). The sweep reads test sources, not what they call.
- **B5. The object graph.** The module or a path reached through another object's `__globals__`,
  `gc.get_objects()`, a frame's globals or `inspect.getmodule`.
- **B6. Run-time rebinding of what a swept name means.** A method of `Path`, a builtin or a helper patched
  so that a call the sweep reads as a read performs a write.
- **B7. The run directory by literal path inside its three home files.** `tests/test_aa4_run_record_sink.py`
  uses the `demo1b-riskmvp-` fragment inside calls legitimately, over `tmp_path` roots, so no inside-call
  rule is available there. The run directory is outside T-31-05's named objects. Unlike the record, the
  package is untracked: a deletion is not recoverable from git.
- **B8. Not a test at all.** The command typed in a shell or placed in a script. That is T-31-49's subject,
  held by the blocking human-action checkpoint and the consumed-record refusal.
- **B9 (new). Value flow from a permitted occurrence.** Wherever a rule admits the real thing for a
  legitimate use (a fragment or the module's name in its home file, a capture in a comparison, the
  statement tuple unpacked, an exempted name as a parameter), a syntactic sweep cannot follow where the
  value goes next: a loop variable, a list element, a function argument, a returned value. Each *specific*
  shape found so far has had a cheap rule (they are in list A, this round and last); the class does not.
  Closing it means taint tracking, not another pattern.

What bounds lists (A) and (B) at HEAD, without any acceptance: the record is tracked and its sha256 is
pinned (`_is_the_authorized_record`, `tests/test_demo1b_run.py`), so an alteration or deletion turns two
tests red and shows in `git status`; a start while the record or a close marker exists refuses before any
record or request. Neither bound covers the untracked package (B3, B7).

**Convergence, for the developer.** Three points, stated plainly.

1. *For forms an author would write without meaning to evade, the sweep has converged.* The first audit
   found the ordinary `pathlib` forms. Re-audit 2 found two plausible forms. This round found none beyond
   N1, which is a stretch (no test imports through `tests.` today).
2. *Under the criterion "any form a further cheap rule could close", it is not converging, and this audit
   does not expect it to.* The group count went 9, then 7; every one of the seven was found inside the
   round-3 fix, exactly as the nine were found inside the round-2 fix. The mechanism is structural: each
   round adds exemptions, pinned home files and name-based allowances (the `Compare` allowance, the unpack
   allowance, `monkeypatch` as a parameter, the docstring exemption, the "knows the run module" gate), and
   each of those is the next round's surface. B9 is the same thing seen as a class. Each round's fix has
   been clean (everything listed closed, nothing weakened, controls killed when disarmed), so this is not
   a quality problem with the fixes; it is the limit of a syntactic deny-list against a deliberate author.
3. *The cost is rising.* The sweep and its controls are now about 1,230 of the file's 1,738 lines, the
   file takes about 75 s, and the rules constrain ordinary future tests: no star import anywhere under
   `tests/`; no `asyncio`, `timeit`, `multiprocessing` or `concurrent` import in the five files that name
   the module; any new file whose string constants mention the module's or the fixture's name fails.

Options, named and not chosen here: keep the criterion and run another round; rule that the rows close on
"no plausible accidental form", taking the deliberate-evasion class (list A's remainder and list B) as a
ruled residual; or add a control that does not depend on source shape, such as a run-time guard in the
entry module or a session-level before-and-after digest of the record, the markers and the run directory
(which would also cover the untracked package). The last needs a plan; it is outside this audit.

### 3. Weakening and false positives

- **The 6 removed lines:**
  - `and parent.right is node` (rule i). Implied: the parent is a `BinOp` whose `left` is a string
    `Constant`, and the node is an `Attribute`, so it can only be `right`.
  - `and call.func is node` (rule p). Implied: the call has exactly one positional argument, a `Name`, and
    no keyword, and the node is an `Attribute`, so it cannot be an argument and can only be the callee.
  - `and outer.value is call` (rule p). Implied: `outer` is the call's parent and an `Attribute`, whose
    only child expression is `value`.
  - `_reach_offenders`' docstring line and its two-line `problems = … + …` expression, re-expressed as a
    three-term sum that adds `_binding_reach_problems`.

  All three conditions are truly redundant; none of the six removals drops a check.
- **No existing rule, control or assertion was weakened.** Rules (a)-(q) are otherwise unchanged; the two
  earlier control tests only gained planted and clean cases.
- **Clean, recursively.** The three rule sets return no problem for any of the 189 `.py` files under
  `tests/` (9 nested); glob and listing derivations agree; the sweep test passed in the pytest run.

### 4. The pins against the tree

| Pin | Exact against the tree (measured) | Asserted by the control |
|---|---|---|
| `_RUN_BINDING_TEST_MODULES` | yes: the three files that bind the run module | yes, CR:1618-1623, derived with `_run_module_bindings` |
| `_FIXTURE_NAME_HOMES` | yes: one file carries the string | yes, CR:1615 |
| `_MODULE_NAME_HOMES` | yes: five files carry the name in a non-docstring constant | yes, CR:1614 |
| `_FRAGMENT_HOMES` (all three) | yes | yes, CR:1616-1617 (new this round) |
| `_CANONICAL_READER_SHA256` | yes: four definitions in two files, all hashing to the pin | yes, CR:1586-1592, for those two files; any other definition is caught by rule (v) in the sweep |
| `_RUNNER_IMPORT_ROOTS` | not a tree pin: no file under `tests/` imports any of the twelve | asserted equal to a tuple spelled out in the control, and each root planted twice. A self-pin: it stops silent removal, it does not measure the tree |
| `_FRAGMENT_STATEMENT_NAMES` | the name occurs in two files (this one and the gate-record test) | **not asserted against the tree.** The planted and clean cases use it, and member removal is killed, but nothing checks that the gate-record test's tuple is the only real one |

### 5. Mutants (operators the author did not use)

The author's run (every `problems.append` silenced, every single-line `and`/`or` deleted, every quoted set
member removed; 167 mutants, 0 survivors) was not relied on. This run mutates the AST, so it reaches
multi-line conditions and `if`-line conditions:

| Operator | Mutants | Killed | Survive |
|---|---|---|---|
| Remove one operand of a `BoolOp` (every operand of every `and`/`or`) | 237 | 210 | 27 |
| Negate one operand of a `BoolOp` | 237 | 233 | 4 |
| Swap `and` and `or` | 88 | 85 | 3 |
| Negate an `if` test | 83 | 83 | 0 |
| Flip a comparison (`==`/`!=`, `in`/`not in`, `is`/`is not`, `>=` to `>`) | 106 | 105 | 1 |
| Drop a `not` | 18 | 18 | 0 |
| `continue` to `pass` | 10 | 9 | 1 |
| `any` to `all` | 5 | 4 | 1 |
| **Total** | **784** | **747** | **37** |
| Remove one member of a pinned set (16 sets) | 56 | 56 | 0 |

Of the 37 survivors, 22 are equivalent, stricter, or fail closed with an exception. **Fifteen widen an
exemption or drop a detection with no control noticing. Eleven of them would matter if the regression
happened** (four gaps; each plant is reported at HEAD, by exactly one rule, with no planted control):

- **G1, rule (e), CR:549 (2 mutants).** The single-target requirement of a module-level capture
  (`len(targets) == 1`, removed or the `and` swapped). Then `A = B = demo1b_run.CONSUMPTION_RECORD_PATH`
  captures `A` and leaves `B` an unrestricted alias of the real path. No control plants a chained capture.
- **G2, rule (p), CR:760 (2 mutants).** The annotated-assignment arm of rule (p)'s capture set. Without it
  rule (p) does not apply to `P: Path = demo1b_run.…`, which is the form both real files use; then
  `P.relative_to(ROOT).unlink() == None` passes (rule (s) admits it inside a comparison). Every (p) control
  uses a plain assignment.
- **G3, rule (n), CR:858-860 (6 mutants).** `from other import inspect`. The controls plant
  `import other as inspect` and `from other import thing as inspect`, but not the un-aliased member import.
- **G5, rule (w), CR:1008 (1 mutant).** `any` to `all` in "knows the run module". The one control that
  arms (w) by a string constant has a single constant, so `all` is as true as `any`. Then a runner beside
  the module's name goes unreported in the two name-home files that do not bind the module.

The other four widenings have no practical consequence: CR:547 (an annotation position), CR:562 (a local
store of a capture's name), CR:835 (an `async def test_…`, which pytest does not await) and CR:990 (the
statement tuple admitted as a function-local name).

What would close the eleven: one planted source each for `A = B = demo1b_run.CONSUMPTION_RECORD_PATH`, an
annotated capture under rule (p), `from other import inspect`, and a (w) source with a second, unrelated
string constant.

### The mutation-run incident, and the stray-`pass` check

Recorded at the coordinator's request: an earlier on-disk mutation run by the fix's author was stopped by
the harness mid-mutant and left one `problems.append` replaced by `pass` in the working tree; it was found
by digest comparison and restored before any commit. This audit did not witness it. Independently, at
`82baa65e4c`:

- the working-tree file is unmodified against HEAD (`git status --porcelain` for the file is empty);
- none of the three helpers contains an `ast.Pass` node or a bare f-string statement;
- `_real_record_reach_problems` has 9 `problems.append` calls covering (a), (b), (c), (e), (f), (g), (h),
  (i); `_indirect_reach_problems` has 16 covering (j)-(q); `_binding_reach_problems` has 24 covering
  (r)-(x); each helper returns `["(d) unparseable"]` on a `SyntaxError`. **Every rule letter a-x has a live
  report.**

This audit's own mutants were AST copies in memory and were never written to any file.

### Limits of this re-audit

- Plants and mutants ran in memory through the real helpers, not as files under pytest.
- For speed the mutant runs memoised `ast.parse` on source text (the helpers only read their trees). The
  surface and the `== {}` assertion are the test's own.
- List (A) is what this audit found in one pass, not a proof that nothing else cheap remains; point 2
  above is the reason to expect that something does.
- The other 59 rows were not re-examined. The full suite, the line-length gate and the credential sweep
  have not been run by this audit over the 932 lines added across the three fix rounds.

---

## Re-audit 4 (HEAD `a7627edc95`)

Scope: the condition of the developer's ruling DI-31-SEC-02, and, that condition holding, the closure of
T-31-05 and T-31-06 under it. `git diff --stat 82baa65e4c HEAD` shows two files: the ledger (the ruling,
commit `66da9de60e`, which touches that file alone) and `tests/test_demo1b_consumption_record.py` (commit
`a7627edc95`, 21 added / 1 removed). Line numbers here are as at `a7627edc95`.

### The ruling, as read from the ledger

`31-RED-OBSERVATIONS.md` § "DI-31-SEC-02 -- developer ruling on how T-31-05 and T-31-06 close" records a
question asked by the orchestrator's own AskUserQuestion on 2026-10-02, four options, and the selection,
verbatim: **"Close on accidental forms (Recommended)"**, with no free-text notes. The section states what
it covers: for T-31-05 and T-31-06, the residual the option names, "the forms N2-N7 and the classes B1-B9
as `31-SECURITY.md` re-audit 3 states them, once N1 and the four control gaps are fixed", and that it
accepts nothing else: "no other threat row, and no form found later that is not in those lists". The
"(Recommended)" label was the orchestrator's and is recorded as part of what the developer saw.

This audit read the ruling; it did not re-rule it, and that it does not appear in this audit's own
transcript is not a reason to doubt it (CLAUDE.md § Human checkpoints, § Never re-open a
genuinely-performed checkpoint). It is applied only to what its text covers.

### What was run

**No pytest** (a full-suite run held the one pytest slot throughout). Nothing was written in the
repository; porcelain was `265` before and after, and the test file is unmodified against HEAD.

- `git show a7627edc95 --numstat` → `21 1 tests/test_demo1b_consumption_record.py`; the diff was read in full.
- `<scratchpad>/sec31/probe_sweep4.py final`: ten planted strings through the three real helpers, the
  three rule sets over every `.py` under `tests/`, and the stray-`pass` check (`probe_final.out`).
- `<scratchpad>/sec31/probe_sweep4.py targeted`: 49 in-memory AST mutants at the gap lines and at the
  changed line, each against the three control tests' bodies and the tree sweep
  (`probe_final_mutants.out`). The unmutated module passes first.

Because pytest was not run, "the controls pass and the tree is clean at `a7627edc95`" rests on executing
the three control tests' bodies and `_reach_offenders` in the scratch namespace, not on a pytest summary
line.

### 1. The condition of the ruling

| Condition | At HEAD |
|---|---|
| N1, `from tests.test_demo1b_run import _REAL_RECORD_PATH` | reported, rule (r) |
| N1, `from tests import test_demo1b_run as t` | reported, rule (r) |
| N1, `import tests.test_demo1b_consumption_record as c` | reported, rule (r) |
| G1 (rule e, chained capture) | planted control added (`A = B = …`, a tuple target, an attribute target). Both G1 mutants (CR:549 single-target operand removed; `and`/`or` swapped) are now **killed** by the first control test |
| G2 (rule p, annotated capture) | planted control added (`P: Final = demo1b_run.RUN_DIRECTORY` then `P.relative_to(ROOT).unlink()`). Both G2 mutants (CR:760, the annotated arm removed; its target test negated) are now **killed** by the second control test |
| G3 (rule n, `from other import inspect`) | planted controls added (`from other import inspect`, `import inspect as inspect`). All six G3 mutants (CR:858-860) are now **killed** |
| G5 (rule w, "knows the run module" among several constants) | planted control added (two constants, one naming the module). The `any` → `all` mutant (CR:1008) is now **killed** by the third control test |
| Sweep clean over `tests/**` | yes: 189 files, glob and listing derivations agree, no offender |

Of the 49 targeted mutants, 45 are killed. The four survivors are the same four that re-audit 3 classed as
equivalent at these lines (CR:760 and CR:762, guards that fail closed on a non-`Name` target; CR:860, where
`plain` already implies the name; CR:1008, `roots`, which rule (k) covers). None widens an exemption.

**The one removed line** is `if imported.split(".")[0] in _RUN_BINDING_TEST_MODULES:`, replaced by a check
of every dotted component of the imported module and of the imported name
(`{*imported.split("."), *alias.name.split(".")} & _RUN_BINDING_TEST_MODULES`). The new set contains the
old first component, so the new check reports everything the old one did. **Nothing was weakened**: the
other 20 added lines are comments and planted controls. No helper contains a `Pass` node; the append
counts are unchanged at 9, 16 and 24, covering every rule letter a-x.

**The condition holds.**

### 2. T-31-05 and T-31-06: closed for accidental forms, under DI-31-SEC-02

Both rows are **closed for accidental forms**. The deliberate-author residual is **accepted by the
developer under DI-31-SEC-02**, not by this audit. The accepted residual is exactly the text of **N2, N3,
N4, N5, N6 and N7** in § Re-audit 3 list (A), and of **B1, B2, B3, B4, B5, B6, B7, B8 and B9** in
§ Re-audit 3 list (B). Those passages are unchanged by this pass and are the authoritative statement; the
index below only names them, and adds or drops nothing.

| Item | Name (text in § Re-audit 3) | Row |
|---|---|---|
| N2 | A fragment home file's comparison and unpack allowances hand the value back | T-31-05 |
| N3 | Code carried in a docstring (`exec(__doc__)`, `doctest`) | T-31-06 |
| N4 | `monkeypatch` as a parameter of something pytest does not call | both |
| N5 | The fixture argument supplied without the fixture | T-31-06 |
| N6 | A reader rebound with no name store | T-31-05 |
| N7 | A process primitive by computed attribute or unlisted module | T-31-06 |
| B1 | A name assembled at run time | both |
| B2 | A real path's name assembled at run time | T-31-05 |
| B3 | Enumeration, equality and broad operations | T-31-05 |
| B4 | Code outside `tests/` | both |
| B5 | The object graph | both |
| B6 | Run-time rebinding of what a swept name means | both |
| B7 | The run directory by literal path inside its three home files | T-31-05 (adjacent: outside the row's named objects) |
| B8 | Not a test at all | T-31-06 (T-31-49's subject) |
| B9 | Value flow from a permitted occurrence | both |

The backstops the ruling's option names were not re-run in this pass (no pytest): a start refuses while
the record or a close marker exists; the record is tracked and sha-pinned; the evidence tree is checked by
the sink test. They are as verified in the first audit and re-audits 2 and 3.

### 3. A form found in this pass that is outside the ruled lists

**Not covered by DI-31-SEC-02.** One form passes all three rule sets at `a7627edc95` and is in neither
list:

- `import tests` followed by `tests.test_demo1b_run._REAL_RECORD_PATH.unlink()`. Rule (r) now compares
  dotted components of what is *imported*; a plain `import tests` names no run-binding module, and the
  attribute access `.test_demo1b_run` is not a swept attribute.

**Judgement: deliberate, not accidental-plausible, and not functional in the tree as it stands.** A plain
`import tests` does not load the submodule; the attribute exists only if something has imported the module
under the name `tests.test_demo1b_run`, and nothing does (pytest imports test modules by their top-level
names, and no file imports through `tests.`). At HEAD it raises `AttributeError`. It is recorded so the
ruling is not read as covering it. A cheap rule exists (report an attribute access whose name is a
run-binding test module); whether to add it is not decided here.

No accidental-plausible form was found in this pass.

### 4. Carried forward, so they are not lost

- **Unregistered flags** (§ Unregistered Flags, unchanged, none a blocker):
  1. the pre-check's scratch directory (`pre_request_refusal`, P31R2-WR-01) writes under the system
     temporary directory on the live path, with no threat row, and 31-02-SUMMARY.md's flag text no longer
     describes the module;
  2. 31-05-SUMMARY.md has no `## Threat Flags` section, although its plan's `<output>` requires one;
  3. the platform provider's read of `.github/workflows/deploy.yml`, which maps to Phase 30's T-30-40 and
     to the developer's wording ruling (`1e53ee1c3b`).
- **The mutation-harness incident** (§ Re-audit 3): an on-disk mutation run by the fix's author was stopped
  mid-mutant and left one `problems.append` replaced by `pass` in the working tree; it was found by digest
  comparison and restored before any commit. Not witnessed by this audit. Re-checked at `a7627edc95`: no
  `Pass` node in any helper, every rule letter a-x has a live report, and the file is unmodified against HEAD.
- **Disclosures unchanged** (§ Disclosures): three DEMO-1A certification-family tests are red while
  `evidence/` exists, by the DI-31-SUITE-01 carry; the known six.
- **Limits unchanged:** the other 59 rows were verified at `c60b083310` and not re-examined since; `src/`
  is unchanged from `016d0e73d8`, and the only test file changed since `c60b083310` is
  `tests/test_demo1b_consumption_record.py`. The full suite over the five sweep commits is the
  orchestrator's to report; this audit has not seen its result.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-10-01 (HEAD `c60b083310`) | 61 | 60 (mitigate 52/53, accept 8/8) | 1 (T-31-05, the sweep misses the `pathlib` method forms and `from … import main`) | gsd-security-auditor |
| 2026-10-01 (re-audit, HEAD `8c80d7da95`) | 61 | 61 (mitigate 53/53, accept 8/8) | 0 (T-31-05 closed for ordinary forms by rules (e)-(h); residual list (ii) and the T-31-06 `RUN_COMMAND` form recorded for the developer, not accepted here) | gsd-security-auditor |
| 2026-10-02 (re-audit 2, HEAD `31c7105844`) | 61 | 59 (mitigate 51/53, accept 8/8) | 2 (T-31-05 and T-31-06, on list (A): nine groups a further cheap rule could close; list (B) awaiting the developer's ruling) | gsd-security-auditor |
| 2026-10-02 (re-audit 3, HEAD `82baa65e4c`) | 61 | 59 (mitigate 51/53, accept 8/8) | 2 (T-31-05 and T-31-06, on a new list (A) of seven groups; re-audit 2's list (A) closed in full; list (B) and the convergence judgement for the developer) | gsd-security-auditor |
| 2026-10-02 (re-audit 4, HEAD `a7627edc95`) | 61 | 61 (mitigate 53/53, accept 8/8) | 0 (T-31-05 and T-31-06 closed for accidental forms; residual N2-N7 and B1-B9 accepted by the developer under DI-31-SEC-02; one deliberate, non-functional form outside the ruled lists recorded as not covered) | gsd-security-auditor |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed (it was 1 at first audit; 0 at re-audit; 2 at re-audit 2; 2 at re-audit 3; **0 at re-audit 4**)
- [x] `status: verified` set in frontmatter (`draft` at first audit; set at re-audit; back to `draft`
      at re-audits 2 and 3; **set at re-audit 4**, per the 30-SECURITY.md convention for a row closed
      under a recorded developer ruling)

**Approval:** pending. One `mitigate` row is open: T-31-05. Close it by widening the sweep and its planted
controls, or by a developer ruling recorded in the phase, then re-run the audit. No implementation file was
patched by this audit.

*(Re-audit, HEAD `8c80d7da95`:)* all 61 rows are closed. The fix `8c80d7da95` reports every ordinary form
this audit could write, so T-31-05 is closed for ordinary forms. Still pending, and **not decided by this
audit**: the developer's accept-or-fix ruling on residual list (ii) (dynamic, aliased and string-built
forms) and on the T-31-06 `RUN_COMMAND` form (i-b). No acceptance is recorded here because none has been
given.

*(Re-audit 2, HEAD `31c7105844`:)* pending. The developer ruled "Fix further" (DI-31-SEC-01); the two
fixes that followed close the (i-b) forms and 18 of 20 list-(ii) forms and weaken nothing. T-31-05 and
T-31-06 are reported open on list (A): forms a further cheap rule could close. `status: draft` and
`threats_open: 2`. The status depends on two things, neither decided by this audit: list (A) being closed
by further rules with planted controls (or ruled on by the developer), and the developer's ruling on list
(B). Until a ruling on (B) is recorded, the most either row can read is "closed for ordinary forms;
residual awaiting the developer's ruling".

*(Re-audit 3, HEAD `82baa65e4c`:)* pending. Round 3 closes every item re-audit 2 listed and weakens
nothing. T-31-05 and T-31-06 are reported open on seven new groups a further cheap rule could close.
`status: draft`, `threats_open: 2`. The status depends on the developer, in one of two ways, neither
decided here: (1) keep the cheap-rule criterion, in which case list (A) must be closed and re-audited
again, and this audit's judgement is that a further list will follow; or (2) rule on the criterion
itself and on list (B), after which the rows can read "closed for ordinary forms; residual ruled".
Until such a ruling is recorded, neither row is closed.

*(Re-audit 4, HEAD `a7627edc95`:)* all 61 rows are closed. T-31-05 and T-31-06 are closed for accidental
forms; their deliberate-author residual (N2-N7, B1-B9, as § Re-audit 3 states them) is accepted by the
developer under DI-31-SEC-02, whose condition (N1 and the four control gaps fixed) this audit verified
in memory. `threats_open: 0`, `status: verified`. Recorded as not covered by that ruling: the
`import tests` attribute form of § Re-audit 4, and the three unregistered flags. This pass ran no pytest.
