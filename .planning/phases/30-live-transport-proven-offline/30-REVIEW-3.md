---
phase: 30-live-transport-proven-offline
reviewed: 2026-09-29T19:54:39Z
depth: deep
round: 3
reviewed_at_head: b550280477
id_prefix: P30R3-
verifies:
  - .planning/phases/30-live-transport-proven-offline/30-REVIEW-FIX.md
  - .planning/phases/30-live-transport-proven-offline/30-REVIEW-FIX-2.md
  - .planning/phases/30-live-transport-proven-offline/30-REVIEW-FIX-3.md
files_reviewed: 9
files_reviewed_list:
  - src/hayes_verify/demo1b_evidence_acquisition.py
  - src/hayes_verify/demo1b_github_transport.py
  - src/hayes_verify/demo1b_live_target_resolution.py
  - src/hayes_verify/demo1b_retained_response_replay_provider.py
  - src/hayes_verify/demo1b_retained_response_writer.py
  - tests/test_demo1b_live_assessment_run.py
  - tests/test_demo1b_live_platform_evidence_provider.py
  - tests/test_demo1b_live_repository_evidence_provider.py
  - tests/test_demo1b_github_transport.py
findings:
  critical: 0
  warning: 6
  info: 3
  total: 9
status: issues_found
---

# Phase 30: Code Review Report, Round 3 (confirmation review)

**Reviewed:** 2026-09-29T19:54:39Z, at HEAD `b550280477`
**Depth:** deep. This covers the never-reviewed diff, a verdict on each of the nine fixes marked
"requires human verification", and a required mutation pass of 41 in-memory mutants.
**Files Reviewed:** 9
**Status:** issues_found

## Summary

**Scope.**
1. The never-reviewed diff `git diff 12ce818923 HEAD -- src tests`: commits `d67bf8b61a`,
   `c9894072dd` and `67c5f42c30`.
2. The nine production fixes the fixer labelled "fixed: requires human verification":
   - CR-01, WR-01, WR-02, WR-03, WR-04, WR-05 and WR-07 from 30-REVIEW.md;
   - R2-WR-01 from 30-REVIEW-2.md;
   - DI-30-R2-01 ruling 1 from 30-REVIEW-FIX-3.md.
3. 30-VERIFICATION.md's carried disclosures.

The transport, provider, replay and writer modules were read to check the fixes' call chains.

**Verdict.**
- No Critical. No fix opens a fail-open path: no mutant or probe turned a failure into exit 0 with
  a package that reads as success.
- Seven of the nine fixes are CLOSED. R2-WR-01 is **PARTIAL**: one post-GET exception site is
  still outside every catch-all. Ruling 1 is **CLOSED**, but its precedence choice is untested.
- The mutation pass applied 41 mutants: **35 KILLED, 6 SURVIVED, 0 apply errors**. Each survivor
  sits on a fix, so by the review rule each is at least a Warning. Survivors were confirmed
  against the full file or files, not a `-k` subset.
- Two probe results were not in any earlier report:
  - Offline-knowable caller errors are still checked only after live GETs (P30R3-WR-01).
  - An `input_problems` join escapes after all 10 GETs (P30R3-WR-02).

**How the evidence was produced.**
- Every probe and mutant ran with `./.venv/Scripts/python.exe -B`, one process at a time, never
  in the background.
- Every pytest run used `-p tests.aa4_suite_netblock`. The probes installed the netblock in
  process before importing `hayes_verify`, and the import resolved to this tree's `src`.
- No network was used, no live run was made, and no `--basetemp` was passed. The DEMO-1B
  authorization is unconsumed.
- Porcelain was 265 before and after. `git diff --stat HEAD -- src tests` is empty, and no
  tracked file was edited.

**Scratchpad artifacts:**
- `p30r3_probe.py`: the probes.
- `p30r3_mut.py`: a `-p` plugin. It rewrites one function's source in memory, then `exec`s it
  into the live module or class. For WR-07 it points the transport test's `MODULE_PATH` at a
  scratch copy of the mutated source.
- `p30r3_drive.sh`: the driver.
- `applycheck/`, `fast/` and `run1/`..`run6/`: logs and `summary.txt`.

## Scope 1: the never-reviewed diff

| Commit | Change | Assessment |
|---|---|---|
| `d67bf8b61a` | A raising finish `clock()` now returns exit 14, `run_refusal=RUN_UNCLASSIFIED_FAILURE`, no package, and the retained ids (`demo1b_evidence_acquisition.py:1175-1189`). | Matches the ruling's text. RC1, RC2 and RC5 are killed. Precedence over an earlier stage refusal and `stage_refusal` are unpinned (RC3 and RC4 survive): P30R3-WR-03. The docstring at `:941-943` contradicts it: P30R3-IN-03. |
| `c9894072dd` | The docstring is corrected, and a new isolated test covers a tally failure after a successful evaluation. | Sound, and it adds real coverage. LF1 (a late failure keeps the 21 results) and LF2 (a late failure never sets exit 14) are killed **only** by the new test and the assembly test, not by the older `run_status_raises` test, whose evaluation had already emptied the results. |
| `67c5f42c30` | `"github_" + "pat_..."` is built at runtime in the two provider tests. | The runtime value is unchanged. The suffix is 43 characters, which still matches `github_pat_[A-Za-z0-9_]{40,}`, so the redaction test still plants a token-shaped message. The `== "ProviderFailure: RuntimeError"` equality is the load-bearing assertion. S1 and S2 (a provider echoes `{exc}`) are both killed. |

## The nine fixes: verdicts

| # | Fix | Verdict | Evidence |
|---|---|---|---|
| 1 | CR-01: an acquisition refusal gives exit 13 and a governed package | **CLOSED** | These are killed by the six `-k acquisition` tests: C1 (refusal ignored), C2 (exit 0 on refusal), C3 (read error dropped from the limitation) and C5 (constant stage code). The exit-13 decision reads the chain's `state`, not the envelopes (`:1078`), so the envelope-capturing seam cannot fail it open. One weakness: C4 survives, because only the two provider-unavailable codes are pinned at run level (P30R3-WR-06). |
| 2 | WR-01: catch-alls in `github_get` and in the run | **CLOSED** (behaviour), with one catch unpinned | Killed: W1a (the `github_get` catch removed), W1b (the exception message recorded instead of its type name), W1d (the resolution catch-all), W1e (the late catch-all), W1f (the write catch-all exits 0) and W1g (the late catch-all exits 0). **W1c survives 58 tests**: removing the `resolve_head_commit` `try` goes unseen (P30R3-WR-04). The remaining post-GET escape is R2-WR-01's class (row 8). |
| 3 | WR-02: `read_commit` is total | **CLOSED** | W2 (the pre-fix chained `.get`) is killed by `test_read_commit_is_total_over_a_malformed_commit_or_tree_block`. |
| 4 | WR-03: replay binding and contiguity | **CLOSED** | W3a-W3f are all killed by `test_a_retained_set_not_bound_to_its_files_or_not_contiguous_is_refused`. W3f loosens the `body_file` check to an `.endswith(".body")` suffix test, and W3e loosens contiguity to "sorted and unique". There is no fail-open: a non-dict record or a load exception refuses the whole set, inside `_ensure_loaded`. |
| 5 | WR-04: the profile gate runs before any GET | **CLOSED** as written | W4 (order reverted) is killed by `test_a_profile_refusal_is_reached_before_any_fetch`. The same class of defect survives for other offline-knowable inputs (P30R3-WR-01). |
| 6 | WR-05: a registry entry is bound to its key | **CLOSED** | Killed: W5a (the `isinstance` check removed), W5b (the key binding removed) and W5c (the binding ignores the host). |
| 7 | WR-07: explicit `ProxyHandler({})` | **CLOSED** (code), with a host-dependent gate | W7a (`ProxyHandler()`) is killed by the AST half. W7b (a second `_OPENER` binding) and W7c (`_OPENER.add_handler(ProxyHandler())`) **survive** on this host, where `getproxies()` returns `{}`. Both are killed when `https_proxy` is set (P30R3-WR-05). |
| 8 | R2-WR-01: late-stage governed stops | **PARTIAL** | Killed: TL1, TL2, LF1-LF3, ST1, AS1 and AS2. But `"; ".join(problems)` at `:1135` is outside every catch-all. Probe `input_problems_not_str` gave `RAISED TypeError: GETs=10` with no package (P30R3-WR-02). |
| 9 | DI-30-R2-01 ruling 1: a raising finish clock gives exit 14 and no package | **CLOSED** (conforms to the ruling) | RC1 (reverting to the start-instant substitution), RC2 (routing to exit 10) and RC5 (retained ids dropped) are killed. RC3 and RC4 survive the full file (P30R3-WR-03). Probes: `clean_then_clock_raises` gives exit 14 with written False and 10 retained. `target_refused_then_clock_raises` gives **exit 14, not 6**, and no package. `acq_refused_then_clock_raises` gives **exit 14, not 13**, and no package. |

## Mutant kill table

The first test set was a `-k` subset of the relevant file. Every SURVIVED line was re-run
against the whole named file or files. Logs are in `scratchpad/{fast,run1..run6}/`.

| Mutant | Fix | Test set | Result | Killing test(s) |
|---|---|---|---|---|
| RC1 finish clock substitutes the start instant (the round-2 shape) | Ruling 1 | run `-k finish_clock` | KILLED | `test_a_raising_finish_clock_is_a_governed_stop_after_every_get` |
| RC2 finish clock routed to `EXIT_RUN_CLOCK_REFUSED` | Ruling 1 | same | KILLED | same |
| RC3 finish clock: `exit_code = stage_exit_code or 14` | Ruling 1 | full run file (30) | **SURVIVED** | none |
| RC4 finish clock: `stage_refusal` overwritten with `RUN_UNCLASSIFIED_FAILURE` | Ruling 1 | full run file (30) | **SURVIVED** | none |
| RC5 finish clock: retained ids dropped | Ruling 1 | `-k finish_clock` | KILLED | same as RC1 |
| TL1 tally `try` removed (G1) | R2-WR-01 / ruling 2 | `-k tally` | KILLED | both tally tests |
| TL2 tally failure swallowed, exit 0 | R2-WR-01 | `-k tally` | KILLED | both tally tests |
| LF1 late failure keeps the results | R2-WR-01 | `-k "tally or assembly"` | KILLED | `..._tally_failure_after_a_successful_evaluation...`, `..._package_assembly_failure...` (**not** the older run-status test) |
| LF2 late failure never sets exit 14 | R2-WR-01 | same | KILLED | same two |
| LF3 late failure adds no limitation | R2-WR-01 | same | KILLED | all three |
| ST1 `evaluated.get("unresolved_conditions", ())` | R2-WR-01 | `-k without_its_conditions` | KILLED | `test_an_evaluation_result_without_its_conditions_...` |
| AS1 assembly `try` removed | R2-WR-01 | `-k assembly` | KILLED | `test_a_package_assembly_failure_is_a_governed_stop` |
| AS2 assembly retry returns exit 0 | R2-WR-01 | `-k assembly` | KILLED | same |
| C1 acquisition refusal ignored (F2) | CR-01 | `-k acquisition` | KILLED | 6 tests |
| C2 refusal exit 0 (F3) | CR-01 | same | KILLED | 6 tests |
| C3 read error dropped (F12) | CR-01 | same | KILLED | 5 tests |
| C4 only the two provider codes refuse | CR-01 | run file and `test_demo1b_evidence_acquisition.py` (50) | **SURVIVED** | none |
| C5 constant stage refusal | CR-01 | `-k acquisition` | KILLED | rate-limit and forbidden/not-found tests |
| W1a `github_get` catch removed (F7) | WR-01 | transport file and run `-k unclassified` | KILLED | `test_a_response_side_exception_...`, `test_an_unclassified_failure_...` |
| W1b `github_get` records `{exc}` | WR-01 | transport file | KILLED | `test_a_response_side_exception_...` |
| W1c `resolve_head_commit` `try` removed | WR-01 | run, evidence-acquisition and phase-30 governance files (58) | **SURVIVED** | none |
| W1d resolution catch-all removed (F4) | WR-01 | run `-k unclassified` | KILLED | `test_an_unclassified_failure_...` |
| W1e late catch-all removed (F5) | WR-01 | run subset | KILLED | 3 tests |
| W1f write catch-all exits 0 (F6) | WR-01 / R2-WR-02 | run `-k write_stage` | KILLED | `test_a_write_stage_failure_...` |
| W1g late catch-all exits 0 | WR-01 | run subset | KILLED | 2 tests |
| W2 `read_commit` reverted (F11) | WR-02 | transport file | KILLED | `test_read_commit_is_total_...` |
| W3a binding returns True (F9) | WR-03 | replay file | KILLED | `test_a_retained_set_not_bound_...` |
| W3b `artifact_id == stem` dropped | WR-03 | replay file | KILLED | same |
| W3c `body_file` equality dropped | WR-03 | replay file | KILLED | same |
| W3d contiguity removed (F10) | WR-03 | replay file | KILLED | same |
| W3e contiguity reduced to sorted and unique | WR-03 | replay file | KILLED | same |
| W3f `body_file` reduced to an `.endswith(".body")` check | WR-03 | replay file | KILLED | same |
| W4 profile gate after the resolver (F1) | WR-04 | run `-k profile_refusal` | KILLED | `test_a_profile_refusal_is_reached_before_any_fetch` |
| W5a `isinstance` removed (R2b) | WR-05 | resolution file | KILLED | `test_a_registry_entry_that_is_not_its_own_keys_registration_...` |
| W5b key binding removed (F8) | WR-05 | resolution file | KILLED | same |
| W5c key binding ignores the host | WR-05 | resolution file | KILLED | same |
| S1 platform provider echoes `{exc}` | DI-30-SUITE-01 | platform provider file | KILLED | `test_the_seam_never_raises_for_any_classified_failure` |
| S2 repository provider echoes `{exc}` | DI-30-SUITE-01 | repository provider file | KILLED | same (repository) |
| W7a `ProxyHandler()` | WR-07 | transport file | KILLED | `test_the_opener_never_uses_an_ambient_proxy` |
| W7b second `_OPENER = build_opener(_NoRedirectHandler)` | WR-07 | transport file (24) | **SURVIVED** (KILLED only with `https_proxy` set) | none on this host |
| W7c `_OPENER.add_handler(ProxyHandler())` | WR-07 | transport file (24) | **SURVIVED** (KILLED only with `https_proxy` set) | none on this host |

**Totals:** 41 mutants: 35 KILLED, 6 SURVIVED (RC3, RC4, C4, W1c, W7b, W7c), 0 APPLY-ERROR.
Unmutated baselines: the full run file gave 30 passed, and the five module files all passed.

## Carried disclosures (30-VERIFICATION.md): is any worse than Info?

| ID | Assessment |
|---|---|
| IN-01 (dead `ARTIFACT_ID_PATTERN`, `RESP-10000` overflow) | Info. An overflowed set is silently truncated, but replay then exhausts, and CR-01 refuses the replayed run with exit 13. Fail-loud. |
| IN-02 (default redirect handler absent, unpinned) | Info. |
| IN-03 (import row is attribute-level, not capability-level) | Info. |
| IN-04 / R2-IN-03 (P4) | Info. The mutant is stricter, not weaker. |
| IN-05 (tree listing not bound to its SHA) | Info. The trust is placed in GitHub; this is a disclosure gap only. |
| R2-IN-01 (WR-07's runtime half depends on the host) | **Worse than Info.** It is now demonstrated by the surviving mutants W7b and W7c, so it becomes P30R3-WR-05 (Warning). |
| R2-IN-02 (a retention failure is coded as provider-unavailable, and fetching continues) | Info. Fail-loud: exit 13, and the statement names `RetainedWriteRefusedError`. The retained gap is refused at replay. The extra GETs stay inside the ruled URL set and are read-only. |
| Pre-fetch start-clock escape | Info (P30R3-IN-01). Re-probed: `RAISED RuntimeError: GETs=0`. |
| Pre-fetch non-dict-profile escape | **Stale, and better than disclosed.** Re-probed: `exit=7 stage=PROFILE_APPROVAL_ABSENT written=False GETs=0`. It no longer escapes (P30R3-IN-02). |

## Warnings

### P30R3-WR-01: Offline-knowable caller errors are still checked only after live GETs, so WR-04's class is not closed

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1043-1049, 1089-1091`
**Issue:** WR-04 moved one network-free gate, the profile gate, ahead of the resolver. Two other
inputs that need no network are validated only after GETs have been issued and retained
(`p30r3_probe.py pre`):
```
bad_paths_dotdot:  exit=14 stage=RUN_UNCLASSIFIED_FAILURE written=True retained=3  GETs=3
bad_paths_list:    exit=14 stage=RUN_UNCLASSIFIED_FAILURE written=True retained=3  GETs=3
ems_root_missing:  exit=14 stage=RUN_UNCLASSIFIED_FAILURE written=True retained=10 GETs=10
```
- `repository_acquisition_paths` is validated by `LiveRepositoryEvidenceSource.__init__`, which
  runs only after the resolver's three GETs.
- `ems_repository_root` is first touched by `_applicability_records_for`, after all 10 GETs.

The authorization is consumed by the first run started, "whatever its outcome". In Phase 31, a
typo in either argument would therefore spend the one-run authorization on a condition knowable
offline. That is exactly WR-04's rationale. It fails loud, not open, so this is a Warning. The
Q8 network-free preflight was deferred to Phase 31, but `run_live_assessment` should not rely on
a caller's preflight for its own inputs.
**Fix:** Construct both providers before any GET, and compute applicability before any GET too.
Construction does no I/O, and the contract's `commit_sha` is already schema-pinned to 40-hex:
```python
# inside the WR-04 try, before require_resolved_live_target:
approved_profile = demo1a_profile_approval_gate.require_approved_profile(...)
contracted_sha = target_contract["repository"]["commit_sha"]
demo1b_live_repository_evidence_provider.LiveRepositoryEvidenceSource(
    fetch=retaining, commit_sha=contracted_sha, acquisition_paths=repository_acquisition_paths
)  # validation only
applicability_records = _applicability_records_for(
    approved_profile, ems_repository_root=ems_repository_root
)
resolved_target = demo1b_live_target_resolution.require_resolved_live_target(...)
```
Add a test for each input, asserting `fetch.urls == []` and that `retained_responses/` is absent.

### P30R3-WR-02: R2-WR-01 is PARTIAL, because the `input_problems` join escapes after every GET with no package

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1132-1142`
**Issue:** `problems = tuple(evaluated.get("input_problems") or ())` runs inside the late
catch-all. `"; ".join(problems)` at `:1135` runs outside it. A non-`str` member raises
`TypeError` after all 10 GETs:
```
input_problems_not_str: RAISED TypeError: GETs=10
```
This is the same planted-dependency fault class that R2-WR-01's own probes used, for example
`split_keyerror`. It is the outcome R2-WR-01 and the comment at `:1148-1152` say cannot happen:
"never a crash that consumes the run with no record". The real evaluator appends strings today,
so it fails loud rather than open. That makes this a Warning.
**Fix:** Build the statement inside the catch-all, or make it total:
```python
problem_text = "; ".join(str(problem) for problem in problems) if problems else "none reported"
```
Better still, put the whole `if run_failure / elif ... / else` classification block (`:1106-1146`)
under one `try` that routes to `_record_late_failure`. Add the probe as a case in
`test_an_evaluation_result_without_its_conditions_is_a_governed_stop_after_every_get`.

### P30R3-WR-03: Ruling 1's precedence over an earlier stage refusal is untested, and was not named in the ruled question (RC3 and RC4 survive)

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1175-1189`; `tests/test_demo1b_live_assessment_run.py:832-863`
**Issue:** The finish-clock return hard-codes exit 14. Probes:
```
target_refused_then_clock_raises: exit=14 stage=TARGET_REPOSITORY_SUBSTITUTED run=RUN_UNCLASSIFIED_FAILURE written=False
acq_refused_then_clock_raises:    exit=14 stage=EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE run=RUN_UNCLASSIFIED_FAILURE written=False
target_refused_clock_ok:          exit=6  ... written=True
```
So a raising finish clock turns a governed exit 6 or exit 13, whose package would have been
written, into exit 14 with no package.

The fixer disclosed this as a judgement call. The recorded ruling ("the live run returns exit 14
and writes no package") was asked about a raising clock, and its text does not name the case of
an earlier stage refusal. Under this project's rule that a ruling covers only what its question
named, that precedence needs its own ruling.

Neither reading is tested:
- **RC3** (`exit_code = stage_exit_code or EXIT_RUN_FAILED`, the opposite choice) survives all 30
  run tests.
- **RC4** (`stage_refusal` overwritten) survives too. The test never asserts `stage_refusal`.

**Fix:** Ask the developer whether an earlier stage's exit code governs when the finish clock
raises. Then pin the answer with a case that combines an acquisition refusal and a raising
finish clock, asserting `exit_code` and `stage_refusal`. Also add
`assert result["stage_refusal"] is None` to the clean-run case. Do not change the code before
the ruling.

### P30R3-WR-04: WR-01's `resolve_head_commit` catch has no test (W1c survives 58 tests)

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:966-971`
**Issue:** 30-REVIEW-FIX.md says "a `resolve_head_commit` failure is an immediate classified
refusal, before any fetch". No test exercises it. Removing the `try` survives the run,
evidence-acquisition and governance files. Nothing is consumed, because it runs before any GET,
but the fix's stated behaviour is not enforced.
**Fix:**
```python
def test_a_head_commit_failure_is_refused_before_any_fetch(tmp_path, monkeypatch):
    def _boom(**kwargs): raise RuntimeError("planted")
    monkeypatch.setattr(acquisition.demo1a_git_reader, "resolve_head_commit", _boom)
    fetch = double.RecordedFetch()
    result = acquisition.run_live_assessment(**_base_kwargs(tmp_path, fetch=fetch))
    assert result["exit_code"] == acquisition.EXIT_RUN_FAILED
    assert result["run_refusal"] == acquisition.RUN_UNCLASSIFIED_FAILURE
    assert fetch.urls == [] and result["package"] is None
```

### P30R3-WR-05: WR-07's gate works only on a host with a proxy configured (W7b and W7c survive; formerly R2-IN-01)

**File:** `tests/test_demo1b_github_transport.py:498-557`; `src/hayes_verify/demo1b_github_transport.py:308`
**Issue:** `_opener_proxy_handler_args` returns at the first `_OPENER` assignment that carries a
`ProxyHandler` argument. Both of these regressions therefore pass the AST half:
- appending `_OPENER = urllib.request.build_opener(_NoRedirectHandler)` (W7b);
- appending `_OPENER.add_handler(urllib.request.ProxyHandler())` (W7c).

The runtime half catches them only when a proxy is configured. On this host `getproxies()`
returns `{}`, and both mutants pass 24/24. With `https_proxy=http://proxy.invalid:3128` set,
both are KILLED. So the gate depends on the host. The regression it misses is exactly the token
exposure WR-07 fixed.
**Fix:** In the AST sweep, reject:
- any module-level `_OPENER` binding after the first;
- any `add_handler` call on `_OPENER`.

Add planted controls for both shapes, next to the three that exist. Keep the file free of
`urllib` imports (D30-07).

### P30R3-WR-06: CR-01's run-level refusal is tested for only 2 of the 10 chain codes (C4 survives 50 tests)

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1078`; `tests/test_demo1b_live_assessment_run.py:454-572`
**Issue:** Mutant C4 replaces the `state == REFUSED` test with membership in
`{EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE, EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE}`. It
survives. Under C4, a refusal on any of the other eight codes would carry on into collection over
`records == ()` and exit 0. That includes `EVIDENCE_RECORD_ID_NOT_UNIQUE`,
`EVIDENCE_RECORD_NOT_LIVE_MARKED` and `EVIDENCE_REPOSITORY_COMMIT_MISMATCH`.

The code is correct today, and with the current providers those codes are practically
unreachable. The reach is low, but the exit-13 rule is enforced only for the provider-unavailable
path.
**Fix:** Add one run-level case that forces a non-provider refusal. For example, monkeypatch the
platform provider's record builder to emit a `fixture:`-sourced record, then assert exit 13 with
`stage_refusal == EVIDENCE_RECORD_NOT_LIVE_MARKED`.

## Info

### P30R3-IN-01: A raising start clock escapes (re-probed; no GET is issued)

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:945`
**Issue:** `clock()` at start is unguarded. The probe gave `RAISED RuntimeError: GETs=0`. Nothing
is consumed, but this is asymmetric with the finish clock, which returns exit 14.
**Fix:** Wrap it in a `try` that returns `_immediate_refusal(exit_code=EXIT_RUN_FAILED,
run_refusal=RUN_UNCLASSIFIED_FAILURE, ...)`, and add a test for it.

### P30R3-IN-02: The carried "non-dict profile escapes" disclosure is stale

**File:** `.planning/phases/30-live-transport-proven-offline/30-VERIFICATION.md` (Pre-existing escapes row)
**Issue:** At HEAD, a non-dict profile gives exit 7 `PROFILE_APPROVAL_ABSENT`, 0 GETs, and
**no** package. Assembly raises twice, and the retry path returns `written=False`. It no longer
escapes. It also writes no package, whereas every other profile refusal writes one.
**Fix:** Update the disclosure when the verification is next revised. Optionally, make
`_authority_binding_of` total over a non-dict profile, so this refusal also writes its package.

### P30R3-IN-03: The docstring contradicts the finish-clock and malformed-instant precedence

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:941-943`
**Issue:** "the stage's own exit code and code always govern when both occur". A raising finish
clock (exit 14) and a malformed finish instant (exit 10) both override an earlier stage code.
**Fix:** Reword this once P30R3-WR-03's precedence is ruled.

---

_Reviewed: 2026-09-29T19:54:39Z_
_Reviewer: Claude (gsd-code-reviewer), round 3, confirmation review_
_Depth: deep_
