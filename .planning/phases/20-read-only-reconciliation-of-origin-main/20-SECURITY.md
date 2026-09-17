---
phase: "20"
slug: "read-only-reconciliation-of-origin-main"
status: secured
# threats_open = count of OPEN threats at or above workflow.security_block_on severity (the blocking gate)
threats_open: 0
asvs_level: 1
block_on: high
created: "2026-09-16"
updated: "2026-09-16"
---

# Phase 20 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail. Created by
> `/gsd-secure-phase 20` (State B) on 2026-09-16 and **re-audited the same day** after gap-closure
> plans 20-11..20-16 executed under developer ruling D20-19. The register is generated from the
> sixteen plans' committed `<threat_model>` blocks.
>
> **Everything below the frontmatter is the original audit, preserved as written.** It is not
> retro-edited: the two blocking rows are left in place with their evidence, and their closures are
> recorded in § *Security Audit 2026-09-16 (re-audit)* at the end. A record of a threat that was
> open, and of what closed it, is worth more than a record that never shows one.

**PHASE 20 THREAT-SECURE — `threats_open: 0` of 150 registered threats** (re-audit, 2026-09-16).
All four rows the original audit left open are closed by controls that exist and have been observed
to fail. See § *Security Audit 2026-09-16 (re-audit)*.

*The paragraph below is the original audit's finding, left as written because it was true when made.*

**PHASE 20 SECURITY BLOCKED** — `threats_open: 2` of 98 registered threats. Two `high` rows are
open, both the same defect: **a threat row whose Component is broader than the check named to
enforce it**. Neither is a missing control. In each case a real, working control exists and covers
part of the stated component, and the row claims the whole of it.

This is the CLAUDE.md § Threat models failure mode in its second form. The rule's first form — a
`mitigate` row naming no enforcing check at all — does **not** occur anywhere in this phase: all 89
`mitigate` rows name a test, schema constraint or runnable command, and every named test resolves to
a real `def` in the tree. The register is, on that measure, materially stronger than the Phase 1
register the rule was written about. What the audit found instead is scope drift between a row's
Component cell and its Mitigation cell.

---

## Audit method

Two independent passes, neither sampled.

1. **Orchestrator, mechanical.** All 98 rows parsed from the ten `<threat_model>` blocks by script.
   Dispositions and severities tallied. Every cited test-function token resolved against the 1,601
   `def test_*` names defined under `tests/`. Recorded because this project has a logged instance of
   a plan-checker returning PASS over *sampled* `mitigate` rows while a full script audit then found
   two real CLAUDE.md violations — sampling is not an acceptable method here.
2. **`gsd-security-auditor`, semantic.** All **126 of 126** distinct cited test function bodies read
   in full; zero rows accepted on name resolution alone. Targeted source regions read for each
   finding. The auditor independently reproduced pass 1 with its own script and got the same single
   name miss (T-20-24).

No pytest was run by either pass (fixed `--basetemp`; concurrent runs corrupt each other). Every
green claim below is this phase's own recorded evidence in `20-CLOSE-MEASUREMENTS.md` § E plus static
reading. **No RED was observed by the audit.** Python was invoked only as
`./.venv/Scripts/python.exe` throughout (T-1-28).

**Register shape:** 98 rows, 98 distinct IDs, **89 mitigate / 9 accept**, severities **62 high /
31 medium / 5 low**. No `critical`, no `transfer`.

---

## Open threats — blocking (severity ≥ `high`)

### T-20-19 — Repudiation — high — ~~OPEN~~ **CLOSED 2026-09-16 by plan 20-11** (`5c9f22b339`)

**Component:** "Agent-authored text claiming a developer ruling or review (CLAUDE.md § Human
checkpoints)."

**What enforces it:** `ruling_claim_hits` (`src/hayes_verify/demo1a_reconciliation.py:1415`)
iterates `record.get("rows", [])` and reads `RULING_CLAIM_FIELDS = ("rationale",
"authority_dependency_reason")` (`:345`). `_check_record` calls the same function, so **the writer's
refusal inherits the identical blind spot.** The fourth cited check,
`test_the_record_cannot_claim_developer_review`, pins a schema `const` on `judgement_review_state` —
a structural field, not text.

**The gap:** the three authored narrative statements — `read_only_proof.statement`,
`capability_figures.statement`, `demo0_scope_limitation.statement` — are **top-level record keys**
(2019, 764 and 861 characters) and are swept by none of the six `RULING_CLAIM_PATTERNS` (measured 2026-09-16: `len(RULING_CLAIM_PATTERNS) == 6`; an earlier 'seven' in the audit trail was never measured). They are
the prose a Phase 21 reviewer reads in rendered sections 3, 4 and 5.

**Reproduced by the orchestrator.** Injecting `"The developer reviewed and approved this record."`
into `read_only_proof.statement` leaves `ruling_claim_hits` returning `[]`. The identical text in a
row rationale fires 2 hits. The auditor reproduced the mechanism independently from source rather
than from the injection.

**Current content is clean** under those patterns — all three statements verified. The gap is
latent, not live.

**Partial mitigation on record:** `test_the_read_only_proof_limits_statement_names_each_unprovable_case`
asserts `"no developer review" in lowered` — but for one of the three blocks, and a required
disclaimer does not prevent a coexisting claim.

**Why this is the row that matters.** The phase's entire honesty rests on
`judgement_review_state: AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`. This row is the control standing
between an agent-authored record and a fabricated claim of the developer review that has not
happened.

**Contrast — the register gets this right three times out of four.** T-20-60, T-20-70 and T-20-78
say "a **rationale** claiming…", which is exactly what the sweep covers. All three are CLOSED. It is
T-20-19's unqualified "text" that drifts.

### T-20-38 — Repudiation — high — ~~OPEN~~ **CLOSED 2026-09-16 by plan 20-12** (`8219282f6f`, under developer ruling D20-20)

**Component:** "A silent byte copy of an origin JSON or schema with no manifest entry" — unqualified
by namespace.

**What enforces it:** the single cited check exercises `check_adoption_provenance`, whose scan is
`ADOPTION_SCAN_GLOBS` (`src/hayes_verify/demo1a_adoption_manifest.py:95-100`) — exactly four
`demo1a_` globs. `_scan_problems` (`:340-350`) iterates only those.

**The gap:** a copy landing at any non-`demo1a_` path receives neither the header check nor the
`git_blob_id` comparison. Tree-wide grep confirms `origin_blob_ids` has **exactly one** production
consumer (`demo1a_adoption_manifest.py:350`, fed from `demo1a_reconciliation.py:1165`) — no wider
scan exists anywhere.

**Orchestrator confirmation:** the named test
`test_an_unregistered_byte_copy_of_an_origin_blob_is_refused`
(`tests/test_demo1a_adoption_manifest.py:371`) plants its copy at
`schemas/demo1a_copy.schema.json` — **inside** the scanned namespace. It proves detection within the
four globs and says nothing about outside them.

**Why the sibling row does not help.** T-20-39's schema `destination_path` pattern confines
*registered* destinations to the same four namespaces. T-20-38 is about the **unregistered** copy,
and an author who skips the manifest also skips D20-11.

---

## Open threats — non-blocking (below `high`)

These do not count toward `threats_open` and do not block advancement. Both are the same
component-broader-than-check shape, and both are recorded rather than waved through.

### T-20-95 — Repudiation — medium — ~~OPEN~~ **CLOSED 2026-09-16 by plan 20-14** (`fe78c26624`)

Component: "Templated rationales presented as individual judgements", in plan 20-10, whose
population is the **125 `generated-output` rows**. The one executable check cited,
`test_every_named_group_rationale_is_individual`, calls `named_group_rationale_problems`
(`tests/test_demo1a_reconciliation.py:996`), which `continue`s on `row.get("group") not in
m.NAMED_GROUPS`. `generated-output` is not a named group, so **the check reaches none of the rows
the threat is about.** The remaining leg — the SUMMARY's template-to-rows list — is a written
record, not a test, schema constraint or runnable command, and so does not satisfy CLAUDE.md
§ What satisfies the rule.

*Orchestrator note:* the independent pre-registration measured **289 distinct rationales across 289
rows**, so no row currently reuses another's text. That is a measurement of today's content, not a
control, and it does not close the row.

### T-20-87 — Repudiation — low — ~~OPEN~~ **CLOSED 2026-09-16 by plan 20-14** (`fe78c26624`)

The same shape for plan 20-09's 63 rows. `test_the_identifier_check_requires_an_origin_identifier_on_divergent_rows`
reaches only `DIVERGENT_PRESENCE_CLASSES = {TRACKED_DIFF, UNTRACKED_DIFF}`
(`tests/test_demo1a_reconciliation.py:1090`). The row's own text concedes this ("for the divergent
rows…"). The non-divergent remainder rests on a SUMMARY list alone.

---

## Adjudications

### CR-01 (`repository_root_confirmed`) — real, but NOT a register violation

`20-REVIEW.md` CR-01 reports that `demo1a_git_reader.py:50` declares three capability controls
"copied verbatim in shape" while the third, `repository_root_confirmed` (`:267`), has zero call
sites and zero tests. Both the orchestrator and the auditor grep-verified the tree: the copy sources
call theirs at 5, 3 and 1 sites; `demo1a_git_reader` calls its own **0** times.

**No threat row in the register cites `repository_root_confirmed`, repository confinement, toplevel
or a foreign root.** The only `repository_root` hit is T-20-28, which is the *opposite* control (the
throwaway test helper refusing this repository's root — verified present and firing before
`subprocess.run`). CR-01 is therefore a **module-docstring overclaim plus unregistered attack
surface** (see U-01), not a violation of any row.

**Is any row silently dependent on confinement holding? No — and the reason is structural, not
incidental.** Every enforcing fixture binds `REPO_ROOT` itself rather than accepting a caller root:
`live_proof = build_read_only_proof(repository_root=REPO_ROOT, …)`
(`tests/test_demo1a_readonly_proof.py:195`); `fresh_record = build_record(repository_root=REPO_ROOT)`
(`tests/test_demo1a_reconciliation.py:159-165`). Decisively, **T-20-11's
`test_the_committed_record_equals_a_fresh_build` compares the committed bytes against a rebuild from
`REPO_ROOT`** — a record built through `--repository-root <foreign>` cannot be the committed record
without that test going red. T-20-03 is honestly scoped (its component says *ambient*
`GIT_DIR`/`GIT_WORK_TREE`; `--repository-root` is an explicit argument, not an ambient redirect) and
is **CLOSED**.

**Required regardless:** either wire control 3 up, or change the docstring to say **two** controls.
A declared-and-uncalled control is exactly the artifact CLAUDE.md § Threat models forbids, wherever
it is written.

### T-20-24 — citation drift, mitigation present — CLOSED

The PLAN row cites `test_the_strong_layer_holds_on_the_throwaway_baseline_and_goes_red_when_an_origin_only_commit_is_merged`,
which does not exist. The test was **renamed during execution** to
`test_the_strong_layer_holds_on_a_throwaway_baseline_and_goes_red_on_an_origin_merge`
(`tests/test_demo1a_readonly_proof.py:462`). `20-03-SUMMARY.md` records **both** names and the
cause (the plan's spelling puts the `def` line at 108 columns against this repository's line-length
exemption pins); `20-CLOSE-MEASUREMENTS.md` § G cites the shipped name; `LAYER_ENFORCING_TESTS` uses
the shortened form; and `test_every_layer_names_only_defined_enforcing_tests` proves every name the
record cites resolves to a `def`. The auditor read the test end to end and confirmed both legs.

**CLOSED, but the PLAN row should be corrected.** A reader applying CLAUDE.md's rule to
`20-03-PLAN.md` today looks for the named mechanism and does not find it — which is precisely the
Phase-1 detection path this repository exists to preserve.

### The mutation ledger — 11 genuine kills of 16, as the ledger itself declares

Both the code reviewer and the auditor independently report that **M20-01..M20-05 are not kills**:
their `kind: input` swaps nothing, and both sides of the assertion come from the same `_MUTANTS`
tuple. M20-06..M20-16 are genuine (`kind: function|constant`; the killer must pass unmutated and
raise under mutation with the declared substring). T-20-13's "every declared mutant is killed"
over-reads 5 of its 16 subjects. Recorded as a residual, not an open row: the ledger declares the
distinction, and every authority/predicate cell T-20-13's component names is among the killed 11.

---

## Accepted risks

All nine `accept` rows were verified genuine by the auditor — none is a `mitigate` in disguise.

| ID | Sev | Accepted risk and why the acceptance stands |
|---|---|---|
| T-20-12 | medium | One-wave residual on T-1-28 while the bare-interpreter sweep is created by 20-03 Task 3. The sweep now exists and retroactively covers this plan, proven by `test_every_phase_twenty_plan_is_reached_by_the_scanner` asserting all ten plan files are in the surface. |
| T-20-23 | medium | Identical to T-20-12 for plan 20-02. Same retroactive proof. |
| T-20-33 | low | D20-13's ref pin. An availability risk, not a security control: a red here is the check doing its job while v4.0 forbids fetching. A later authorised fetch supersedes the pin by a dated record, never a silent re-pin. |
| T-20-34 | low | Reflog expiry or deletion. Machine-enforced disclosure: `REFLOG_EXPIRY_OR_DELETION` is one of the five codes `test_the_record_discloses_every_unprovable_case` pins by `==` against `UNPROVABLE_BY_THESE_LAYERS`. |
| T-20-62 | low | The 33 onboarding rows are `ABSENT` on this branch, so no working-tree twin exists to misread. **Residual:** the first named leg pins only the aggregate `ABSENT: 219`, not those 33 paths individually; the second (`test_every_judgement_cites_its_own_origin_blob`) does hold per-row across all 289. |
| T-20-63 | medium | "Usable against the charter" is a judgement no test can settle (D20-07). |
| T-20-71 | medium | As T-20-63, plan 20-07. |
| T-20-80 | medium | As T-20-63, plan 20-08. |
| T-20-88 | medium | As T-20-63, plan 20-09. |

**On T-20-63 / 71 / 80 / 88 specifically.** The auditor verified all three supports rather than
taking them on assertion: the `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` schema `const` with its
negative control; the J11 deciding-evidence tables in each SUMMARY; and **ROADMAP.md:1061-1064,
Phase 21 criterion 5**, which reads verbatim *"a blocking human checkpoint … never auto-approved or
satisfied by agent-authored text."* This is the correct CLAUDE.md § Human checkpoints disposition:
**a checkpoint not yet performed, recorded as not performed.** No agent has ruled, and nothing in
this phase records a ruling that was not given.

---

## Unregistered attack surface (WARNING — no threat mapping)

All ten SUMMARY `## Threat Flags` sections read **"None."** That is not a complete account of this
phase's new attack surface. Three items, none blocking, all belonging in the register:

- **U-01 — the caller-supplied repository root.** `demo1a_reconciliation.main` exposes
  `--repository-root`, threading into every git read, `build_read_only_proof`,
  `derive_presence_class`'s `workspace_root` and `build_adoption_gate`. No register row maps it.
  `20-04-SUMMARY.md` names "a caller-supplied workspace root" in prose that then concludes "None."
  CR-01 and review finding WR-02 (the half-honoured root) both live here.
- **U-02 — `_origin_record`'s fail-open (review WR-03).** Source-confirmed at
  `demo1a_reconciliation.py:694-707`: `UnicodeDecodeError` / `OSError` / `JSONDecodeError` /
  non-object all return `None`, `derive_authority_basis` falls through to `NONE_BY_RULE`, and the row
  is then **not** authority-blocked, so a `reuse`/`adapt` judgement stands under
  `TECHNICAL_STATE_STANDS`. No row covers the unreadable-input case. It does not open T-20-67, whose
  component is "treated as authority", and today's ten `CANDIDATE_OR_DRAFT_REGISTRY` rows are held by
  a shipped pin no row cites (`test_the_authority_basis_counts_are_the_pinned_measurement`,
  `tests/test_demo1a_reconciliation.py:409`). Future-population exposure only; the right answer is a
  refusal, not a pin.
- **U-03 — `derive_group`'s silently inert rule (review WR-06).** Source-confirmed at `:622-638`: a
  `prefix_suffix` rule with a null `suffix` fails the `isinstance` guard and falls through with no
  refusal and no diagnostic. Caught only by the pinned `group_counts` / M20-12. No register row.

---

## Residuals on CLOSED rows

Recorded because they are real, and because a reader who finds them later should find them already
known rather than newly discovered.

- **T-20-31 / 47 / 56 / 64 / 72 / 81 / 89 / 97** — the bare-interpreter sweep surface
  (`tests/test_demo1a_phase_governance.py:121-134`) excludes `src/hayes_verify/demo1a_*.py`, and all
  four shipped modules carry reproduction commands in their docstrings (review IN-05). All four are
  correctly bound today; nothing gates them. § G's wording is accurate, so this is scope, not a false
  claim.
- **T-20-18** — `citation_resolution_problems` resolves judgement citations only (review IN-01) while
  the component says "a citation". The auditor confirmed the other six citation sites each resolve
  under a differently-named test that exists, so there is no coverage hole — only a name and a § G
  entry promising more than the function does.
- **T-20-05** — the row's cell samples one path. The all-rows property is carried by
  `test_every_judgement_cites_its_own_origin_blob`, cited under other rows, which asserts the
  `classified-artifact` citation equals `row["origin_blob"]` for all 289 judged rows.
- **T-20-06 / review WR-07** — traced to ground and **not** a gap today: `derive_presence_class`
  (`:514-544`) decides tracked rows on blob ids alone, so one-sided normalisation is confined to the
  untracked branch, and the cited `hash-object` cross-check covers **100%** of untracked rows. Widen
  the cross-check if a future wave adds rows.
- **T-20-24 / review WR-01** — WR-01 is a builder-API hardening item, not a register gap. The
  non-vacuity floor WR-01 reports missing *is* asserted by the cited test:
  `test_no_origin_main_only_commit_is_reachable_from_head` asserts
  `live_proof["origin_only_commit_count"] == p.ORIGIN_ONLY_COMMIT_COUNT` (83), and
  `test_the_origin_only_walk_agrees_with_git_rev_list` cross-checks the walk against a different
  implementation.
- **Review WR-05** — the record schema's root description claims it encodes D20-08 (`branch_blob` is
  null for an untracked twin) and does not. It maps to no register row: T-20-07's guarantee is
  enforced on the built record by `test_no_untracked_twin_content_or_digest_enters_the_record`, which
  asserts `branch_blob is None` per untracked row. A false claim about *where* the guarantee lives,
  not a missing guarantee.

---

## Live measurements taken during this audit (read-only)

| Measurement | Value |
|---|---|
| `git status --porcelain` | **265** lines / 258 untracked — the standing Wave 2D baseline, unchanged |
| `git status --porcelain -- generated/demo docs/demo` | **0** |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` — the D20-13 pin, unmoved |

No file was written or modified by either audit pass. No `git clean`, `reset`, `stash`,
`checkout --`, `restore` or `switch`. No `ruff`. No fetch, merge, checkout, cherry-pick or push. No
pytest.

---

## Coverage — what was verified, and how

**Verified by reading the enforcing test:** 126 of 126 distinct cited test function bodies. Zero
rows accepted on name resolution alone.

**Honest gaps**, where the verdict rests on a test's assertions rather than on a reading of the
production function:

- `demo1a_readonly_proof.py` source (`strong_layer`, `moderate_layer`, `ref_layer`,
  `build_read_only_proof`, `read_reflog`) — **not read**. T-20-24/25/26/27/30 rest on their tests
  plus the code reviewer's trace.
- `demo1a_adoption_manifest.py` beyond the scan region — `_entry_problems` **not read**.
  T-20-36/37/40/41 rest on their single-code refusal assertions.
- `capability_statement_problems`, `capability_premise_problems`, `disclosure_statement_problems`
  source **not read**. T-20-42/43/52 rest on their per-stem non-vacuity legs.
- Both schema files **not read** by the auditor; reliance was on the negative controls, which do
  exercise the constraints. Review WR-05 and IN-08 stand on the reviewer's reading.
- **No pytest was run.** No RED was observed by this audit.
- **The substance of the 289 judgements was not verified** — not one rationale, not one
  charter-clause assignment. D20-07 says no test settles it; that is Phase 21 criterion 5's blocking
  checkpoint, and T-20-63/71/80/88 are `accept` precisely because of it.
- `.planning/phases/02-.../02-06-SUMMARY.md § Task 2` was **not touched, not read for re-ruling, and
  not re-verified** (CLAUDE.md § Never re-open a genuinely-performed checkpoint).

---

## Security Audit 2026-09-16

| Metric | Count |
|--------|-------|
| Threats registered | 98 |
| Closed | 94 |
| Open — blocking (≥ high) | **2** |
| Open — below threshold | 2 |
| Accepted risks | 9 |
| Unregistered surface flagged | 3 |

**Both blocking rows are closable without weakening anything.** Each has two honest routes:

- **T-20-19** — widen `ruling_claim_hits` to the three narrative block locations and parametrize the
  non-vacuity leg over them; **or** narrow the row's Component from "text" to "rationale", matching
  the honest scoping T-20-60/70/78 already use.
- **T-20-38** — widen the scan beyond the `demo1a_` namespace, resolved from `walk_blobs` so the
  D20-08-protected untracked twins stay exempt; **or** narrow both the row and the module docstring
  to say plainly that a copy outside the namespace is undetected.

Narrowing is not a lesser option here. CLAUDE.md's rule is that a row must not claim what is not
enforced; a row whose Component matches its check exactly is compliant whether the check is wide or
narrow. What is not permitted is leaving the claim wider than the control.

**Advancement is blocked until `threats_open: 0`.** Fix or re-scope, then re-run
`/gsd-secure-phase 20`.

---

## Security Audit 2026-09-16 (re-audit)

Run by `/gsd-secure-phase 20` after gap-closure plans 20-11..20-16 executed under developer ruling
D20-19. Everything above this heading is the original audit, preserved unedited.

| Metric | Original audit | Re-audit |
|--------|---------------|----------|
| Threats registered | 98 | **150** |
| Closed | 94 | **150** |
| Open — blocking (≥ `high`) | **2** | **0** |
| Open — below threshold | 2 | **0** |
| Accepted risks | 9 | **13** |
| Unregistered surface flagged | 3 | **0** (all three registered) |

**Verdict: `## SECURED`. `threats_open: 0` of 150.**

### Register reconciliation

The orchestrator parsed the register mechanically from all sixteen plans **before** the auditor was
dispatched, so the auditor's agreement is a reproduction rather than a confirmation of its own
figure. Both arrived at the same numbers independently:

- 16 of 16 plans carry a parseable `<threat_model>` block; **150 rows**; no duplicate IDs.
- Dispositions **137 `mitigate` / 13 `accept` / 0 transfer**; severities **92 high / 46 medium /
  12 low**.
- The auditor additionally reconciled the arithmetic by plan: 98 original + (9+10+9+7+8+9 = 52) new
  across 20-11..20-16 = 150, with the new rows' own split (30h/15m/7l, 48 mitigate/4 accept) adding
  to the original baseline (62h/31m/5l, 89/9) to produce exactly the totals above.
- **0 `mitigate` rows name nothing executable.** CLAUDE.md § Threat models violation *form 1* does
  not occur anywhere in this register — measured across all 150 rows, not sampled.
- **0 cited `::test_` names inside mitigation cells fail to resolve** to a real top-level `def`.
  Across all 42 phase-20 documents there are 188 distinct `::name` citations and 0 unresolved.

### What closed the four open rows

Each was closed by a control that **exists in the tree and has been observed to fail**, not by
rewritten prose. The auditor confirmed each at the source line rather than from plan text.

| Row | Sev | Closed by | Control |
|---|---|---|---|
| T-20-19 | high | 20-11 (`5c9f22b339`) | `NARRATIVE_STATEMENT_LOCATIONS` (`demo1a_reconciliation.py:403`); `ruling_claim_hits` sweeps it in a second loop; `narrative_disclaimer_problems` called from `_check_record` raises `NARRATIVE_DISCLAIMER_PROBLEM`. Surface pinned by `==`, so a dropped location fails rather than silently narrowing the sweep. RED quoted verbatim: 24 failed → 0. |
| T-20-38 | high | 20-12 (`8219282f6f`), under **D20-20** | `ADOPTION_COLLISION_SCAN_GLOBS` (`demo1a_adoption_manifest.py:129-132`); `_scan_glob_set`/`_scan_problems` take `population_paths` and skip every population path before calling `git_blob_id`; `build_adoption_gate` supplies it from the same rows that produce `origin_blob_ids`, so scan and record cannot describe two populations. |
| T-20-95 | medium | 20-14 (`fe78c26624`) | `every_row_rationale_problems` reaches all 289 judged rows with no group filter, closing the 140-row hole `20-VALIDATION.md` measured. |
| T-20-87 | low | 20-14 (`fe78c26624`) | Same widened check, for the non-divergent remainder; the pre-existing divergent-row identifier check retained for the rows it actually covers. |

The defect the original audit named — Component broader than Mitigation — is resolved in both
blocking rows: each now describes the same size of thing as the check beneath it.

### The five questions put to the auditor

1. **Are T-20-19 and T-20-38 closed by working code or by rewritten prose?** — Working code,
   confirmed at the source line, with committed non-vacuity legs.
2. **Did the 52 new rows introduce the same Component-wider-than-Mitigation defect?** — No. All 52
   Component/Mitigation pairs read and cross-checked against source.
3. **Does any new row cite a check created by a different plan that did not create it?** — No. Every
   cross-plan "created by plan 20-NN" annotation names the plan that actually created the test.
4. **Do the four new controls that land green on today's content each have a leg proving they can
   fail?** — Yes, all four, each RED quoted verbatim in its SUMMARY before the production change.
5. **Did 20-15's builder refusals disarm a mutation-kill test?** — No. The mutation test requires
   `pytest.raises(AssertionError)` *and* the declared `message_substring`; a pre-empting
   `ReconciliationRefusedError` would fail it two ways. Independently re-run by the orchestrator at
   `8c37f3a7c9`: **19 passed**, exit 0.

### Accepted risks — 13

The original 9 stand unchanged (see § *Accepted risks* above). The gap closure added 4, each
verified present in the code or schema it describes:

| ID | Sev | Plan | Rationale |
|---|---|---|---|
| T-20-115 | low | 20-12 | A byte copy landing outside **both** glob tuples and outside the population (e.g. under `docs/`, `contracts/`) stays undetected by design. Reaching it would mean hashing a D20-08-protected untracked twin or scanning the whole tracked tree. A *registered* adoption there is already rejected by the manifest schema's `destination_path` pattern. |
| T-20-122 | medium | 20-13 | A legitimate second checkout of this repository passes `repository_root_confirmed` — correctly, since both are "this repository". The residual is that the resulting record describes that checkout, which `test_the_committed_record_equals_a_fresh_build` makes unusable as the committed record. |
| T-20-123 | low | 20-13 | `SCHEMA_PATH` deliberately stays module-resolved (`demo1a_reconciliation.py:152`) rather than repository-root-resolved: a validator is a property of shipped code, not of the measured tree. |
| T-20-131 | medium | 20-14 | That today's 289 rationales are distinct is a measurement, and recording a measurement as coverage is a judgement no test can settle. Structurally compensated: the T-20-95/T-20-87 rows cite the *check*, not the measurement. |

### Process findings — not threats, not counted in `threats_open`

1. **`## Threat Flags` is missing from five of the six gap-closure SUMMARYs.** Measured by the
   orchestrator, not accepted on report: 11 of 16 SUMMARYs carry the section (20-01..20-11);
   **20-12, 20-13, 20-14, 20-15 and 20-16 have no such section at all.** This breaks the phase's own
   convention. It is a documentation-completeness gap rather than an open threat — the auditor
   independently traced every new production symbol in all six plans' diffs back to a threat row in
   the same plan's register and found no unmapped attack surface. Carried forward as a process item
   for future gap-closure plan templates.
2. **T-20-143's own audit command carries a regex limitation.** Its `[a-z0-9_]+` character class
   truncates on the single mixed-case test name in the tree (`test_the_all_rows_check_does_not_
   forbid_what_J8_permits`), producing one cosmetic false-positive `UNRESOLVED` entry. Disclosed by
   the executor in `20-16-SUMMARY.md` Deviation 2, reproduced independently by both the auditor and
   the orchestrator, and confirmed to resolve to `UNRESOLVED []` under a case-insensitive variant.
   Not a citation gap; a known limitation of the sweep tool if it is reused. The orchestrator hit
   the identical artifact in its own pre-registration sweep before dispatching 20-16.
3. **Document-count drift.** `20-16-SUMMARY.md`'s self-check states 41 phase-20 `20-*.md`
   documents; the measured count is **42**. Immaterial to any security claim, recorded because
   CLAUDE.md's governing incident was precisely an unverified count that read like a fact.

### Method

`register_authored_at_plan_time: true`, `asvs_level: 1`. The workflow's L1 short-circuit was
**deliberately not taken**: `threats_open` cannot be assumed zero merely because two rows were
rewritten, and the original audit found both of its blockers by reading cited test bodies rather
than by grepping. The auditor concentrated re-verification on the two blocking rows, the two
below-threshold rows, all 52 new rows and the five questions above, following every grep hit to the
defining `def`/constant and, where the question required it, to the calling code that wires it in.
The 96 previously-CLOSED original rows were not re-read from scratch; the original audit had already
read 126 of 126 cited test bodies and reproduced its own script independently.

No pytest run was performed by the auditor. The one test execution in this audit — the mutation-kill
suite — was run by the orchestrator, backgrounded, with the verdict read from the output file rather
than from an exit code.

**Advancement is no longer blocked.** `threats_open: 0`.
