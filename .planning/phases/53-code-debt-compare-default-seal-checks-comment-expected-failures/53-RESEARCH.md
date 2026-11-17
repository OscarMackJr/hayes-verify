# Phase 53: Code Debt -- Compare Default, Seal Checks, Comment & Expected Failures - Research

**Researched:** 2026-11-17, at HEAD `2e611bc33f`
**Domain:** test-governance code debt in this repository (`scripts/suite_shard_tools.py`, run-service seal checks, Phase 14 fence-mask check, DEMO-0 determinism timeout)
**Confidence:** HIGH. Every claim below is read from code or records at HEAD, and three were measured in memory during research (see § Ground truth pre-registered).

## Summary

All four requirements can be met with **tests/ and scripts/ edits only and no `src/` change**. The KWR-02
question D53-06 asks ("tests only first") has a positive answer: both seal checks can be disarmed
one at a time in memory, and the other check still refuses. This was rehearsed out of tree during
research and printed `armed 33 / content disarmed 33 / digest disarmed 33 / both disarmed SEALED 0`.
**No developer stop was found.**

KWR-01 is a small move-and-rebind: `V61_EXPECTED_FAILED_IDS` (`scripts/suite_shard_tools.py:270-328`)
is a standalone literal that must be bound before `compare` (`:183`). No test reads the tool by line,
blob or digest. The D40-07 test passes an explicit `expected_failed` on every call
(`tests/test_suite_shard_partition.py:426-437`), so it stays byte-unchanged. KWR-04 is one comment
line, and nothing pins that file. D53-03 changes one assertion: the mask is correct, and the
*check* is wrong. D53-04 changes one constant and adds a measurement.

The largest planning hazard sits **outside** this phase, and the planner must record it. `union-check`
and `measure-record` compare against `V61_EXPECTED_FAILED_IDS` with no override: `union_problems`
defaults to it at `:457`, `_cmd_union_check` calls it with no set at `:700`, `measurement_record`
hard-codes it at `:595`, and the prior-record check does too at `:894-896`. Once #8-#11 pass, Phase
55's governed suite run through the documented procedure will therefore print `failed set differs:
unexpected [] absent [<the four>]` and `measure-record` will REFUSE. Phase 53 should add the 9-id
`V62_EXPECTED_FAILED_IDS` beside V61 and leave the tool's union/measure defaults alone, because six
tests pin them. It should also write down that Phase 55 must wire the v6.2 set into union-check and
measure-record.

**Primary recommendation:** six sequential plans, with no `src/` and no `schemas/` path and no new
test file:
(1) KWR-01 + the V62 constant;
(2) KWR-02, two tests appended to `tests/test_run_service_resume.py`;
(3) KWR-04;
(4) D53-03;
(5) D53-04, with the EMS bracket and a shard-3 re-measure;
(6) the KXF-01 written record.
Run one pytest process at a time, and background anything over a minute.

## Project Constraints (from CLAUDE.md)

- **Threat-model rule:** every `mitigate` row names an executable check (test name, schema constraint,
  or command plus assertion) that exists or is created by a task in the same plan; otherwise `accept`
  with rationale. Human checkpoints are never satisfied by agent text and never auto-approved
  (CLAUDE.md § Threat models).
- **Interpreter:** always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28). The guard hook
  denies bare `python`/`pytest`.
- **Protected worktree:** never `git clean|reset|stash|checkout --` (also `git restore --`,
  `merge`, `merge-base`). Never `ruff check --fix` or repo-wide ruff; lint only edited files (T-1-11).
- **Scope:** no live run, run request, push, merge, dispatch, binding activation; fixture-only (v6.2 Q2).
  Nothing appended to CLAUDE.md.
- **Never put the sibling EMS path in a command** (guard denies `../ems` / `standars/ems`).
- **Never `--basetemp`** (pyproject owns it; guard denies it).
- **Code-review fallback:** scope review explicitly with `--files`; do not accept the git-diff fallback.
- **Absolute paths** in verification commands (cwd persistence).
- **v6.2 dispatch rule** (`.planning/v6.2-DISPATCH-RULE.md`): each PLAN.md carries
  `## Permitted paths (v6.2 dispatch rule)` with one line each for `src/`, `schemas/`, `tests/`,
  `scripts/`. Always forbidden: `pyproject.toml`, `.gitignore`, any `conftest.py`, `tests/__init__.py`,
  `generated/`, `contracts/`, the EMS tree.
- **Q7:** a ruled option pre-authorizes only the codes, counts and assertions it names; anything else
  is a developer stop.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Asked under start ruling Q8 (sub-forks only) through the orchestrator's own AskUserQuestion in the main
session on 2026-11-17, in two calls (four, then two questions). Verbatim questions and options are in
`53-DISCUSSION-LOG.md`. Clusters and causes are from `.planning/phases/50-test-governance-expected-failures-nyquist/50-XF-DIAGNOSIS.md`
§ Clusters (an agent reading there, now ruled per cluster here).

#### The 13 expected failures (KXF-01)
- **D53-01 (C1, #1-#3, DEMO-1A certification -- `evidence/` exists):** "Keep, re-ruled (Recommended)". No
  change; the three stay in the expected failed set, re-ruled for v6.2 with the cause recorded.
- **D53-02 (C2, #4-#7, DEMO-1A read-only proof / reconciliation -- empty origin/main reflog):** "Keep,
  re-ruled (Recommended)". No change; no reflog fabrication.
- **D53-03 (C3, #8, #9, fence-mask):** "Fix the mask test (Recommended)". Authorizes changing the mask/check in
  `tests/test_governance_coverage_phase_fourteen_checkpoint.py` so the fenced headings at
  `14-14-SUMMARY.md:118` and `:124` are handled, with a RED/GREEN proof that a real hidden heading is still
  caught; `14-14-SUMMARY.md` stays byte-unchanged. #9 (the mutation harness) is expected to pass once #8 does;
  the expected set loses #8 and #9 (count change authorized).
- **D53-04 (C4, #10, #11, DEMO-0 terminal determinism -- 180 s timeout):** "Raise the timeout
  (Recommended)". Authorizes changing only the timeout constant at `tests/test_demo0_terminal_determinism.py:33`
  to a value measured in the phase (about 1.5x the measured build; Phase 50 measured 333.37 s), with the
  holding shard's runtime re-measured; the expected set loses #10 and #11 (count change authorized).
- **D53-05 (C5, #12, #13, DEMO-0 summary vs live EMS identity):** "Keep, re-ruled (Recommended)". No change.

**Resulting expected failed set (for KGATE-02):** the 9 ids #1-#7, #12, #13. How that set is carried in code
(a new constant beside `V61_EXPECTED_FAILED_IDS`, which stays as the historical v6.1 record, versus a
parameter) is the planner's call within D53-03/D53-04's authorized count change; `V61_EXPECTED_FAILED_IDS`
itself and the historical 13 are not edited, and KWR-01's default stays `V61_EXPECTED_FAILED_IDS` exactly
as Q9 named. A count pin that reads 13 elsewhere is changed only where it measures the v6.2 expected set.

#### Seal checks (KWR-02)
- **D53-06:** "Tests only first (Recommended)". Prove both checks with in-memory monkeypatching in `tests/`
  and no `src/` change; if that proves impossible, STOP and ask the developer before any `src/` edit.

#### Already ruled, carried here (not re-asked)
- Q9 (KWR-01), Q10 (KWR-02), Q12 (KWR-04), Q19 (the 13 ids in scope), Q6/Q7 (path lists, code stops).

### Claude's Discretion
- Plan count and order (tests run one process at a time; background any run over a minute).
- How the new expected set is represented in code and which tests pin it (within D53-03/D53-04).
- The new timeout value, from a measurement taken in the phase.

### Deferred Ideas (OUT OF SCOPE)
- Fixing #1-#7, #12, #13 (kept and re-ruled; their repair paths need `evidence/`, a fabricated reflog,
  re-certification, the EMS tree or `generated/`).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| KWR-01 | `compare` defaults `expected_failed` to `V61_EXPECTED_FAILED_IDS`; D40-07 test kept, adjusted only as Q9 names [Q9] | § KWR-01: move the V61 literal above `compare`, rebind the default; D40-07 test untouched; removed-tests check reads HEAD |
| KWR-02 | Both seal checks kept; two in-memory tests each disarm one and show the other still refuses [Q10, D53-06] | § KWR-02: disarm targets `terminal._package_content_ok` and a source-derived copy of `entry._sealed_consistent`; rehearsed, no `src/` change |
| KWR-04 | `tests/v61_closing_packet.py:690` comment rewritten in place, line count unchanged, no code change [Q12] | § KWR-04: no pin on the file; candidate texts measured at 97-99 columns, ASCII only |
| KXF-01 | Each of the 13 ids diagnosed or re-ruled; resulting set ruled by the developer [Q19, D53-01..05] | § KXF-01: #8 fix design, #9 confirmed dependent on #8 only, #10/#11 timeout measurement, 9-id V62 constant, written record |
</phase_requirements>

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| `compare` default (KWR-01) | scripts/ shard tool | tests/ (shard tool tests) | The default is bound at `def` time in `scripts/suite_shard_tools.py:183` |
| v6.2 expected failed set | scripts/ shard tool constant | tests/ pin; Phase 55 consumer | The V61 set lives at `:270`; a sibling constant keeps V61 historical |
| Seal-check proofs (KWR-02) | tests/ (`test_run_service_resume.py`) | src/ read only | Both checks are reached through module-attribute or `globals()` lookups, so they can be patched in memory |
| Comment fix (KWR-04) | tests/ (`v61_closing_packet.py`) | -- | Comment only |
| Fence-mask check (#8, #9) | tests/ (Phase 14 checkpoint test) | `.planning/phases/14-*` read only | The mask is correct; the corpus assertion over-reports |
| Timeout (#10, #11) | tests/ (`test_demo0_terminal_determinism.py:33`) | the subprocess build (`hayes_verify.demo0_summary`) | Only the constant changes; the build cost is measured |
| EMS bracket (SC4) | developer `!` command | orchestrator record | Agents may not name the EMS path (guard) |

## Ground truth pre-registered (measured during research, HEAD `2e611bc33f`)

All of these were run out of tree with no pytest session. Process count was 0 before each run, and
`git status --porcelain | wc -l` read **268** before and after.

1. **#8's offenders are exactly two.** In-process over `_summary_paths(PHASE_FOURTEEN_DIR)`, which
   found 14 summaries, the masked `_HEADING_RE` lines are:
   - `14-14-SUMMARY.md 118 '## Task 3 -- ... Status'`
   - `14-14-SUMMARY.md 124 '## Task 5 -- ... Status'`

   This matches `50-XF-DIAGNOSIS.md` #8.
2. **#9 fails only because of #8.** The harness's `run_module_tests` was run over every module in
   `_ALL_TARGET_MODULES`, unmutated, in 2.22 s. The checkpoint module failed only
   `test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`. The other three
   modules failed nothing: debt_closure, aa4_evidence_contract and aa4_live_runtime_purity.
3. **KWR-02 legs.** `_unmatched` + `_next` from `tests/test_run_service_resume.py` were run under a
   scratch temp dir:
   - `armed` -> `STORE_LOG_NOT_INTACT`, exit 33
   - `content disarmed` (only `terminal._package_content_ok` -> True) -> `STORE_LOG_NOT_INTACT`, exit 33
   - `digest disarmed` (only `entry._sealed_consistent` replaced by a source-derived copy with the
     digest clause replaced by `True`) -> `STORE_LOG_NOT_INTACT`, exit 33
   - `both disarmed` -> `SEALED`, exit 0

   Each check therefore refuses alone, and the pair is what stands between this fixture and a seal.

## KWR-01 -- `compare` defaults to `V61_EXPECTED_FAILED_IDS`

**Current code.** `scripts/suite_shard_tools.py:183` reads
`def compare(baseline_text, shard_texts, expected_failed=KNOWN_FAILED_IDS):`. `KNOWN_FAILED_IDS` (`:57`)
is the Phase 33 nine. `V61_EXPECTED_FAILED_IDS` is a self-contained tuple literal at `:270-328`, with no
reference to other names. The file is LF, 975 lines.

**Exact edit (recommended).** Move the `V61_EXPECTED_FAILED_IDS = (...)` block, with its in-literal
cluster comments, so that it sits after `KNOWN_FAILED_IDS` (`:57`) and before `compare`. Then change
`:183` to `expected_failed=V61_EXPECTED_FAILED_IDS`. Move nothing else: `S13_TIMEOUT_IDS` and
`EXPECTED_FAILED_IDS` (`:249-269`) do not need to move. Python binds defaults at `def` time, so the
constant must be bound first, as CONTEXT notes. Do **not** use a `None` sentinel: Q9 says "Change the
default to V61_EXPECTED_FAILED_IDS", and a sentinel's default is `None`.

**What reads the tool, and what each needs:**

| Reader | What it pins | Effect of the edit |
|---|---|---|
| `tests/test_suite_shard_partition.py:419-437` (D40-07 test) | Calls `compare` with an explicit set every time | None. Keep the test byte-unchanged; Q9 names no adjustment |
| `tests/test_suite_shard_six_tools.py:470-490` | `union_problems` default `== EXPECTED_FAILED_IDS` | None (`union_problems` is untouched) |
| `tests/test_suite_shard_six_tools.py:550-556` | `union_problems` default `is` V61; `"sorted(V61_EXPECTED_FAILED_IDS)"` in `measurement_record` source | None, as long as V61 is moved and not copied (object identity is kept) |
| `tests/test_suite_shard_six_tools.py:1354-1368` | `setitem(namespace, "V61_EXPECTED_FAILED_IDS", reduced)` changes `measurement_record`'s call-time lookup | None |
| `tests/test_suite_shard_six_tools.py:445-468`, `tests/test_suite_shard_six_measurement.py:412-424`, `tests/test_demo3_debt_suite_measurement.py:212-244, 305, 409-425` | 9 / 11 / 13 counts of `KNOWN_FAILED_IDS`, `S13_TIMEOUT_IDS`, `EXPECTED_FAILED_IDS` | None: these measure historical sets and must not change (D53 rule: change only v6.2-set pins) |
| `tests/test_suite_shard_six_tools.py:1127-1144` | Copies the tool's bytes into a temp repo | None (it reads the bytes live) |
| `tests/test_suite_shard_completeness.py:722-734` (removed-tests check) | For every `.py` under `tests/`, `scripts/` changed between `OPENING_COMMIT` and **committed HEAD**, no top-level `def test_*` vanished | Passes, because no test is removed. It reads HEAD, so run it **after** the commit |
| `tests/test_suite_shard_completeness_bound.py:27-38` | Signed-list completeness, bounded at `BOUND e052f461...` | Not affected (edits after BOUND are not seen, by design) |
| `tests/test_suite_shard_signed_list.py:196-233` (items E7/E7a: "`compare` ... not changed") | Phase 40 history record | Not re-judged at HEAD; leave as is |
| `tests/v61_closing_packet.py:466` | Command string only | None |
| D50-01 "scripts/ listable" | Applied to v6.1 / Phase 50 only (`50-CONTEXT.md:51-57`) | Superseded for v6.2 by the dispatch rule, which names `scripts/` explicitly. List `scripts/suite_shard_tools.py` in the plan |
| `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:179` ("older `compare` ... history of Phase 33") | Prose | Still true. Do not edit (not required; the file is read by `command_problems`) |

**Proof test (recommended, flagged as agent reading).** Add one new test in
`tests/test_suite_shard_six_tools.py` (shard-2; AST-floor margin 714), for example
`test_the_compare_default_is_the_v61_expected_ids`:
- `inspect.signature(TOOLS["compare"]).parameters["expected_failed"].default is TOOLS["V61_EXPECTED_FAILED_IDS"]`
- a behavioural leg: `compare(base, shards)` over runs whose failed set is the 13 reports no "failed
  set differs", and over runs failing only the Phase 33 nine it does report one.

Q9 names the default and no new assertion. Because of that, the planner should state that this test
proves the ruled change and adds no new rule. This is the named check the CLAUDE.md threat rule needs
for "the default is V61". If the orchestrator reads Q7 as forbidding it, fall back to SC1's code
inspection with the command
`./.venv/Scripts/python.exe -c "import inspect,runpy;t=runpy.run_path('scripts/suite_shard_tools.py');print(inspect.signature(t['compare']).parameters['expected_failed'].default is t['V61_EXPECTED_FAILED_IDS'])"`,
which prints `True`.

## KXF-01 -- the v6.2 expected set (13 -> 9)

**Recommendation.** Add `V62_EXPECTED_FAILED_IDS` in `scripts/suite_shard_tools.py`, placed after the
moved V61 block. Derive it from V61 by excluding a 4-id literal, so V61 is not duplicated:

```python
# v6.2 (53-CONTEXT.md D53-01..D53-05): V61 less #8-#11, fixed under D53-03 and D53-04.
V62_FIXED_IDS = (
    V61_EXPECTED_FAILED_IDS[7], ...  # or the four literal ids; literal is more inspectable
)
V62_EXPECTED_FAILED_IDS = tuple(n for n in V61_EXPECTED_FAILED_IDS if n not in V62_FIXED_IDS)
```

Prefer writing the four fixed ids as literals rather than indexes. Pin the result in a new test in
`tests/test_suite_shard_six_tools.py` (e.g. `test_the_v62_expected_ids_are_the_nine_ruled_under_d53`):
- equal to a 9-id literal in V61 order (#1-#7, #12, #13);
- `len == 9`, distinct, a subset of V61;
- `set(V61) - set(V62)` equals the #8-#11 ids;
- `union_problems(whole, runs, V62)` reports a planted #8 failure as `unexpected` (load-bearing), and
  passing `V61` instead reports the four as `absent`.

**Do not change:** `V61_EXPECTED_FAILED_IDS` or `EXPECTED_FAILED_IDS`; `union_problems`' default; the
`measurement_record` hard-code; the prior-record check; any 9/11/13 pin. Every one of these measures
v6.1 or older history, and six tests pin them (table above).

**Every place the 13 is consumed (for the record):**
- `scripts/suite_shard_tools.py:457` (`union_problems` default), `:595` (`known_failed_ids` in the
  record), `:700` (`union-check`, no override), `:885-896` (`--prior-record` re-check);
- `tests/test_suite_shard_six_tools.py:7, 445-468, 470-490, 493-556, 559-575, 742, 800, 817-823, 872-873, 1284-1294, 1354-1368, 1418, 1455, 1473`;
- `tests/test_suite_shard_six_measurement.py:6, 44, 255, 373-424, 447, 505, 541, 548`;
- `tests/test_demo3_debt_suite_measurement.py:85-92, 212-244, 305, 409-420, 811-813`;
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:171-172`;
- `.planning/suite-runtime/SUITE-MEASURE-PHASE-{39,40,45,51}.json` (committed records);
- `tests/v61_closing_packet.py:1017, 1054, 2133` (v6.1 packet prose).

None of these measure the v6.2 set. **No existing count pin changes in Phase 53.**

**Phase 55 hazard (must be written in the KXF-01 record and carried forward).**
`tests/test_suite_shard_six_tools.py::test_the_v61_default_reports_a_fixed_id_that_fails_again`
(`:559`) proves the mechanism: a V61 id that passes is reported as `absent`. At F, the documented
`union-check` (`SUITE-SHARD-PROCEDURE.md:167`) will print `failed set differs: unexpected []
absent [#8, #9, #10, #11]` and exit 1. `measure-record` will refuse at `:785-787` (`union check: 1
problems`). Phase 55 therefore needs a scripts/ change, for example an `--expected-set v62` option, or
a `tests/v62_*` caller passing `V62_EXPECTED_FAILED_IDS`. Q7 means that change needs its own ruling.
See Open Question 1.

## KWR-02 -- both seal checks, each proven load-bearing, tests only

**The two checks:**
- **Content check (Phase 49, D49-06):** `src/hayes_verify/run_service_terminal.py:591-605`
  `_package_content_ok`, called by `seal_problems` through `globals()["_package_content_ok"]` at `:639`.
  It adds `TERMINAL_PACKAGE_CONTENT_MISMATCH` (`:213`, listed at `:228`) at `:640`.
- **Digest check (Phase 44, D44-08):** in `src/hayes_verify/run_service_entry.py:1014-1034`
  `_sealed_consistent`, the clause `record.get("package_sha256") == chain.sha256_hex(package)` (`:1033`).
  `_sealed_consistent` is looked up through `globals()["_sealed_consistent"]` by `_on_disk_state` (`:975`),
  `_finishable` (`:1042`) and `_finishable_beside_stray_package` (`:1081`). The entry calls
  `terminal.seal_problems` as a module attribute (`:1024`).

**Monkeypatch targets (no src change):**
- Disarm the content check: `monkeypatch.setattr(terminal, "_package_content_ok", lambda *_arguments: True)`.
  The same target is used by the existing `tests/test_run_service_terminal.py:856-865`.
- Disarm the digest check: `monkeypatch.setattr(entry, "_sealed_consistent", <copy>)`. `<copy>` is the
  real function's source read from `entry.__file__`, with exactly that one clause replaced by `True`.
  Assert `count == 1` before replacing. Compile it into `dict(vars(entry))`.

  This is the repository's own precedent, `_r44_113_helper_without` at
  `tests/test_run_service_crash_matrix.py:9786-9804`. A source-derived copy tracks src. A hand-written
  stand-in, like the existing `pre_fix` at `tests/test_run_service_resume.py:1350-1360`, drifts
  silently if `_sealed_consistent` changes.

**Fixture:** `_unmatched(tmp_path)` (`tests/test_run_service_resume.py:1275-1310`) and `_next` (`:166`).
Together they give a SEALED record citing the golden digest, a log at EVALUATING and a package holding
other bytes.

**Test shape (each test, one check disarmed):**
1. Armed: `_next` gives `reason_code == "STORE_LOG_NOT_INTACT"` and `exit_code_of == 33`.
2. Disarm X only. A fresh `_unmatched` still gives `STORE_LOG_NOT_INTACT`, exit 33, and no `0007-SEALED.json`.
3. Non-vacuity, in the same test: also disarm Y. A fresh `_unmatched` then gives `terminal_state == "SEALED"`,
   exit 0. This proves step 2's refusal came from Y, not from some third check.
4. `monkeypatch.undo()`. A fresh `_unmatched` refuses again.

Suggested names, following the `test_<rule>_is_load_bearing` convention from the in-memory
disarm substitution the developer confirmed in Phase 38:
- `test_the_entry_digest_check_refuses_alone_with_the_content_check_disarmed`
- `test_the_content_check_refuses_alone_with_the_entry_digest_check_disarmed`

**Keep:** `test_the_finish_digest_check_is_load_bearing` (`:1347-1375`) stays byte-unchanged. T-44-42's
mitigation names it (`44-SECURITY.md:237`), and the removed-tests check forbids deleting it. **Append**
the two new tests at the end of the file. Do not insert them, because the rulings cite lines
`1347-1360`.

**Gates that touch this design:**
- `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (`:1197`):
  never bind the name `monkeypatch` other than as a parameter, and never rebind `inspect` (rules (u), (n),
  `:924-925`). Use only the `monkeypatch` def parameter, with no `with ... as monkeypatch:`. Rule (l)
  bans `exec`/`compile` only in sources that know `demo1b_run`, and `tests/test_run_service_resume.py`
  has 0 occurrences, so the source-derived copy is allowed. Add `# noqa: S102` as the precedent does.
  It is harmless, because ruff selects only the defaults plus E501 (`pyproject.toml:29-33`).
- Crash matrix (R45-04): no `src/` name is added, so `TRACKED_RUN_SERVICE_FILES`,
  `RUN_SERVICE_MODULE_NAMES` (`tests/test_run_service_crash_matrix.py:4804`), `RUN_SERVICE_REACH_NAMES`
  (`:5406`) and the import closure are untouched. SC2's crash-matrix clause is met by
  `git diff --quiet <P0> -- src schemas`, which exits 0.
- AST floor: `tests/test_run_service_resume.py` is in **shard-6**. Its recorded `collected` 1735 is
  against an AST floor of 1728, a **margin of 7**. Two tests leave 5. More than 7 new top-level tests
  in shard-6 files would fail `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`
  (`tests/test_suite_shard_partition.py:392`) and force a manifest edit.

## KWR-04 -- `tests/v61_closing_packet.py:690`

- Current line (93 columns): `# The v6.1 requirements whose box is ticked in REQUIREMENTS.md; HTST-04 and HGATE-* are open.`
- **No pin.** No test reads the file's source, blob or digest. `tests/test_v61_closing_packet.py:24`
  imports it, and the committed `51-REVIEW-PACKET.md` has 0 occurrences of `v61_closing_packet.py`. The
  102 blob citations are on `tests/v61_closing_gate.py`. The file is LF, 2309 lines.
- **Facts behind the wording:**
  - HTST-04 was closed by the 51-01 commit `3e187430b5` and ticked under D51-03
    (`.planning/milestones/v6.1-REQUIREMENTS.md:179`).
  - HGATE-01..04 were completed at R `6eb598361a` (`:184-187`).
  - `REQUIREMENTS.md` is now the v6.2 file, so the comment should say "v6.1".
- **Candidates, measured, all ASCII and at most 100 columns:**
  - `# The v6.1 requirements ticked when 51-06 wrote this; HTST-04 (51-01) and HGATE-* (R) closed later.` (99)
  - `# v6.1 requirements ticked when 51-06 ran; HTST-04 and HGATE-* were open then and are closed now.` (97)
- **Observation, not for this phase:** `:725` also reads "HTST-04 is open (R50-29)". Q12 names only
  `:690`, so leave `:725` alone and record it as a residual for the packet.
- **Verify:**
  - `git diff --numstat <P0> -- tests/v61_closing_packet.py` prints `1	1	tests/v61_closing_packet.py`.
  - The line count is still 2309.
  - `git diff <P0> -- tests/v61_closing_packet.py` shows only `:690`.
  - `tests/test_v61_closing_packet.py` is green (~167 s, background).
  - `git diff --quiet <P0> -- tests/v61_closing_gate.py` exits 0.

## KXF-01 D53-03 -- #8 fence-mask check, #9 harness

**Why it trips.** `_fenced_line_mask` (`tests/test_governance_coverage_phase_fourteen_checkpoint.py:319-391`)
is correct. `14-14-SUMMARY.md:115` opens a four-backtick fence, and `:118`/`:124` are example text
inside it. The test at `:1549-1591` counts **every** masked line matching `_HEADING_RE` as a "real
heading hidden" (`:1581-1591`). Its premise was that no committed summary quotes heading-shaped text
inside a fence. 14-14 (commit `9625205075`) broke that premise by quoting the defect shape.

**Minimal check change (recommended).** Pin the known example lines exactly; leave the mask alone.
Add a module-level constant, for example

```python
_FENCED_EXAMPLE_HEADINGS: tuple[str, ...] = (
    "14-14-SUMMARY.md :: 118 :: '## Task 3 -- ... Status'",
    "14-14-SUMMARY.md :: 124 :: '## Task 5 -- ... Status'",
)
```

and change only `assert offenders == []` (`:1589`) to `assert offenders == list(_FENCED_EXAMPLE_HEADINGS)`.
Keep the message, and keep the order of assertions.

This choice holds up on four counts:
- **Exact match.** Any other hidden heading, a moved line or changed text fails the test. A
  disappearing entry fails it too.
- **M-01 still kills the test** (`tests/test_governance_gate_mutation_kills.py:478-484`). That kill
  expects the substring "an index the opener scan called an opener is not masked by
  _fenced_line_mask", and the opener-agreement assertion (`:1573-1577`) still fires first.
- **The rest of the module stays clean.** It adds no function that binds `fence_char`/`fence_len`, so
  `test_no_unregistered_fence_state_machine_mirror_exists` (`:1644`) is untouched. It does not touch the
  fence docstrings that `test_no_unregistered_bound_claim_appears_in_the_fence_docstrings` (`:807`) scans.
- **The ledger stays put.** No mutant changes, so `14-MUTATION-LEDGER.md` and
  `test_the_mutation_kill_ledger_matches_the_registry` stay as they are.

Optional, recommended: a guard that each pinned line lies inside the four-backtick fence opened at
`14-14-SUMMARY.md:115`, so the pin records *why* the lines are examples.

**RED/GREEN proof (in memory, zero-argument, appended at the end of the file).** Factor the offender
collection into a pure helper over `(name, lines)` pairs, or call the same loop on in-memory data.
Then assert:
- (GREEN) the committed corpus gives exactly the pin;
- (RED) the corpus with a heading planted inside a new fence in an in-memory copy of a summary gives an
  extra offender, so the pin assertion fails;
- (RED) a pinned line shifted by one line, or with changed text, fails;
- (RED) a planted 14-06-style shape (a real heading swallowed by a fence) is reported.

The mutation harness runs every zero-argument test in this module under each mutant
(`run_module_tests`, `:124-160`). That is harmless: only named kills are asserted.

**Rejected alternatives:**
- Editing `14-14-SUMMARY.md`: forbidden, it stays byte-unchanged.
- Changing `_fenced_line_mask`: it is correct, it has a byte-identical sibling in
  `tests/test_governance_coverage_phase_fourteen_debt_closure.py`, and spec tests and mutants M-01..M-10
  pin it.
- A heuristic such as "headings inside 4+ backtick fences are examples": not robust, and untested
  against the 14-06 defect.

**#9.** Measured: the harness baseline fails only on #8. Once #8 passes, #9 passes. Nothing in
`tests/test_governance_gate_mutation_kills.py` changes.

## KXF-01 D53-04 -- #10, #11 timeout

- **Current:** `_SUMMARY_BUILD_TIMEOUT = 180` (`tests/test_demo0_terminal_determinism.py:33`), used at
  `:89` for each `python -m hayes_verify.demo0_summary --output <path>` subprocess (`:74-92`). The
  report build has its own 60 s timeout (`:34`).
  - #11 (`:143`) runs **two** builds (seeds 0 and 4242), each with its own timeout.
  - #10 (`:185`) runs one.
  - No test pins 180 (grep over `tests/*.py`).
- **Phase 50 measurement:** 333.37 s, rc 0 (`50-XF-DIAGNOSIS.md:60-72`). That is 1.8x the prior
  178.6-190.6 s range. The build reads the sibling EMS checkout's identity
  (`reconciliation_evidence/ems_identity`), read-only.
- **Safe measurement (one background run, nothing else running):**
  - Pre-check `ps -W | grep -i venv | grep -ic "pytho[n]"`, which must print 0.
  - Run a Write-tool script under the scratchpad that calls
    `subprocess.run([sys.executable, "-m", "hayes_verify.demo0_summary", "--output", <scratch path>], cwd=<repo>, env={..., "PYTHONHASHSEED": "0"})`
    with no timeout, timed by `time.perf_counter()`. This is Phase 50's method.
  - Record `git status --porcelain -- generated evidence | sha256sum` before and after.
  - The command text never names the EMS path.
  - Then set the constant to about 1.5x the measured value, rounded up. For example, 333 s gives 500.
  - Then run the two node ids in the background (~15-20 min) and read pytest's own final line.
- **Shard effect:**
  - `tests/test_demo0_terminal_determinism.py` is in **shard-3** (`tests/suite_shards.json`). Phase 51
    measured shard-3 at **1358.29 s** (`SUITE-MEASURE-PHASE-51.json`, 6 failed).
  - Today each test dies at 180 s. With the build allowed to finish, #10 costs about 1 build plus a
    report, and #11 about 2 builds plus 2 reports.
  - Estimated delta: (333-180) + (667-180) = **+640 s**, plus report builds. Shard-3 would land at
    about **2000-2100 s**, under the 3600 s ceiling (`ceiling_problems`, `tests/test_suite_shard_partition.py:141`).
  - D53-04 requires re-measuring the holding shard. Do it with one background shard-3 run, using the
    procedure's shard command (`SUITE-SHARD-PROCEDURE.md:142`) over shard-3's files: about 35 min.
    Record its final line.
  - Do **not** rewrite `tests/suite_shards.json` seconds; that is `measure-record --write-manifest`, in
    Phase 55. The manifest's recorded seconds (shard-3 3074.73) are not compared with runs.
- **EMS bracket (SC4):** the developer runs Phase 50's `!` command (`50-EMS-RECORD.md:16-18`: HEAD,
  branch, porcelain count) before the first build or test run that reads EMS, and again after the last
  one. The orchestrator records the output verbatim. This is a `checkpoint:human-action`; no agent runs it.

## Recommended plan shape

| Plan | Requirement | Permitted paths (src / schemas / tests / scripts) | Long runs |
|---|---|---|---|
| 53-01 | KWR-01 + V62 constant | none / none / `tests/test_suite_shard_six_tools.py` / `scripts/suite_shard_tools.py` | completeness removed-tests node after commit (~60 s, background) |
| 53-02 | KWR-02 | none / none / `tests/test_run_service_resume.py` / none | file ~13 s; consumption sweep node ~20 s |
| 53-03 | KWR-04 | none / none / `tests/v61_closing_packet.py` / none | `tests/test_v61_closing_packet.py` ~167 s, background |
| 53-04 | KXF-01 D53-03 | none / none / `tests/test_governance_coverage_phase_fourteen_checkpoint.py` / none | checkpoint + mutation-kills files |
| 53-05 | KXF-01 D53-04 | none / none / `tests/test_demo0_terminal_determinism.py` / none | EMS bracket (developer), timed build ~6 min, two node ids ~17 min, shard-3 ~35 min, all background |
| 53-06 | KXF-01 record | none / none / none / none | records only: `53-XF-RECORD.md` naming all 13 with cause/ruling, the 9-id set quoted from D53-01..05, the Phase 55 hazard, EMS before/after |

No new test file is needed, so `tests/suite_shards.json` stays unchanged and SC5's partition test passes
as is. If a planner does add a file, it must be added to exactly one shard
(`test_every_test_file_is_assigned_to_exactly_one_shard`), and its tests count against that shard's AST floor.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| Disarming `_sealed_consistent`'s digest clause | A hand-written stand-in body | A source-derived copy, as `_r44_113_helper_without` does (`tests/test_run_service_crash_matrix.py:9786`) | A stand-in silently drifts from src |
| Disarming the content check | A copy of `seal_problems` | `setattr(terminal, "_package_content_ok", ...)` | `seal_problems` reads it through `globals()` (`:637-640`) |
| A v6.2 failed-set checker | New comparison code | `union_problems(whole, runs, V62_EXPECTED_FAILED_IDS)` | Already parameterised (`:457`) |
| EMS identity | Any agent command | The developer `!` command (`50-EMS-RECORD.md`) | The guard denies the path; CLAUDE.md § Scope |
| Fence parsing for the fix | A second fence state machine | The pin on the real mask | A mirror must be registered (`:1644`) and mutation-proved |

## Common Pitfalls

1. **Default bound before definition.** Writing `expected_failed=V61_EXPECTED_FAILED_IDS` without moving
   the constant gives a `NameError` at import. That breaks every `runpy.run_path` of the tool across 6
   test files.
2. **Copying V61 instead of moving it** breaks `default is live` (`test_suite_shard_six_tools.py:554`).
3. **Naming collision.** `KNOWN_FAILED_IDS` is also 9 ids (Phase 33), but a **different** nine (it holds
   #8 and #9). Never reuse it for the v6.2 set.
4. **Line length / ASCII.** Ruff line-length is 100 (`pyproject.toml:30`). Run
   `tests/test_lint_line_length_regression.py` after ruff: it pins carve-outs, and
   `test_the_swept_surfaces_contain_no_tab_or_wide_character` refuses non-ASCII, so use `--`, never
   an em dash. Join gate and commit with `&&`, never `;`.
5. **Monkeypatch name rebinding.** Never write `with pytest.MonkeyPatch.context() as monkeypatch:`. The
   consumption-record sweep fails on it, but only in the full suite (shard 2). Run that one node after
   each test-file edit.
6. **Removed-tests and completeness read committed HEAD.** Run them after the commit, not before.
7. **Line citations.** Rulings cite `test_run_service_resume.py:1347-1360` and
   `phase_fourteen_checkpoint.py:1549/:1589`. Append new code at the end of the file, and keep in-place
   edits line-neutral where possible.
8. **One pytest at a time.** Another session runs tests in a sibling repo. Check the process count
   before every run, and background anything over a minute. A piped `| tail` exit code is not pytest's.
9. **Modern Standby** can stall timed runs (negative `TimeoutExpired`). Keep the machine awake for the
   build measurement and the shard-3 run, and read Kernel-Power 506/507 before blaming code.
10. **`.gitignore`, `pyproject.toml`, `conftest.py`** are always forbidden. `.gitignore` is a pinned
    DEMO-1A population path.
11. **Scratch files.** Compare the full `git status --porcelain | wc -l` (268 at research) after every
    executor.
12. **R52-03.** Design the phase's own record checks so later tracking commits (ROADMAP/STATE/
    REQUIREMENTS ticks) do not turn them red. Compare only the phase's own paths, not whole tracking
    files.

## Code Examples

```python
# Source: tests/test_run_service_crash_matrix.py:9786-9804 (repository precedent), adapted
_DIGEST_CLAUSE = 'record.get("package_sha256") == chain.sha256_hex(package)'

def _sealed_consistent_without_the_digest_check():
    text = Path(entry.__file__).read_text(encoding="utf-8")
    [node] = [n for n in ast.parse(text).body
              if isinstance(n, ast.FunctionDef) and n.name == "_sealed_consistent"]
    source = ast.get_source_segment(text, node)
    assert source is not None and source.count(_DIGEST_CLAUSE) == 1
    namespace = dict(vars(entry))
    exec(compile(source.replace(_DIGEST_CLAUSE, "True"), "<wr2 copy>", "exec"), namespace)  # noqa: S102
    return namespace["_sealed_consistent"]
```

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|---|---|---|
| A1 | A new test pinning `compare`'s default fits within Q9 without a new ruling | KWR-01 | Developer stop under Q7; fall back to the inspection command. RESOLVED: R53-02 "Add one test (Recommended)" |
| A2 | The shard-3 delta is about +640 s | D53-04 | Only an estimate; the re-measure settles it |
| A3 | `V62_FIXED_IDS`/`V62_EXPECTED_FAILED_IDS` naming and placement | KXF-01 | Cosmetic; planner's call |

## Open Questions

1. **How Phase 55 compares against the 9.** RESOLVED: R53-01 "Wire it in Phase 55 (Recommended)". `union-check` and `measure-record` are hard-wired to V61.
   Recommendation: Phase 53 adds only the constant and its pin, records the hazard, and Phase 55 plans
   the wiring under its own ruling. Alternatively, the orchestrator asks now whether Phase 53 should add
   it.
2. **Exact timeout value.** RESOLVED: plan 53-06's pinned rule T = ceil(1.5 x S / 10) x 10 over one recorded in-phase sample S. It depends on the in-phase measurement. If the build again varies widely
   (179-333 s seen), 1.5x of one sample may be thin. The developer ruled "about 1.5x"; record the sample.
3. **`:725` stale comment** ("HTST-04 is open") is outside Q12. RESOLVED: R53-03 "Fix it too, line-neutral (Recommended)": rewritten in place in plan 53-04, like :690.

## Environment Availability

| Dependency | Required By | Available | Version |
|---|---|---|---|
| venv interpreter `./.venv/Scripts/python.exe` | all | yes | Python 3.12 |
| pytest | all tests | yes | 8.4.2 |
| ruff | lint of edited files | yes | 0.16.3 |
| sibling EMS checkout | #10/#11 builds read its identity | developer-verified only | -- (agent must not name it) |

## Validation Architecture

### Test Framework
| Property | Value |
|---|---|
| Framework | pytest 8.4.2 (`pyproject.toml` `testpaths = ["tests"]`, `--basetemp=.pytest-temp`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file or node>` |
| Full suite command | Phase 55 only (six governed shards, about 2 h); never in this phase |

### Phase Requirements -> Test Map
| Req / SC | Behavior | Type | Automated Command | Exists? |
|---|---|---|---|---|
| KWR-01 / SC1 | `compare` default is V61 | unit | `... tests/test_suite_shard_six_tools.py::test_the_compare_default_is_the_v61_expected_ids` | Wave 0 (53-01) |
| KWR-01 / SC1 | D40-07 test kept and green | unit | `... "tests/test_suite_shard_partition.py::test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id"` | yes |
| KWR-01 / SC1 | Removed-tests check | integration (git) | `... tests/test_suite_shard_completeness.py::test_the_opening_commit_is_in_history_and_holds_the_watched_trees` (after commit, ~60 s, background) | yes |
| KWR-01 | Historic constants intact | unit | `... tests/test_suite_shard_six_tools.py tests/test_suite_shard_six_measurement.py tests/test_demo3_debt_suite_measurement.py` | yes |
| KXF-01 | V62 = the ruled nine, load-bearing | unit | `... tests/test_suite_shard_six_tools.py::test_the_v62_expected_ids_are_the_nine_ruled_under_d53` | Wave 0 (53-01) |
| KWR-02 / SC2 | Digest check refuses alone | integration (tmp store) | `... tests/test_run_service_resume.py::test_the_entry_digest_check_refuses_alone_with_the_content_check_disarmed` | Wave 0 (53-02) |
| KWR-02 / SC2 | Content check refuses alone | integration | `... tests/test_run_service_resume.py::test_the_content_check_refuses_alone_with_the_entry_digest_check_disarmed` | Wave 0 (53-02) |
| KWR-02 / SC2 | T-44-42 test kept | integration | `... tests/test_run_service_resume.py::test_the_finish_digest_check_is_load_bearing` | yes |
| KWR-02 / SC2 | No src change | command | `git diff --quiet <P0> -- src schemas` exits 0 | -- |
| KWR-02 | Sweep not tripped | sweep | `... tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` | yes |
| KWR-04 / SC3 | One line changed, count kept | command | `git diff --numstat <P0> -- tests/v61_closing_packet.py` prints `1 1`; `wc -l` 2309; `grep -c "HTST-04 and HGATE-\* are open" tests/v61_closing_packet.py` prints 0 | -- |
| KWR-04 / SC3 | Packet still green | integration | `... tests/test_v61_closing_packet.py` (~167 s, background) | yes |
| KXF-01 D53-03 | #8 green; RED/GREEN | unit | `... tests/test_governance_coverage_phase_fourteen_checkpoint.py` | Wave 0 (53-04, the new RED/GREEN test) |
| KXF-01 D53-03 | #9 green; kills/ledger intact | unit | `... tests/test_governance_gate_mutation_kills.py` | yes |
| KXF-01 D53-03 | Summary unchanged | command | `git diff --quiet <P0> -- .planning/phases/14-v1-0-debt-triage/14-14-SUMMARY.md` | -- |
| KXF-01 D53-04 | #10, #11 green | integration (subprocess) | the two node ids, background (~15-20 min) | yes |
| KXF-01 D53-04 | Shard-3 under ceiling | measurement | shard-3 command from `SUITE-SHARD-PROCEDURE.md:142`, background (~35 min) | -- |
| SC4 | Record of 13 + EMS bracket | record + developer `!` | a phase record-check script (e.g. `53-XF-CHECK.py.txt`, Phase 50 precedent) | Wave 0 (53-06) |
| SC5 | Partition and floors | unit | `... tests/test_suite_shard_partition.py` | yes |
| all edits | Lint contract | lint | `./.venv/Scripts/python.exe -m ruff check <edited files>` && `... tests/test_lint_line_length_regression.py` | yes |

### Sampling Rate
- **Per task commit:** the edited file's tests, plus ruff and the line-length gate on edited files.
- **Per plan:** the plan's map rows above, plus the consumption-record sweep node if a test file changed.
- **Phase gate:** all rows green. The governed full suite is Phase 55's (KGATE-02).

### Wave 0 Gaps
- [ ] `test_the_compare_default_is_the_v61_expected_ids`, `test_the_v62_expected_ids_are_the_nine_ruled_under_d53` (53-01)
- [ ] two KWR-02 tests (53-02)
- [ ] fence-pin RED/GREEN test (53-04)
- [ ] the phase record check script (53-06)

## Security Domain

The phase touches test governance and refusal paths. No auth, session, crypto or input surface changes.

| ASVS Category | Applies | Standard Control |
|---|---|---|
| V2/V3/V4/V6 | no | -- |
| V5 Input Validation | indirectly (seal refusal paths unchanged) | the existing seal checks, now each proven load-bearing |

### Threat register seed (each row names its enforcing check)

| Threat | STRIDE | Disposition | Mitigation (named check) |
|---|---|---|---|
| A later edit removes one seal check unnoticed (WR2) | Tampering | mitigate | the two new KWR-02 tests (53-02) plus `test_the_finish_digest_check_is_load_bearing` |
| The digest stand-in drifts from src, so the test proves a copy | Repudiation | mitigate | the source-derived copy's `count == 1` assertion inside the 53-02 tests |
| The fence pin masks a future real hidden heading | Repudiation | mitigate | the exact-equality assertion plus the RED legs of the 53-04 test; M-01 kill in `test_every_declared_mutant_is_killed_by_its_named_control` |
| The v6.2 set silently differs from the ruling | Tampering | mitigate | `test_the_v62_expected_ids_are_the_nine_ruled_under_d53` (53-01) |
| V61 historical set edited | Tampering | mitigate | `test_the_v61_expected_ids_are_the_thirteen_kept_in_order` (`tests/test_suite_shard_six_tools.py:550`) |
| Comment edit spills into code | Tampering | mitigate | `git diff --numstat <P0> -- tests/v61_closing_packet.py` prints `1 1` |
| Executor touches src/ | Elevation | mitigate | `git diff --quiet <P0> -- src schemas` exits 0 |
| Bare `python` runs the sibling worktree (T-1-28) | Spoofing | mitigate | guard hook denial; commands use `./.venv/Scripts/python.exe` |
| EMS changed during measurements | Tampering | mitigate | developer `!` EMS records before and after (`checkpoint:human-action`, never agent-run) |

## Sources

### Primary (HIGH, read at HEAD 2e611bc33f)
- `scripts/suite_shard_tools.py:18-57, 183-230, 249-328, 457-496, 550-601, 671-718, 722-927`
- `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_six_tools.py`, `tests/test_suite_shard_completeness.py`, `tests/test_suite_shard_completeness_bound.py`, `tests/test_suite_shard_signed_list.py`
- `src/hayes_verify/run_service_entry.py:947-1090`, `src/hayes_verify/run_service_terminal.py:583-641`
- `tests/test_run_service_resume.py:166, 1275-1375, 1446-1475`, `tests/test_run_service_terminal.py:856-865`, `tests/test_run_service_crash_matrix.py:9786-9840`
- `tests/test_governance_coverage_phase_fourteen_checkpoint.py:311-391, 1498-1591`, `tests/test_governance_gate_mutation_kills.py:124-160, 455-485, 835-945`
- `tests/test_demo0_terminal_determinism.py:1-200`, `tests/test_demo1b_consumption_record.py:690-760, 924-925`
- `.planning/phases/50-*/50-XF-DIAGNOSIS.md`, `50-EMS-RECORD.md`; `.planning/suite-runtime/SUITE-MEASURE-PHASE-51.json`, `SUITE-SHARD-PROCEDURE.md`; `.planning/milestones/v6.1-REQUIREMENTS.md:179-187`; `44-SECURITY.md:237`

## Metadata

- Standard stack: HIGH (existing repository tooling only; no package installed, so the package audit is not applicable)
- Architecture: HIGH (KWR-02 and D53-03 rehearsed in memory)
- Pitfalls: HIGH (repository records and memory notes)
- Valid until: the next commit touching any file named above
