# 14-DEBT-TRIAGE.md — v1.0's 19-item `tech_debt` census, re-derived against the live tree

**Written:** 2026-09-08, by plan `14-01` (DEBT-01), Task 1.

**What this is.** `v1.0-MILESTONE-AUDIT.md`'s `tech_debt:` frontmatter block carries 19 items across
two groups (16 `milestone-wide`, 3 `06-d8-gate-closure`), dated 2026-08-31/09-01. This document
re-measures every one of the 19 against the live tree as of 2026-09-08 and classifies each with
stated evidence. **It supersedes that block; it does not edit it.** `v1.0-MILESTONE-AUDIT.md` is a
shipped record whose `tech_debt:` prose is deliberately un-retro-edited (its own frontmatter says
so), and `git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md` exits `0` for the whole
of this plan. The precedent for superseding rather than correcting is
`.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` § "W6 re-derived (LINT-03/D12-17)",
which did exactly this for W6 alone; this document does it for all 19.

Stable row IDs `V1-01`..`V1-19` are assigned below in the audit's own YAML order (16 milestone-wide
items, then the 3 `06-d8-gate-closure` items) so the census can be counted programmatically without
matching heterogeneous item names.

---

## 1. Row-ID map (fixed, so a later reader can check nothing was dropped or reordered)

V1-01 Boundary 5 · V1-02 W1 · V1-03 W2 · V1-04 W3 · V1-05 W4 · V1-06 W5 · V1-07 W6 · V1-08 W7 ·
V1-09 N1 · V1-10 N2 · V1-11 N3 · V1-12 N4 · V1-13 WR-04/WR-03 prose · V1-14 two stale planning
artifacts · V1-15 Phase 2 fsmonitor flake · V1-16 Phase 3 T-3-37 · V1-17 T-4-66 six-row class ·
V1-18 T-6-84 · V1-19 T-6-10.

---

## 2. The vocabulary, and the label that had to be added

**Decision D14-01 (planner decision, not a developer ruling).** ROADMAP.md's own Phase 14 Success
Criterion 1 requires each item be classified `already-closed-incidentally`,
`still-true-and-actionable`, or `still-true-and-correctly-accepted`. This document uses those three
labels and adds a **fourth**: `already-closed-deliberately`.

| ROADMAP label (SC1) | Evidence cell must contain |
|---|---|
| `already-closed-incidentally` | the phase or commit that closed it, plus the named check that keeps it closed |
| `already-closed-deliberately` *(fourth label, added below)* | the phase or commit that named it as its own target, plus the named check |
| `still-true-and-actionable` | the live measurement, with command and file:line, proving it is still open |
| `still-true-and-correctly-accepted` | the written rationale for taking the risk |

**Why the fourth label exists, rather than forcing every closure into "incidentally."**
`already-closed-incidentally` means, by its own word, "a phase working on something else happened to
fix it." That is not what happened to any of the nine already-closed items below. W6 (V1-07) was
named by identifier as Phase 12's own LINT-03 target. W5 (V1-06), N1 (V1-09), N2 (V1-10), the two
stale artifacts (V1-14), the T-4-66 six-row class (V1-17), T-6-84 (V1-18) and T-6-10 (V1-19) were all
closed by Lanes A–E, which were v1.0 remediation work aimed at these very items. V1-13 (the
WR-04/WR-03 prose) was closed by a developer ruling on that item specifically. **All nine
already-closed items are deliberate closures; `already-closed-incidentally` ends this document with
zero members.** Recording nine deliberate closures under a label that says "incidentally" would be a
false statement of how they closed.

This document therefore uses four labels, keeps `already-closed-incidentally` in the table above
(empty is a finding, not an omission — see § 4's table, no row takes it), and discloses the addition
here rather than silently picking one: SC1's vocabulary was written 2026-09-03, before Phase 12
closed W6 on 2026-09-06, and assumed closures would be side-effects of unrelated work. They were not.
This over-satisfies SC1 rather than under-satisfying it — every item below still receives one of
SC1's three labels or a strictly more precise one, and the addition is disclosed, not hidden.

---

## 3. The corrected count

**19 total. 9 already closed. 10 live.** Cited from `14-RESEARCH.md` § Central Finding, which
independently re-verified the live count in the tree this session rather than re-tracing its own
narrative reconstruction of how the day-of-2026-09-01 documents arrived at their own stated figures
(that research explicitly warns its narrative arithmetic is less precise than the live enumeration it
is cross-checked against — this document cites the conclusion, not the narrative).

Arithmetic, shown once:

```
19 total
 − 7  (Lanes A–E, 2026-09-01: V1-06 W5, V1-09 N1, V1-10 N2, V1-14 stale artifacts,
                V1-17 T-4-66 class, V1-18 T-6-84, V1-19 T-6-10)
 − 1  (V1-13 WR-04/WR-03 prose — developer ruling, 2026-09-01, commit 3d5dcc701f)
 − 1  (V1-07 W6 — Phase 12, requirement LINT-03, 2026-09-06)
 ────
 = 10 live
```

`.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` currently say **11** remaining — stale by
exactly one, because W6 (V1-07) was still open when those two documents were authored 2026-09-03 and
was not closed until three days later. Task 2 of this plan corrects both documents in place, with an
inline disclosure citing this document as evidence.

---

## 4. The 19-row table

Vocabulary per § 2. For the ten live rows, every command below was **re-run in this task's own
session** (2026-09-08); none is quoted from `14-RESEARCH.md` without independent re-confirmation.

| ID | Item | Classification | Evidence |
|---|---|---|---|
| V1-01 | Boundary 5 | still-true-and-actionable — disposition routed to plan 14-02's checkpoint; not ruled here | `pyproject.toml:28` reads `addopts = "--basetemp=.pytest-temp"`, no `-p` flag anywhere, confirmed by direct read this session. A repo-wide `conftest.py` search (`find . -iname conftest.py`) returns no matches, re-run this session. TEST-01's offline guarantee rests solely on the four import-closure gates; the netblock plugin (`tests/aa4_suite_netblock.py`) is never installed under the baseline command. |
| V1-02 | W1 | still-true-and-actionable | `grep -n "_call_record_validator(" src/hayes_verify/aa4_run_orchestration.py` returns exactly two lines this session: `:582` (the `def`) and `:1182` (the sole call site, inside `seal_blocked_run`). Many distinct early-return arms (malformed-envelope, gate-1/2/3-unmet, clock-seam-failure, etc.) precede that one call site; Phase 4 has no second validation surface. |
| V1-03 | W2 | still-true-and-actionable | `grep -rl --include="*.py" "CHECK_NAMES" src/hayes_verify/` returns exactly three files this session — `aa4_live_runtime.py`, `aa4_real_evidence.py`, `aa4_run_orchestration.py` — and `aa4_github_app_launcher.py` (Phase 1) is absent from that list. The reverse direction (every enum value emitted by some module) is derived nowhere, confirmed by the same absence. |
| V1-04 | W3 | still-true-and-actionable | `src/hayes_verify/aa4_run_orchestration.py:720` still reads `return _UnderlyingOutcome(source_module, "FAIL", codes[0], codes, {"codes": list(codes)})`, re-read this session (the audit's own citation of `:703` has since shifted to `:720` from intervening, unrelated edits — the code itself is unchanged in substance). No Phase 4 test drives `classify_upstream_envelope` with reversed tier-two evidence codes; the guarantee lives entirely on Phase 3's declared precedence ordering. |
| V1-05 | W4 | still-true-and-actionable | `grep -n "EVIDENCE_ACQUISITION_NOT_ATTEMPTED" src/hayes_verify/aa4_run_orchestration.py` returns line `:387`, inside `UPSTREAM_TIER_TWO_REASON_CODES`, unchanged and re-confirmed this session. Placement is correct only because V1-04/W3's ordering guarantee holds — the two interlock. |
| V1-06 | W5 | already-closed-deliberately | DISCHARGED 2026-09-01 by Lane B (`8b4b68389d`, merged `5f398c8677`). `aa4_run_orchestration.py`'s tier-split comment (`:321-324`, re-read this session) now states the D4-06 property it can actually defend — "this module reads no reason-code value from any of them" — rather than the audit's quoted false "never imports those three modules" claim. Named enforcing check: `test_the_sanctioned_import_set_arm_catches_an_unlisted_first_party_import` (`tests/test_aa4_run_orchestration_purity.py:376`, confirmed present this session), which proves the equality arm of `test_orchestration_does_not_import_its_providers` actually fires against an unlisted first-party import (`aa4_git_object_provider`), rather than only the blacklist arm. |
| V1-07 | W6 | already-closed-deliberately | Closed by Phase 12 under its own named requirement LINT-03/D12-17, 2026-09-06 (`12-LINT-MEASUREMENT.md` § "W6 re-derived (LINT-03/D12-17)"). Re-confirmed live, this session (not quoted from `14-RESEARCH.md`): `./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py -q -k "w6s_ungated_population" --basetemp=.pytest-temp` → `1 passed, 7 deselected in 0.58s`. Named enforcing check: `test_the_tracked_surface_covers_w6s_ungated_population` (`tests/test_lint_line_length_regression.py:864`). `v1.0-MILESTONE-AUDIT.md`'s own W6 entry is unedited (D14-02) — this row is classified `already-closed-deliberately`, not `-incidentally` (§ 2): LINT-03 named W6 by identifier as its own target. |
| V1-08 | W7 | still-true-and-actionable | `ls src/hayes_verify/aa4_*.py` returns exactly 8 files this session: `aa4_evidence_contract.py`, `aa4_fixture_evidence_provider.py`, `aa4_git_object_provider.py`, `aa4_github_app_launcher.py`, `aa4_live_runtime.py`, `aa4_real_evidence.py`, `aa4_run_orchestration.py`, `aa4_run_record_sink.py` — unchanged from the audit. `REVIEWED_MODULES` (`tests/d8_closure_structural_map.py:85-106`, re-read this session) is still a hand-written 5-tuple naming 5 of the 8. `MODULE_ENTRY_POINTS` (confirmed this session at `tests/aa4_suite_coverage_analyser.py:150`) is keyed by 4 of the 8. Neither carries a totality assertion against the live population; a ninth module arriving unreviewed fails no gate. *(Path correction, in the `13-REVIEW-DISPOSITIONS.md:63`/WR-05 shape: `14-RESEARCH.md`'s Architectural Responsibility Map row for W7 cites `src/hayes_verify/aa4_suite_coverage_analyser.py` for `MODULE_ENTRY_POINTS`. That file does not exist — confirmed this session, `ls src/hayes_verify/aa4_suite_coverage_analyser.py` reports "No such file or directory." The constant actually lives at `tests/aa4_suite_coverage_analyser.py:150`, confirmed present there this session and consistent with `14-PATTERNS.md`'s own citation. Found while verifying this row's evidence directly rather than trusting RESEARCH's citation. The W7 finding itself — two hand-maintained sets, no totality assertion — is unaffected; only the file's location was wrong.)* |
| V1-09 | N1 | already-closed-deliberately | DISCHARGED 2026-09-01 by Lane A (`e688f9a006`, merged `5ec76de811`). Named enforcing check: `test_structural_map_matches_the_golden_byte_for_byte` (`tests/test_aa4_suite_structural_map.py:94`, confirmed this session it reads `GOLDEN_PATH.read_bytes().decode("utf-8")` at `:116`) with its mandatory negative control `test_a_crlf_golden_is_caught_rather_than_hidden_by_the_reader` (`:120-153`), both confirmed present this session. `.gitattributes` pins the path `-text` so the checkout matches the LF blob on every platform. |
| V1-10 | N2 | already-closed-deliberately | DISCHARGED 2026-09-01 by Lane A (`e688f9a006`, merged `5ec76de811`). Named enforcing check: `test_no_reserved_fixture_prefix_leaked_into_the_golden_record` (`tests/test_aa4_run_orchestration.py:661`) via `_golden_contract_violations` (`:646`, reads bytes and decodes), with mandatory negative control `test_the_golden_contract_predicate_catches_each_synthetic_offender` (`:669-696`), both confirmed present this session. |
| V1-11 | N3 | still-true-and-actionable | `tests/test_aa4_run_orchestration.py:932-954` (`test_upstream_tier_sets_classify_every_code_each_module_declares`), re-read in full this session — computes `uncovered = declared - combined` (`:950`) and asserts it empty; no reverse-direction (`combined - declared`) assertion exists anywhere in the file, confirmed by a full read, not merely a grep for the forward leg. |
| V1-12 | N4 | still-true-and-actionable — disposition routed to plan 14-02's checkpoint; not ruled here | `grep -rn --include="*.py" "validate_evidence_record" .` returns exactly one hit this session: `src/hayes_verify/aa4_evidence_contract.py:162`, its own `def`. Zero call sites anywhere in `src/` or `tests/`. Orphaned by design per its own docstring; untested, it would go silent if an edit dropped `registry=`. |
| V1-13 | WR-04/WR-03 prose | already-closed-deliberately | DISCHARGED 2026-09-01 by **developer ruling** (`3d5dcc701f`) — the second of the three dispositions the audit named: "annotate as superseded only." This is a developer ruling, not a planner decision, labelled as such per CLAUDE.md § Human checkpoints. The false prose in `docs/aa4-d8-corrected-readiness-declaration.md` stands byte-identical to its shipped form; each passage carries a dated "Superseded 2026-09-01" note. Named enforcing check: `test_the_readiness_record_transcribes_every_pinned_disposition` (`tests/test_d8_closure_records.py:269`, confirmed present this session) for WR-04's four transcription ratios; WR-03's bullets 1-3 citation is gated the same way, bullets 4-6 declared `accept` rather than gated. Residual, stated by the audit itself: a reader who stops at the shipped paragraph without reading the adjacent note still reads a false sentence. |
| V1-14 | two stale planning artifacts | already-closed-deliberately | DISCHARGED 2026-09-01 by Lane E under Option 1 (quick task 260901-ejo): Critical Anti-Patterns content migrated into `CLAUDE.md` (`1d37a42441`), nine citations repaired to cite `CLAUDE.md` by content rather than by line (`de0121708a`), both carriers retired (`f93b11cec3`). Enforcing check: reproducible absence, confirmed this session — `ls .planning/HANDOFF.json` and `ls ".planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md"` both report "No such file or directory," a command any reader can re-run. No automated test pins this absence; the check named here is that command itself. |
| V1-15 | Phase 2 fsmonitor flake | still-true-and-actionable — disposition routed to plan 14-02's checkpoint; not ruled here | `tests/test_aa4_git_object_provider.py:321` (`test_injected_fsmonitor_config_cannot_execute_a_program`), read in full this session; its docstring and `pytest.skip("core.fsmonitor does not execute a program here; gate unprovable")` arm (`:341-342`) are unchanged in substance from the audit's description. Flakiness itself was not re-triggered this session — confirming it would require multiple full-suite runs under load, outside this plan's budget (`14-RESEARCH.md` Open Question 2). |
| V1-16 | Phase 3 T-3-37 | still-true-and-actionable | `grep -rn "detail.\]\[.by_code" tests/` returns no matches this session. `_merge_detail`'s `setdefault`-on-`setdefault` replaceability with a naive last-write-wins would leave the full suite green — nothing in `tests/` reads `envelope['detail']['by_code']`. |
| V1-17 | T-4-66 six-row class | already-closed-deliberately | Covers the audit's T-6-20, T-6-32, T-6-44, T-6-58, T-6-70. DISCHARGED 2026-09-01 by Lane D (`df191bf889`; register `1659dd11f7`). Named enforcing check: `test_no_phase_six_plan_invokes_a_bare_python` (`tests/test_d8_closure_interpreter_binding.py:152`, confirmed present this session), which reads all seven `06-*-PLAN.md` documents and reports every interpreter-as-a-command occurrence whose prefix does not bind to `.venv/Scripts/`; non-vacuity pinned by `test_every_plan_contributes_at_least_one_bound_invocation` (`:169`). |
| V1-18 | T-6-84 | already-closed-deliberately | DISCHARGED 2026-09-01 by Lane C (`565415233d`; register `e2c6d5693b`, merged `25d92e4717`). Named enforcing check: `test_every_test_citation_in_the_records_resolves_to_a_defined_function` (`tests/test_d8_closure_records.py:526`, confirmed present this session), whose `CITATION_SOURCES`/`BARE_REFERENCE_SOURCES` now include `06-07-SUMMARY.md` (`SUMMARY_RECORD`, `:52`, confirmed present this session), held by per-source floors of 6 citations / 5 bare references. |
| V1-19 | T-6-10 | already-closed-deliberately | DISCHARGED 2026-09-01 by Lane D (`1659dd11f7`). `06-01-PLAN.md:462` (confirmed unchanged this session) now reads the admitted literal `accept`, the old scoping moved into the rationale, and the false temporal claim corrected to match ancestry (the artifact `a316230f3d` precedes its guard `b169a27ca8` by two commits). This is a **corrected record**, not an enforcing test — the same shape `13-REVIEW-DISPOSITIONS.md` calls `corrected` — `06-SECURITY.md` § Caveats C-2/C-3 are retained unedited. |

**No row above takes `still-true-and-correctly-accepted`.** V1-01, V1-12 and V1-15 are dispositions
the developer must make, routed to plan `14-02`'s blocking checkpoint. Per CLAUDE.md § Human
checkpoints, an agent may prepare a recommendation; it may not rule — so none of the three is written
as `accept` here, and no `accept` disposition appears anywhere in this document.

**Self-count, run against this table:**

```
./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md').read_text(encoding='utf-8'); rows=re.findall(r'^\| (V1-(?:0[1-9]|1[0-9])) \|', t, re.M); print(len(rows), len(set(rows)))"
```

prints `19 19`. By classification: 9 rows read `already-closed-deliberately` (V1-06, V1-07, V1-09,
V1-10, V1-13, V1-14, V1-17, V1-18, V1-19); 10 rows read `still-true-and-actionable` (V1-01, V1-02,
V1-03, V1-04, V1-05, V1-08, V1-11, V1-12, V1-15, V1-16); 0 rows read
`still-true-and-correctly-accepted`; 0 rows read `already-closed-incidentally`.

---

## 5. Named non-actions

Four things this wave deliberately did not do, so a later reader does not mistake silence for
completion:

1. **`v1.0-MILESTONE-AUDIT.md` was not edited.** `git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md` exits `0` after this task, verified in this plan's automated verify.
2. **`.planning/phases/13.1-anchor-durability/` was not touched.** It is a differently-named piece of
   work (Ruby/C++ anchor-durability tagging, developer-authorised 2026-09-07) that briefly collided
   with this phase's directory name before being renamed. Its D7-02 supersession, ANCH-01, and its
   two evidence tags are not this phase's surface and are not referenced by any row above.
3. **No checkpoint was performed by this plan.** V1-01 (Boundary 5), V1-12 (N4) and V1-15 (the
   fsmonitor flake) carry no ruling — plan `14-02`'s blocking developer checkpoint is where that
   ruling belongs, and none of the three rows above states or implies one occurred.
4. **`.planning/ROADMAP.md`'s Phase 14 top-checklist checkbox is not ticked.** Phase completion is
   verification's business, not this plan's. This task also makes no edit to either `ROADMAP.md` or
   `REQUIREMENTS.md` — that is Task 2's own, separately-verified work.

---

*Phase: 14-v1-0-debt-triage*
*Plan: 14-01, Task 1*
