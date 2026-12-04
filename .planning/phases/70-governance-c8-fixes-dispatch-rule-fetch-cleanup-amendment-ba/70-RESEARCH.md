# Phase 70: Governance & C8 Fixes - Research

**Researched:** 2026-12-04
**Domain:** fixture-only repo governance and test re-pinning (Python 3.12.10 venv, pytest, git blobs); no network, no new packages
**Confidence:** HIGH for every measured fact (each has its command); MEDIUM for the proposed code shapes (proof-of-concept run in scratch copies only)

<user_constraints>
## User Constraints (from 70-CONTEXT.md)

### Locked Decisions
D70-01..06 are the developer's selections through the orchestrator's own AskUserQuestion on 2026-12-04. Every selection was the option marked "(Recommended)". Verbatim text is in `70-CONTEXT.md` and `70-DISCUSSION-LOG.md`; the operative content:

- **D70-01 -- Re-pin to the last 9477-B commit.** The 8 tests the swap turned red (named below) read CLAUDE.md at `1673c996d8` (the swap's parent) instead of `HEAD`. **This is a test-code edit only.** Stop condition: if any committed v6.1/v6.2 record (a packet `.md` or a ruling record) would have to change for these tests to go green, the plan stops and asks the developer. Each re-pinned load-bearing leg must still disarm: the planted-commit legs keep refusing.
  - `tests/test_v61_closing_gate.py`: `claude_md_is_unchanged`, `claude_md_pin_is_load_bearing`
  - `tests/test_v62_closing_gate.py`: `claude_md_is_unchanged`, `claude_md_pin_is_load_bearing`
  - `tests/test_v61_closing_packet.py`: `review_packet_is_the_renderers_output`, `every_figure_traces_to_its_source`, `committed_packet_is_the_render_of_the_committed_inputs`, `unfixed_review_ids_are_listed_with_their_rulings`
- **D70-02 -- New `docs/v67_run_package/`.** `docs/v66_run_package/` and `tests/test_v66_run_package.py` stay byte-unchanged. Phase 70 creates `docs/v67_run_package/` with the fixed amendment draft, walkthrough and `RUN_PACKAGE.md` (both `!` commands), plus a new `tests/test_v67_run_package.py`. Phase 72 (RPKG-01) adds the amended request and `RSA-` authorization draft to the same directory. The dispatch rule places `docs/v66_run_package/**` and `tests/test_v66_run_package.py` outside every v6.7 seam.
- **D70-03 -- Retry the cleanup, then name any leftover.** After the rename attempts are exhausted, the cleanup of `<out>.partial` is retried over the same `RENAME_RETRY_WAITS_SECONDS`, through the `_sleep` seam (about 3.6 s at most). If `<out>.partial` still exists afterwards, the refusal's detail names the leftover path. A residue is never silent. Supersedes the R69-14 "cleanup unchanged" pin, for the cleanup only. The module and `fetch_retained_set` docstrings are corrected to match.
- **D70-04 -- The next fetch also names the leftover.** `_output_problem`'s temp-sibling refusal gains a detail ("temp sibling exists") with the path. A named test backs it. The change stays inside `src/hayes_verify/riskmvp_fetch.py`.
- **D70-05 -- Disjoint directories.** Distinct placeholders: `--out <ABS RETAINED PARENT>/retained-riskmvp-42aa362c` for the fetch, `--store-root <ABS STORE ROOT>`, and `--retained-set` equal to the fetch's `--out`. The pair check refuses (a) when the run's `--retained-set` is not the fetch's `--out`; (b) when the store root and the retained set overlap, either way. Each refusal clause has a load-bearing leg.
- **D70-06 -- Normalised comparison, filesystem untouched.** Both paths absolute; compared as Windows paths with case and separators normalised (`C:\x` equals `c:/x`); nothing resolved on disk.
- **RGOV-01 carried precedent (not re-asked):** one milestone-level script with its own negative controls; every v6.7 plan carries a permitted-paths section; "existing file" judged against a pinned base commit, never HEAD. Agent picks (not rulings): script is `.planning/v6.7-DISPATCH-CHECK.py.txt`; base commit `e1d67fed21`; never-edited set is RGOV-01's list plus `docs/v66_run_package/**` and `tests/test_v66_run_package.py`; the check commits before the first v6.7 source edit.

### Claude's Discretion
- Exact placeholder spelling and the refusal detail wording, within D70-03..06.
- How the re-pin is expressed (e.g. a named constant such as `CLAUDE_PRE_SWAP_COMMIT`), within D70-01.
- Plan split and wave order, provided the dispatch check commits first.

### Deferred Ideas (OUT OF SCOPE)
None. Carried debt (CR69-WR-02, CR69-IN-01..07, WR66/IN66/IN67/CR651) is Phase 71's. The request and `RSA-` amendments (RPKG-01) are Phase 72's. No CLAUDE.md edit in this phase (the amendment is appended only in Phase 73).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| RGOV-01 | `.planning/v6.7-DISPATCH-RULE.md` + committed check; never-edited set | Section 6 (v6.6 precedent, how to adapt), Section 4 (which new paths are safe), Section 2 (extra frozen files found) |
| RFIX-01 | Exhausted rename leaves no `<out>.partial` or names it | Section 5 (current code, refusal shape, pinned tests, proposed shape) |
| RFIX-02 | Amendment base named by length + sha256; test fails if first 8091 B differ | Section 1 (measured values), Section 7 (v67 package design) |
| RFIX-03 | Distinct placeholders; pair refused when `--retained-set` != `--out` | Section 7 (CR69-WR-04 defect, pair-check design, D70-06 normalisation) |
</phase_requirements>

## Summary

**Headline findings (planner must act on these):**

1. **D70-01 is feasible without changing any committed v6.1/v6.2 record, but only if four files are NOT edited.** The "known risk" in the CONTEXT is real and larger than stated. Editing `tests/v61_closing_gate.py` changes its blob `ec4ed8f081`, which the committed v6.1 packet cites 101 times. Editing `tests/v61_closing_packet.py` changes its blob `3630605e02`, which the committed v6.2 packet (`55-REVIEW-PACKET.md:92`) cites, and it also breaks `tests/test_v62_closing_packet.py::test_the_v61_modules_differ_from_the_v62_opening_only_as_ruled` (pinned to exactly lines 690 and 725, one commit `a25cadc197`, and `v61_closing_gate.py` byte-equal to its blob at `8e8c6c0773`). Both would be a **STOP**. The minimal re-pin edits only three TEST files: `tests/test_v61_closing_gate.py`, `tests/test_v62_closing_gate.py`, `tests/test_v61_closing_packet.py` (none is cited by any blob or sha in the tree). Proven in scratch copies: all 8 go green (Section 2).
2. **A second STOP-adjacent trap:** the obvious packet fix (rebind `p.blob_at` in the test) turns `test_the_packet_primitives_are_imported_not_copied` red (it asserts `p.blob_at is packet46.blob_at`). The working form replaces `p.render_scope_section` with a clone whose globals map `blob_at` and `sc4_exit` to the pinned commit (Section 2).
3. **A new test file forces a `tests/suite_shards.json` edit** (`test_every_test_file_is_assigned_to_exactly_one_shard`, plus the collected-count sum and AST-floor checks). That file is an existing tracked file and must be in the Phase 70 seam. v6.6's precedent is commit `ee72c4e294` (shard-6, collected + unsharded re-recorded).
4. **D70-04 turns one existing test red unless it is edited:** `tests/test_riskmvp_fetch.py::test_an_existing_output_directory_is_refused` asserts the `.partial` leg prints exactly `[refusal: FETCH_OUTPUT_REFUSED]` (line 653). The plan must name that edit (SC5).
5. **The v6.6 dispatch check cannot be reused as-is.** Its `PLAN_RE` and `PHASE_DIR_RE` match phases 65-69 only, `CLAUDE.md` is a path-level never-edit (Phase 73 must append to it), and its byte pins are for the v6.6 rule. Adaptation list in Section 6.
6. **STOP status: not triggered** for the recommended path. It IS triggered for any plan task that edits `tests/v61_closing_gate.py` or `tests/v61_closing_packet.py`; the plan must forbid both and carry a blob-equality acceptance check.

**Primary recommendation:** Wave 1 = rule + check (committed alone, before any source edit); Wave 2 = the D70-01 re-pin (test files only) and the RFIX-01 fetch fix, independent; Wave 3 = `docs/v67_run_package/` + `tests/test_v67_run_package.py` + `tests/suite_shards.json`.

## Measured Facts (commands run 2026-12-04, cwd `C:\temp\standars\hayes-verify`, HEAD `46e19475e3`)

All bytes read with `subprocess.run(["git","show",rev+":CLAUDE.md"], capture_output=True)` (bytes, not text) under `./.venv/Scripts/python.exe` with `PYTHONUTF8=1`. [VERIFIED: command output]

### 1. CLAUDE.md pins

| Item | Value | Command |
|------|-------|---------|
| `HEAD:CLAUDE.md` | 8091 B, sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2` | `git show HEAD:CLAUDE.md` bytes, `len`, `hashlib.sha256` |
| `e1d67fed21:CLAUDE.md` | 8091 B, same sha256 | same |
| first 8091 bytes of `HEAD:CLAUDE.md` | sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2` | `sha256(data[:8091])` |
| `1673c996d8:CLAUDE.md` | 9477 B, sha256 `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1` | same |
| first 8091 bytes of the 9477-B file | sha256 `2752cadac727fd8890334261ddca374fd40e3d136191369808262816890f324f` (differs; byte 8091 is mid-word, CR69-WR-03) | same |
| `git rev-parse e1d67fed21^` | `1673c996d801602c33cd48438fcc0d44299df653` | confirms parent |
| `git log --format=%H -- CLAUDE.md` (newest first) | `e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1`, `de26f2aedd0b7a595b0aa0d4c909744db2a4c687`, `1d37a424410f2c8f838600fefde000896b50578c`, `862e1fe61b7563e59d43051a5341256126b72fb7` | so e1d67fed21 is the only commit that introduced the 8091-B version and 1673c996d8 (its parent) is the last 9477-B holder |
| `git rev-list HEAD \| grep -cx e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1` | `1` (ancestor) | ancestry without `merge-base` |
| `git diff --name-only e1d67fed21 HEAD -- . ':!.planning'` | 0 lines | HEAD differs from the base only under `.planning/` |
| blob ids | `HEAD:CLAUDE.md` = `308938b7f3`, `1673c996d8:CLAUDE.md` = `9626182ab3` | `git rev-parse` |

The packet currently contains `FIG sc4_exit = 0 | source: CLAUDE.md@9626182ab3 | command: git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` (line 18 of `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md`): the figure names the 9477-B blob, not today's HEAD blob.

### 2. The 8 red tests (confirmed red now)

Run: `./.venv/Scripts/python.exe -m pytest -q --tb=line -p tests.aa4_suite_netblock <8 node ids>` -> `8 failed in 36.84s` (no other pytest running; `pyproject.toml` `addopts` supplies `--basetemp=.pytest-temp`, which is git-ignored; porcelain count stayed 266).

| Node | Failure |
|------|---------|
| `test_v61_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees` (:849) | `claude_md_problems(OPENING_COMMIT,"HEAD")` = `['CLAUDE.md: the blob at HEAD differs from the blob at 1e84ed5e898910dccc3bcb19511db861d0011ad7', 'CLAUDE.md: the sha256 at HEAD is not the pinned digest', 'CLAUDE.md: 8091 bytes at HEAD, pinned 9477']` |
| `test_v61_closing_gate.py::test_the_claude_md_pin_is_load_bearing` (:861) | same list |
| `test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees` (:888), `::test_the_claude_md_pin_is_load_bearing` (:907) | same list (via `g61.claude_md_problems`) |
| `test_v61_closing_packet.py::test_review_packet_is_the_renderers_output` (:797), `::test_the_committed_packet_is_the_render_of_the_committed_inputs` (:1241), `::test_the_unfixed_review_ids_are_listed_with_their_rulings` (:2700) | packet bytes != render: the render reads `blob_at(root,"HEAD","CLAUDE.md")` and `sc4_exit()` (`git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` now exits 1) |
| `test_v61_closing_packet.py::test_every_figure_traces_to_its_source` (:914) | `fig_source_problems`: `sc4_exit: 9626182ab3 is not the blob of CLAUDE.md`; also `fig_value_problems` re-runs the packet's own command against HEAD |

After the re-pin, `g.claude_md_problems(g.OPENING_COMMIT, "1673c996d801602c33cd48438fcc0d44299df653")` returns `[]` (measured).

## D70-01 stop-condition analysis (item 2)

**Citations in committed records that an edit would move** [VERIFIED: `git grep` of each file's 10-char blob id, full blob id and sha256[:16] across `HEAD`]:

| File | Blob at HEAD | Cited by | Consequence of editing |
|------|--------------|----------|------------------------|
| `tests/v61_closing_gate.py` | `ec4ed8f081e5ab1b7cbbc27ff57247be4eb71b35` | v6.1 packet `51-REVIEW-PACKET.md` 101 times (derived blocks `tests/v61_closing_gate.py@ec4ed8f081`), plus 51-22-SUMMARY, 51-RED-OBSERVATIONS, 51-REVIEW-R7, 51-RULINGS-EXECUTE, 55-02-PLAN, 55-RED-OBSERVATIONS, 55-RESEARCH. `derived_problems` checks `block.commit == short(blob at HEAD)`; the packet is a committed record | **STOP**: packet `.md` would have to change. Also `test_v62_closing_packet.py::test_the_v61_modules_differ_from_the_v62_opening_only_as_ruled` requires the file byte-equal to its blob at `8e8c6c0773` |
| `tests/v61_closing_packet.py` | `3630605e026d82ba9c1225da590a72b4e0fe0232` | v6.2 packet `55-REVIEW-PACKET.md:92`: `FIG v61_packet_changed_lines = 690,725 | source: tests/v61_closing_packet.py@3630605e02 | command: git diff -U0 8e8c6c0773 HEAD -- tests/v61_closing_packet.py` (re-derived by `tests/v62_closing_packet.py:1676-1680`). `SC1_ALLOWED_LINES=(690,725)`, `SC1_COMMIT=a25cadc197`, line count fixed | **STOP**: v6.2 packet figure, the SC1 test and the blob citation all move |
| `tests/v62_closing_gate.py` | `aee3dde7929aa4ff5710896da89e09b835195153` | `55-REVIEW-PACKET.md` (cited once, `tests/v62_closing_gate.py@aee3dde792`) | not needed; do not edit |
| `tests/v62_closing_packet.py`, `tests/test_v62_closing_packet.py` | `11b6e67550...`, `97aced919c...` | the v6.2 packet render | not needed; do not edit |
| `tests/test_v61_closing_gate.py` | `13c854889f` | none | safe to edit |
| `tests/test_v62_closing_gate.py` | `b3195c4e6f` | none | safe to edit |
| `tests/test_v61_closing_packet.py` | `7d9d84cc4a` | none | safe to edit |

**Minimal re-pin that touches no committed record** (edits three test files only; the four modules above stay byte-identical):

1. `tests/test_v61_closing_gate.py` (lines ~846-871) and `tests/test_v62_closing_gate.py` (lines ~885-921): replace the `"HEAD"` argument of `claude_md_problems`, the `HEAD:CLAUDE.md` reads and the SC4 `git diff --quiet` command's `HEAD` by a named constant, e.g. `CLAUDE_PRE_SWAP_COMMIT = "1673c996d801602c33cd48438fcc0d44299df653"`. The planted-commit legs (`CLAUDE_PLANTED_COMMIT cf5e3de3...`; v62's `monkeypatch.setattr(g61, "CLAUDE_COMMITTED_BYTES", 9476)` and `CLAUDE_COMMITTED_SHA256` legs) keep their meaning; the expected message strings change from `at HEAD` to `at <constant>`. `tests/v61_closing_gate.py` is not edited: `claude_md_problems(opening, later)` already takes the second commit as an argument and its pins (9477, `615e609a...`) are correct for `1673c996d8`.
2. `tests/test_v61_closing_packet.py`: the render must read the pre-swap CLAUDE.md blob and exit code, and the figure checks must accept the packet's literal text. Scratch-proven form (all four target tests plus `test_the_packet_primitives_are_imported_not_copied` pass):

```python
# Source: scratch proof in the session scratchpad exp/ copy; not committed
import types
PRE = "1673c996d801602c33cd48438fcc0d44299df653"
_blob_at, _scope_section = p.blob_at, p.render_scope_section

def _pre_blob_at(root, commit, path):
    return _blob_at(root, PRE if (commit, path) == ("HEAD", "CLAUDE.md") else commit, path)

def _pre_sc4_exit(root=p.REPO_ROOT):
    return packet46._run_git(str(root), "diff", "--quiet", p.SC4_BASE, PRE, "--", "CLAUDE.md")[0]

def _pre_swap_scope_section(repository_root=p.REPO_ROOT):
    names = {**_scope_section.__globals__, "blob_at": _pre_blob_at, "sc4_exit": _pre_sc4_exit}
    clone = types.FunctionType(_scope_section.__code__, names, "render_scope_section",
                               _scope_section.__defaults__)
    return clone(repository_root)

@pytest.fixture(autouse=True)
def _claude_pre_swap():
    with pytest.MonkeyPatch.context() as patch:          # target is NOT named `monkeypatch`
        patch.setattr(p, "render_scope_section", _pre_swap_scope_section)
        yield
```
   plus, in `fig_source_problems` and `fig_source_head_problems`, read `g._committed_blob(PRE if fig.path == "CLAUDE.md" else "HEAD", fig.path)`; in `fig_value_problems` for kind `scope`, run `fig.command` with the word `HEAD` replaced by `PRE`. `assert (sc4.value, sc4.command) == ("0", p.SC4_COMMAND)` stays true because the packet text and `SC4_COMMAND` are untouched. In-memory check: with these substitutions `render_packet()` equals the committed packet byte for byte (330634 B, equal True).

**Rejected variant (measured):** rebinding `p.blob_at` with an autouse fixture made 39 pass and 1 fail on the whole file: `test_the_packet_primitives_are_imported_not_copied` (`getattr(p,'blob_at') is getattr(packet46,'blob_at')`). One `ERROR` in that run was `PermissionError ... pytest-of-OMack`, an artifact of running scratch copies outside the rootdir (no `--basetemp`); not code-related. [ASSUMED: the cause is the missing `addopts` outside the rootdir; not separately verified.]

**Disclosure the plan must write (honesty, not a record change):** the committed packet's figure reads `command: git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md`, but after D70-01 the tests execute that command with `HEAD` read as `1673c996d8`. The plan should say so in its SUMMARY and in a code comment at the substitution. The packet still describes the pre-swap state, which is what it recorded.

**Acceptance checks for the plan** (blob equality, not text): `git rev-parse HEAD:tests/v61_closing_gate.py` stays `ec4ed8f081e5ab1b7cbbc27ff57247be4eb71b35`; `HEAD:tests/v61_closing_packet.py` stays `3630605e026d82ba9c1225da590a72b4e0fe0232`; `git diff --quiet HEAD -- tests/v61_closing_gate.py tests/v61_closing_packet.py tests/v62_closing_gate.py tests/v62_closing_packet.py tests/test_v62_closing_packet.py` exits 0 (run after commit as `git diff --quiet <commit>^ <commit> -- <paths>`). Add these four modules to the dispatch rule's frozen-by-record list (agent pick; RGOV-01's enumerated never-edited list does not name them, so it is a proposal for the developer, more restrictive and harmless).

**Collateral run:** the whole `tests/test_v61_closing_packet.py` takes about 352 s in the scratch run; run it in the background after the edit (never foreground). Also run `tests/test_v62_closing_packet.py::test_the_v61_modules_differ_from_the_v62_opening_only_as_ruled` and `tests/test_v62_closing_gate.py`, `tests/test_v61_closing_gate.py` whole files.

## 3. Byte / sha / line-number pins on the files Phase 70 edits

Searched: every tracked file at HEAD for each file's 10-char blob, full blob and sha256[:16] (`git grep -l`), plus `git grep -l <filename>` outside phases 50-69.

| File | Pinned/cited by | Would a Phase 70 edit turn a test red? |
|------|-----------------|-----------------------------------------|
| `src/hayes_verify/riskmvp_fetch.py` (blob `452e6ee75b`, 34204 B, sha256 `3fb00b51c5bb...`) | `69-16-PLAN/SUMMARY`, `69-GATE-PACKET.md:28` state its size and sha as history (no test reads them: `git grep "34204\|3fb00b51c5bb" -- tests src scripts` is empty). `tests/test_riskmvp_fetch.py` uses it for AST/copy pins (below). `tests/test_demo1a_profile_boundaries.py` pins only the *file name* in a module population (62 outside / 35 outside new_since_phase_23). | No test turns red from the byte change. The v6.6 gate packet's figure for this module becomes stale **by design** (C8 re-asks owner approval); do not edit that record. No new `src/` module is added, so the profile-boundaries count stays 62. |
| `tests/test_riskmvp_fetch.py` | self-reads: `_module_sha256()` before/after mutants (relative only); `test_no_phase_68_test_opens_a_socket` reads its own source and requires exactly one opener-less `make_fetch` call, `main` called only through `_run`, no banned imports (`socket`, process modules); `TERMINAL_RECORD_SHA256` (line 75) pins the sealed terminal record, not the module. Mutants exist only for `_decode_json_object`, `_retain_into`, `read_blob`, `read_commit`, `read_tree`; none targets `fetch_retained_set`, `_rename_into_place`, `_output_problem`. | New tests must not add an opener-less `make_fetch` call, a `main()` call outside `_run`, or import `socket`/`subprocess`. `test_the_transport_copies_equal_the_demo1b_source` AST-compares only the copied transport functions; editing `_output_problem`/`fetch_retained_set` is outside that set. |
| `tests/v61_closing_gate.py`, `tests/v61_closing_packet.py` | see Section 2 | **Yes, red or STOP. Do not edit.** |
| `tests/test_v61_closing_gate.py`, `tests/test_v62_closing_gate.py`, `tests/test_v61_closing_packet.py` | listed by name in `tests/suite_shards.json`, `tests/suite_estimates.json`, `.planning/suite-runtime/SUITE-MEASURE-PHASE-51/55.json` (file names only) | No. Editing adds/removes no test function, so the shard manifest is unchanged if no `test_*` is added or removed (a removed top-level `test_*` is separately policed by `removed_tests` against the D40 opening commit; do not remove any). |
| `tests/test_v66_run_package.py`, `docs/v66_run_package/*` | `69-GATE-PACKET.md` records sizes and sha256 of all six; `tests/test_v66_gate_records.py:77-81` pins the Phase 69 seam text naming them | Read-only (D70-02). Editing would contradict what owner approval `bc00f8ef1a` approved. |
| `tests/suite_shards.json` | `tests/test_suite_shard_partition.py` (`test_every_test_file_is_assigned_to_exactly_one_shard`, `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`: sum of `collected` == `unsharded_collected` and each shard's `collected` >= AST floor of its files), `test_suite_shard_completeness.py`, `test_suite_shard_six_*` (no literal count pins: `git grep -E "3485\|9535"` empty) | Must be edited when `tests/test_v67_run_package.py` is added (see Section 4). |

No entry for any of these files exists in `.planning/**/64-WOUT-EDITS.json`, `v6.6-RULED-REDS.json` or `tests/test_ems_v2_output_regen.py` pins (checked by the same git grep; no hits). The 8 D70-01 tests are not in `v6.6-RULED-REDS.json` (CONTEXT; consistent with their having been green at v6.6).

## 4. Name lists and scanners that react to new files

New files Phase 70 creates and the tests that scan or enumerate them:

| New file | Existing tests that see it | Constraint |
|----------|---------------------------|-----------|
| `.planning/v6.7-DISPATCH-CHECK.py.txt` | `test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree` fails on a tracked `.py` outside `src/`, `tests/`, `scripts/` (v6.6's C66-1 `e9b763ae88` hit this); `.py.txt` is outside every `*.py` surface. Credential sweep `tests/test_aa4_suite_credential_sweep.py` reads every tracked+untracked-not-ignored file (`git ls-files` union `--others --exclude-standard`) for `gh[pousr]_[A-Za-z0-9]{36,}`, `github_pat_[A-Za-z0-9_]{40,}`, PEM headers | Name it `.py.txt`; run `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt`. Contain no token-shaped literal. The v6.6 check still self-tests 58/58 at HEAD (`./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt --self-test`), so it is stable to leave untouched. |
| `.planning/v6.7-DISPATCH-RULE.md` | credential sweep only. No test globs `.planning/v6.7-*`; `tests/v62_closing_gate.py:440` globs only `v6.2-*.md`; `tests/test_v66_gate_records.py:42` reads only the v6.6 rule | No line-length rule (not `.py`). CRLF: the v6.6 check refuses any CR byte in the rule (`R.prefix`); write LF only (use the Write tool, not heredocs). |
| `docs/v67_run_package/*.md` | credential sweep; no test pins the `docs/` population (checked: no `iterdir`/`listdir`/`glob` over `docs/` outside named subdirectories; the only count pins are `docs/demo1a/*` 24 and `docs/demo1b/*` 12). The AA4-surface scanners (`test_aa4_suite_offline.py` import scan, `test_aa4_suite_lint.py`) select only `aa4`-named files (`_is_aa4_suite_member`) | Avoid the run-directory fragment `demo1b-riskmvp-` (rule (q) of `test_demo1b_consumption_record.py`, needs a ruling and a homes edit). No token-shaped strings. The v66 docs carry the env-var *name* `HAYES_FETCH_GITHUB_TOKEN` and pass the sweep. |
| `tests/test_v67_run_package.py` | `test_lint_line_length_regression.py` (E501, 100 columns; no tabs or wide characters; single-unsplittable-token over-length lines are pinned by identity in `_SINGLE_TOKEN_CARVE_OUT_LINES`, so add none: a 40-hex commit string must sit inside a line of at most 100 columns); `test_suite_shard_partition.py` (must be listed in exactly one shard); `test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (never bind the names `monkeypatch` or `inspect` except as a test parameter; a `with pytest.MonkeyPatch.context() as monkeypatch:` fails a full-suite-only sweep). `test_aa4_suite_offline.py` import confinement applies only to the AA4 surface, so `subprocess` in a non-aa4 test is allowed (`test_v62_closing_gate.py` does it), but prefer `packet46.blob_at` or `hayes_verify.demo1a_git_reader` to read blobs | Same discipline as `tests/test_v66_run_package.py`. |
| `tests/suite_shards.json` (edited) | `test_suite_shard_partition.py`, `test_suite_shard_completeness.py` | Add `tests/test_v67_run_package.py` to shard-6 (where `test_v66_run_package.py` sits); raise shard-6 `collected` and `unsharded_collected` by the same delta (new file's count plus new tests in `tests/test_riskmvp_fetch.py`, which is also in shard-6). Measure the delta with `pytest --collect-only -q` on the two files before and after, not the whole tree. Current: `unsharded_collected` 9535 = 57+1534+1656+1498+1305+3485. |

Other scanners checked and not triggered: crash-matrix `run_service_*` name lists (no new `src/` module in Phase 70, keep it so; R45-04), discovery-token scan of `src/` (no new src module), `.gitignore` population pin (never edit), `test_demo1a_profile_boundaries.py` (62/35 counts unchanged), `docs/` population (none). The memory note that an in-repo `--basetemp` junction fails whole-repo walkers does not apply; the config's own `.pytest-temp` is ignored (`git check-ignore .pytest-temp` printed it).

## 5. The fetch fix (RFIX-01, D70-03, D70-04)

**Current code** (`src/hayes_verify/riskmvp_fetch.py` at HEAD):
- `RENAME_RETRY_WAITS_SECONDS = (0.05, 0.1, 0.2, 0.4, 0.8, 1.0, 1.0)` (:732; sum 3.55 s); `_sleep: Callable[[float], None] = time.sleep` (:736).
- `_rename_into_place(temp, out)` (:739-751): loops the 7 waits, retrying `temp.rename(out)` on `PermissionError` only, then makes an 8th attempt whose error propagates.
- `fetch_retained_set` (:754-775): `_output_problem(out)` -> `FetchRefusedError(problem)` with **no detail**; `temp.mkdir()`; `try: _retain_into; try: _rename_into_place ... except OSError: raise FetchRefusedError(FETCH_OUTPUT_REFUSED, detail="rename")`; `finally: if os.path.lexists(temp): shutil.rmtree(temp, ignore_errors=True)`. `ignore_errors=True` hides a blocked cleanup: the defect (CR69-WR-01).
- `_output_problem(out)` (:664-673) returns a code or None: `FETCH_OUTPUT_EXISTS` for an existing/junction `out`; `FETCH_OUTPUT_REFUSED` for a relative `out`/missing parent, or for an existing `<out>.partial` (`TEMP_SUFFIX = ".partial"`).
- `main` (:809-831) calls `_output_problem` first (raising `FetchRefusedError(problem)` with no detail), then `fetch_retained_set` calls it again. `_refuse` prints `refusal: <CODE>` and `detail: <text>` only when a detail exists. Exit values `EXIT_OK 0`, `EXIT_USAGE 2`, `EXIT_REFUSED 3`.
- The docstrings that must be corrected: the module docstring (:26-27, "on any refusal the temp sibling is removed, so no partial set is left") and `fetch_retained_set`'s ("On any exception the temp sibling is removed and nothing is left").
- The module docstring also says "CLAUDE.md § Scope forbids any run of this command in milestone v6.6"; fixing it is optional and Phase 71 carries other debt, so leave it unless a plan names it.

**Existing tests that touch this** (`tests/test_riskmvp_fetch.py`):
- `test_the_output_rename_retries_only_a_permission_error_within_the_ruled_waits` (:1736-1794) is the R69-14/R69-15 test. It injects `Path.rename` failures for names ending `.partial` and records waits through `_sleep` with `raising=False` (CR69-IN-01, Phase 71 debt; do not fix here unless a plan names it). Its `permanent` leg asserts `(exit_refused, ["refusal: FETCH_OUTPUT_REFUSED","detail: rename"], "", [], 8, list(RULED_RENAME_WAITS), 12)`, i.e. `_listing(out.parent) == []`: it passes because the real `rmtree` succeeds. There is **no test that pins "cleanup unchanged"**: no test patches `rmtree` (`grep rmtree tests/test_riskmvp_fetch.py` is empty). The "pin" is R69-14's wording and the `finally` block. So D70-03 supersedes a ruling text, not a test; with a succeeding `rmtree` all five legs of that test stay green unchanged.
- `test_an_existing_output_directory_is_refused` (:623-656): the third leg (`.partial` pre-exists) asserts `lines == [f"refusal: {FETCH_OUTPUT_REFUSED}"]` and `_listing(parent) == ["set.partial"]`. **D70-04 changes the printed lines, so this assertion must be edited in the plan (name it for SC5).** The listing assertion stays true (the refusal must not delete the pre-existing sibling).
- `test_the_existing_output_refusal_is_load_bearing` (:1077) disarms `_output_problem` with `lambda _out: None`; it stays valid if `_output_problem` keeps returning something falsy for "no problem". If D70-04 changes its return shape to `(code, detail)` or None, the lambda still works. No other test names `_output_problem`.
- `test_the_token_*`, `test_no_exit_path_prints_or_writes_the_token` (:670) sweep outputs for the token; a leftover path in a detail is not a secret, but keep it free of the environment value.

**Recommended shape (agent proposal; the plan settles wording):**

```python
def _remove_temp(temp: Path) -> bool:
    """True when `temp` is gone. One attempt, then one more after each wait of
    RENAME_RETRY_WAITS_SECONDS through `_sleep` (D70-03)."""
    for wait in (*RENAME_RETRY_WAITS_SECONDS, None):
        if not os.path.lexists(temp):
            return True
        try:
            shutil.rmtree(temp)
        except OSError:
            pass
        if not os.path.lexists(temp):
            return True
        if wait is not None:
            _sleep(wait)
    return False
```
In `fetch_retained_set`, replace the `finally` with a structure that, after `_remove_temp` returns False, raises/updates the refusal so the detail names `temp` (for example `detail: rename; leftover <temp>` on the rename path). Keep every refusal **code** unchanged; only details change. Decide explicitly (and test) what happens when cleanup is blocked after a non-rename failure (a read refusal): D70-03's "a residue is never silent" says name it there too; the minimal reading is the rename-exhausted path only (RFIX-01 text). Pick one, say so in the plan. In the `_output_problem` temp-sibling branch return a detail naming the path (e.g. `temp sibling exists: <path>`), threaded through both call sites (`main`, `fetch_retained_set`).

**Test shape (agent pick from CONTEXT, with a safe seam):** patch the module-local name, not the global `shutil`: `monkeypatch.setattr(riskmvp_fetch, "shutil", types.SimpleNamespace(rmtree=planned), raising=True)` (an attribute that exists, so `raising=True` bites; avoids breaking pytest's own tmp cleanup that uses the real `shutil`). Two legs: (a) `rmtree` fails N times then succeeds -> refusal `detail: rename`, `_listing(out.parent) == []`, waits recorded in `RULED_RENAME_WAITS` order after the rename waits; (b) `rmtree` always fails -> refusal detail names the leftover path, `.partial` present on disk (the injected failure leaves it), and a following invocation prints the D70-04 detail. Each leg gets an in-memory `test_<rule>_is_load_bearing`: rebuild the function with the clause removed using the file's existing `_disarmed(mutant)` pattern (compile in memory over a namespace copy; `_Mutant` requires `segment.count(old) == 1`), assert `AssertionError` armed->disarmed->restored. No on-disk disarm (the classifier denies it). Make "restore" part of the acceptance condition: each load-bearing test asserts the armed state again after the disarmed leg and that `_module_sha256()` is unchanged.

## 6. Dispatch rule and check (RGOV-01)

**v6.6 precedent, as measured:**
- Files: `.planning/v6.6-DISPATCH-RULE.md` (23563 B) and `.planning/v6.6-DISPATCH-CHECK.py.txt` (19977 B).
- Run: `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` prints `PLAN <path> OK` per clean plan, `PROBLEM <sid> <where> <detail>` per problem, `PLANS <n>`, last `PROBLEMS <n>`; `--self-test` runs 58 in-memory cases, prints `COVERAGE OK` and `SELF-TEST 58/58`. At HEAD it passes (measured now).
- Reads: plan text, the rule file from the working tree, and one `git ls-tree -r --name-only -z <BASE>` (`GIT_ARGV`); never names HEAD (the `base_relativity` case asserts it).
- Plan parsing: a plan must carry exactly one line equal to `## Permitted paths (v6.6 dispatch rule)` (`heads = [i for i, line in enumerate(lines) if line == HEADING]`; `len(heads) != 1` -> `D.heading`), followed (blank lines allowed, until the next `#{1,6} ` heading) by exactly six prefixed lines in order `- src/: `, `- schemas/: `, `- tests/: `, `- docs/: `, `- scripts/: ` (always `none`), `- .planning/ (only these): `, each `none` or backticked paths joined by `, `. The union of listed paths must equal the frontmatter `files_modified`, each path must sit under its line's directory, and the plan must cite the rule path. Existing = in the base listing; an existing path must be in that phase's seam `- existing:` line; a new non-`.planning/` path must be in the seam `- new:` line; a new `.planning/` path is free unless never-edited; `src/hayes_verify/run_service_*.py` new modules are always refused (R45-04).
- Seam sections: heading `## Seam -- Phase <N>` then exactly `- existing: ` and `- new: ` lines, then a blank line; duplicate headings and never-edited paths in a seam are `R.seam` problems. The rule's Phase 65 prefix is pinned by length and sha256 (`R.prefix`), CR bytes refused, so the file is append-only.
- Negative controls: 13 sub-rule ids (`D.census D.heading D.lines D.form D.dir D.scripts D.union D.cite D.never D.seam D.new R.prefix R.seam`), each with a "strict" case that shows the sub-rule's own `off` switch changes the outcome, a positive control, every never-edited glob and path planted against the real base listing, non-vacuity counts of the globs at the base, and base-relativity.

**First-match pitfalls (relevant to the memory note on threat-model audits):** the v6.6 check is not first-match for plans: it counts heading lines (so a plan that quotes the heading line verbatim on its own line, e.g. inside a template or a `<verify>` block, yields `D.heading` with 2); it takes the body of `heads[0]` to the next heading (`NEXT_HEADING_RE`), so a markdown `#` line inside the section ends it early (`D.lines`). `parse_frontmatter_files` reads the first `files_modified:` after the opening `---` and stops at the first line that does not start `  - `; a second `files_modified:` in the body is ignored. The plan text scanned includes the `<threat_model>` and `<action>` blocks, so any literal heading or `- src/: ` line quoted there can confuse it. Mitigation for v6.7: assert in the self-test that a plan with the heading quoted in a fenced block is a `D.heading` problem (or require the heading to be outside fences), and assert the plan count in the default run (never accept `PLANS 0`). The seam parser errors on a duplicate seam heading rather than choosing one, which is the right behaviour; keep it.

**What changes for v6.7 (adaptation list):**
1. `BASE = "e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1"` (agent pick, the swap commit; CONTEXT). Derivation recorded in this research: ancestry printed `1`; `git diff --name-only e1d67fed21 HEAD -- . ':!.planning'` printed 0 lines. Base listing: 3856 paths.
2. `PLAN_RE`/`PHASE_DIR_RE`/`SEAM_HEAD_RE`: phases `7[0-4]` (and decimal inserts), heading text `## Permitted paths (v6.7 dispatch rule)`, rule path `.planning/v6.7-DISPATCH-RULE.md`. Remove the v6.6-only 65.x special cases from the self-test and recompute the "free phase id" cases for 70+.
3. **Never-edited counts re-measured at the new base (non-vacuity pins):** `src/hayes_verify/aa4_*.py` 8, `demo1a_*.py` 19, `demo1b_*.py` 9, `demo2_*.py` 2, `demo3_*.py` 5, `docs/demo1a/*` 24, `docs/demo1b/*` 12, `schemas/demo1a_*` 6, `schemas/demo1b_*` 2 (all unchanged from v6.6); `docs/v66_run_package/*` 5; `src/hayes_verify/fixture_package_launcher.py`, `schemas/aa4_sealed_run_record.schema.json`, `.gitignore`, `.planning/v4.1-DEMO1B-CONSUMPTION.json`, `.planning/v4.1-MILESTONE-AUDIT.md` present at the base; `.planning/milestones/v4.1-MILESTONE-AUDIT.md` absent (never created). Add `tests/test_v66_run_package.py` (present) and the two v6.6 gate records `.planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-CHECKPOINT-OWNER.md` and `69-CHECKPOINT-GONOGO.md` (both present at the base).
4. **CLAUDE.md must not be a blanket never-path.** v6.6 refused any plan listing it (R65-03). v6.7 Phase 73 (RAMD-01) must append to it. Recommended: CLAUDE.md is in no seam for Phases 70-72 and 74 (so it is refused as an out-of-seam existing path, `D.seam`), the first 8091 bytes are protected by the v67 package test and by the Phase 73 append test (sha256 `0555b210...`), and a negative control shows a Phase 70 plan listing `CLAUDE.md` is refused. This reads RGOV-01's "the first 8091 bytes of CLAUDE.md" literally; flag it as an agent reading for the developer (Open Question 2).
5. Frozen-by-record additions (agent proposal, Section 2): `tests/v61_closing_gate.py`, `tests/v61_closing_packet.py`, `tests/v62_closing_gate.py`, `tests/v62_closing_packet.py`, `tests/test_v62_closing_packet.py`. Phase 70's own plan for D70-01 lists only the three safe test files; the check would then refuse a plan that tries the others.
6. Seam for all 16 requirements: the ROADMAP SC1 says the rule states which existing files each v6.7 requirement may edit, while v6.6 appended seams per phase by ruling (D65-07). Known now: Phase 70 seam below; RDEBT/RREG/RPKG/RAMD/RRUN/RREC seams cannot be known without Phase 71+ discussion. Recommended: write a "Seam per requirement" section with Phase 70's real entries and "seam to be appended by ruling, verbatim, before that phase's first plan (D65-07 pattern)" for the rest; this is Open Question 1.
7. The check must run a rule-prefix pin (byte length and sha256 of the rule's Phase 70 bytes) as in v6.6, so later phases only append.
8. A check run needs at least one plan file (zero plans is `D.census`). Commit the rule and check in the same task as the first run over the Phase 70 plans; state the run output (`PLANS <n>`, `PROBLEMS 0`) and the `--self-test` line in the SUMMARY.

**Proposed Phase 70 seam (agent proposal, needs the developer's ruling per D65-07):**
- existing: `src/hayes_verify/riskmvp_fetch.py`, `tests/test_riskmvp_fetch.py`, `tests/test_v61_closing_gate.py`, `tests/test_v62_closing_gate.py`, `tests/test_v61_closing_packet.py`, `tests/suite_shards.json`
- new: `docs/v67_run_package/RUN_PACKAGE.md`, `docs/v67_run_package/WALKTHROUGH.md`, `docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md`, `tests/test_v67_run_package.py`
- (`.planning/v6.7-DISPATCH-RULE.md` and `.planning/v6.7-DISPATCH-CHECK.py.txt` are new `.planning/` paths, free by the rule's own wording; list them in the plan's `.planning/` line.)

## 7. The v66 package and the v67 design (RFIX-02, RFIX-03)

**v66 contents** (all read): `RUN_PACKAGE.md` (3427 B: Files list, the two `!` commands in one fence, notes, the synthetic-controls paragraph, the R69-01 sentence), `WALKTHROUGH.md` (2594 B, 9 numbered steps), `CLAUDE_MD_AMENDMENT_DRAFT.md` (1832 B), `RUN_REQUEST_DRAFT.json` and `RUN_AUTHORIZATION_DRAFT.json` (Phase 72 re-creates these in v67; not Phase 70).

**Defects to remove in the copies:**
- CR69-WR-03: `CLAUDE_MD_AMENDMENT_DRAFT.md` says "appended to CLAUDE.md past byte 8091" and `WALKTHROUGH.md` step 2 says "appended to CLAUDE.md past byte 8091, append-only"; `tests/test_v66_run_package.py:64-66` (`BYTE_STATEMENT = "past byte 8091 only when a later milestone opens for the run"`) pins the ambiguous wording and `test_the_amendment_draft_is_not_adopted` asserts it. Against the 9477-B file byte 8091 is mid-word. v67 wording (agent pick): "appended at the end of CLAUDE.md, whose committed base is 8091 bytes, sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`", with no bare offset.
- CR69-WR-04: `<ABS NEW DIR>` is the parent of the fetch `--out`, the `--store-root`, and the parent of `--retained-set`; `COMMAND_SAMPLES` maps every `<...>` to one sample (`<ABS NEW DIR>` -> `C:/sample/v66-run-store`) so the conflation is the tested form; `command_problems` parses each `!` line on its own. Facts confirmed from the code: the fetch refuses an `--out` whose parent is not an existing directory (`_output_problem`), so the "new" in `<ABS NEW DIR>` is wrong; the run's store root "must already exist; it is never created (D42-02)" and refuses `STORE_ROOT_ABSENT` (`run_service_store.py` docstring and `_STORE_ROOT_CHECKS`); the docstring does not say an occupied store root is refused, which is why D70-05 makes the directories disjoint. Also `<ABS NEW DIR>/retained-riskmvp-42aa362c` would sit inside the store root. v67 text should say the retained parent and the store root are existing, empty, separate directories.
- The v66 amendment draft also names `docs/v66_run_package/RUN_PACKAGE.md`; the v67 copy must name `docs/v67_run_package/RUN_PACKAGE.md`.
- The v66 `RUN_PACKAGE.md` Files section lists the request and authorization drafts; those do not exist in v67 until Phase 72. The Phase 70 copy must say they are added in Phase 72, and `tests/test_v67_run_package.py` must not require them yet.

**Copy, do not import** `command_problems`, `COMMAND_SAMPLES`, `PARSERS`, `label_problems` and the `SYNTHETIC_IDS` pattern from `tests/test_v66_run_package.py` (CONTEXT). The real parsers are `riskmvp_fetch._parse_arguments` (exactly `--out`, `--fixture-dir`, absolute values, none starting `--`) and `run_service_entry._parse_arguments` (seven required flags plus optional `--retained-set`, 14 or 16 tokens) plus `_paths_absolute`.

**Pair-check design (D70-05/06):**

```python
# agent proposal; plan settles names
import ntpath
from pathlib import PureWindowsPath

def _norm(path: str) -> PureWindowsPath:
    return PureWindowsPath(ntpath.normcase(ntpath.normpath(path)))      # lexical, no disk

def _absolute(path: str) -> bool:
    return PureWindowsPath(path).is_absolute()     # needs drive and root; stable across 3.12/3.13

def pair_problems(fetch_out: str, store_root: str, retained_set: str) -> list[str]:
    problems = [f"not absolute: {p}" for p in (fetch_out, store_root, retained_set) if not _absolute(p)]
    if problems:
        return problems
    if _norm(retained_set) != _norm(fetch_out):
        problems.append("run --retained-set is not the fetch --out")
    a, b = _norm(store_root).parts, _norm(retained_set).parts
    if a[: len(b)] == b or b[: len(a)] == a:
        problems.append("store root and retained set overlap")
    return problems
```
Measured on 3.12.10: `ntpath.normcase(ntpath.normpath("C:/x"))` == `c:\x` == that of `c:\X\`; `PureWindowsPath("/x").is_absolute()` False; `"C:x"` False; UNC `\\srv\sh\a` True; `C:/a/../b` normalises to `c:\b`. `ntpath.isabs("/x")` is True on 3.12 (False on 3.13), so use `PureWindowsPath.is_absolute()`.

Substitution: the new samples must be distinct per placeholder (e.g. `<ABS RETAINED PARENT>` -> `C:/sample/v67-retained`, `<ABS STORE ROOT>` -> `C:/sample/v67-store`, and the fetch's `--out` and run's `--retained-set` are the same expression `<ABS RETAINED PARENT>/retained-riskmvp-42aa362c`). Parse each command with the real parsers as v66 does, then run `pair_problems` on `(fetch out, run store_root, run retained_set)` taken from the parsed argv, not from the text. Planted legs, each in memory and each load-bearing (clause removed -> the planted case is no longer refused): retained-set differs from out; store root equals the retained set; store root is the parent of the retained set; store root is a child of it; case-only difference (`C:/S` vs `c:\s`, must be equal); relative path refused. Keep `exactly two lines start with "! "` and the module order assertion.

**CLAUDE.md base test (SC4):** read `packet46.blob_at(REPO_ROOT, "HEAD", "CLAUDE.md")` (bytes), assert `len(blob) >= 8091` and `hashlib.sha256(blob[:8091]).hexdigest() == "0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2"`; do not assert `len == 8091` (Phase 73 appends). Plant in memory one flipped byte at an offset below 8091 and one truncated blob -> refused; the legitimate appended-blob case (8091-byte prefix then more bytes) passes. Check `docs/v67_run_package/*` name the base by `8091` and the digest and contain no `past byte` phrase (planted: a draft text with `past byte 8091` is refused). The test never reads the working-tree CLAUDE.md.

Also keep from v66: both labels (`terminal.SYNTHETIC_CONTROLS_LABEL`) carried verbatim in `RUN_PACKAGE.md` and `WALKTHROUGH.md`, the unlabelled-package R69-01 sentence in `RUN_PACKAGE.md`, the banner `**AGENT DRAFT -- NOT ADOPTED.**`, the unbound slots `<OWNER APPROVAL as ruled>` and `<RUN AUTHORIZATION as ruled>`, no window key names and no 20-char instant in the draft. The `RSA-V66-...` id appears only in the Phase 72 drafts; do not introduce an id in Phase 70.

## 8. Tests that could trip on the new v67 directory (item 8)

None found that enforce "no new file under docs/" or "every committed packet unchanged" in a way a new directory trips. The unchanged-record enforcement is by blob citation (Sections 2-3). Whole-repo walkers that read every tracked or untracked-not-ignored file are the credential sweep and the `ls-files`-based sweeps (`test_demo1a_golden_package_sweep_coverage.py`, `test_demo1a_certification.py` group re-derivation from `git ls-files` patterns for specific directories only). Untracked scratch files an executor leaves are also read by the credential sweep (memory: compare the full porcelain count, 266 now, after every executor).

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Dispatch rule and check | Governance records (`.planning/`) | git object store (base listing) | Reads plan text and one `ls-tree`; never runtime code |
| Fetch cleanup and refusal detail | `src/hayes_verify/riskmvp_fetch.py` (command module) | filesystem (`<out>.partial`) | The only runtime change in the phase |
| Re-pin of 8 tests | Test layer | git blobs at a fixed commit | Test-code only; records and modules byte-frozen |
| Amendment base and pair check | Docs + package test (`docs/v67_run_package/`, `tests/test_v67_run_package.py`) | real argument parsers | Check lives in the test helper (agent pick), not a `src/` command |
| Shard manifest | `tests/suite_shards.json` | partition tests | New test file must be assigned |

## Standard Stack

No new packages are installed. `pip`/`npm` are not used.

| Tool | Version | Purpose | Source |
|------|---------|---------|--------|
| Python (venv) | 3.12.10 | everything; invoke only as `./.venv/Scripts/python.exe` | [VERIFIED: `sys.version`] |
| pytest | the repo's venv version | targeted tests, `-p tests.aa4_suite_netblock` | [VERIFIED: `.planning/config.json` `test_command`] |
| jsonschema, stdlib `ntpath`, `pathlib.PureWindowsPath`, `hashlib`, `shlex`, `types` | stdlib / already imported by `tests/test_v66_run_package.py` | package test and pair check | [VERIFIED: file read] |

### Package Legitimacy Audit
No external packages are recommended; nothing is installed. slopcheck was not needed. Packages removed: none. Packages flagged `[SUS]`: none.

### Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| Windows path comparison | `str.lower()` + `replace` | `ntpath.normcase(ntpath.normpath())` and `PureWindowsPath.parts` | handles drive letters, separators, `..`, UNC, prefix-by-component rather than prefix-by-string (`C:/ab` is not under `C:/a`) |
| Committed blob reads | `git show` with `text=True` | `packet46.blob_at(REPO_ROOT, commit, path)` (bytes) | `text=True` decodes cp1252 (memory note) |
| Argument validity of the two `!` commands | a new regex | the real `_parse_arguments` of each module | the v66 test already does this |
| Collected-count totals | hand arithmetic | `pytest --collect-only -q` on the touched files | sum and AST-floor tests are exact |

## Common Pitfalls

1. **Editing `tests/v61_closing_gate.py` or `tests/v61_closing_packet.py`** (even line-neutral) moves a blob cited by committed v6.1/v6.2 packets: STOP. Check by blob equality after the commit.
2. **Rebinding `p.blob_at`** in the packet test breaks `test_the_packet_primitives_are_imported_not_copied`. Replace `render_scope_section` instead.
3. **Forgetting `tests/suite_shards.json`** turns `test_every_test_file_is_assigned_to_exactly_one_shard` red; a wrong count turns `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` red. Both only show in a shard that includes `test_suite_shard_partition.py`; run that file at phase end.
4. **`monkeypatch` rebinding** (`with ... as monkeypatch:`) fails a sweep that only the full suite runs. Name the target `patch`.
5. **ImportError substituted for RED.** Executors write a test that imports a name which does not exist yet and call that RED. Require the RED run output to show the assertion failing for the stated reason, and make per-check disarm and restore a hard acceptance condition (each `*_is_load_bearing` test must show armed green, disarmed raises `AssertionError`, restored green, module sha unchanged).
6. **On-disk disarm legs** are denied by the classifier; every load-bearing leg is in memory (`_disarmed`-style compile over a namespace copy, or `monkeypatch.setattr` on a module name).
7. **Plan tasks must not hardcode line numbers of this RESEARCH.md** (memory: 24-02 pinned 10 absolute lines). Cite section names.
8. **Forbidden git undo.** If a hand-revert is needed, the path is: `git show <commit>:<path>` bytes -> write the file with the Write tool -> `git diff --quiet <commit> -- <path>`. Never `git checkout --`, `restore`, `reset`, `stash`, `clean`. Never edit `.gitignore`. Lint only the edited files (`./.venv/Scripts/python.exe -m ruff check <file>`; no `--fix`, no repo-wide run) and then run `tests/test_lint_line_length_regression.py` because ruff-clean is not the lint contract.
9. **Threat-model audits** parse the LAST `<threat_model>` block and exclude the threat block when scanning (memory). Assert the row count.
10. **Shard counts.** Counting `collected` for `tests/test_riskmvp_fetch.py` changes shard-6 too; update the same shard and `unsharded_collected` by the same delta.
11. **The v6.6 check's `.py.txt` rename** is mandatory; a `.planning/*.py` file fails the gate-surface test.
12. **`HEAD:CLAUDE.md` grows in Phase 73.** No Phase 70 test may assert `len == 8091` of HEAD; assert the first-8091 digest.

## Code Examples

The re-pin helper (Section 2) and the pair check (Section 7) are the two load-bearing snippets. A blob read by bytes:

```python
# Source: tests/v6_closing_packet.py:137-139 (blob_at) and tests/test_v62_closing_gate.py (_git_bytes)
data = packet46.blob_at(REPO_ROOT, "HEAD", "CLAUDE.md")   # bytes via `git cat-file blob`
assert hashlib.sha256(data[:8091]).hexdigest() == BASE_SHA256 and len(data) >= 8091
```

## State of the Art

| Old approach | Current approach | Impact |
|--------------|------------------|--------|
| Rename retry only (R69-14), `rmtree(ignore_errors=True)` | Rename retry, cleanup retry, named leftover (D70-03/04) | a blocked cleanup is never silent |
| `past byte 8091` | base named by committed length and sha256 | wording cannot be followed against the wrong base |
| single shared placeholder | disjoint directories, pair check | the retained set cannot sit in the store root |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The scratch run's `PermissionError ... pytest-of-OMack` error was caused by running test copies outside the rootdir (no `addopts --basetemp`), not by the re-pin shim | Section 2 | Low: the final run of the five relevant tests passed (5 passed); the plan re-runs the whole real file in the background anyway |
| A2 | The proposed Phase 70 seam and the extra frozen-by-record files will be accepted by the developer as drafted | Section 6 | Medium: the seam is a ruling (D65-07 pattern); a different seam only changes the rule file and check inputs |
| A3 | CLAUDE.md should not be a path-level never-edit in the v6.7 check, so Phase 73 can append | Section 6 | Medium: if the developer wants path-level refusal, Phase 73 needs a seam amendment; the check's self-test must then change |
| A4 | A blocked-cleanup leftover should be named on every refusal path, not only the rename path | Section 5 | Low: either reading satisfies RFIX-01 if tested; the plan must state its pick |
| A5 | Each v6.7 plan's `<threat_model>` rows need named checks per CLAUDE.md; rows proposed below name them | Security Domain | Low |

## Open Questions (RESOLVED)

1. **Seam for all 16 requirements (SC1 wording) vs per-phase seams (D65-07).**
   - Known: ROADMAP SC1 says the rule states which existing files each v6.7 requirement may edit; v6.6 appended seams per phase by ruling.
   - Unclear: whether Phase 70 must pre-write seams for Phases 71-74.
   - Recommendation: write Phase 70's real seam now; mark RDEBT/RPKG/RREG/RREC/RAMD/RRUN as "to be appended by ruling before that phase's first plan" and ask once at plan time (an agent reading, not a ruling). RESOLVED: R70-01 (70-PLAN-RULINGS.md).
2. **CLAUDE.md in the never-edited set.** See Section 6 item 4. Recommend per-seam refusal plus the byte-prefix tests; ask once. RESOLVED: R70-02.
3. **Extra frozen-by-record files** (Section 2). Recommend adding them to the rule's never-edited list; ask once, or record as an agent pick. RESOLVED: R70-03.
4. **Leftover wording scope (A4).** Plan-time pick, stated in the plan. RESOLVED: plan-time agent pick in 70-03 (not a ruling).

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | all | yes | 3.12.10 | none (never bare `python`) |
| git | blob reads, `ls-tree` base listing | yes | repo works | none |
| pytest (venv) | targeted tests | yes | in venv | none |
| Network | none required (fixture-only) | not used | n/a | n/a |

No missing dependencies.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest in the repo venv (`.planning/config.json` `test_command`) |
| Config file | `pyproject.toml` (`testpaths=["tests"]`, `addopts="--basetemp=.pytest-temp"`; never pass `--basetemp` yourself) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock <file>::<test>` |
| Full suite command | **Forbidden in this phase** (about 5.5 h; start ruling Q4 runs it once in Phase 72). |

Before every pytest run: `ps -W | grep -i venv | grep -ic "pytho[n]"` must print 0 (the guard hook also refuses a second pytest). Never judge pass or fail from a piped command's exit code: redirect to a file and read the summary line. Run anything over about a minute with `run_in_background`.

### Phase Requirements -> Test Map
| Req | Behavior | Test type | Automated command | File exists? |
|-----|----------|-----------|-------------------|--------------|
| RGOV-01 | every v6.7 plan has a permitted-paths section inside the seam; negative controls refuse out-of-seam paths | script self-test + default run | `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt --self-test` (expect `COVERAGE OK`, `SELF-TEST n/n`) and the default run (expect `PROBLEMS 0`, `PLANS >= 1`) | Wave 0 (created first) |
| RGOV-01 | `git log` shows the check committed before the first source edit | git record | `git log --format=%h --reverse -- .planning/v6.7-DISPATCH-CHECK.py.txt` vs `-- src tests docs` | n/a |
| RFIX-01 | exhausted rename -> refusal, no `.partial`; blocked cleanup -> refusal names leftover; next fetch names it (D70-04) | unit | `pytest ... tests/test_riskmvp_fetch.py::<new test names>` | Wave 0 (new tests) |
| RFIX-01 | cleanup clause and temp-sibling detail are load-bearing | in-memory unit | `pytest ... tests/test_riskmvp_fetch.py::<name>_is_load_bearing` | Wave 0 |
| RFIX-01 | edited existing test stays green | unit | `pytest ... tests/test_riskmvp_fetch.py::test_an_existing_output_directory_is_refused` and the whole file in the background | exists (edited) |
| RFIX-02 | HEAD first 8091 B sha256 is `0555b210...`; drafts and walkthrough name base by length+sha256, no `past byte` | unit | `pytest ... tests/test_v67_run_package.py::<base tests>` | Wave 0 |
| RFIX-03 | pair refused on mismatch/overlap; distinct placeholders; each clause load-bearing | unit | `pytest ... tests/test_v67_run_package.py::<pair tests>` | Wave 0 |
| D70-01 (SC5) | the 8 tests green; the four frozen modules byte-identical | unit + git | the 8 node ids (below) and `git diff --quiet <commit>^ <commit> -- <frozen paths>` | exist (edited) |
| shard manifest | new file assigned; counts sum | unit | `pytest ... tests/test_suite_shard_partition.py` | exists |

The 8 node ids: `tests/test_v61_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees`, `...::test_the_claude_md_pin_is_load_bearing`, `tests/test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees`, `...::test_the_claude_md_pin_is_load_bearing`, `tests/test_v61_closing_packet.py::test_review_packet_is_the_renderers_output`, `...::test_every_figure_traces_to_its_source`, `...::test_the_committed_packet_is_the_render_of_the_committed_inputs`, `...::test_the_unfixed_review_ids_are_listed_with_their_rulings`.

### Sampling Rate
- **Per task commit:** the tests of that task's file only (single files or node ids); the dispatch check default run for any task that adds a plan or a seam.
- **Per wave merge:** the 8 D70-01 nodes, `tests/test_riskmvp_fetch.py` (whole, background), `tests/test_v67_run_package.py`, `tests/test_suite_shard_partition.py`, `tests/test_lint_line_length_regression.py`, `tests/test_v62_closing_packet.py::test_the_v61_modules_differ_from_the_v62_opening_only_as_ruled`.
- **Phase gate (targeted, no full suite):** the above plus whole `tests/test_v61_closing_packet.py` (background, about 6 min), `tests/test_v61_closing_gate.py`, `tests/test_v62_closing_gate.py`, `tests/test_v66_run_package.py` and `tests/test_v66_gate_records.py` (must be unchanged green), `tests/test_aa4_suite_credential_sweep.py`, `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`, then `git status --porcelain | wc -l` equals the starting count plus only the phase's files.

### Wave 0 Gaps
- [ ] `.planning/v6.7-DISPATCH-RULE.md` and `.planning/v6.7-DISPATCH-CHECK.py.txt` (committed before any source edit).
- [ ] `tests/test_v67_run_package.py` (new), plus `docs/v67_run_package/*`.
- [ ] New fetch tests in `tests/test_riskmvp_fetch.py` (RED first, with a real assertion failure shown).
- [ ] `tests/suite_shards.json` re-recorded (shard-6 + `unsharded_collected`).

## Every existing test whose outcome Phase 70 is expected to change (SC5)

| Test | Before | After | How | Named in plan? |
|------|--------|-------|-----|----------------|
| `test_v61_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees` | red | green | D70-01 test-file re-pin | must name |
| `test_v61_closing_gate.py::test_the_claude_md_pin_is_load_bearing` | red | green | same | must name |
| `test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees` | red | green | same | must name |
| `test_v62_closing_gate.py::test_the_claude_md_pin_is_load_bearing` | red | green | same | must name |
| `test_v61_closing_packet.py::test_review_packet_is_the_renderers_output` | red | green | scope-section shim in the test file | must name |
| `test_v61_closing_packet.py::test_every_figure_traces_to_its_source` | red | green | shim + figure checks read the pre-swap blob / `HEAD` -> pinned commit | must name |
| `test_v61_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` | red | green | same | must name |
| `test_v61_closing_packet.py::test_the_unfixed_review_ids_are_listed_with_their_rulings` | red | green | same | must name |
| `test_riskmvp_fetch.py::test_an_existing_output_directory_is_refused` | green | green after a plan-named edit (would be red unedited) | D70-04 adds a detail line to the `.partial` leg | must name |
| `test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` and `::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | green | green only if `suite_shards.json` is edited in the same commit as the new test file | manifest edit | must name |
| new tests (fetch, v67 package) | absent | green | added | n/a (additions) |

Expected to stay unchanged (must be checked, not edited): `test_riskmvp_fetch.py::test_the_output_rename_retries_only_a_permission_error_within_the_ruled_waits` (all five legs), `test_the_existing_output_refusal_is_load_bearing`, the transport-copy tests, `test_v66_run_package.py` (all nine), `test_v66_gate_records.py`, `test_v62_closing_packet.py` (SC1 and the committed-packet render), `test_demo1a_profile_boundaries.py` (62/35 counts).

## Recommended Plan Split and Wave Order

- **Wave 1 -- 70-01 (rule + check, committed first):** write `.planning/v6.7-DISPATCH-RULE.md` (LF only, base `e1d67fed21` with its derivation, never-edited set, Phase 70 seam, plan section format, stop sentence, `D70-0x` citations) and `.planning/v6.7-DISPATCH-CHECK.py.txt` adapted per Section 6. Task order inside the plan: check + self-test first with a synthetic seam, then the rule, then the default run over the Phase 70 plans (`PROBLEMS 0`). Commit alone. SC1 is shown by `git log`. The seam sections need the developer's ruling (Open Question 1) before plans 70-02..04 are dispatched, so surface it at plan time.
- **Wave 2 (parallel-safe, disjoint files):**
  - **70-02 (D70-01 re-pin):** the three safe test files only; start with the Section 2 measurements as pre-registered ground truth (the 8 red messages above), RED already exists (they are red now), GREEN after; blob-equality acceptance for the four frozen modules; whole-file background runs.
  - **70-03 (RFIX-01):** `src/hayes_verify/riskmvp_fetch.py` + `tests/test_riskmvp_fetch.py` (RED tests first, then fix, docstrings, the plan-named edit of `test_an_existing_output_directory_is_refused`). `tests/suite_shards.json` is edited in 70-04, not here, to avoid two plans editing it; if 70-03 adds tests, measure its delta and let 70-04 record both.
- **Wave 3 -- 70-04 (RFIX-02/03):** `docs/v67_run_package/{RUN_PACKAGE.md,WALKTHROUGH.md,CLAUDE_MD_AMENDMENT_DRAFT.md}`, `tests/test_v67_run_package.py`, `tests/suite_shards.json` (single owner, after 70-03 so the delta is final). Phase-end targeted run as in Sampling Rate; record the swap commit `e1d67fed21` with the measured length and sha256 (RFIX-02 precondition record) in the SUMMARY.
- Every plan carries `## Permitted paths (v6.7 dispatch rule)` and cites `.planning/v6.7-DISPATCH-RULE.md`, and its `<threat_model>` rows name their check (below).

## Security Domain

Applicable ASVS: V5 input validation (path arguments, retained-set paths), V14 configuration (no secrets in new files). No authentication, session or cryptography is added (sha256 is a digest comparison with `hashlib`).

| Threat | STRIDE | Disposition | Enforcing check (named; must exist in the plan that creates it) |
|--------|--------|-------------|---------------------------------------------------------------|
| An executor edits a file outside the seam (e.g. `tests/v61_closing_gate.py`) | Tampering | mitigate | `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt` default run `PROBLEMS 0`, `--self-test` case `never tests/v61_closing_gate.py` (created by 70-01) and `git diff --quiet <commit>^ <commit> -- <frozen paths>` exits 0 |
| The 8091-B base differs from what the walkthrough names | Tampering | mitigate | `test_v67_run_package.py::test_the_committed_claude_md_prefix_is_the_named_base` and its in-memory `..._is_load_bearing` (70-04) |
| Fetch leaves `<out>.partial` silently after a blocked cleanup | Repudiation / DoS | mitigate | the two new fetch tests and their `_is_load_bearing` legs (70-03) |
| Store root contains the retained set / `--retained-set` != `--out` | Tampering | mitigate | `test_v67_run_package.py::<pair tests>` and load-bearing legs (70-04) |
| A credential or token-shaped string lands in a new file | Information disclosure | mitigate | `tests/test_aa4_suite_credential_sweep.py` (existing), run at phase end |
| A live fetch or run is started | Elevation of privilege | accept | out of Phase 70 by CLAUDE.md Scope and start ruling Q4; no task runs either command; the tests parse the commands but never run them (`test_no_phase_68_test_opens_a_socket` stays green) |
| Bare `python` analyses the sibling worktree | Tampering | mitigate | every command in the plan uses `./.venv/Scripts/python.exe`; `scripts/claude_hooks/guard.py` denies bare `python` (existing) |

## Sources

### Primary (HIGH confidence, measured in this session)
- `git show`, `git rev-parse`, `git ls-tree`, `git grep`, `git log` over the repo at HEAD `46e19475e3` (commands in each section).
- Files read: `70-CONTEXT.md`, `CLAUDE.md`, `.planning/v6.7-MILESTONE-START-RULINGS.md` (Q1-Q4), `.planning/REQUIREMENTS.md` (RGOV/RFIX/RPKG-01), `.planning/ROADMAP.md` Phase 70, `.planning/v6.6-DISPATCH-RULE.md`, `.planning/v6.6-DISPATCH-CHECK.py.txt`, `src/hayes_verify/riskmvp_fetch.py`, `src/hayes_verify/run_service_store.py` (docstring), `src/hayes_verify/run_service_entry.py` (`_parse_arguments`), `tests/test_riskmvp_fetch.py`, `tests/test_v66_run_package.py`, `docs/v66_run_package/*`, `tests/v61_closing_gate.py`, `tests/v61_closing_packet.py`, `tests/v62_closing_packet.py`, `tests/test_v61_closing_gate.py`, `tests/test_v62_closing_gate.py`, `tests/test_v61_closing_packet.py`, `tests/test_suite_shard_partition.py`, `tests/test_lint_line_length_regression.py`, `69-REVIEW.md` (CR69-WR-01/03/04).
- Targeted pytest runs: the 8 red tests (8 failed); scratch-copy proof of the re-pin (7 then 5 targeted nodes passed).

### Secondary / Tertiary
- None. No web sources were needed; this phase has no external libraries.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH (no new packages)
- Architecture and stop analysis: HIGH (blob citations measured; scratch proof passed)
- Fetch fix shape: MEDIUM (design proposal, not yet run against the real module)
- Dispatch adaptation: MEDIUM (precedent read and self-tested; v6.7 seam needs rulings)

**Research date:** 2026-12-04
**Valid until:** the next commit that touches `tests/`, `docs/v66_run_package/`, `CLAUDE.md` or the base listing; re-measure by bytes at plan time.
