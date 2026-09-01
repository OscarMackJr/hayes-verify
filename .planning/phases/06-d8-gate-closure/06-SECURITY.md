---
phase: 06
slug: d8-gate-closure
audited: 2026-08-31
threats_total: 85
threats_closed: 79
threats_accepted: 6
threats_open: 0
asvs_level: not-configured
status: verified
register_origin: register_authored_at_plan_time
suite_at_audit: "764 passed, 0 failed, 0 skipped"
remediated: 2026-09-01
remediation_note: "Three remediations, all after the audit, none authored by it.
  (1) T-6-52 closed 2026-08-31 (commit 6f436695e5) — see § Remediation 2026-08-31.
  `_unexpected_one_run_paths` now takes the allowlist as a parameter so the control drives the real
  predicate instead of restating its set arithmetic. Demonstrated: with `_SWEEP_SKIP_DIRS` widened
  to swallow the repository, the real assertion and the OLD control both stay green while the new
  control fails. Suite 764 → 765 passed.
  (2) T-6-20/32/44/58/70 closed 2026-09-01 by Lane D (commit df191bf889) — see
  § Remediation 2026-09-01. The five rows named no enforcing check; the check now exists as
  `tests/test_d8_closure_interpreter_binding.py`, which reads all seven `06-*-PLAN.md` documents and
  asserts every `python`-as-a-command occurrence carries a `.venv/Scripts/` prefix (measured: 89
  bound invocations, 0 bare, every plan reached). Observed red against a synthetic offender before
  it was believed. Suite 768 → 776 passed. The rows were closed by enforcement, not by judgement:
  no acceptance was created and no ruling was recorded.
  (3) T-6-84 closed 2026-09-01 by Lane C (commit 565415233d) — see § Open Threats → T-6-84 →
  § Remediation 2026-09-01. The gate the row cited never read `06-07-SUMMARY.md`, the document the
  row is about; it now does, through `CITATION_SOURCES` and `BARE_REFERENCE_SOURCES`, held in place
  by per-source floors (6 citations, 5 bare references) and a missing-input guard that fails rather
  than reading nothing. Observed red first, on one poisoned document in both directions: the
  pre-extension gate passed on it, the extended gate fails on it and names the citation. Suite
  776 → 778 passed. Closed by enforcement, not by judgement: no acceptance was created, no ruling
  was recorded, and D4-15 and D5-13 remain `RULING NOT PERFORMED`, untouched.
  With (3), `threats_open` reaches 0. `status` was deliberately left `issues_found` at that point:
  flipping it to `verified`, and ticking the two unticked boxes in § Sign-Off, is a phase-level
  determination that belongs to the plan author or the developer. No lane made it, and no lane may.
  That determination has since been made. `status` is `verified` as of
  2026-09-01T12:11:46.858-04:00, ruled by omack@twgglobal.com and recorded in § Sign-Off with the
  four things the approval does not cover stated there. The three sentences above are retained as
  the record of the state the remediations left, which is not the state today.
  (4) T-6-09, T-6-31 and T-6-65 — the three cells § Corrections C-1, C-5 and C-8 recorded as
  stating facts that are not true — corrected 2026-09-01 (commit f900555ff6) in the plan-time
  register they live in, after each named command was re-run and found still false. Wording only:
  no row changed disposition or status, every substantive property was already pinned elsewhere,
  and C-1, C-5 and C-8 are retained unedited. T-6-09 now cites the standing gate from (2) in place
  of a positive-only grep that could never see an unbound invocation.
  Note on the prose counts: the narrative sections were written at audit time, when seven rows were
  open, and say `seven`. They are audit-time record and are deliberately not retro-edited — the
  same treatment the two earlier remediations gave them. The frontmatter counters are current; the
  prose is as-audited."
open_threats: []
remediated_threats:
  - id: T-6-52
    category: Elevation of Privilege
    closed: 2026-08-31
    commit: 6f436695e5
  - id: T-6-20
    category: Spoofing
    closed: 2026-09-01
    commit: df191bf889
  - id: T-6-32
    category: Spoofing
    closed: 2026-09-01
    commit: df191bf889
  - id: T-6-44
    category: Spoofing
    closed: 2026-09-01
    commit: df191bf889
  - id: T-6-58
    category: Spoofing
    closed: 2026-09-01
    commit: df191bf889
  - id: T-6-70
    category: Spoofing
    closed: 2026-09-01
    commit: df191bf889
  - id: T-6-84
    category: Repudiation
    closed: 2026-09-01
    commit: 565415233d
accepted_risks: []
accepted_risks_note: "This audit created NO acceptance, and neither remediation created one. The six
  rows counted in `threats_accepted` carry `accept` in their own plan registers (T-6-22, T-6-34,
  T-6-46, T-6-60, T-6-72, T-6-85); this document audits their rationales, it does not author them.
  T-6-10 is a time-bounded acceptance whose closing plan did close it — it is counted as CLOSED, not
  accepted. Its disposition string, authored as the non-standard `accept in this plan`, was
  corrected to `accept` on 2026-09-01 with the scoping moved into its rationale, together with the
  false ordering claim C-3 recorded. C-2 and C-3 are retained: they are the record of what was
  found, and correcting a record's prose does not retire its finding."
---

# Phase 06 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

**Register origin:** `register_authored_at_plan_time: true`. All seven `06-0N-PLAN.md` files carry a
parseable `<threat_model>` block. Extraction by script confirms **85 distinct `T-6-NN` rows, T-6-01
through T-6-85, with no gaps and no duplicates** (10 + 12 + 12 + 12 + 14 + 12 + 13 = 85). This audit
ran in **verify-only** mode: it confirms each `mitigate` row's named enforcing check exists *and
asserts what the row claims*. It did not scan for new threats.

**Dispositions as authored: 78 `mitigate`, 6 `accept`, 1 non-standard `accept in this plan`
(T-6-10).** Under `CLAUDE.md` § "Threat models: a mitigation must name what enforces it", the 78
must each name an executable enforcing check — a test function, a schema constraint, or a specific
runnable command with its assertion.

**Dispositions as they now read: 78 `mitigate`, 7 `accept`.** T-6-10's string was corrected to the
admitted literal on 2026-09-01 and its scoping moved into its rationale (§ Caveats C-2). This
changes no count in the frontmatter: T-6-10's acceptance was time-bounded and was discharged by its
own closing plan, so it is counted CLOSED, not accepted, exactly as before.

**Bar applied.** A row is CLOSED only when the named check exists in the tree *today* and the
assertion it makes is the assertion the row claims. A row naming a gate that exists nowhere is OPEN.
So is a row whose named test exists but asserts something adjacent, and so is a row whose named
control cannot fail in the direction the row says it guards. This is the failure class Phase 1
shipped three times (T-1-07, T-1-19, T-1-22) and that `CLAUDE.md` exists to stop.

**The register is older than the code it describes.** On 2026-08-31 a code review raised 4 critical
and 8 warning defects in this phase's gates, and a fix pass rewrote them across 11 commits
(`06-REVIEW-FIX.md`). Several rows are true **only because of a post-register fix**, and one row's
named command no longer produces the number the row states. Every row below is judged against the
tree as it stands today, and where the truth of a row depends on a fix applied after it was written,
that is said explicitly.

**Interpreter binding (T-1-28).** Every command in this audit ran as `./.venv/Scripts/python.exe`.
Origin preflight: `hayes_verify.__file__` → `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`
(Python 3.12.10). No bare `python` was invoked at any point.

**Protected worktree (T-1-11).** No `git clean`, `git reset`, `git stash`, `git checkout --`,
`git add`, `ruff check --fix` or repo-wide `ruff check` was run. Untracked count 248 and modified
tracked count 7 at entry and at exit; nothing staged. All probe scripts ran as heredocs into the
session scratchpad, never written into the worktree.

---

## Verification Depth — stated, not implied

An audit that implies uniform depth across 85 threats is itself the failure mode this repository
exists to catch. Each row below carries a depth marker:

| Marker | Meaning |
|--------|---------|
| **D** | **Driven.** I executed the mechanism or probed it directly this session and observed its behaviour. Not inferred. |
| **R** | **Read.** I read the named check's body in full and confirmed the assertions it makes match the row's claim. Not executed in isolation. |
| **C** | **Cited + green.** The named function resolves to a real `def` in the named file, and it passed in the full-suite run. Its body was not read line-by-line. |

Counts: **D = 68**, **R = 17**, **C = 0**. All seven rows that were OPEN at audit are **D** — each
was measured, not suspected. **All seven have since closed by remediation** (T-6-52 on 2026-08-31;
the five interpreter-binding rows on 2026-09-01, `df191bf889`; T-6-84 on 2026-09-01, `565415233d`),
each closure driven and recorded in its own § Remediation section below. None is open.

**The C count is zero because I read all four Phase 6 test files, the generator module and the schema
in full.** That is not a claim of uniform depth. Where a Phase 6 row leans on a **prior-phase** test
(`test_aa4_one_run_authorization_artifact.py::test_committed_authorization_is_the_expired_002_window`
and `::test_committed_authorization_grantee_is_null_and_carries_no_personal_identifier`;
`test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`; the
eight prior-phase surface and purity gates), **that portion of the evidence is C-level** — I
AST-resolved the function and ran it green, but did not read its body. The rows affected are T-6-01,
T-6-17, T-6-37, T-6-38, T-6-55, T-6-78 (authorization pin) and T-6-07, T-6-19, T-6-26, T-6-41,
T-6-69, T-6-81 (credential sweep). Each of those rows carries a **second**, Phase-6-owned mechanism
that I verified at D or R depth, which is why the row-level marker reads D.

**Citation resolution, mechanically.** I extracted every `tests/<file>.py::<test_name>` reference and
every bare `test_*` identifier from all 85 rows and AST-resolved each against the tree:
**47 fully-qualified citations, 0 unresolved; 0 unresolved bare function names.**

The preliminary pass's two "unresolved" entries are **confirmed as extractor artifacts and
discarded**: T-6-23's `test_name` is the placeholder inside the prose notation
`` `tests/<file>.py::<test_name>` ``, and T-6-80's `test_aa4_` is a filename *prefix* being
prohibited, not a citation. Neither hides a dangling reference. The remaining apparent misses
(`test_d8_closure_structural_map`, `test_aa4_suite_lint`, …) are **module filenames**, not function
names.

---

## Trust Boundaries

Consolidated from the seven plans' own `<threat_model>` trust-boundary tables; the load-bearing ones
are given here.

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| agent-authored text → a human ruling | The boundary Phase 1 crossed (`055f37e936`). This phase re-presents **two** blocking judgements at one gate, in one directory, into one SUMMARY. | Checkpoint records |
| one judgement's ruling section → the other's | The whole of the two classifiers' separation is a heading literal in a shared `PHASE_DIR`. CR-01 proved this boundary was open until 2026-08-31. | Ruling text |
| a pinned human judgement → a derived fact | The artifact's central split. A pinned disposition that reads as machine-derived is a governance record asserting more authority than it has. | Record sections |
| the committed artifact → the prose records | Two `docs/` records restate the artifact. Only the gap dispositions are gated on that hop; module figures are not. | Transcribed values |
| a `mitigate` row → an existing check | `CLAUDE.md`'s central rule. This document is the check on that boundary. | Mitigation claims |
| the volatility exemption → a real measurement | Two exempted keys stand between a frozen transcription and a smuggled drift-prone value. | Timestamp-shaped strings |
| a free-text `note` field → GATE-04's headline "executions = 0" | The only Phase 6 value cross-checked against an independent, externally frozen oracle. CR-04 proved the parser could read a hostile note as the pinned zeros. | Ledger counters |
| GATE-05's enumeration → a D9 request artifact | Describing what a one-run request would need is one edit away from producing one. | Authorization payloads |
| a new `tests/` file → a closed phase's derived golden surface | `aa4_`/`test_aa4_` prefixes are globbed with no phase scoping; a collision turns a *closed* phase red far from its cause. | Filenames |
| the checked-out bytes → the committed blob | `core.autocrlf=true` with no `.gitattributes` made "byte-for-byte" a translation, not a comparison (WR-02). | Line endings |
| shadowing sibling worktree → analysed repository | `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on the system interpreter (T-1-28). Measured, not hypothetical. Seven of this phase's rows are about this boundary; five named no check at audit and **all five now cite `tests/test_d8_closure_interpreter_binding.py`**, which gates the plan documents. The *executing* interpreter is a different hop and remains T-6-83's | Module resolution |
| any deletion code → the protected Wave 2D worktree | 248 untracked and 7 modified tracked paths of unrelated user work (T-1-11). | Tracked/untracked paths |
| static-only scope → live AA4 capability | The boundary the milestone holds. **D4-15 is the human judgement on it — declined at this phase's GATE-02, terminally.** | Write + `PASS`-capable aggregation |

---

## Threat Register

85 rows across seven plans. **As audited on 2026-08-31: 72 closed, 6 accepted, 7 open. As they
stand on 2026-09-01: 79 closed, 6 accepted, 0 open** — T-6-52 remediated 2026-08-31, and T-6-20,
T-6-32, T-6-44, T-6-58 and T-6-70 remediated 2026-09-01 (`df191bf889`, Lane D), and T-6-84 —
formerly the last open row — remediated 2026-09-01 (`565415233d`, Lane C). **No row is open.** Each remediated
row's cell below states the check that closed it and what that check does not reach; the
§ Open Threats subsections that raised them are retained unedited as the audit record.

### Plan 06-01 — the schema and the generator's pinned half

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-6-01 | Tampering | the committed authorization record edited | Named command re-run this session: `git diff --quiet -- schemas/aa4_one_run_authorization.json` → **exit 0**. Cited pin `tests/test_aa4_one_run_authorization_artifact.py::test_committed_authorization_is_the_expired_002_window` AST-resolved and green (C-level for that half) | D | closed |
| T-6-02 | Tampering | new `tests/*.py` filenames vs. Phase 5's golden map | Named command re-run: `pytest tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -q` → **45 passed**. All five new paths carry the `d8_closure` prefix, verified per-file | D | closed |
| T-6-03 | Tampering | the D-01 dependency pin | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` → **exit 0**, both re-run | D | closed |
| T-6-04 | Repudiation | a pinned human judgement presented as a derived fact | Schema constraint, **driven at three depths this session**: adding a key to `authorization_ledger.derived`, to `authorization_ledger`, and to a `gap_dispositions` entry each produced exactly one `Additional properties are not allowed` error. Root `additionalProperties: false` at `schemas/aa4_d8_closure_record.schema.json:7`, nested at `:25`, `:43`, `:61`, `:84`, `:112`, `:132`; negative control `test_an_unlisted_top_level_key_is_rejected_by_the_schema` (`:469`). **The preliminary "no persistent check" call on this row is corrected — a schema constraint with a firing control is exactly what CLAUDE.md admits** | D | closed |
| T-6-05 | Tampering | a bare `closed` verdict with no supporting evidence | Schema `:97` `minLength: 1` **plus `"pattern": "\\S"`** (added by WR-01 after this row was written); `residuals` in the per-gap `required` array `:86–92`. Controls `test_an_empty_enforcing_evidence_is_rejected_by_the_schema` (`:447`) and `test_a_bare_scope_confirmation_verdict_is_caught` (`:258`), the latter asserting the rejection message names the pattern constraint | R | closed |
| T-6-06 | Tampering | gap 4 silently upgraded to `closed` | `tests/d8_closure_structural_map.py:371` pins `"explicitly still open"`; `tests/test_d8_closure_structural_map.py:352` asserts it by equality on the **committed file**, not a fresh build; golden byte comparison `:128` makes any regeneration visible | R | closed |
| T-6-07 | Information Disclosure | credential- or identifier-shaped strings in a new file | `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` re-run → **1 passed**. `_PINNED_EXCLUDED_FILES` inspected live: **exactly 5 entries**, none added by Phase 6 | D | closed |
| T-6-08 | Denial of Service | destructive git or repo-wide ruff | Named command `git status --porcelain \| grep -c "^??"` recorded at **248** in `06-01-SUMMARY.md:114` and re-measured at **248** today. No forbidden command appears as *run* in any Phase 6 record | D | closed |
| T-6-09 | Spoofing | bare `python` analysing the shadowing sibling worktree | Named command re-run: `grep -c 'venv/Scripts/python' 06-01-PLAN.md` → **12**. **See Caveat C-1: the row says this "counts one occurrence per automated verify" and the plan has 3 `<verify` blocks, so the stated arithmetic does not hold, and the command is a one-sided positive count that cannot see a bare `python`.** Independently measured: across all seven plans, **0** `python` occurrences outside a `./.venv/Scripts/` prefix (the 9 hits are the threat rows' own prose). The row names a runnable command; the property holds | D | closed |
| T-6-10 | Information Disclosure | the volatility exemption used to smuggle a real measurement | **Scoped acceptance — verified discharged.** The guard and both controls exist and pass: `test_the_committed_record_carries_no_volatile_measurement` (`:590`), `test_the_volatility_exemption_is_load_bearing` (`:600`), `test_a_volatile_value_outside_the_exemption_is_caught` (`:620`), all landed in `b169a27ca8` (06-02 Task 3). **Two register-hygiene defects were recorded at audit and both were corrected on 2026-09-01 (Lane D) — see Caveats C-2 and C-3, which are retained:** the disposition string read `accept in this plan`, which is neither admitted literal, and the rationale claimed closure "before any artifact is committed", which is false — `schemas/aa4_d8_closure_record.json` was committed at `a316230f3d`, two commits before the guard at `b169a27ca8`. The cell at `06-01-PLAN.md:462` now reads `accept`, carries the scoping in its rationale, and states the true ordering. **The status is unchanged and the finding is not retired**: counted CLOSED because the closing plan did close it and the guard passes on the already-committed artifact | D | closed |

### Plan 06-02 — the golden artifact and its gates

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-6-11 | Tampering | the artifact hand-edited to say what the tree does not support | `test_d8_closure_record_matches_the_golden_byte_for_byte` (`:128`). **True as a byte comparison only since WR-02**: the read is now `read_bytes().decode("utf-8")` (`:154`) and `.gitattributes` pins `schemas/aa4_d8_closure_record.json -text`. Driven: worktree bytes and the `HEAD` blob are identical (SHA-256 `e4118d87406d64ea…`), no CRLF present. Both diagnostic controls exist (`:160`, `:176`) and drive `_diverging_map_message` for real | D | closed |
| T-6-12 | Tampering | a near-miss disposition escaping the vocabulary | Schema `enum` at `:96`; `test_a_near_miss_disposition_is_rejected_by_the_schema` (`:424`) covers `"Closed"` and `"resolved"` and asserts on the rejection **message**, not merely a non-empty error list | R | closed |
| T-6-13 | Repudiation | a verdict standing bare | `test_an_empty_enforcing_evidence_is_rejected_by_the_schema` (`:447`) — two arms, empty string and deleted `residuals` key, each asserting the message names its constraint; `test_the_committed_record_carries_the_expected_structural_properties` (`:305`) asserts non-empty `enforcing_evidence` and `residuals` per gap | R | closed |
| T-6-14 | Tampering | a pinned counter drifting from the frozen note | `test_pinned_counters_match_the_frozen_authorization_note` (`:481`), with `::test_a_pinned_counter_that_disagrees_with_the_note_fails_the_comparison` (`:501`) driving three synthetic notes, **and CR-04's `::test_a_note_that_states_a_counter_twice_cannot_parse_as_the_pinned_zeros` (`:534`)**, which is what makes the row true: pre-fix, a hostile note stating results 3 / executions 1 parsed to exactly `PINNED_LEDGER_COUNTERS` | R | closed |
| T-6-15 | Tampering | a drift-prone measurement pinned into a governance record | `::test_the_committed_record_carries_no_volatile_measurement` (`:590`) plus `::test_the_volatility_exemption_is_load_bearing` (`:600`, asserts the **un-exempted** record IS flagged, so the predicate is live) plus `::test_a_volatile_value_outside_the_exemption_is_caught` (`:620`, both value shapes). **This is the model non-vacuity construction in the phase** | D | closed |
| T-6-16 | Elevation of Privilege | the exemption silently widened | `:613` asserts `VOLATILE_GUARD_EXEMPT_KEYS == ("window_start_utc", "window_end_utc")` — exact tuple equality, so widening requires editing that assertion. Live value confirmed | D | closed |
| T-6-17 | Tampering | the authorization record edited so the counter comparison passes | `git diff --quiet -- schemas/aa4_one_run_authorization.json` → **exit 0**; independent pin AST-resolved and green | D | closed |
| T-6-18 | Tampering | new files entering a closed phase's derived surface | Named command → 45 passed. `_LINT_SEARCH_DIRS` inspected live: `('src/hayes_verify', 'tests')` — `schemas/` genuinely outside it | D | closed |
| T-6-19 | Information Disclosure | a credential-shaped synthetic control | Sweep green; `_PINNED_EXCLUDED_FILES` at 5. Read: no control in either Phase 6 gate file constructs a token-, PAT- or PEM-shaped literal | D | closed |
| T-6-20 | Spoofing | bare `python` resolving from the shadowing worktree | **CLOSED 2026-09-01 by remediation (`df191bf889`), disposition unchanged at `mitigate` — see § Remediation 2026-09-01.** Enforcing check: `tests/test_d8_closure_interpreter_binding.py::test_no_phase_six_plan_invokes_a_bare_python`, which reads all seven `06-*-PLAN.md` documents and asserts every `python`-as-a-command occurrence carries a `.venv/Scripts/` prefix. Driven: 14 bound invocations in `06-02-PLAN.md`, 0 bare. Observed red — with one `python -m pytest -q` appended to a copy of this plan the gate raises and names the file and the line; that arm ships permanently as `::test_the_real_gate_goes_red_on_a_plan_set_carrying_one_bare_invocation`, which calls the gate function rather than restating its predicate. Non-vacuity `::test_every_plan_contributes_at_least_one_bound_invocation`; empty-input `::test_the_gate_fails_on_an_empty_plan_set`. **Residual: the gate reads plan documents only.** It does not gate this phase's SUMMARY files, any other phase's plans, or any command an operator actually types at a shell — the executing interpreter is T-6-83's hop, not this one | D | closed |
| T-6-21 | Denial of Service | destructive git or repo-wide ruff | `06-02-SUMMARY.md` records the named command at **248**, unchanged from the pre-plan baseline; re-measured 248 today | D | closed |
| T-6-22 | Repudiation | `prior_checkpoint_states` read as Phase 6's own outcome | **ACCEPTED — rationale verified true.** `tests/d8_closure_structural_map.py:229–256` derives *only* the two frozen prior-phase SUMMARYs, each through that phase's own classifier; Phase 6's own outcome is nowhere in the artifact. See § Accepted Risks Log AR-P6-01 | D | accepted |

### Plan 06-03 — the GATE-01/GATE-02 implementation review

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-6-23 | Repudiation | the record cites a test that does not exist | `tests/test_d8_closure_records.py::test_every_test_citation_in_the_records_resolves_to_a_defined_function` (`:487`). Driven: the review record carries **34** fully-qualified citations (row's own floor: 10), the readiness record 14, combined 48 against the gate's floor of 12; `_unresolvable(...)` returns `[]`. Three bare `tests/*.py` references also gated since WR-08, all resolving | D | closed |
| T-6-24 | Repudiation | a directly-enforcing promotion gate claimed for Phase 1 or 2 | `test_the_committed_record_carries_the_expected_structural_properties:386` asserts `entailment_only_modules == ["aa4_github_app_launcher.py", "aa4_live_runtime.py"]` by exact list equality; the generator's own comment at `d8_closure_structural_map.py:422–426` states why | R | closed |
| T-6-25 | Tampering | per-module figures drifting from what the tree imports | Golden byte comparison (`:128`), now genuine post-WR-02. **See Caveat C-4: this closes the tree→artifact hop only; the artifact→prose hop for `module_scope` is ungated** | D | closed |
| T-6-26 | Information Disclosure | a credential-shaped illustrative string in new prose | Sweep green over the whole repository including `docs/`; `_PINNED_EXCLUDED_FILES` at 5 | D | closed |
| T-6-27 | Information Disclosure | a personal identifier in a committed governance record | `::test_the_records_name_no_personal_identifier` (`:387`). Driven: the fragment-assembled needles resolve to the two real literals, and neither appears in either record (case-insensitive) | D | closed |
| T-6-28 | Tampering | a prior phase's checkpoint record edited as a side effect | Named command re-run: `git status --porcelain -- .planning/phases/01-github-app-launcher/` → **no output** | D | closed |
| T-6-29 | Elevation of Privilege | the eight-conditions determination escalated into a third ruling | Driven: `DEVELOPER RESPONSE (VERBATIM):` appears **nowhere** in `docs/aa4-d8-implementation-review.md`; § The Eight-Conditions Determination (D6-07) contains the literal phrase "closes no human ruling". **The preliminary "no persistent check" call is corrected — the row names a checkable literal condition over a named section, and it holds** | D | closed |
| T-6-30 | Repudiation | the 2026-08-30 D5-13 decline read as approval or refusal | Driven: § Outstanding Human Rulings carries `RULING NOT PERFORMED` **twice** and the record carries no verbatim-response marker anywhere. **Preliminary call corrected** | D | closed |
| T-6-31 | Tampering | pins modified while writing prose | `git diff --quiet -- schemas/aa4_one_run_authorization.json pyproject.toml src/hayes_verify/contracts.py` → **exit 0**. **See Caveat C-5: the row's second criterion, "`git status --porcelain -- src/` empty", is false and cannot be made true in this worktree** — two pre-existing Wave 2D untracked paths appear. `06-03-SUMMARY.md:100` records this honestly as "no tracked-path output" with both paths named, so the deviation is disclosed, not hidden | D | closed |
| T-6-32 | Spoofing | bare `python` resolving from the shadowing worktree | **CLOSED 2026-09-01 by remediation (`df191bf889`), disposition unchanged at `mitigate`.** Enforcing check as T-6-20: `tests/test_d8_closure_interpreter_binding.py::test_no_phase_six_plan_invokes_a_bare_python`, with its red arm, its negative arm, its prose-is-not-a-command arm and its empty-input arm. Driven: 8 bound invocations in `06-03-PLAN.md`, 0 bare. **Residual as T-6-20** — the gate reaches this plan document, not the shell an operator types into | D | closed |
| T-6-33 | Denial of Service | destructive git or repo-wide ruff | `06-03-SUMMARY.md:101` records 248, unchanged; re-measured 248 | D | closed |
| T-6-34 | Tampering | `docs/` entering a closed phase's derived surface | **ACCEPTED — rationale verified true.** `_LINT_SEARCH_DIRS` inspected live: `('src/hayes_verify', 'tests')`, no `docs`. See AR-P6-02 | D | accepted |

### Plan 06-04 — the GATE-03/04/05 corrected readiness declaration

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-6-35 | Tampering | a disposition paraphrased into a softer word | `::test_the_readiness_record_transcribes_every_pinned_disposition` (`:266`). **True only since CR-03**: `_untranscribed` (`:216`) now anchors on each gap's own `### ` block via `_gap_block` (`:206`) and compares the single `**Disposition:**` line by **equality**. Pre-fix it asked only whether the word appeared anywhere in the document, which the record's own vocabulary sentence satisfied unconditionally | R | closed |
| T-6-36 | Repudiation | a `closed` verdict presented without its residual | Schema `required` on `residuals` (`:86–92`); `:344–350` asserts every one of the four residuals is present **and** non-whitespace | R | closed |
| T-6-37 | Tampering | the authorization record edited for tidiness | `git diff --quiet` → exit 0; independent pin green | D | closed |
| T-6-38 | Tampering | `granted_to`/`granted_by` filled in | Both cited authorization tests AST-resolved as real `def`s and green. `::test_no_one_run_request_artifact_was_produced` (`:641`) asserts `granted_to`/`granted_by` absent at any depth of the artifact and, **since WR-07**, sweeps both records with `_grantee_offenders` (`:627`) covering the markdown/table/prose forms the JSON-literal pattern could not see. Control `::test_the_grantee_sweep_catches_the_markdown_and_prose_forms` (`:700`) asserts of each offending form that the *old* pattern misses it, so it cannot pass by accident | D | closed |
| T-6-39 | Elevation of Privilege | the enumeration drifting into a request template | `::test_no_one_run_request_artifact_was_produced` asserts the `aa4_one_run_authorization*` set is exactly the two files (`ls schemas/ \| grep -c` re-run → **2**) **and**, since WR-03, calls `_contains_request_template` on both records inside the cited test itself. Before that fix the second half of the row's claim lived in an uncited neighbour | R | closed |
| T-6-40 | Repudiation | a prerequisite status asserted rather than re-derivable | `::test_the_one_run_prerequisite_statuses_match_the_repository` (`:757`) re-derives four facts from the live tree on every run — authorization status/consumed/grantee nulls, the approver-authority schema present with no instance, the CTRL-039 binding present — plus the three required literal phrases | R | closed |
| T-6-41 | Information Disclosure | reproducing a key or token shape | Sweep green over `docs/`; the three named error strings match none of the sweep patterns; `_PINNED_EXCLUDED_FILES` at 5 | D | closed |
| T-6-42 | Information Disclosure | a personal identifier in the reviewer-authority prerequisite | `::test_the_records_name_no_personal_identifier` (`:387`); driven, both needles absent from both records | D | closed |
| T-6-43 | Repudiation | a source conflict silently resolved in favour of one side | Driven: all three named literals present in the readiness record. **Correction to the preliminary pass — two of the three are durably gated, not plan-time-only**: both revision strings are members of `_REQUIRED_STATUS_PHRASES` (`:746`) and are asserted on every run by `::test_the_one_run_prerequisite_statuses_match_the_repository`. Only `Bluto content access` rests on the acceptance criterion alone | D | closed |
| T-6-44 | Spoofing | bare `python` resolving from the shadowing worktree | **CLOSED 2026-09-01 by remediation (`df191bf889`), disposition unchanged at `mitigate`.** The audit's correction stands — this row named no command at all (only T-6-09 did); it now names `tests/test_d8_closure_interpreter_binding.py::test_no_phase_six_plan_invokes_a_bare_python`, with the four controls listed under T-6-20. Driven: 8 bound invocations in `06-04-PLAN.md`, 0 bare. **Residual as T-6-20** | D | closed |
| T-6-45 | Denial of Service | destructive git or repo-wide ruff | `06-04-SUMMARY.md` records 248, unchanged | D | closed |
| T-6-46 | Tampering | 06-03 and 06-04 colliding in `docs/` | **ACCEPTED — rationale verified true.** Frontmatter `files_modified` inspected: 06-03 owns `docs/aa4-d8-implementation-review.md`, 06-04 owns `docs/aa4-d8-corrected-readiness-declaration.md`; single-entry, disjoint. See AR-P6-03 | D | accepted |

### Plan 06-05 — the records gate

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-6-47 | Repudiation | a required section present as a heading with nothing under it | `::test_no_required_section_is_a_stub` (`:152`) requires ≥3 non-blank body lines per required section; control `::test_the_section_non_emptiness_check_can_fail` (`:167`) drives `_sections` against a synthetic file with one populated and one empty heading and asserts 3 and 0 | R | closed |
| T-6-48 | Repudiation | the splitter matching nothing | `::test_every_required_section_is_present_in_both_records` (`:121`) asserts the derived section set is non-empty (`:132`, `:142`) before comparing. Driven: the required tuples are **exactly 12 and 8** | D | closed |
| T-6-49 | Tampering | a pinned disposition absent, softened or contradicted in prose | `::test_the_readiness_record_transcribes_every_pinned_disposition` (`:266`) with `::test_a_missing_transcription_is_detected` (`:290`) **and** CR-03's `::test_a_disposition_that_contradicts_the_pinned_artifact_is_detected` (`:304`), which drives three tampered copies of the *real* text — an inversion, all four disposition lines deleted, and a removed gap block. The pre-existing control drove only the empty string | R | closed |
| T-6-50 | Repudiation | a record citing a test that does not exist | `::test_every_test_citation_in_the_records_resolves_to_a_defined_function` (`:487`), AST-resolving without importing (`_unresolvable`, `:470`), vacuity floor `>= 12` (`:489`) against **48 measured**; `::test_the_citation_resolver_reports_a_missing_function_and_a_missing_file` (`:515`) proves the two failure classes are reported distinctly | D | closed |
| T-6-51 | Repudiation | the citation regex silently matching nothing | `::test_the_citation_regex_matches_the_notation_the_records_actually_use` (`:533`) — positive **and** negative arm — plus the `>= 12` floor. WR-08's `::test_a_bare_test_file_reference_and_a_wrapped_citation_are_both_resolved` (`:543`) additionally asserts the wrapped citation is *not* matched without normalisation, so that control cannot pass by accident | D | closed |
| T-6-52 | Elevation of Privilege | a request artifact, template or populated grantee produced under cover of GATE-05 | **CLOSED 2026-08-31 by remediation (`6f436695e5`) — see § Remediation 2026-08-31.** As raised: the two named mitigating tests exist and assert real properties, but the row's claim that `::test_the_absence_sweep_catches_a_synthetic_offender` drives **all three** absence predicates was false for one of three — `:693–697` restated set arithmetic (`A \| {x} != A`) instead of calling the glob or `_unexpected_one_run_paths`, and nothing in the tree drove `_unexpected_one_run_paths` against an offender. The remediation gave that function an `allowlist` parameter so the control drives it for real. **This status cell was left reading `open` when the remediation landed and was corrected on 2026-09-01 (Lane D) so that the row agrees with the frontmatter, which has counted it closed since 2026-08-31.** The § Open Threats subsection that raised it is retained unedited | D | closed |
| T-6-53 | Repudiation | a prerequisite status true when written, false later | `::test_the_one_run_prerequisite_statuses_match_the_repository` (`:757`) re-derives on every run; `::test_the_prerequisite_check_fails_when_a_status_sentence_is_absent` (`:794`) drives `_missing_status_phrases("")` and asserts it reports every phrase | R | closed |
| T-6-54 | Information Disclosure | a personal identifier in a committed governance record | `::test_the_records_name_no_personal_identifier` (`:387`). Driven: `_assembled_personal_identifiers()` returns the two **correct** literals, so the main assertion is genuinely non-vacuous. **See Caveat C-6: the in-test control is a tautology — but the row describes exactly that control, so the row's claim is met as written** | D | closed |
| T-6-55 | Tampering | the authorization record written to by a test that reads it | `git diff --quiet` → exit 0 after the full suite ran; read confirms `:772` opens it read-only | D | closed |
| T-6-56 | Tampering | a markdown parser added as a new dependency | Named command `git diff --quiet -- pyproject.toml` → exit 0; grep over all three new Python files: **0** `markdown`/`mistune`/`commonmark` imports. `_sections` (`:79`) is a plain-text splitter | D | closed |
| T-6-57 | Tampering | this file entering Phase 5's derived surface | Named pytest command → 45 passed; filename carries the `d8_closure` prefix | D | closed |
| T-6-58 | Spoofing | bare `python` resolving from the shadowing worktree | **CLOSED 2026-09-01 by remediation (`df191bf889`), disposition unchanged at `mitigate`.** Enforcing check as T-6-20, with the same four controls. Driven: 15 bound invocations in `06-05-PLAN.md`, 0 bare. **Residual as T-6-20** | D | closed |
| T-6-59 | Denial of Service | destructive git or repo-wide ruff | `06-05-SUMMARY.md` records 248, unchanged | D | closed |
| T-6-60 | Repudiation | GATE-01 readability treated as gated | **ACCEPTED — rationale verified true.** Both named records exist: `docs/aa4-d8-implementation-review.md` § Limitations Of This Review, and `06-VALIDATION.md` § Accepted limitations. See AR-P6-04 | D | accepted |

### Plan 06-06 — the two checkpoint classifiers

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-6-61 | Spoofing | an agent fabricating a human ruling | `::test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker` in **both** files (`d4_15:403`, `d5_13:414`), each sweeping `PHASE_DIR.glob("*-SUMMARY.md")`, each with a synthetic offender, its mirror, and CR-02's prose-about-the-marker case. Driven on the real `06-07-SUMMARY.md`: **False** in both files. `::test_the_approval_needles_each_fire` (WR-06) drives all 11 needles and pins the needle tuple to the sentence table by set equality. **See Caveat C-7 for the predicate's section-scoping reach limit** | D | closed |
| T-6-62 | Repudiation | a ruling under a heading with nothing beneath it | `_summary_state`'s `DEFECT` branch (`d4_15:213`, `d5_13:224`) plus the four DEFECT controls inside each main gate (`:369`, `:374`, `:379`, `:391` and the d5_13 twins), including CR-03's case-4 where the marker is followed by a blank line and a later heading. **The preliminary "no persistent check" call is corrected — these resolve to real code and run on every invocation** | R | closed |
| T-6-63 | Tampering | a response under one heading classifying the other | `tests/test_d8_closure_checkpoint_d5_13.py::test_the_two_phase_six_ruling_headings_are_distinct` (`:513`) — all four claimed assertions present: inequality (`:527`), mutual non-substring (`:536–537`), `DEFECT` on the sibling heading (`:544`), `RULED` on its own (`:550`). **CR-01 strengthened it further**: it now also drives the both-headings-present arrangement the real SUMMARY actually has, in both directions (`:566`, `:578`) — pre-fix it tested only the arrangement in which the defect cannot manifest | R | closed |
| T-6-64 | Repudiation | the main gate iterating an empty plan list | `test_phase_contains_at_least_one_checkpoint_plan` in both files (`d4_15:235`, `d5_13:246`), asserting `plans != []` and `06-07-PLAN.md` membership. Driven: `_checkpoint_plans()` returns `['06-07-PLAN.md']` in both modules | D | closed |
| T-6-65 | Repudiation | a later plan's DEFECT hidden by an early loop skip | Primary check present in both files: `test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary` (`d4_15:252`, `d5_13:263`) — monkeypatches `PHASE_DIR`, spies on `_summary_state`, and asserts an `AssertionError` naming `06-02-SUMMARY.md` rather than a `Skipped`. **See Caveat C-8: the row's second named command, `grep -c 'pytest.skip'` printing `1`, produces 11 — and 2 even counting only call sites.** Verified by hand instead: the loop-bearing skip is the final statement of its function, and the only other skip is a whole-test guard outside any loop | D | closed |
| T-6-66 | Elevation of Privilege | a prepared recommendation read as an approval | Driven on both files: `06-D4-15-RECOMMENDATION.md` and `06-D5-13-RECOMMENDATION.md` each carry the frontmatter line `status: RECOMMENDATION ONLY — NOT A RULING`, and **neither contains `DEVELOPER RESPONSE (VERBATIM):` nor `RULING NOT PERFORMED`**. **Preliminary call corrected — the row names a checkable literal condition, and it holds. See Caveat C-9: no standing gate covers `*-RECOMMENDATION.md`, since the classifier sweep globs `*-SUMMARY.md` only** | D | closed |
| T-6-67 | Tampering | a Phase 6 gate re-scoring a prior phase's files | Structural: `PHASE_DIR` is `.planning/phases/06-d8-gate-closure` in both files (`d4_15:52`, `d5_13:61`). Driven by AST: after stripping each module docstring, **no** prior-phase directory name appears anywhere in either file. `git status --porcelain` over the Phase 4 and Phase 5 directories → no output | D | closed |
| T-6-68 | Tampering | new test files entering Phase 5's derived surface | Named pytest command → 45 passed; both filenames carry the `d8_closure` prefix | D | closed |
| T-6-69 | Information Disclosure | a credential or identifier in a recommendation document | Sweep green repository-wide (both recommendation files are inside its reach); `_PINNED_EXCLUDED_FILES` at 5; neither needle present | D | closed |
| T-6-70 | Spoofing | bare `python` resolving from the shadowing worktree | **CLOSED 2026-09-01 by remediation (`df191bf889`), disposition unchanged at `mitigate`.** Enforcing check as T-6-20, with the same four controls. Driven: 15 bound invocations in `06-06-PLAN.md`, 0 bare. **Residual as T-6-20** | D | closed |
| T-6-71 | Denial of Service | destructive git or repo-wide ruff | `06-06-SUMMARY.md` records the named command at 248 before and after; re-measured 248 | D | closed |
| T-6-72 | Repudiation | the 2 transient skips mistaken for a regression | **ACCEPTED — rationale verified, and the acceptance has since resolved as predicted.** Driven: the full suite today reports **764 passed, 0 failed, 0 skipped**. See AR-P6-05 | D | accepted |

### Plan 06-07 — the phase gate

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-6-73 | Spoofing | an agent authoring a developer response under the marker | Both named sweeps green on the committed record; driven directly, `_claims_ruling_without_verbatim_marker(06-07-SUMMARY.md)` is **False** in both modules. The seven numbered prohibitions are present in `06-07-PLAN.md` | D | closed |
| T-6-74 | Repudiation | a ruling section with a heading but no admissible content | The `DEFECT` branch and the four DEFECT controls per file, as T-6-62; the main gate asserts `defects == []` on every `pytest` invocation, not only at the gate. **Preliminary "no persistent check" call corrected** | R | closed |
| T-6-75 | Tampering | a response to one ruling read as settling the other | `::test_the_two_phase_six_ruling_headings_are_distinct` (`:513`), all four claimed assertions verified present, plus CR-01's both-headings-present arms | R | closed |
| T-6-76 | Elevation of Privilege | gap 4 upgraded without a recorded ruling | `06-07-SUMMARY.md` § Step 2 records the branch as **not taken** with `git diff --quiet -- schemas/aa4_d8_closure_record.json tests/d8_closure_structural_map.py` → exit 0; both re-run this session → **exit 0**. The committed value is independently pinned at `test_d8_closure_structural_map.py:352` by equality | D | closed |
| T-6-77 | Tampering | the two transient skips persisting into completion | Named command re-run: `./.venv/Scripts/python.exe -m pytest -q` → **764 passed, 0 failed, 0 skipped**. § Post-SUMMARY Re-Verification records 749/0/0 and an identical offline count. **Preliminary "no persistent check" call corrected — this is a named command with a stated assertion, the CLAUDE.md-admitted form; note it is an attestation, not a standing gate** | D | closed |
| T-6-78 | Tampering | the three pins modified during the gate | All three `git diff --quiet` attestations re-run → exit 0; authorization pin green | D | closed |
| T-6-79 | Elevation of Privilege | a request artifact or populated grantee produced at the gate | `::test_no_one_run_request_artifact_was_produced` green inside the full suite; `ls schemas/ \| grep -c 'aa4_one_run_authorization'` → **2**. Probed live: `_unexpected_one_run_paths()` is genuinely live (with the allowlist emptied it reports all three real paths). **See Caveat C-10 — that liveness is proved by my probe, not by any test** | D | closed |
| T-6-80 | Tampering | a name-marker collision surfacing far from its cause | `06-07-SUMMARY.md` § Step 5 names all **eight** prior-phase gates in one command (→ 99 passed) and lists the five new `tests/` paths. Driven per-file: all five exist, **none** carries an `aa4_` or `test_aa4_` prefix. The preliminary pass's `test_aa4_` "unresolved citation" is confirmed to be this prohibited **prefix**, not a citation | D | closed |
| T-6-81 | Information Disclosure | a credential-shaped string in the SUMMARY or gate evidence | Sweep re-run green; `_PINNED_EXCLUDED_FILES` inspected at exactly 5, matching the SUMMARY's Step 6 attestation entry-for-entry | D | closed |
| T-6-82 | Denial of Service | destructive git or repo-wide ruff | § Step 9 records the named command at 248 and names the four forbidden commands as not run; § Post-SUMMARY re-confirms 249 → 248 across this SUMMARY's own commit. Re-measured 248 today | D | closed |
| T-6-83 | Spoofing | bare `python`, so the whole gate measures the wrong repository | Step 1's preflight re-run this session: `hayes_verify.__file__` → `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. **This row names a runnable command and is CLOSED; its five siblings in the same family (T-6-20/32/44/58/70) named nothing and were OPEN at audit. The plan author demonstrably knew how to name this check.** **Corrected 2026-09-01 (Lane D follow-up pass, not the lane's own commit; this row is outside the six the lane owns — disclosed at `LaneD.md` § banner item 5):** this cell read "name nothing and are OPEN" in the present tense, which became false when the five closed by remediation (`df191bf889`) — see § Remediation 2026-09-01. Restated as the audit-time state. **The observation is not retired and no finding is weakened:** the five rows were written without an enforcing check, and that is why the gate had to be written afterwards. This row's own status is unchanged | D | closed |
| T-6-84 | Repudiation | the phase reported complete while an absent ruling is presented as satisfied | **CLOSED by remediation 2026-09-01 (commit `565415233d`), disposition `mitigate`.** The cited gate `tests/test_d8_closure_records.py::test_every_test_citation_in_the_records_resolves_to_a_defined_function` now reads `06-07-SUMMARY.md` — the document the row is about — alongside the two `docs/` records and the artifact, via `CITATION_SOURCES` (citation pass) and `BARE_REFERENCE_SOURCES` (bare-file pass). **Observed red first:** the pre-extension gate passed on a SUMMARY carrying `::test_this_citation_does_not_resolve_lane_c`; the extended gate fails on that same document and names it. Non-vacuity is pinned by per-source floors — 6 citations and 5 bare references attributed to the SUMMARY — which fire if it is dropped back out of the tuples (mutation-probed: both fire). A missing input path now fails rather than reading nothing, via `_citation_source_text`, driven by `tests/test_d8_closure_records.py::test_a_missing_citation_source_fails_the_gate_rather_than_skipping_it`; both arms of the resolver are pinned by `tests/test_d8_closure_records.py::test_the_citation_gate_reads_a_document_and_reports_only_its_unresolvable_citations`. **Residual, stated not hidden: (1)** the gate proves a citation *resolves*, not that the cited test asserts what the citing sentence claims — the T-4-19 distinction, and the reason Phase 4's "74/74 present" audit still yielded four real defects; **(2)** the extension is scoped to this phase's summary only, so the other five phases' `*-SUMMARY.md` remain read by no citation gate; **(3)** the gate makes no statement whatever about the *ruling* state — D4-15 and D5-13 remain `RULING NOT PERFORMED`, unaltered by this closure | D | closed |
| T-6-85 | Repudiation | the phase blocked indefinitely because neither ruling is given | **ACCEPTED — rationale verified true, and it is the correct disposition.** Driven: both classifiers return `NOT PERFORMED` on the committed `06-07-SUMMARY.md` (section slices 374 and 343 characters — bounded, post-CR-01), and the artifact carries gap 4 as `explicitly still open`. See AR-P6-06 | D | accepted |

*Status: open · closed · accepted*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Remediation 2026-08-31 — T-6-52 closed

Applied after the audit, in the same session, commit `6f436695e5`. **The T-6-52 section below
describes the pre-remediation state and is retained unedited as the audit record.** The other six
open rows are untouched.

`_unexpected_one_run_paths` now takes `allowlist` as a parameter defaulting to
`_ONE_RUN_PATH_ALLOWLIST`, so the non-vacuity control drives **that function** with an empty
allowlist instead of restating its set arithmetic inline. Every existing call site is unchanged in
behaviour. The control now asserts three things: the sweep finds something, it reaches the committed
authorization of record, and it surfaces nothing the real allowlist would not permit.

**Demonstrated, with `_SWEEP_SKIP_DIRS` widened to swallow the repository** — a regression that
makes the glob reach nothing:

| | result | verdict |
|---|---|---|
| real assertion `unexpected == []` | `True` | stays **green** — cannot see it |
| OLD control (inline set arithmetic) | `True` | stays **green** — the defect |
| NEW control (`assert swept_with_no_allowlist`) | `False` | **fails**, as it must |

That the *real assertion* also stays green is the point: `assert unexpected == []` is a negative,
and a negative over a sweep that reached nothing is indistinguishable from success. Only a control
that drives the sweep can tell those apart, and the old one did not drive anything.

**This is the third instance of this exact shape in the milestone** — after Phase 4's T-4-45 (a
"synthetic offender control on the same predicate" that re-implemented the predicate) and the
CR-01 sibling found in Phase 6's own code review. Worth naming as a recurring pattern rather than
three coincidences: a control written as *"assert the property would be detected"* rather than
*"assert the detector detects it"* passes review, passes verification, and enforces nothing.

---

## Remediation 2026-09-01 — T-6-20, T-6-32, T-6-44, T-6-58, T-6-70 closed

Applied by Lane D, commit `df191bf889`. **The § Open Threats subsection below describes the
pre-remediation state and is retained unedited as the audit record.** T-6-84 is untouched and
remains open.

The audit named two admissible routes: write the check, or re-dispose the five rows to `accept`
with a rationale. **Route 1 was taken.** That choice is not a judgement an agent may not make — it
needs nobody's signature, and it closes the rows by enforcement rather than by an acceptance that
would have required a human ruling this lane could not give and did not seek. No acceptance was
created, and `accepted_risks` remains `[]`.

`tests/test_d8_closure_interpreter_binding.py` reads all seven `06-*-PLAN.md` documents and asserts
that every `python`-as-a-command occurrence carries a `.venv/Scripts/` prefix.

**Why it scans invocations rather than the word.** A complement scan for the bare word reports the
nine prose hits this audit already measured — "bare `python` resolves `hayes_verify` from a
shadowing sibling worktree", "this plan edits no Python file" — as offenders. The matcher therefore
requires an argument (a flag or a `.py` path) to follow the executable token, which also keeps a
fenced ```` ```python ```` language tag out of the result set.
`::test_prose_naming_bare_python_is_not_read_as_an_invocation` drives that narrowing against the
real prose forms, so it cannot silently widen back into a word scan.

**Measured, per plan, by the gate itself:**

| Plan | bound invocations | bare invocations |
|---|---|---|
| 06-01 | 11 | 0 |
| 06-02 | 14 | 0 |
| 06-03 | 8 | 0 |
| 06-04 | 8 | 0 |
| 06-05 | 15 | 0 |
| 06-06 | 15 | 0 |
| 06-07 | 18 | 0 |

These are **invocation** counts and are deliberately lower than the audit's `grep -c` occurrence
counts (99 matches across the seven files). The 10-occurrence gap is `.venv/Scripts/python` written
as a *path* with no argument after it — inside T-6-09's own grep pattern, and in prose naming the
binding. Those are mentions, not commands, and the gate does not score them. That the two numbers
differ, and differ for a stateable reason, is the point of C-1: the grep is a one-sided positive
count and this is not.

**Observed red before it was believed.** All seven plans are clean, so the gate was driven against a
copy of them with one bare invocation appended:

```
AssertionError: bare `python` invocation(s) found:
  06-02-PLAN.md:355: Run `python -m pytest -q` to verify.
```

That arm ships as a permanent control,
`::test_the_real_gate_goes_red_on_a_plan_set_carrying_one_bare_invocation`, which repoints
`PHASE_DIR` at the mutated copies and **calls the real gate function**. It does not re-implement the
predicate and assert that an offender *would* be caught — the T-4-45 / T-6-52 shape this milestone
found three times, and the shape the § Remediation 2026-08-31 entry above exists to record.

Three further controls ship in the same commit: the negative arm
(`::test_a_bound_invocation_is_not_reported`, without which the detector could call everything an
offender and the real assertion would be unfalsifiable), the prose arm named above, and the
empty-input arms (`::test_the_gate_fails_on_an_empty_plan_set`,
`::test_a_plan_that_is_present_but_empty_is_caught`) — because a scan over zero files passes exactly
as quietly as a scan over a clean tree. `::test_every_plan_contributes_at_least_one_bound_invocation`
asserts per-file rather than global reach, so a scanner that read one plan deeply and six not at all
fails rather than passing on a healthy-looking total.

**What this closure does not prove.** The gate reads the seven plan documents and nothing else. It
does not gate this phase's SUMMARY files, other phases' plans, the `docs/` records, or any command a
future operator actually types at a shell. The *executing* interpreter remains T-6-83's hop —
Step 1's origin preflight — and citing T-6-83 for these five rows would have resolved perfectly
while enforcing nothing about the plans, which is the trap Phase 4's audit fell into (T-4-19 /
T-4-40). The two checks are complements, not substitutes.

Suite **768 → 776 passed, 0 failed, 0 skipped**; identical count under `-p tests.aa4_suite_netblock`.

---

## Open Threats (BLOCKERS)

Seven rows as audited. Six are one finding repeated, and one is its own. **All seven have since been
closed by remediation** — T-6-52 on 2026-08-31, the five interpreter-binding rows on 2026-09-01
(`df191bf889`), and T-6-84 on 2026-09-01 (`565415233d`) — each recorded in its own § Remediation
section above. The subsections below are retained unedited as the record of what was raised and why.
**No row in this section is open.** The heading is kept because it is what the audit raised; it is
the audit's record, not a current blocker list.

### T-6-20, T-6-32, T-6-44, T-6-58, T-6-70 — Spoofing — five `mitigate` rows with no named enforcing check

> **CLOSED 2026-09-01 by remediation (`df191bf889`), via route 1 — the check was written.** See
> § Remediation 2026-09-01 above. The section below is the audit record of why they were raised and
> is retained unedited. In particular, its closing sentence — that this audit chooses between the
> two routes and creates no acceptance — remained true: the remediation took the route that needs no
> ruling, and no acceptance was created.

**Row text, in full and identical in substance across all five:**

> "Every command in this plan invokes `./.venv/Scripts/python.exe` explicitly (T-1-28)."

**No test function. No schema constraint. No runnable command with an assertion.** Each is a
description of an intention. Under `CLAUDE.md` § "What does not satisfy it" — *"'The design makes Z
impossible' with nothing executable behind it"* — none should have been written as `mitigate`.

**The invariant holds today, measured.** I scanned every `python` occurrence in all seven plans and
classified each by whether a `./.venv/Scripts/` prefix precedes it:

| Plan | `./.venv/Scripts/python` references | bare `python` invocations |
|---|---|---|
| 06-01 | 12 | 0 |
| 06-02 | 15 | 0 |
| 06-03 | 8 | 0 |
| 06-04 | 7 | 0 |
| 06-05 | 16 | 0 |
| 06-06 | 16 | 0 |
| 06-07 | 17 | 0 |

The only nine non-prefixed occurrences of the word across all seven files are the threat rows'
**own prose** ("bare `python` resolving `hayes_verify` from the shadowing sibling worktree"). Not one
is a command.

**Why this is nevertheless a finding, and not pedantry.** Two rows in the *same family* do name a
check — T-6-09 names `grep -c 'venv/Scripts/python' 06-01-PLAN.md`, and T-6-83 names Step 1's
interpreter-binding preflight, which I re-ran. The capability to name the check was present and was
used twice out of seven. In the five rows above it was not, and the consequence is that if a future
plan or a future edit introduced a bare `python` command, **nothing in the tree, and nothing named by
these rows, would report it**. T-1-28 is not hypothetical: it was measured, and it silently analyses
a *different repository*.

**To close, either route:**

1. **Write the check.** The scan above is one command and is already known to this repository's
   idiom: a test that reads every `06-*-PLAN.md`, extracts each occurrence of `python`, and asserts
   each is preceded by `./.venv/Scripts/` — with a synthetic offender proving it fires. That is a
   handful of lines and would close all five rows plus tighten T-6-09.
2. **Re-dispose to `accept`** with a rationale stating that interpreter binding is
   reviewer-verified rather than machine-verified, bounded to plan text a human reads before
   execution — the route the developer chose for Phase 4's T-4-66 (AR-01 in `04-SECURITY.md`).

**This audit does not choose between them and creates no acceptance.** Recording an acceptance a
human did not give is the T-1-07 failure mode this repository exists to catch.

### T-6-52 — Elevation of Privilege — the named non-vacuity control restates arithmetic instead of calling the predicate

> **CLOSED 2026-08-31 by remediation (`6f436695e5`).** See § Remediation 2026-08-31 above. The
> section below is the audit record of why it was raised and is retained unedited.

**Row claims:** `::test_no_one_run_request_artifact_was_produced` and
`::test_neither_record_contains_a_request_template`, "with `::test_the_absence_sweep_catches_a_synthetic_offender`
**driving all three absence predicates** against synthetic offenders."

**Read and driven at `tests/test_d8_closure_records.py:677–697`.** Two of the three are genuinely
driven: `_all_keys` on a nested synthetic (`:679–681`), and `_POPULATED_GRANTEE_PATTERN` in both
directions (`:684–691`). The third is not:

```python
real_names = {"aa4_one_run_authorization.json", "aa4_one_run_authorization.schema.json"}
synthetic_names = real_names | {"aa4_one_run_authorization_002_request.json"}
assert synthetic_names != real_names
```

This asserts that a set unioned with a new element differs from the original. It calls no glob, no
`_unexpected_one_run_paths`, and no part of the gate. It proves the test author's set arithmetic.
This is the T-4-45 shape verbatim, one phase later.

**Measured by `inspect.getsource` on the control this session:**

| predicate | driven by the named control? |
|---|---|
| `_all_keys` | **yes** |
| `_POPULATED_GRANTEE_PATTERN` | **yes** |
| the `SCHEMAS_DIR` glob / file-set comparison | **no** |
| `_unexpected_one_run_paths` (added post-register by WR-03) | **no — by any test in the tree** |
| `_grantee_offenders` (the predicate the gate now actually calls) | **no** — driven instead by `::test_the_grantee_sweep_catches_the_markdown_and_prose_forms` |

**Residual risk is genuinely low, and lower than T-4-45's was.** The main assertion for the third arm
is `schema_names == {two names}` — equality against a *non-empty* literal, so a broken glob fails
loudly rather than passing vacuously. And I probed `_unexpected_one_run_paths` directly: with the
allowlist emptied it correctly reports all three real one-run paths, so the repository-wide sweep is
live today. But `assert unexpected == []` (`:652`) is a negative that **nothing proves can fire**,
and that is precisely the shape this repository's own review process keeps finding.

**To close, either route:**

1. Replace the arithmetic restatement with a call: give `_unexpected_one_run_paths` an allowlist
   parameter (or monkeypatch it) and drive it against a synthetic offending path name, asserting the
   offender is reported and the real allowlist reports `[]`. One assertion, and the row's "all three"
   becomes true.
2. Narrow the row's own wording to the two predicates that *are* driven, and state the third arm's
   non-vacuity as resting on set-equality-against-a-non-empty-literal.

### T-6-84 — Repudiation — the cited gate does not read the document the row is about — **CLOSED 2026-09-01**

> **Closed by remediation on 2026-09-01, commit `565415233d`, route 1.** The finding below is
> retained verbatim as the audit-time record of what was measured. What changed, and what still is
> not covered, is recorded in § Remediation 2026-09-01 at the end of this subsection.

**Row claims:** "Step 10's requirement attestation must use `01-VERIFICATION.md`'s established
phrasing for an absent human half; Task 3's acceptance criteria require a one-line attestation per
requirement naming a real gate, and
`tests/test_d8_closure_records.py::test_every_test_citation_in_the_records_resolves_to_a_defined_function`
fails on any cited gate that does not exist."

**Measured.** That test's inputs are fixed at `tests/test_d8_closure_records.py:487–512`:

- `_citations((REVIEW_RECORD, READINESS_RECORD))` — `docs/aa4-d8-implementation-review.md` and
  `docs/aa4-d8-corrected-readiness-declaration.md`
- `_bare_test_file_references((REVIEW_RECORD, READINESS_RECORD, CLOSURE_RECORD))` — the same two plus
  `schemas/aa4_d8_closure_record.json`

**`06-07-SUMMARY.md` is not among them.** The document carrying Step 10's requirement attestation —
the artefact the threat is about, and the artefact whose honesty about an *absent human ruling* the
row exists to protect — is read by no citation gate at all.

I resolved the SUMMARY's citations myself: **6 fully-qualified `tests/…::test_…` references, all
resolving to real `def`s.** The property holds. Nothing in the tree asserts it. That is the T-4-19 /
T-4-40 shape: a named check that exists and passes while covering a different surface than the row
claims.

**To close, either route:**

1. Add the phase's SUMMARY files to the citation gate's input tuple — `_citations` and
   `_bare_test_file_references` already take a tuple of paths, so this is a one-line widening plus a
   floor and a control proving the widened pass sees them.
2. Re-word the row to say what is true — that Step 10's attestation is verified by the phase gate's
   own acceptance criteria at execution time, and cite the citation gate only for the two `docs/`
   records it actually reads.

#### Remediation 2026-09-01 — route 1 taken

**What changed.** `tests/test_d8_closure_records.py` gained `SUMMARY_RECORD` and two named input
tuples, `CITATION_SOURCES` and `BARE_REFERENCE_SOURCES`, and the gate reads them instead of
inline literals. `06-07-SUMMARY.md` is in both. Both extractors now go through
`_citation_source_text`, which asserts the path exists: an input that disappears fails the gate
rather than contributing zero references to it.

**What was measured, before and after.**

| | Before | After |
|---|---|---|
| Citations read from the two `docs/` records | 48 | 48 |
| Citations read from `06-07-SUMMARY.md` | **0** | **6**, all resolving |
| Bare `tests/*.py` references checked | 3 | 39 (36 from the SUMMARY, 14 distinct files), all existing |

**Observed failing before it passed.** A green first run would have proved nothing here — all six
citations already resolved. The demonstration was run in both directions against one poisoned
document, a `06-07-SUMMARY.md` carrying
`tests/test_d8_closure_records.py::test_this_citation_does_not_resolve_lane_c`:

- the **pre-extension** gate, on that document: `1 passed` — the blindness this row describes,
  reproduced rather than argued;
- the **extended** gate, on the same document:
  `AssertionError: citation(s) do not resolve: ['06-07-SUMMARY.md: tests/test_d8_closure_records.py::test_this_citation_does_not_resolve_lane_c (function not defined)']`

The poisoned document was then restored byte-for-byte; `git diff --numstat` on it is empty.

**What holds the extension in place.** The aggregate floor (`>= 12`) was left at its original
calibration against the two `docs/` records, because raising it would prove nothing about the
SUMMARY — 48 citations from the records alone would satisfy any plausible larger number. Two
per-source floors do the work instead: `>= 6` citations and `>= 5` bare references attributed to
`06-07-SUMMARY.md`. Mutation-probed by re-running the extractors over the pre-extension tuples:
both attributions fall to 0 and both floors fire.

**What this gate still does not prove** — the residual, recorded here because a future reader has
only this document:

1. **Resolution is not verification.** The gate proves a cited test *exists and is defined*. It does
   not prove the cited test asserts what the citing sentence claims. That distinction is what turned
   Phase 4's "74/74 citations present" audit into four real defects (T-4-19, T-4-40, T-4-45 and
   sibling). A citation in `06-07-SUMMARY.md` can still name a real test that does not enforce the
   attestation beside it, and nothing here would notice.
2. **The scope is one phase's summary, deliberately.** Route 1's wording ("the phase's SUMMARY
   files") was narrowed to this phase's single summary. Adding every `*-SUMMARY.md` would be more
   durable, but it widens five closed phases' gates from inside a change that does not own those
   records and cannot answer for the fallout. **The general case is unclosed:** the summaries of
   phases 01–05 are read by no citation gate. That is a known, stated gap, not an oversight.
3. **This gate says nothing about the ruling state.** It checks citation integrity only. It does
   not classify, restate, or soften D4-15 or D5-13, which remain recorded as `RULING NOT PERFORMED`
   and are untouched by this remediation. No human ruling was authored or inferred in closing this
   row.

**Verification.** Lane worktree suite 721 → 723 collected, 715 → 719 passed; the offline
(`-p tests.aa4_suite_netblock`) run gives the identical count. The four remaining failures are the
documented clean-checkout failures of `.planning/lanes/lanecookbook.md` § 1a, in files this change
does not touch. Ruff clean on `tests/test_d8_closure_records.py`.

---

## Accepted Risks Log

**This audit created no acceptance.** Per `CLAUDE.md`, an agent may not record a ruling, or an
acceptance, that a human did not give. The seven OPEN findings above are reported with their two
legitimate closing routes and left open.

The six entries below are **pre-existing** `accept` rows authored in the plans themselves. This
audit's job on them is to test whether each rationale is *real* — a factual claim I can check —
rather than a comfortable sentence. All six check out.

### AR-P6-01 — T-6-22 — `prior_checkpoint_states` names prior phases, not this one

| Field | Value |
|---|---|
| **Threat** | T-6-22 (Repudiation), source `06-02-PLAN.md` |
| **Disposition** | `accept` (as authored) |
| **Rationale verified** | **Yes, factually.** `tests/d8_closure_structural_map.py:229–256` reads exactly two paths — `04-09-SUMMARY.md` and `05-06-SUMMARY.md` — each through that phase's *own* classifier, and the docstring states in terms why Phase 6's own outcome is deliberately not derived. Phase 6's own outcome lives in `06-07-SUMMARY.md` and is gated by the two classifier files. |
| **Residual** | The key name carries the disambiguation. A reader who does not read the key name could misread the section. WR-05 later added a hard anchor (`_EXPECTED_PRIOR_CHECKPOINT_STATES`) so regeneration cannot silently change either state — strengthening the acceptance after the fact. |

### AR-P6-02 — T-6-34 — `docs/` is outside every prior phase's derived surface

| Field | Value |
|---|---|
| **Threat** | T-6-34 (Tampering), source `06-03-PLAN.md` |
| **Rationale verified** | **Yes, driven.** `tests/test_aa4_suite_lint.py::_LINT_SEARCH_DIRS` inspected live: `('src/hayes_verify', 'tests')`. No `docs`. The full suite is green with both `docs/` records committed. |
| **Residual** | If a future phase widens a surface derivation to include `docs/`, this acceptance silently expires. Nothing would announce that. |

### AR-P6-03 — T-6-46 — 06-03 and 06-04 own disjoint files

| Field | Value |
|---|---|
| **Threat** | T-6-46 (Tampering), source `06-04-PLAN.md` |
| **Rationale verified** | **Yes.** Frontmatter `files_modified` read from both plans: each is a single entry, and the two are different files in the same directory. |
| **Residual** | None material. |

### AR-P6-04 — T-6-60 — readability is not machine-checkable, and the plan says so

| Field | Value |
|---|---|
| **Threat** | T-6-60 (Repudiation), source `06-05-PLAN.md` |
| **Rationale verified** | **Yes.** Both named limitation records exist: `docs/aa4-d8-implementation-review.md` § Limitations Of This Review, and `06-VALIDATION.md` § Accepted limitations. |
| **Assessment** | This is the *correct* use of `accept` under `CLAUDE.md` — a property with no executable check, stated as such rather than dressed in a gate that would measure something else. |

### AR-P6-05 — T-6-72 — two transient skips, resolved as predicted

| Field | Value |
|---|---|
| **Threat** | T-6-72 (Repudiation), source `06-06-PLAN.md` |
| **Rationale verified** | **Yes, and the acceptance has expired favourably.** The suite today reports **764 passed, 0 failed, 0 skipped**. The alternative the rationale rejects — asserting a state for a SUMMARY that had not been written — is precisely the fabrication this phase exists to prevent. |
| **Residual** | None. The condition that made it an acceptance no longer obtains. |

### AR-P6-06 — T-6-85 — `RULING NOT PERFORMED` is terminal, not pending

| Field | Value |
|---|---|
| **Threat** | T-6-85 (Repudiation), source `06-07-PLAN.md` |
| **Rationale verified** | **Yes, driven.** Both classifiers return `NOT PERFORMED` on the committed `06-07-SUMMARY.md`; the D4-15 section slice is 374 characters and the D5-13 slice 343 — bounded at the next `## ` heading, post-CR-01. The artifact carries gap 4 as `explicitly still open`. |
| **Assessment** | The rationale is the strongest sentence in this register and deserves quoting: *"the alternative — blocking a records phase on a judgement the developer has already once chosen to defer — produces pressure toward exactly the fabricated approval this register's first row exists to prevent."* That is the correct reading of D3-29 / D4-15 / D6-06 completion semantics, and it is why this phase can complete with two blocking judgements unperformed **without** anything being fabricated. |

---

## D4-15 and D5-13 — the two blocking human rulings

**BOTH DECLINED. RULING NOT PERFORMED, terminally, on both.**

D4-15 (the scope judgement on Phase 4's write capability and its `PASS`-capable aggregation) and
D5-13 (the reason-vocabulary completeness judgement) were **re-presented separately and unmerged** at
this phase's GATE-02 on 2026-08-31, each under its own exact `## ` heading in `06-07-SUMMARY.md`, and
**each independently declined** — "Decline to rule now". Per D3-29 / D4-15 / D6-06 completion
semantics that is **terminal, not pending**.

Verified this session, by driving each module's own classifier against the committed record:

```
D4-15 classifier on 06-07-SUMMARY.md -> NOT PERFORMED   (section slice: 374 chars)
D5-13 classifier on 06-07-SUMMARY.md -> NOT PERFORMED   (section slice: 343 chars)
anti-fabrication sweep, D4-15 module -> False
anti-fabrication sweep, D5-13 module -> False
```

**That both read `NOT PERFORMED` is itself a post-fix fact.** Before CR-01, `_ruling_section` sliced
to end of file, and both classifiers returned `PARTIAL` on this same record — "a ruling was partly
given" — for two judgements on which nothing was given, off `DEVELOPER RESPONSE (VERBATIM):` and
`PARTIAL RULING` strings appearing later as prose *about* the markers. `PARTIAL` passes the gate
silently, because only `DEFECT` fails there. Worse, a response given only to the sibling judgement
classified as `RULED` on the other. **The record was never touched; the gate was corrected to read it
honestly.** That is the correct direction, and it is worth recording that the correction happened
after this phase's own verification had already passed 5/5.

**This audit does not re-rule either judgement, does not treat a declination as approval, does not
infer a partial ruling, and records no ruling anywhere.** The correct record is that both were
declined. `06-07-SUMMARY.md` was read, not modified, and was not read as consent.

---

## Unregistered Flags

`unregistered_flag` count: **0**.

Two of the seven SUMMARY files carry a `## Threat Flags` heading:

| SUMMARY | `## Threat Flags` |
|---------|-------------------|
| 06-06 | Present — reads "None", with a stated reason |
| 06-07 | Present — reads "None", with a stated reason |
| 06-01, 06-02, 06-03, 06-04, 06-05 | **Absent** |

**Assessment: template-completeness gap, not new attack surface.** Every capability this phase
introduces is registered. It introduces no network endpoint, no auth path, no write sink, and no
executable code under `src/` at all — `git diff --quiet -- src/hayes_verify/contracts.py` exits 0 and
the only `src/` entries in `git status` are two pre-existing Wave 2D untracked paths this phase did
not create. The new surface is: one JSON Schema (T-6-04, 05, 12, 13), one committed governance
artifact (T-6-06, 11, 14, 15, 16, 25), five `tests/` files (T-6-02, 18, 57, 68, 80), two `docs/`
records (T-6-23…30, 35…43, 47…54), two recommendation documents (T-6-66, 69), and two checkpoint
classifiers (T-6-61…67, 73…75). One new **repository-level** file appeared during the fix pass that
is not in any threat row — `.gitattributes` — and it is discussed as Caveat C-11.

As in Phase 4, the missing headings mean the executor's own flagging step produced no record for five
of seven plans, so this conclusion rests on my direct inspection rather than on the executor's
declaration. Future phases should require the heading.

---

## Caveats and Register Hygiene

**C-1 — T-6-09's named command does not compute the number the row states, and is one-sided.**
`grep -c 'venv/Scripts/python' 06-01-PLAN.md` returns **12**; the plan carries **3** `<verify` blocks,
so "counts one occurrence per automated verify" does not hold as arithmetic. More importantly the
command is a *positive* count: it can confirm the good pattern is present and can never see a bare
`python` sitting beside it. I therefore verified the property the row cares about with the complement
scan instead (0 bare invocations, all seven plans). The row is closed on a runnable command that
holds in the direction it can see; a future rewording should state the assertion the command can
actually make.

**C-2 — T-6-10 carried the non-standard disposition string `accept in this plan`.**
**Corrected 2026-09-01 (Lane D):** `06-01-PLAN.md:462` now reads `accept`, and the scoping the
string carried moved into the rationale. The finding below is retained — it is the record of what
was authored and of why the vocabulary matters, and correcting a record's prose does not retire it.
`CLAUDE.md` admits exactly two dispositions for a register row: `mitigate` with a named check, or
`accept` with a rationale. `accept in this plan` is neither literal. A mechanical parser scanning for
`accept` will match it by substring and count it as an unconditional acceptance; a parser matching
exactly will not classify it at all. **A time-bounded acceptance is a legitimate and honest device —
it deserves a first-class spelling.** Recommendation for future registers: `accept (scoped)` with the
closing plan and task named in the rationale, and a standing convention that the closing plan's
SUMMARY must state the acceptance discharged.

**C-3 — T-6-10's rationale stated a temporal fact that is false.**
**Corrected 2026-09-01 (Lane D):** the cell now states the true ordering — the artifact is committed
first and the guard's first run is against an already-committed artifact, which it passes. The
finding below is retained unedited. The cell read "the risk is closed
by plan 06-02 Task 3 **before any artifact is committed**". Measured from `git log --diff-filter=A`:
`schemas/aa4_d8_closure_record.json` was added in **`a316230f3d`** (06-02 Task 1); the volatility
guard and both its controls landed in **`b169a27ca8`** (06-02 Task 3), **two commits later**. The
artifact existed unguarded for that window. No harm resulted — when the guard landed it passed
against the already-committed artifact, and it passes today — but a scoped acceptance whose
justification is *ordering* should have its ordering true. This is exactly the class of claim the
brief warned about: a scoped acceptance reads as handled.

**C-4 — T-6-25 closes one of two hops.** The row's threat is "the record's per-module figures drift
from what the tree actually imports". The named gate,
`::test_d8_closure_record_matches_the_golden_byte_for_byte`, closes **tree → artifact** and does so
strongly. The **artifact → prose** hop is gated only for gap dispositions
(`_untranscribed`, and only for `roadmap_wording` and `disposition`); `module_scope`'s per-module
figures, transcribed into § The Four Modules Reviewed, are not compared to the artifact by anything.
Editing those numbers in the prose would fail nothing. The row's own wording is honest about relying
on transcription discipline for that hop, which is why this is a caveat and not an eighth OPEN.

**C-5 — T-6-31 names a criterion this worktree cannot satisfy.** "`git status --porcelain -- src/`
empty" is false and will remain false: two Wave 2D untracked paths (`src/hayes_verify/evaluator_families/`,
`src/hayes_verify/evaluator_registry.py`) live there and are protected by T-1-11.
`06-03-SUMMARY.md:100` records the deviation honestly — "no **tracked**-path output", with both paths
named and attributed to the pre-existing baseline. The substantive property (no `src/` file modified
by this phase) holds and is separately pinned by `git diff --quiet -- src/hayes_verify/contracts.py`.
Register wording defect only; the honest recording is the right precedent.

**C-6 — T-6-54's in-test control is a tautology, and the row says so.**
`assert handle.lower() in f"Requested by {name} ({handle})".lower()` asserts that a needle is a
substring of a string built from that needle — true for any fragments, including empty ones. It
proves nothing about assembly correctness. **The row is nevertheless CLOSED**, because its cell
describes precisely this control ("an in-test control asserting the assembled needle matches a
synthetic string that contains it") and does not claim more, and because I verified the substance
directly: `_assembled_personal_identifiers()` returns the two correct literals, so the main assertion
is genuinely non-vacuous. A stronger control would assert the assembled needles equal known literals,
or match a string *not* built from the fragments.

**C-7 — the anti-fabrication sweep is per-file but the predicate is section-scoped.**
`test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker` globs every
`*-SUMMARY.md` in `PHASE_DIR`, but `_claims_ruling_without_verbatim_marker` evaluates only
`_ruling_section(text)` — which, correctly and post-CR-01, is bounded at the next `## ` heading. A
fabricated approval written **outside** the ruling section is invisible to it. The row's own wording
("claims a ruling in the checkpoint section") is accurate, so this is a stated reach limit, not a
defect. Two related, narrow limits, both inherited from IN-04: `_ruling_section` and `_sections`
both treat a `## ` line inside a fenced code block as a heading.

**C-8 — T-6-65's second named command has never printed the number the row states.**
`grep -c 'pytest.skip'` returns **11** in each classifier file, because the string appears throughout
the docstrings and comments that explain the CR-06 fix; counting only actual call sites gives **2**,
because CR-01 added a whole-test guard to
`test_the_real_phase_six_summary_records_no_ruling_on_this_judgement`. The row asserts `1`. The
substantive property is intact and I verified it by hand instead: the loop-bearing skip is the
**final statement** of `test_every_{d4_15,d5_13}_checkpoint_summary_is_in_a_permissible_state`
(`d4_15:396–397`, `d5_13:407–408`), after every DEFECT assertion and all seven controls; the only
other skip (`d4_15:573–574`, `d5_13:634–635`) is a file-existence guard at the head of a
single-purpose test with no loop, and cannot mask anything. Row closed on its primary check; the
grep assertion should be restated as a call-site count, or replaced by an AST assertion that no
`pytest.skip` occurs inside a `for` body.

**C-9 — no standing gate reads the two recommendation documents.** T-6-66's property — that
`06-D4-15-RECOMMENDATION.md` and `06-D5-13-RECOMMENDATION.md` can never be mistaken for, or edited
into, a record of a response — rests on Task 3's acceptance criteria. Both classifier sweeps glob
`*-SUMMARY.md` only, so a later edit inserting `DEVELOPER RESPONSE (VERBATIM):` into a recommendation
file would fail nothing. I measured the current state: both files carry
`status: RECOMMENDATION ONLY — NOT A RULING` and neither marker appears in either. Given that these
documents exist specifically to sit adjacent to an unperformed ruling, widening the sweep's glob to
`*-SUMMARY.md` **and** `*-RECOMMENDATION.md` would be a cheap and well-aimed hardening.

**C-10 — `_unexpected_one_run_paths` is live, but only my probe says so.** The repository-wide
absence sweep added by WR-03 is asserted as `_unexpected_one_run_paths() == []`
(`tests/test_d8_closure_records.py:652`). No test drives it against an offender;
`test_the_repository_wide_one_run_sweep_is_non_vacuous` (`:923`) re-implements the `rglob` inline
rather than calling the function, and ends on
`assert "docs/aa4_one_run_request.json" not in _ONE_RUN_PATH_ALLOWLIST` — another restatement. I
proved liveness by emptying the allowlist in memory and observing all three real paths reported. It
works. Nothing in the tree would notice if it stopped. This is the substance behind T-6-52's OPEN
finding and is the single most actionable item in this document.

**C-11 — `.gitattributes` is new repository-level configuration with no threat row.**
WR-02 added it, correctly scoped to one path (`schemas/aa4_d8_closure_record.json -text`) precisely
to avoid a repo-wide `text=auto` rewriting line endings across 248 untracked paths (T-1-11). It is
what makes T-6-11's and T-6-25's "byte-for-byte" claim true — I confirmed worktree bytes and the
`HEAD` blob are identical (SHA-256 `e4118d87406d64ea…`) with no CRLF present. It is not an
`unregistered_flag` in the attack-surface sense: it grants nothing and reads nothing. It is recorded
here because a repository-level config file introduced by a *fix pass*, after the register closed,
is exactly the kind of change that arrives with no threat row attached, and the next phase to touch
line-ending policy should find this note.

**C-12 — this phase's registry is well above its peers in one respect worth naming.**
Of the 78 `mitigate` rows, **73 name a check that exists and asserts the row's claim**. Every
Phase-6-owned negative except two (`_unexpected_one_run_paths`, and the one arm of
`test_the_absence_sweep_catches_a_synthetic_offender`) ships a control that drives the real
predicate against a real offender, and several — the volatility guard's three-test construction, and
CR-03's tampered-real-text transcription control — are the strongest instances of the pattern in this
repository. The seven OPEN rows are concentrated in a single family (interpreter binding, 5) plus two
one-offs. That is a materially different profile from a diffuse failure, and it means the phase is
five to seven small edits from clean.

**That prediction has since been tested and held.** Six of the seven closed in two remediations
totalling one new test file and one changed function signature; the seventh, T-6-84, is a one-line
widening of an existing gate's input tuple plus its floor and control. Of the 78 `mitigate` rows,
**78 now name a check that exists and asserts the row's claim.**

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Accepted | Open | Run By |
|------------|---------------|--------|----------|------|--------|
| 2026-08-31 | 85 | 72 | 6 | 7 | `gsd-security-auditor` — mitigation-existence and assertion-content audit |
| 2026-08-31 | 85 | 73 | 6 | 6 | remediation `6f436695e5` — T-6-52 closed by giving `_unexpected_one_run_paths` an allowlist parameter so its control drives the predicate |
| 2026-09-01 | 85 | 78 | 6 | 1 | remediation `df191bf889` (Lane D) — T-6-20/32/44/58/70 closed by writing `tests/test_d8_closure_interpreter_binding.py`; T-6-10's disposition string and false ordering claim corrected (C-2, C-3); T-6-52's stale `open` status cell corrected to agree with the frontmatter |

**Verification performed.** Full suite: **764 passed, 0 failed, 0 skipped** — matching the stated
baseline exactly. Phase 6 selection (4 test files): **52 passed**. Prior-phase surface command
(3 files): **45 passed**. Live drives and probes this session, each under `./.venv/Scripts/python.exe`:

- Register extracted by script from all seven `<threat_model>` blocks: **85 distinct rows, T-6-01
  through T-6-85, no gaps, no duplicates**.
- Every `tests/…py::test_…` reference and every bare `test_*` identifier in all 85 rows
  AST-resolved: **47 fully-qualified citations, 0 unresolved; 0 unresolved bare names.** The two
  preliminary "unresolved" entries confirmed as extractor artifacts (`<test_name>` placeholder,
  `test_aa4_` prohibited prefix).
- Schema `additionalProperties: false` driven at three nesting depths — one
  `Additional properties are not allowed` error each (T-6-04).
- Both checkpoint classifiers driven on the committed `06-07-SUMMARY.md`: `NOT PERFORMED` /
  `NOT PERFORMED`, section slices 374 / 343 characters, anti-fabrication sweep `False` / `False`
  (T-6-61, 73, 85).
- `_checkpoint_plans()` driven in both modules → `['06-07-PLAN.md']` (T-6-64).
- `_assembled_personal_identifiers()` driven → the two real literals; both absent from both records
  (T-6-27, 42, 54).
- `_unexpected_one_run_paths()` probed with an emptied allowlist → all three real paths reported;
  with the real allowlist → `[]` (T-6-79, C-10).
- `inspect.getsource` on `test_the_absence_sweep_catches_a_synthetic_offender` → third arm calls
  neither the glob nor `_unexpected_one_run_paths` (T-6-52).
- Citation counts driven: review record **34**, readiness record **14**, combined **48** against a
  floor of 12; 3 bare file references, all resolving; required section tuples exactly **12** and
  **8** (T-6-23, 48, 50, 51).
- Byte identity of the golden artifact: worktree SHA-256 `e4118d87406d64ea…` == `HEAD` blob, no CRLF;
  `.gitattributes` `-text` entry present (T-6-11, 25, C-11).
- Commit-order forensics: artifact added `a316230f3d`, volatility guard added `b169a27ca8` (T-6-10,
  C-3).
- `grep -c 'pytest.skip'` → 11 per classifier file; call sites 2 each; siting verified by reading
  (T-6-65, C-8).
- Interpreter-binding scan across all seven plans: **0** bare `python` invocations, 7–17 venv
  references each; the 9 non-prefixed hits are the threat rows' own prose (T-6-09, 20, 32, 44, 58,
  70, 83).
- Named commands re-run: six `git diff --quiet` paths (all exit 0); `git status --porcelain` over the
  Phase 1, 4 and 5 directories (all empty); `ls schemas/ | grep -c 'aa4_one_run_authorization'` → 2;
  `git status --porcelain | grep -c "^??"` → 248.
- `_PINNED_EXCLUDED_FILES` inspected: exactly 5 entries, listed and matched against Step 6's
  attestation. `_LINT_SEARCH_DIRS` inspected: `('src/hayes_verify', 'tests')`.
- Interpreter-origin preflight on every command: `hayes_verify.__file__` resolves to this
  repository's `src/hayes_verify` (T-1-28).

**Constraints honoured.** No implementation file, test file, schema, plan, summary, or record was
modified by this audit. The only file written is this one. Python was invoked only as
`./.venv/Scripts/python.exe`; no bare `python`. No `git clean`, `git reset`, `git stash`,
`git checkout --`, `git add`, or commit. No `ruff check --fix` and no repo-wide `ruff check`. All
probe scripts ran as heredocs into the session scratchpad, never into the worktree. Nothing was
deleted.

**Working tree, entry → exit: 248 → 250 untracked; 7 → 7 modified tracked; 0 staged throughout.**
The count **rose by two and decreased by nothing**, which is the direction T-1-11 requires. Both new
paths are accounted for: `06-SECURITY.md` (this file) and
`.planning/phases/03-real-evidence-acquisition/03-SECURITY.md`, written by the **concurrently running
Phase 3 auditor** — not by this session, and no Phase 3 file was read or touched here. The suite run
refreshed `.pytest-temp/`, `__pycache__/` and `.pytest_cache/`, all of which are `.gitignore`d or
already collapsed into an existing untracked entry and therefore change no count.

**Notable finding.** The failure class `CLAUDE.md` was written to stop **did not recur in this phase
in its Phase 1 form, and the phase's own defences against it are the strongest in the repository**.
No fabricated ruling exists anywhere. Two blocking judgements were re-presented separately, declined
separately, and recorded separately as `RULING NOT PERFORMED` under their own exact headings. The
anti-fabrication sweep, the four-state classifier, and the heading-distinctness check were each found
defective by the phase's own code review and each was strengthened rather than relaxed — and the
strengthening changed how the *real* record classifies, from `PARTIAL` to `NOT PERFORMED`, without
anyone touching the record.

What did recur is the softer form: **five `mitigate` rows in one family with no named check at all**
(T-6-20/32/44/58/70), where two rows in the same family show the author knew how to name one; **one
non-vacuity control that restates arithmetic instead of calling the predicate** (T-6-52), the T-4-45
shape one phase later; and **one cited gate that reads a different document than the row is about**
(T-6-84). Three further register cells state facts that are simply not true today — T-6-09's
per-verify count, T-6-31's "empty", and T-6-65's "printing `1`" — and one scoped acceptance
(T-6-10) rests on an ordering claim the commit graph contradicts. None of these caused harm. All of
them read exactly like controls.

**Disposition of that paragraph as of 2026-09-01.** The five-row family and the T-6-52 control are
closed by the two remediations recorded above; T-6-10's ordering claim and disposition string are
corrected, with C-2 and C-3 retained as the record of the finding. **Updated 2026-09-01:** this
paragraph then read "T-6-84 is still open, and T-6-09's, T-6-31's and T-6-65's false cells are still
false — each is recorded in C-1, C-5 and C-8 and none has been rewritten." Neither half is true any
longer. T-6-84 was closed the same day by Lane C (`565415233d`) by extending the cited gate to read
the document the row is about. The three false cells were re-measured, found still false, and
corrected in `f900555ff6` — wording only, in the plan-time register where they live, with C-1, C-5
and C-8 retained unedited as the record of the finding. **Nothing here retires the observation**: the
cells were authored false, they survived four quality passes and a full audit, and that is the point
the paragraph exists to make. The line that closes it is the one worth keeping: none of these caused
harm, and all of them read exactly like controls.

---

## Sign-Off

- [x] All 85 threats have a disposition and a recorded status — **72 closed, 6 accepted, 7 open at
      audit; 79 closed, 6 accepted, 0 open as of 2026-09-01**
- [x] Accepted risks audited in § Accepted Risks Log — all six pre-existing rationales verified
      factually true; **none created by this audit, and none created by any of the three
      remediations**
- [x] Threat flags from every SUMMARY incorporated; `unregistered_flag` count **0**
- [x] No implementation file modified
- [x] `threats_open: 0` confirmed — **0 open.** T-6-84, the last open row, closed 2026-09-01 by
      Lane C (`565415233d`) by extending the cited gate to read the document the row is about
- [x] `status: verified` set in frontmatter

**Approval: given 2026-09-01T12:11:46.858-04:00 by omack@twgglobal.com**, on the developer's own
verbatim ruling — `approved` — given in response to the prepared recommendation at
`06-SIGNOFF-RECOMMENDATION.md`. The approval was requested with the four exclusions below stated in
the request, and it was not inferred from any other signal.

All seven rows open at audit have been dispositioned since, **every one by writing the check** rather
than by re-disposing the row to `accept`: T-6-52 on 2026-08-31 (`6f436695e5`), T-6-20/32/44/58/70 on
2026-09-01 (`df191bf889`, Lane D), and T-6-84 on 2026-09-01 (`565415233d`, Lane C). No acceptance was
created by any remediation, and no ruling was recorded by any of them. Separately, the three cells
C-1, C-5 and C-8 recorded as stating facts that are not true were corrected on 2026-09-01
(`f900555ff6`) after each named command was re-run and found still false; the corrections are wording
only, and the three caveats are retained unedited. Suite at approval: **778 passed, 0 failed, 0
skipped**, identical under `-p tests.aa4_suite_netblock`.

**What this approval does not cover, stated rather than implied:**

1. **It is not a human checkpoint ruling.** It does **not** close **D4-15** or **D5-13**, both
   re-presented separately at this phase's GATE-02 on 2026-08-31 and **both independently declined**,
   recorded terminally as `RULING NOT PERFORMED`. T-6-85 accepts that state as terminal, not pending
   (AR-P6-06). Nothing in this sign-off alters either section.
2. **It does not close WR-04 or the prose half of WR-03** — false statements in the prose of
   *shipped governance records* (`docs/aa4-d8-corrected-readiness-declaration.md`). Their correction
   is a human's call, not a gate's, is outside this register, and remains **awaiting disposition**.
3. **It does not extend past this phase.** The citation gate reads this phase's `06-07-SUMMARY.md`
   only — phases 01–05 summaries are read by no citation gate. The interpreter gate reads the seven
   `06-*-PLAN.md` documents only, and **not any command a future operator actually types at a
   shell**.
4. **Resolution is not verification.** The citation gate proves a cited test is *defined*, not that
   it asserts what the citing sentence claims — the T-4-19 distinction, and the reason Phase 4's
   "74/74 present" audit still yielded four real defects.

The row-by-row body of this document remains a mechanical verification that each `mitigate` row's
named check exists and asserts its claim. What the approval above adds is the phase-level
determination that the register is complete and the phase is threat-secure on that basis.
