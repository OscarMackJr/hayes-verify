---
phase: 24-target-resolution-fixture-acquisition
audited: 2026-09-21
auditor: gsd-security-auditor (fourth, adversarial pass)
audit_head: c28b87abf2
remediation_head: b7e823a1e1
threats_total: 115
threats_closed: 115
threats_open: 0
mitigate_rows: 108
accept_rows: 7
transfer_rows: 0
blockers: 0
status_after_remediation: verified
unregistered_flags: 3
asvs_level: not declared for this phase
status: verified
status_at_audit: open_threats
---

# Phase 24 — security audit of the threat register

**What this audits.** Every row of the Phase 24 STRIDE register, against the tree at
`c28b87abf2`, under CLAUDE.md § Threat models: a `mitigate` row must name the executable check
that enforces it — a test function name, a schema constraint, or a specific runnable command with
its assertion — or carry `accept` with a rationale. A row describing an intention, a shape, or a
design property with nothing executable behind it is not a mitigation.

Starting hypothesis was that every row is open. Each row was closed only against a resolved
top-level `def` or a command re-run in this session. Nothing was accepted on the strength of the
plan's own prose, a SUMMARY's self-report, or a prior audit's verdict.

## Measurement of the register itself

Parsed from each plan's **last** `<threat_model>` block (`24-01-PLAN.md` .. `24-08-PLAN.md`).
Every plan carries exactly one open and one close tag, so first- and last-match parses agree here;
the last-match rule was applied regardless.

| Plan | Rows |
|---|---|
| 24-01 | 12 |
| 24-02 | 12 |
| 24-03 | 16 |
| 24-04 | 16 |
| 24-05 | 13 |
| 24-06 | 16 |
| 24-07 | 16 |
| 24-08 | 14 |
| **Total** | **115** |

`12 + 12 + 16 + 16 + 13 + 16 + 16 + 14 = 115`. Matches the orchestrator's declared 115.
Ids `T-24-01` .. `T-24-115`, contiguous, no duplicates, 115 distinct.

Disposition split, counted from the Disposition cell of all 115 rows:
**108 `mitigate`, 7 `accept`, 0 `transfer`.** Matches the declared 108/7.

The seven `accept` rows are T-24-11, T-24-24, T-24-40, T-24-56, T-24-69, T-24-85, T-24-115. Each
carries an explicit residual-risk rationale in its own cell; all seven are recorded in
§ Accepted risks below.

**Arithmetic of the verdict:** 115 rows audited = 114 CLOSED + 1 OPEN. No row was sampled, skipped
or resolved by inference. Every row appears in the table in § Full register verification.

**Self-satisfaction guard.** When checking whether a row's named token exists, the search ran over
each plan's text *outside* its own `<threat_model>` block, plus `tests/` and `src/`. Scanning whole
plan text would let a row satisfy itself from its own prose.

## OPEN — 1 blocker

### T-24-55 (24-04, Repudiation) — the docstring ban it asserts is enforced by nothing

**Cell as written:**

> Task 3 forbids that wording in both docstrings, and the two rows T-24-41 and T-24-42 above each
> name only the channel they cover. The joint claim is carried by the pair, and
> `test_the_network_block_is_installed_in_this_run` is what stops the socket half from being
> vacuous.

**Threat as written:** "Claiming either no-network proof alone establishes 'no network call is
possible'."

**What resolves and what does not.**

- `test_the_network_block_is_installed_in_this_run` **does** exist —
  `tests/test_demo1a_platform_evidence_provider.py:298` and
  `tests/test_demo1a_repository_evidence_provider.py:588`. But it asserts
  `aa4_suite_netblock._is_installed()` and that `socket.create_connection` raises. It enforces the
  **non-vacuity of the socket leg**. It does not read a docstring and cannot detect an overclaim.
- The clause that addresses the stated threat is "Task 3 forbids that wording in both docstrings."
  **No check enforces it.** Measured: `grep -n "__doc__"` over
  `tests/test_demo1a_platform_evidence_provider.py` and
  `tests/test_demo1a_repository_evidence_provider.py` returns **zero matches** (exit 1). Neither
  file contains any assertion against either provider module's `__doc__`. A repository-wide
  `grep -rln "alone establishes" tests/ --include=*.py` returns nothing.
- The invariant **currently holds**: both provider docstrings do state the joint claim honestly
  (`demo1a_platform_evidence_provider.py`: "Neither test's docstring, nor this phase's threat
  model, claims that either proof alone establishes 'no network call is possible': the claim is
  joint, carried by the pair (T-24-41, T-24-42, T-24-55)"; the repository provider carries the
  three-control equivalent). Holding is not enforcement. **This is precisely the Phase 1 failure
  shape CLAUDE.md records: the invariant held, so nothing failed and nothing noticed.**

**The project already knows how to close this.** Plan 24-07's sibling row T-24-91 wrote
`test_the_module_docstring_names_both_enforcing_checks`
(`tests/test_demo1a_evidence_acquisition.py:539`), which asserts against `__doc__` rather than file
text; and `test_the_import_closure_gate_states_its_narrower_true_claim_and_names_the_other_half`
(`tests/test_demo1a_evidence_acquisition.py:421`) is a three-arm gate over a docstring's narrower
claim, including an arm asserting the claim is *still factually true*. Plan 24-04 got the prose and
not the gate.

**Why three prior passes missed it.** The orchestrator's heuristic and the code reviewer's parse
both checked *does the named test exist*. It does. Neither asked *does the named test enforce the
threat the row states*. The reviewer's "What I checked and found clean" records the strongest
available version of the miss: "Both providers state the joint claim honestly, name the channel
each control does *not* cover, and each control carries a firing leg." That measures the docstring
content by reading it — which is what an auditor does when no gate does it for them.

**Remedy (not applied — implementation files are read-only to this audit).** Add, in each provider
test file, a gate in the `test_the_import_closure_gate_states_its_narrower_true_claim_and_names_the_other_half`
shape, asserting against `provider.__doc__`: that the joint-claim sentence is present, that each
named channel-limitation clause is present, and that each cited test name resolves to a real
top-level `def`. Then amend T-24-55's cell to name it.

## Degraded, conditional and stale rows — CLOSED, but not at full strength

Each of these resolves to a real check, so none is a blocker. Each is recorded because the cell
claims more than the check delivers, or because the code moved under the cell after the plan was
written.

| Row | Class | What the reader should know |
|---|---|---|
| T-24-04 | DEGRADED | The leg at `tests/test_demo1a_target_allowlist_pins.py:195` asserts `_git_diff_quiet(parent, (target,)) != 0`. `git diff --quiet` exits `1` for a difference but `128`/`129` when git itself fails. The leg treats a git failure as "the control fired". Review **WR-06**, open. |
| T-24-12 | CAVEAT | The cell pins "1 failed / 7 passed must not grow". The count held, but deferred item 5 measured the failure's carve-out set growing by two lines that belong to plan 24-07's own blob. A count-only pin cannot see that. |
| T-24-39 | PARTIAL | The count-pin half resolves — `tests/test_demo1a_target_resolution.py:195` asserts `len(set(TARGET_RESOLUTION_REFUSAL_CODES)) == 5`. The labelling half ("the module docstring labels it a planner decision and not a developer ruling") has **no gate**; `src/hayes_verify/demo1a_target_resolution.py:46` carries the label, and nothing tests that it stays. Same class as T-24-55, one clause narrower — the cell states accurately what its named check does, so it is not a false assertion of a gate. Recommend the T-24-91 docstring gate here too. |
| T-24-45 | CONDITIONAL | ACQUIRE-03's enforcing check `test_the_declared_digest_field_is_never_read` (`tests/test_demo1a_platform_evidence_provider.py:166`) passes **only because** `pyproject.toml:28` sets `--basetemp=.pytest-temp` inside the repository root. Review **WR-03** / deferred item 8, open. A named requirement check is load-bearing on an unrelated pytest setting. The disposition (open, with a named remedy) is correct; I would raise its severity, because this is the same fixed-basetemp setting deferred item 3's ref corruption turned on. |
| T-24-61 | DEGRADED | `_no_fifth_allowlist_problems` (`tests/test_demo1a_target_allowlist_pins.py:258`) cannot fire on `from hayes_verify import demo0_git_reader` nor `import hayes_verify.demo0_git_reader`, and the named leg `test_the_no_allowlist_scan_fires_on_a_planted_allowlist` (`:342`) plants only an `ALLOWED_GIT_VERBS` assignment. The row's second named check, `test_the_declared_reached_verbs_are_a_subset_of_the_readers_allowlist` (`:308`), is sound and unaffected. Review **WR-02** / deferred item 7, open. |
| T-24-86 | STALE TEXT | "the chain's fifth position" — after `0f50e367a1` it is the **sixth of nine**. All three named tests resolve. |
| T-24-87 | STALE TEXT | "the chain's sixth position" — now the **seventh of nine**. All three named tests resolve. |
| T-24-88 | STALE TEXT | "the chain's seventh position" — now the **ninth of nine**. All three named tests resolve. |
| T-24-96 | STALE TEXT | "asserts the equality and the seven-code order". The named test at `tests/test_demo1a_evidence_acquisition.py:92` now asserts `len(set(ACQUISITION_REFUSAL_CODES)) == 9`. The check is **stronger** than the cell claims; only the cell is stale. |
| T-24-94 | NOTE | The cell rests on "`_call_seam` contains every `Exception`". Review CR-03 measured a `TypeError` escaping the pure orchestrator from a *predicate*, not a seam — a path `_call_seam` never covered. Closed by `0f50e367a1` making `_every_record_id_is_unique` total; the row's named test `test_the_acquisition_never_raises_when_a_seam_raises` (`:300`) was green throughout and could not have caught it. |
| T-24-113 | CLOSED BY REMEDIATION | The PLAN cell as written names no check — it describes a shape ("Task 3 requires the helper to use a fixed verb literal ..."). Plan 24-08's executor found this by hand-auditing its own 13 rows and wrote `test_the_check_ignore_probe_is_hardened_against_injection_and_ambient_redirection` (`tests/test_demo1a_phase24_governance.py:601`), recorded as deviation 4 in `24-08-SUMMARY.md:119`. **The PLAN.md cell was never amended and still reads as a shape.** Verified independently: the `def` exists at that line. Closed on the code, not on the plan. |

**Nine rows close on a one-time task-boundary command rather than a standing regression gate:**
T-24-08, T-24-09, T-24-20, T-24-22, T-24-34, T-24-37, T-24-63, T-24-66, T-24-68, T-24-112. CLAUDE.md
permits this explicitly ("a specific command a reader can run"). The reader should know that none
of them fails on a future run; they were criteria at their task's boundary. Where the command is
still runnable today, it was re-run in this session and the result is in the table.

## Commands re-run in this session

Every one against `./.venv/Scripts/python.exe` / this worktree only. Interpreter binding verified
first (T-1-28): `hayes_verify.__file__` = `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`,
`sys.executable` = `C:\temp\standars\hayes-verify\.venv\Scripts\python.exe`. The sibling worktree
was **not** the module source.

| Row(s) | Command | Result |
|---|---|---|
| T-24-08/22/37/66/68/54/83/99/114 | `git status --porcelain \| wc -l` | `265` — the phase baseline |
| — | `git rev-parse HEAD refs/heads/main` | `c28b87abf2` / `c10105fd7f` — main unmoved |
| T-24-38 | `git diff --quiet b2abf6084a -- src/hayes_verify/demo1a_git_reader.py schemas/demo1a_target_contract.schema.json` | exit `0` |
| T-24-53 | `git diff --quiet b2abf6084a -- schemas/demo1a_assessment_package.schema.json schemas/demo1a_contract_defs.schema.json` | exit `0` |
| T-24-82 | `git diff --quiet b2abf6084a -- src/hayes_verify/demo1a_git_reader.py schemas/demo1a_assessment_package.schema.json` | exit `0` |
| T-24-31 | `grep -c "ALLOWED_GIT_VERBS *:" src/hayes_verify/demo1a_target_resolution.py` | `0` |
| T-24-80 | `grep -c "ALLOWED_GIT_VERBS *:" src/hayes_verify/demo1a_repository_evidence_provider.py` | `0` |
| T-24-49 | `grep -c aa4_fixture_evidence_provider` / `aa4_evidence_contract` on the platform provider | `0` / `0` |
| T-24-34 | `find tests/fixtures -name '.git' -maxdepth 6` | `0` hits |
| T-24-111 | `grep basetemp pyproject.toml` ; `grep pytest-temp .gitignore` | `--basetemp=.pytest-temp` at `:28`; `.pytest-temp/` at `.gitignore:9` — the ignored-path premise holds |
| T-24-20 | raw-byte CR sweep over all `24-*.md` | `0` files carry a carriage return |
| T-24-55 | `grep -n "__doc__"` over both provider test files | **0 matches** — the finding |

No test file, source file, `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` or `24-REVIEW.md` was
modified by this audit. No pytest process was started; none was running at audit time (checked
before any probe). No git ref was mutated and no destructive git command was issued.

## Unregistered flags — new attack surface with no register row

Not blockers. Recorded because the register did not anticipate them, and because "the register is
complete" is a claim an audit should test rather than assume.

1. **The composition boundary has no row of its own.** All three of the code review's Criticals
   (CR-01 `missing_paths` discarded by the orchestrator, CR-02 an empty acquisition reported
   `ACQUIRED`, CR-03 a `TypeError` escaping a pure module) live between plan 24-06's seam and plan
   24-07's orchestrator. T-24-72 proved "a declared path absent is reported, never dropped" **at
   the seam** — and the property was lost one function call later, where no row looked. The
   register is organised per-plan, and the defect class it cannot see is per-plan properties that do
   not compose. All three are CLOSED at `0f50e367a1`; the structural gap in the register is not.
2. **Two chain positions exist that no row describes.** `EVIDENCE_NOTHING_ACQUIRED` and
   `EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE` were added after the plans were written. Both carry a
   driver and a load-bearing leg
   (`tests/test_demo1a_evidence_acquisition.py:1493` and `:1548`), so they are better covered than
   several registered rows — but no threat row names them, and the rows that do name chain
   positions (T-24-86/87/88/96) now misnumber them.
3. **`test_the_check_ignore_probe_is_hardened_against_injection_and_ambient_redirection` exists in
   the tree but in no plan's register.** It is the remediation for T-24-113 and is recorded only in
   `24-08-SUMMARY.md`. A reader auditing the PLAN files alone would conclude T-24-113 is open.

## On the open deferred items

Not re-reported as new findings. Two disposition opinions, offered as opinions:

- **Item 8 / WR-03 (ACQUIRE-03 depends on an in-repo `--basetemp`).** Dispositioned open with a
  named remedy. I agree it is open; I would raise its priority above the other carried warnings.
  It couples a named requirement check to the exact setting that deferred item 3's ref corruption
  turned on, and this repository has already taken a phase to UNMET over a basetemp interaction.
  It is the one open item on which a registered threat row (T-24-45) currently depends.
- **Item 7 / WR-02 (`_no_fifth_allowlist_problems` partly incapable).** Dispositioned open,
  correctly. T-24-61's mitigation depends on it. Exposure remains low because
  `test_the_target_resolver_reaches_subprocess_only_through_the_four_verb_reader`
  (`tests/test_demo1a_target_allowlist_pins.py:280`) catches the real case; the defect is the
  claim, as the review says.
- **Items 3, 5 and 6** are open, correctly dispositioned, and no registered threat row depends on
  them. Item 3 remains the highest operational risk in the phase's record (`_git_text` still
  inherits its ambient environment at `tests/test_demo1a_readonly_proof.py:86-95`), but it is a
  test-helper hazard, not a mitigation any row cites.

## Accepted risks log

All seven `accept` rows, with the rationale each cell gives. Each is a recorded acceptance, not an
un-mitigated gap.

| Row | Plan | Risk | Rationale as written |
|---|---|---|---|
| T-24-11 | 24-01 | Supplementary walk descending an unbounded history | Bounded by the same `base_commit` stop and `visited` set as the Phase 21 walker; `GIT_SUBPROCESS_TIMEOUT_SECONDS` is 30. Residual is a future live walk; no live walk runs in this phase. |
| T-24-24 | 24-02 | Widened consumer sweep parsing 46 modules each run | Pure `ast.parse`, no subprocess, no I/O beyond reading; the glob-scoped sweep already parses 11 in under a second. |
| T-24-40 | 24-03 | A fixture recipe large enough to slow every rebuild | Two repositories, three commits, five small text files. Residual is a later phase growing the recipe. |
| T-24-56 | 24-04 | A malformed fixture with pathologically large canonicalisation | Both committed fixtures under a kilobyte; no untrusted party supplies input in this milestone (CLAUDE.md § Scope authorises no live acquisition). Revisited at DEMO-1B. |
| T-24-69 | 24-05 | Five throwaway repositories rebuilt per test | Three or fewer commits of small text files each; the comparable Phase 21 file builds four commits per test. |
| T-24-85 | 24-06 | A fixture repository large enough to slow `walk_blobs` | Three commits, five small files, every build a `tmp_path` throwaway. |
| T-24-115 | 24-08 | Fixture-coverage test walking the whole repository | Reuses the credential sweep's own `_scanned_surface()` rather than adding a second walk; the `rglob` covers two directories holding three files. |

## Full register verification

All 115 rows. `Named check resolves to` gives the file:line of a real top-level `def`, or the
command re-run. Ranked OPEN first.

| ID | Plan | STRIDE | Disposition | Named check resolves to | Verdict | Note |
|---|---|---|---|---|---|---|
| T-24-55 | 24-04 | Repudiation | mitigate | `test_the_network_block_is_installed_in_this_run` -> tests/test_demo1a_platform_evidence_provider.py:298 | **OPEN** | OPEN -- see Open Threats below. |
| T-24-01 | 24-01 | Tampering | mitigate | tests/test_demo1a_profile_ancestry.py:247 | CLOSED |  |
| T-24-02 | 24-01 | Tampering | mitigate | `test_the_path_set_cardinality_pins_survive_optimisation` -> tests/test_demo1a_profile_ancestry.py:664 | CLOSED |  |
| T-24-03 | 24-01 | Spoofing | mitigate | `test_the_phase_24_declared_paths_carry_no_escaping_shape` -> tests/test_demo1a_profile_ancestry.py:643 | CLOSED |  |
| T-24-04 | 24-01 | Tampering | mitigate | `test_the_byte_unchanged_pin_fires_on_a_planted_revision` -> tests/test_demo1a_target_allowlist_pins.py:195; `test_the_pin_revision_is_an_ancestor_of_head` -> tests/test_demo1a_target_allowlist_pins.py:218; `test_the_three_pinned_allowlists_are_byte_unchanged` -> tests/test_demo1a_target_allowlist_pins.py:186 | CLOSED | DEGRADED (review WR-06, open): the named leg at :195 asserts `!= 0`, which accepts git's 128/129 error exits as 'the control fired'. |
| T-24-05 | 24-01 | Tampering | mitigate | `test_the_pin_revision_is_an_ancestor_of_head` -> tests/test_demo1a_target_allowlist_pins.py:218 | CLOSED |  |
| T-24-06 | 24-01 | Elevation of Privilege | mitigate | `test_the_three_pinned_allowlists_are_byte_unchanged` -> tests/test_demo1a_target_allowlist_pins.py:186 | CLOSED |  |
| T-24-07 | 24-01 | Tampering | mitigate | tests/test_demo1a_phase24_governance.py:170, :220, :247 | CLOSED |  |
| T-24-08 | 24-01 | Tampering | mitigate | cmd `git status --porcelain \\| wc -l` == 265 -- re-measured now: 265 | CLOSED | One-time task-boundary criterion, not a standing regression gate. |
| T-24-09 | 24-01 | Repudiation | mitigate | cmd `git diff --numstat HEAD~1 -- 24-RED-OBSERVATIONS.md` deleted-col 0 (24-01-PLAN acceptance criterion, 6 occurrences outside block) | CLOSED | One-time task-boundary criterion, not a standing regression gate. |
| T-24-10 | 24-01 | Information Disclosure | mitigate | tests/test_aa4_suite_credential_sweep.py:351 | CLOSED |  |
| T-24-11 | 24-01 | Denial of Service | accept | accept -- bounded by `base_commit` stop + `GIT_SUBPROCESS_TIMEOUT_SECONDS`=30; rationale given | CLOSED |  |
| T-24-12 | 24-01 | Tampering | mitigate | cmd `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py`, baseline 1 failed / 7 passed (file exists; gate is a real module) | CLOSED | CAVEAT (deferred item 5, open): the count baseline held (1 failed / 7 passed) but the failure's carve-out content grew by two of 24-07's own lines. |
| T-24-13 | 24-02 | Spoofing | mitigate | tests/test_demo1a_profile_boundaries.py:982, :1068, :1089 | CLOSED |  |
| T-24-14 | 24-02 | Spoofing | mitigate | `test_no_module_at_all_consumes_a_profile_except_through_the_phase_23_gate` -> tests/test_demo1a_profile_boundaries.py:990; `test_the_widened_module_scope_fires_on_a_planted_non_demo1a_consumer` -> tests/test_demo1a_profile_boundaries.py:998 | CLOSED |  |
| T-24-15 | 24-02 | Tampering | mitigate | `test_the_outside_glob_routing_exemptions_are_the_measured_set` -> tests/test_demo1a_profile_boundaries.py:1015 | CLOSED |  |
| T-24-16 | 24-02 | Tampering | mitigate | `test_the_module_scope_figures_are_the_measured_set` -> tests/test_demo1a_profile_boundaries.py:1023 | CLOSED |  |
| T-24-17 | 24-02 | Tampering | mitigate | `test_the_ancestry_module_names_the_approved_profile_path_without_consuming_it` -> tests/test_demo1a_profile_boundaries.py:1141; `test_the_conditions_module_declares_the_rule_vocabulary_without_consuming_a_profile` -> tests/test_demo1a_profile_boundaries.py:1114 | CLOSED |  |
| T-24-18 | 24-02 | Tampering | mitigate | `test_no_phase_twenty_four_document_invokes_an_unbound_interpreter` -> tests/test_demo1a_phase24_governance.py:170; `test_the_bare_runner_sweep_fires_on_an_injected_line` -> tests/test_demo1a_phase24_governance.py:220; `test_the_bound_interpreter_is_not_flagged` -> tests/test_demo1a_phase21_governance.py:189 | CLOSED |  |
| T-24-19 | 24-02 | Tampering | mitigate | `test_the_phase_twenty_four_sweep_carries_no_exclusion` -> tests/test_demo1a_phase24_governance.py:191 | CLOSED |  |
| T-24-20 | 24-02 | Tampering | mitigate | cmd `git diff --numstat` 10/10 + CR sweep; re-measured now: 0 of 24 `24-*.md` files carry a CR. Standing gate: test_demo1a_phase24_governance.py:258 | CLOSED |  |
| T-24-21 | 24-02 | Repudiation | mitigate | tests/test_demo1a_phase24_governance.py:170 + tests/test_demo1a_phase_governance.py:153 (sweep over `test_demo1a_*.py`, glob at :73/:141) | CLOSED |  |
| T-24-22 | 24-02 | Tampering | mitigate | cmd `git status --porcelain \\| wc -l` == 265 -- re-measured now: 265 | CLOSED | One-time task-boundary criterion, not a standing regression gate. |
| T-24-23 | 24-02 | Information Disclosure | mitigate | tests/test_aa4_suite_credential_sweep.py:351 | CLOSED |  |
| T-24-24 | 24-02 | Denial of Service | accept | accept -- pure `ast.parse` over 46 files, no subprocess; rationale given | CLOSED |  |
| T-24-25 | 24-03 | Tampering | mitigate | `test_the_declared_refusal_codes_are_derived_from_the_enforced_chain` -> tests/test_demo1a_target_resolution.py:184 | CLOSED |  |
| T-24-26 | 24-03 | Tampering | mitigate | `test_the_fixture_target_registry_document_is_well_formed` -> tests/test_demo1a_target_resolution.py:134 | CLOSED |  |
| T-24-27 | 24-03 | Tampering | mitigate | `test_the_resolution_writes_nothing_to_the_fixture_repository` -> tests/test_demo1a_target_resolution.py:291 | CLOSED |  |
| T-24-28 | 24-03 | Elevation of Privilege | mitigate | `test_the_resolver_reaches_only_the_two_declared_verbs` -> tests/test_demo1a_target_resolution.py:256 | CLOSED |  |
| T-24-29 | 24-03 | Spoofing | mitigate | `test_the_root_commit_fingerprint_is_the_parentless_commit` -> tests/test_demo1a_target_resolution.py:243 | CLOSED |  |
| T-24-30 | 24-03 | Tampering | mitigate | `test_the_declared_refusal_codes_are_derived_from_the_enforced_chain` -> tests/test_demo1a_target_resolution.py:184 | CLOSED |  |
| T-24-31 | 24-03 | Tampering | mitigate | tests/test_demo1a_target_resolution.py:256 + cmd `grep -c "ALLOWED_GIT_VERBS *:"` -- re-run now: 0 | CLOSED |  |
| T-24-32 | 24-03 | Denial of Service | mitigate | `test_the_root_commit_fingerprint_is_the_parentless_commit` -> tests/test_demo1a_target_resolution.py:243 | CLOSED |  |
| T-24-33 | 24-03 | Information Disclosure | mitigate | tests/test_aa4_suite_credential_sweep.py:351 + cmd `git check-ignore -q <recipe>` non-zero | CLOSED |  |
| T-24-34 | 24-03 | Tampering | mitigate | cmd `find tests/fixtures -name '.git' -maxdepth 6` prints nothing -- re-measured now: 0 hits | CLOSED | One-time task-boundary criterion, not a standing regression gate. |
| T-24-35 | 24-03 | Spoofing | mitigate | cmd: full `tests/test_demo0_*.py` set + 5-token grep (24-03-PLAN, outside block: 3 + 5 occurrences) | CLOSED |  |
| T-24-36 | 24-03 | Tampering | mitigate | tests/test_demo1a_phase24_governance.py:170 | CLOSED |  |
| T-24-37 | 24-03 | Tampering | mitigate | cmd `git status --porcelain \\| wc -l` == 265 -- re-measured now: 265 | CLOSED | One-time task-boundary criterion, not a standing regression gate. |
| T-24-38 | 24-03 | Tampering | mitigate | cmd `git diff --quiet b2abf6084a -- demo1a_git_reader.py demo1a_target_contract.schema.json` -- re-run now: exit 0 | CLOSED |  |
| T-24-39 | 24-03 | Repudiation | mitigate | `test_the_declared_refusal_codes_are_derived_from_the_enforced_chain` -> tests/test_demo1a_target_resolution.py:184 | CLOSED | PARTIAL: the count-pin half resolves (tests/test_demo1a_target_resolution.py:195 asserts 5). The labelling half ('the docstring labels it a planner decision') has no gate; src:46 carries the label, nothing tests that it stays. Project precedent for the gate exists (T-24-91). |
| T-24-40 | 24-03 | Denial of Service | accept | accept -- 3 commits / 5 small files; rationale given | CLOSED |  |
| T-24-41 | 24-04 | Tampering | mitigate | `test_the_import_closure_check_fires_on_a_planted_network_import` -> tests/test_demo1a_platform_evidence_provider.py:285; `test_the_platform_provider_import_closure_carries_no_network_capable_import` -> tests/test_demo1a_platform_evidence_provider.py:266 | CLOSED |  |
| T-24-42 | 24-04 | Tampering | mitigate | `test_the_network_block_is_installed_in_this_run` -> tests/test_demo1a_platform_evidence_provider.py:298; `test_the_platform_provider_acquires_under_the_network_block` -> tests/test_demo1a_platform_evidence_provider.py:314 | CLOSED |  |
| T-24-43 | 24-04 | Elevation of Privilege | mitigate | `test_every_platform_seam_call_signature_is_zero_argument` -> tests/test_demo1a_platform_evidence_provider.py:113; `test_the_zero_argument_seam_check_fires_on_a_planted_one_argument_seam` -> tests/test_demo1a_evidence_acquisition.py:514 | CLOSED |  |
| T-24-44 | 24-04 | Tampering | mitigate | `test_a_fixture_path_outside_the_bound_directory_is_refused` -> tests/test_demo1a_platform_evidence_provider.py:135 | CLOSED |  |
| T-24-45 | 24-04 | Tampering | mitigate | `test_the_declared_digest_field_is_never_read` -> tests/test_demo1a_platform_evidence_provider.py:166 | CLOSED | CONDITIONAL (review WR-03 / deferred item 8, open): the named check passes only because `pyproject.toml:28` sets `--basetemp=.pytest-temp` inside the repository root. |
| T-24-46 | 24-04 | Information Disclosure | mitigate | tests/test_aa4_suite_credential_sweep.py:351 + cmd `git check-ignore -q` | CLOSED |  |
| T-24-47 | 24-04 | Tampering | mitigate | `test_the_committed_platform_fixtures_are_the_two_platform_controls` -> tests/test_demo1a_platform_evidence_provider.py:48 | CLOSED |  |
| T-24-48 | 24-04 | Denial of Service | mitigate | `test_the_seam_classifies_a_read_failure_instead_of_raising` -> tests/test_demo1a_platform_evidence_provider.py:195 | CLOSED |  |
| T-24-49 | 24-04 | Spoofing | mitigate | cmd `grep -nE "aa4_fixture_evidence_provider\\|aa4_evidence_contract" ...` (24-04-PLAN:230) -- re-run now: 0 / 0 | CLOSED |  |
| T-24-50 | 24-04 | Tampering | mitigate | tests/test_demo1a_platform_evidence_provider.py:278 (+ repository:581, acquisition:531) -- identity with test_aa4_launcher_purity.import_closure | CLOSED |  |
| T-24-51 | 24-04 | Tampering | mitigate | cmd `_assigns_an_outcome` -> False + tests/test_demo1a_profile_boundaries.py:648 | CLOSED |  |
| T-24-52 | 24-04 | Spoofing | mitigate | cmd: full `tests/test_demo0_*.py` set + 5-token grep (24-04-PLAN, outside block: 2 occurrences) | CLOSED |  |
| T-24-53 | 24-04 | Tampering | mitigate | cmd `git diff --quiet b2abf6084a -- demo1a_assessment_package.schema.json demo1a_contract_defs.schema.json` -- re-run now: exit 0 | CLOSED |  |
| T-24-54 | 24-04 | Tampering | mitigate | tests/test_demo1a_phase24_governance.py:170 + porcelain 265 (re-measured: 265) | CLOSED |  |
| T-24-56 | 24-04 | Denial of Service | accept | accept -- both fixtures < 1 KB, no untrusted input under CLAUDE.md Scope; rationale given | CLOSED |  |
| T-24-57 | 24-05 | Repudiation | mitigate | `test_each_declared_code_is_individually_reachable` -> tests/test_demo1a_target_resolution.py:451 | CLOSED |  |
| T-24-58 | 24-05 | Tampering | mitigate | per-code template resolves: tests/test_demo1a_target_resolution.py:527,547,569,599,617 (5 legs) + :635 chain leg + :678 | CLOSED |  |
| T-24-59 | 24-05 | Tampering | mitigate | `test_a_short_commit_sha_is_refused_before_any_git_call` -> tests/test_demo1a_target_resolution.py:347 | CLOSED |  |
| T-24-60 | 24-05 | Elevation of Privilege | mitigate | tests/test_demo1a_target_allowlist_pins.py:280 + :321 | CLOSED |  |
| T-24-61 | 24-05 | Tampering | mitigate | `test_the_declared_reached_verbs_are_a_subset_of_the_readers_allowlist` -> tests/test_demo1a_target_allowlist_pins.py:308; `test_the_no_allowlist_scan_fires_on_a_planted_allowlist` -> tests/test_demo1a_target_allowlist_pins.py:342; `test_the_target_resolver_declares_no_verb_allowlist_of_its_own` -> tests/test_demo1a_target_allowlist_pins.py:294 | CLOSED | DEGRADED (review WR-02 / deferred item 7, open): `_no_fifth_allowlist_problems` cannot fire on 2 of 3 import forms and its named leg plants only an `ALLOWED_GIT_VERBS` assignment. The row's second named check (:308) is sound. |
| T-24-62 | 24-05 | Tampering | mitigate | tests/test_demo1a_target_allowlist_pins.py:186 + :195 + :218 | CLOSED |  |
| T-24-63 | 24-05 | Tampering | mitigate | cmd `git diff --quiet HEAD -- src/hayes_verify/demo1a_target_resolution.py` (24-05-PLAN, 2 occurrences outside block) | CLOSED |  |
| T-24-64 | 24-05 | Spoofing | mitigate | `test_a_substituted_repository_is_refused` -> tests/test_demo1a_target_resolution.py:389 | CLOSED |  |
| T-24-65 | 24-05 | Tampering | mitigate | `test_a_missing_object_is_refused` -> tests/test_demo1a_target_resolution.py:418 | CLOSED |  |
| T-24-66 | 24-05 | Tampering | mitigate | cmd `git status --porcelain \\| wc -l` == 265 -- re-measured now: 265 | CLOSED | One-time task-boundary criterion, not a standing regression gate. |
| T-24-67 | 24-05 | Tampering | mitigate | tests/test_demo1a_phase24_governance.py:170 | CLOSED |  |
| T-24-68 | 24-05 | Tampering | mitigate | cmd `git status --porcelain \\| wc -l` == 265 -- re-measured now: 265 | CLOSED | One-time task-boundary criterion, not a standing regression gate. |
| T-24-69 | 24-05 | Denial of Service | accept | accept -- <=3 commits of small text files per build; rationale given | CLOSED |  |
| T-24-70 | 24-06 | Spoofing | mitigate | `test_the_provider_reads_the_contracted_commit_and_not_the_working_tree` -> tests/test_demo1a_repository_evidence_provider.py:172 | CLOSED |  |
| T-24-71 | 24-06 | Tampering | mitigate | `test_the_record_digest_is_recomputed_from_the_blob_bytes` -> tests/test_demo1a_repository_evidence_provider.py:229 | CLOSED |  |
| T-24-72 | 24-06 | Tampering | mitigate | `test_a_declared_path_absent_at_the_contracted_commit_is_reported_not_dropped` -> tests/test_demo1a_repository_evidence_provider.py:88 | CLOSED | CLOSED at the seam. The composition boundary that discarded `missing_paths` (review CR-01) was covered by NO register row -- see Unregistered Flags. |
| T-24-73 | 24-06 | Elevation of Privilege | mitigate | `test_every_repository_seam_call_signature_is_zero_argument` -> tests/test_demo1a_repository_evidence_provider.py:150; `test_the_zero_argument_seam_check_fires_on_a_planted_one_argument_seam` -> tests/test_demo1a_evidence_acquisition.py:514 | CLOSED |  |
| T-24-74 | 24-06 | Elevation of Privilege | mitigate | `test_the_repository_provider_reaches_subprocess_only_through_the_four_verb_reader` -> tests/test_demo1a_repository_evidence_provider.py:549 | CLOSED |  |
| T-24-75 | 24-06 | Tampering | mitigate | tests/test_demo1a_repository_evidence_provider.py:512 + :581 | CLOSED |  |
| T-24-76 | 24-06 | Tampering | mitigate | `test_the_network_block_is_installed_in_this_run` -> tests/test_demo1a_platform_evidence_provider.py:298; `test_the_repository_provider_acquires_under_the_network_block` -> tests/test_demo1a_repository_evidence_provider.py:604 | CLOSED |  |
| T-24-77 | 24-06 | Tampering | mitigate | `test_the_acquisition_writes_nothing_to_the_fixture_repository` -> tests/test_demo1a_repository_evidence_provider.py:410 | CLOSED |  |
| T-24-78 | 24-06 | Tampering | mitigate | `test_the_seam_classifies_a_reader_failure_instead_of_raising` -> tests/test_demo1a_repository_evidence_provider.py:277 | CLOSED |  |
| T-24-79 | 24-06 | Denial of Service | mitigate | `test_the_seam_classifies_a_reader_failure_instead_of_raising` -> tests/test_demo1a_repository_evidence_provider.py:277 | CLOSED |  |
| T-24-80 | 24-06 | Tampering | mitigate | tests/test_demo1a_repository_evidence_provider.py:373 + `grep -c "ALLOWED_GIT_VERBS *:"` -- re-run now: 0 | CLOSED |  |
| T-24-81 | 24-06 | Spoofing | mitigate | cmd: full `tests/test_demo0_*.py` set + 5-token grep (24-06-PLAN, outside block: 3 occurrences) | CLOSED |  |
| T-24-82 | 24-06 | Tampering | mitigate | cmd `git diff --quiet b2abf6084a -- demo1a_git_reader.py demo1a_assessment_package.schema.json` -- re-run now: exit 0 | CLOSED |  |
| T-24-83 | 24-06 | Tampering | mitigate | tests/test_demo1a_phase24_governance.py:170 + porcelain 265 (re-measured: 265) | CLOSED |  |
| T-24-84 | 24-06 | Information Disclosure | mitigate | tests/test_aa4_suite_credential_sweep.py:351 | CLOSED |  |
| T-24-85 | 24-06 | Denial of Service | accept | accept -- 3 commits / 5 files, `tmp_path` throwaway; rationale given | CLOSED |  |
| T-24-86 | 24-07 | Spoofing | mitigate | `test_an_unmarked_evidence_record_refuses_the_acquisition` -> tests/test_demo1a_evidence_acquisition.py:1009; `test_the_composed_acquisition_returns_every_fixture_marked_record` -> tests/test_demo1a_evidence_acquisition.py:161; `test_the_evidence_record_not_fixture_marked_check_is_load_bearing` -> tests/test_demo1a_evidence_acquisition.py:1512 | CLOSED | STALE TEXT: cell says 'the chain's fifth position'; after gap closure `0f50e367a1` it is the SIXTH of nine. Named tests all resolve. |
| T-24-87 | 24-07 | Tampering | mitigate | `test_a_malformed_evidence_record_refuses_the_acquisition` -> tests/test_demo1a_evidence_acquisition.py:1050; `test_the_composed_acquisition_returns_every_fixture_marked_record` -> tests/test_demo1a_evidence_acquisition.py:161; `test_the_evidence_record_malformed_check_is_load_bearing` -> tests/test_demo1a_evidence_acquisition.py:1531 | CLOSED | STALE TEXT: cell says 'sixth position'; now SEVENTH of nine. Named tests all resolve. |
| T-24-88 | 24-07 | Spoofing | mitigate | `test_the_composed_acquisition_returns_every_fixture_marked_record` -> tests/test_demo1a_evidence_acquisition.py:161; `test_the_evidence_record_id_not_unique_check_is_load_bearing` -> tests/test_demo1a_evidence_acquisition.py:1567; `test_two_records_sharing_an_identifier_refuse_the_acquisition` -> tests/test_demo1a_evidence_acquisition.py:1146 | CLOSED | STALE TEXT: cell says 'seventh position'; now NINTH of nine. Named tests all resolve. |
| T-24-89 | 24-07 | Elevation of Privilege | mitigate | `test_every_acquisition_seam_call_signature_is_zero_argument` -> tests/test_demo1a_evidence_acquisition.py:493; `test_evidence_acquisition_import_closure_is_allowlisted` -> tests/test_demo1a_evidence_acquisition.py:395 | CLOSED |  |
| T-24-90 | 24-07 | Tampering | mitigate | `test_evidence_acquisition_does_not_import_its_providers` -> tests/test_demo1a_evidence_acquisition.py:462; `test_the_non_import_check_fires_on_a_planted_provider_import` -> tests/test_demo1a_evidence_acquisition.py:475 | CLOSED |  |
| T-24-91 | 24-07 | Repudiation | mitigate | `test_the_module_docstring_names_both_enforcing_checks` -> tests/test_demo1a_evidence_acquisition.py:539 | CLOSED |  |
| T-24-92 | 24-07 | Tampering | mitigate | `test_the_four_other_class_controls_have_no_acquisition_attempted` -> tests/test_demo1a_evidence_acquisition.py:201 | CLOSED |  |
| T-24-93 | 24-07 | Repudiation | mitigate | `test_the_four_other_class_controls_resolve_through_the_existing_authority_absent_fallback` -> tests/test_demo1a_evidence_acquisition.py:250 | CLOSED |  |
| T-24-94 | 24-07 | Denial of Service | mitigate | `test_the_acquisition_never_raises_when_a_seam_raises` -> tests/test_demo1a_evidence_acquisition.py:300 | CLOSED | CLOSED, but note review CR-03: a `TypeError` escaped via a predicate (not a seam) until `0f50e367a1` made `_every_record_id_is_unique` total. `_call_seam` never covered that path. |
| T-24-95 | 24-07 | Tampering | mitigate | `test_the_seams_are_each_called_exactly_once` -> tests/test_demo1a_evidence_acquisition.py:279 | CLOSED |  |
| T-24-96 | 24-07 | Tampering | mitigate | `test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain` -> tests/test_demo1a_evidence_acquisition.py:84 | CLOSED | STALE TEXT: cell says 'the seven-code order'; the named test at tests/test_demo1a_evidence_acquisition.py:92 now asserts NINE. The check is stronger than the cell claims. |
| T-24-97 | 24-07 | Spoofing | mitigate | cmd: full `tests/test_demo0_*.py` set + 5-token grep (24-07-PLAN, outside block: 2 occurrences) | CLOSED |  |
| T-24-98 | 24-07 | Tampering | mitigate | cmd `_assigns_an_outcome` -> False (24-07-PLAN, outside block) + whole boundaries file as `<verify>` | CLOSED |  |
| T-24-99 | 24-07 | Tampering | mitigate | tests/test_demo1a_phase24_governance.py:170 + porcelain 265 (re-measured: 265) | CLOSED |  |
| T-24-100 | 24-07 | Repudiation | mitigate | `test_the_composed_acquisition_returns_every_fixture_marked_record` -> tests/test_demo1a_evidence_acquisition.py:161; `test_the_module_docstring_names_both_enforcing_checks` -> tests/test_demo1a_evidence_acquisition.py:539 | CLOSED |  |
| T-24-101 | 24-07 | Information Disclosure | mitigate | tests/test_aa4_suite_credential_sweep.py:351 | CLOSED |  |
| T-24-102 | 24-08 | Repudiation | mitigate | `test_each_declared_acquisition_code_is_individually_reachable` -> tests/test_demo1a_evidence_acquisition.py:1340 | CLOSED |  |
| T-24-103 | 24-08 | Tampering | mitigate | per-code template resolves: tests/test_demo1a_evidence_acquisition.py:1429,1445,1461,1478,1493,1512,1531,1548,1567 (9 legs) + :1584 chain leg | CLOSED |  |
| T-24-104 | 24-08 | Spoofing | mitigate | `test_an_unmarked_evidence_record_refuses_the_acquisition` -> tests/test_demo1a_evidence_acquisition.py:1009 | CLOSED |  |
| T-24-105 | 24-08 | Tampering | mitigate | `test_a_malformed_evidence_record_refuses_the_acquisition` -> tests/test_demo1a_evidence_acquisition.py:1050 | CLOSED |  |
| T-24-106 | 24-08 | Spoofing | mitigate | `test_two_records_sharing_an_identifier_refuse_the_acquisition` -> tests/test_demo1a_evidence_acquisition.py:1146 | CLOSED |  |
| T-24-107 | 24-08 | Repudiation | mitigate | `test_every_check_entry_records_its_predicate_answer` -> tests/test_demo1a_evidence_acquisition.py:1645; `test_the_reason_list_and_the_primary_reason_agree` -> tests/test_demo1a_evidence_acquisition.py:1617 | CLOSED |  |
| T-24-108 | 24-08 | Information Disclosure | mitigate | `test_no_phase_twenty_four_fixture_carries_credential_material` -> tests/test_demo1a_phase24_governance.py:525; `test_no_real_credential_or_key_material_in_the_repository` -> tests/test_aa4_suite_credential_sweep.py:351; `test_the_fixture_credential_scan_fires_on_a_planted_token` -> tests/test_demo1a_phase24_governance.py:553 | CLOSED |  |
| T-24-109 | 24-08 | Tampering | mitigate | `test_the_credential_sweep_covers_every_phase_twenty_four_fixture_directory` -> tests/test_demo1a_phase24_governance.py:408; `test_the_fixture_coverage_check_would_miss_a_gitignored_directory` -> tests/test_demo1a_phase24_governance.py:444 | CLOSED |  |
| T-24-110 | 24-08 | Tampering | mitigate | tests/test_demo1a_phase24_governance.py:584 | CLOSED |  |
| T-24-111 | 24-08 | Information Disclosure | mitigate | `test_the_fixture_coverage_check_would_miss_a_gitignored_directory` -> tests/test_demo1a_phase24_governance.py:444 | CLOSED |  |
| T-24-112 | 24-08 | Tampering | mitigate | cmd `git diff --quiet HEAD -- src/hayes_verify/demo1a_evidence_acquisition.py` (24-08-PLAN, 2 occurrences outside block) | CLOSED |  |
| T-24-113 | 24-08 | Tampering | mitigate | tests/test_demo1a_phase24_governance.py:601 `test_the_check_ignore_probe_is_hardened_against_injection_and_ambient_redirection` -- written as 24-08 deviation 4; the PLAN cell itself still names no check | CLOSED | CLOSED BY REMEDIATION, not by the plan as written. The 24-08 executor found this row non-compliant and wrote the check; the PLAN.md cell was never amended and still reads as a shape. |
| T-24-114 | 24-08 | Tampering | mitigate | `test_no_phase_twenty_four_document_invokes_an_unbound_interpreter` -> tests/test_demo1a_phase24_governance.py:170 | CLOSED |  |
| T-24-115 | 24-08 | Denial of Service | accept | accept -- reuses `_scanned_surface()`; rationale given | CLOSED |  |

---

_Audited 2026-09-21 against `c28b87abf2`. Register parsed from each plan's last `<threat_model>`
block: 115 rows, 108 `mitigate`, 7 `accept`, 0 `transfer`. 114 CLOSED, 1 OPEN._

---

## Remediation — T-24-55 closed, 2026-09-21

Written by the orchestrator after the audit above. The audit's single OPEN row is now closed; the
findings above are unedited.

**The finding, restated.** T-24-55's Mitigation Plan cell asserted "Task 3 forbids that wording in
both docstrings." Nothing enforced that clause. The test the cell named
(`test_the_network_block_is_installed_in_this_run`) is real and sound, but it asserts the netblock
plugin is installed and that `socket.create_connection` raises -- it never reads a docstring and
cannot detect an overclaim. Orchestrator-measured before remediation: `grep -c "__doc__"` over both
provider test files returned **0** and **0**.

Three earlier passes cleared this row because each asked *does the named test exist?* rather than
*does the named test enforce the threat this row states?* That is the CLAUDE.md Phase 1 shape
exactly: the gate was never written, the invariant happened to hold, nothing failed and nothing
noticed.

**Remediation at `b7e823a1e1`**, `fix(24): write the missing docstring gate T-24-55 only described`,
two test files, no `src/` change, no PLAN edit.

| Gate | Where |
|---|---|
| `test_both_platform_no_network_proofs_state_a_joint_claim_and_name_their_gaps` | `tests/test_demo1a_platform_evidence_provider.py:447` |
| `test_all_three_repository_no_network_proofs_state_a_joint_claim_and_name_their_gaps` | `tests/test_demo1a_repository_evidence_provider.py:679` |
| `test_the_platform_no_network_wording_gate_fires_on_a_planted_overclaim` (leg) | `:525` |
| `test_the_repository_no_network_wording_gate_fires_on_a_planted_overclaim` (leg) | `:776` |

All four resolved to real top-level `def`s by the orchestrator, by name, at `b7e823a1e1`.

The governed docstring set is **derived** from `__doc__` objects and filtered by `__module__`
equality, never hand-listed and never read from file text, so a comment cannot satisfy it. A vacuity
guard requires at least two governed docstrings to actually state the conclusion, so the gate cannot
pass by nobody mentioning it. One arm asserts the claim is still **factually true** -- the platform
provider's closure must still lack `subprocess`, the repository provider's must still carry it with
`SANCTIONED_SUBPROCESS_READERS` exactly the git reader -- so a drift that made a docstring false
would go red even while every underlying proof stayed green. The detectors are defined once and
imported, with an object-identity arm, so a pasted copy fails loudly.

**Neither provider docstring required any change.** Both already stated the joint claim honestly and
named their own gaps. The gate pins them as they stood at `ff0692e97e`. The invariant held; nothing
held it.

**Stated limit, recorded rather than glossed:** the gate reads *declared wording*. It catches the
conclusion stated with no joint attribution in the same docstring, and pins the gap sentences
present today. An overclaim written in wholly different words is outside it. It forbids the shape
T-24-55 names, not every conceivable misstatement.

### A second document defect this remediation surfaced

The remediation run showed **this file** tripping the Phase 24 document sweep: line 247, T-24-12's
cell, opened a command with the bare runner word. That is the same self-scanning hazard that caught
`24-02-SUMMARY.md` earlier in the phase -- a document narrating commands is itself scanned for them
-- and it is doubly apt on a row about lint enforcement. Fixed at `1184487a22` by binding the
interpreter. Orchestrator-measured: `git diff --numstat` reads `1 1`; raw-byte comparison gives 355
lines before and after with CR count 0 -> 0 and exactly line 247 differing;
`tests/test_demo1a_phase24_governance.py` went 1 failed / 13 passed -> **14 passed**.

It also corrected an orchestrator figure: the "1277 passed / 0 failed" glob baseline was measured
*before* this document existed, so it could not have covered it.

### Register state after remediation

**115 rows = 115 CLOSED + 0 OPEN.** 108 `mitigate`, 7 `accept`, 0 `transfer`.

The audit's three unregistered flags stand and are NOT closed by this remediation -- they are
observations about the register's shape, not threats:
1. the composition boundary between 24-06's seam and 24-07's orchestrator has no row of its own,
   which is where all three review Criticals lived;
2. two chain positions exist (`EVIDENCE_NOTHING_ACQUIRED`, `EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE`)
   that no threat row describes;
3. T-24-113's enforcing check appears in no plan's register, only in `24-08-SUMMARY.md`.

The eleven CLOSED-but-weaker rows the audit recorded also stand as recorded. In particular the
PLAN.md cells for T-24-86/87/88/96 still pin "seven-code" chain positions that gap closure moved to
nine, and T-24-113's cell still reads as a shape though its gate now exists. **Those cells were
deliberately not amended**: the plans are historical governance records, cited by line number
elsewhere, and rewriting a threat cell after execution to match what shipped would edit the record
to fit the outcome. A reader auditing PLAN files alone should read this document beside them.
