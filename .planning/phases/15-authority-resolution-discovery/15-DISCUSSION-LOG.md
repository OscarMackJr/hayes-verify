# Phase 15: Authority Resolution & Discovery - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-09
**Phase:** 15-authority-resolution-discovery
**Areas discussed:** EMS read mode, 80-control population source, ACTIVATED semantics, tooling and output home

---

## Area selection

| Option | Description | Selected |
|--------|-------------|----------|
| EMS read mode — tree vs objects | Whether the reconciliation reads EMS via `git show <commit>:<path>` or from the working tree | ✓ |
| Which file IS the 80-control population | 15+ files in `../ems` carry all 80 IDs; nothing says which is authoritative | ✓ |
| What ACTIVATED means | Zero occurrences of the word in `src/` or `tests/`; the SC2 test cannot be designed until settled | ✓ |
| Where the tooling and its output live | `src/` inherits two gates, `scripts/` inherits neither; and precursor-vs-summary | ✓ |

**User's choice:** All four.
**Notes:** Two remaining gray areas (AUTH-04's discovery contract and the 17-vs-14 component count) were folded into the fourth area during discussion rather than presented separately.

---

## EMS read mode — working tree vs committed objects

### Q1 — How does the tooling read EMS sources from `../ems`?

| Option | Description | Selected |
|--------|-------------|----------|
| Both, labelled | Read pinned blob AND working-tree file; authority from the blob, tree recorded as CANDIDATE. Mirrors CTRL-05's shape and gives AUTH-02's RED observation a real candidate to refuse | ✓ |
| Git objects only | Every read via `git show`; working tree never opened. Strongest no-contamination guarantee, but AUTH-02's mandated RED observation has nothing real to fire against | |
| Working tree, classified | Read from disk, classify via `git status`. Simplest, but the pinned commit stops being load-bearing | |

**User's choice:** Both, labelled.
**Notes:** Claude flagged before asking that a blob-only reader would make AUTH-02's test a control that cannot fire — this project's signature defect class, met five times in six phases.

### Q2 — What does a blob/tree divergence on a cited authority path do?

| Option | Description | Selected |
|--------|-------------|----------|
| Per-row blocking | Rows whose authority chain touches a diverged path get `demo_eligible = false` with an exact `blocking_reason`; the ledger is still built | ✓ |
| Recorded delta only | Blob wins unconditionally, divergence emitted as a field, no status effect | |
| Whole-run BLOCKED | Any divergence terminates the milestone. Flagged as likely terminating DEMO-0 on day one, since two such files are dirty right now | |

**User's choice:** Per-row blocking.
**Notes:** Grounded in a live measurement — `registry/adjudication_rules.json` and `registry/policy_decisions.json` are both tracked-and-modified in `../ems` today.

### Q3 — How do we get a git reader that reaches `../ems` with AUTH-01's extra verbs?

| Option | Description | Selected |
|--------|-------------|----------|
| New module, copy-and-scope | Copy `stream_git_object_provider.py`'s hardening with its own allowlist. Precedent: plans 10-08, 13-02, 13-08. Touches no pinned constant | ✓ |
| Extend the existing provider | Less duplication, but widens an allowlist pinned by tests and governed by CONTROL-03 — a weakening TEST-03 forbids | |
| Extract a shared hardened core | Best long-term shape, but a refactor of shipped gate-covered v2.0 code in a measuring milestone | |

**User's choice:** New module, copy-and-scope.
**Notes:** The existing allowlist is exactly `{cat-file, rev-parse, for-each-ref, merge-base}` and deliberately dropped `status`. AUTH-01 needs `status`, `tag`/`describe`, and `rev-parse --abbrev-ref` — all outside it.

### Q4 — What if `../ems` HEAD is no longer `62a8955dc2`?

| Option | Description | Selected |
|--------|-------------|----------|
| Resolve, record, flag drift | Resolve actual HEAD via § 3's order, record it, emit an explicit drift field naming pin and resolved commit. Not blocking | ✓ |
| Pin and refuse | Any other HEAD is BLOCKED. Maximum reproducibility, but reads § 3 backwards | |
| Resolve and record silently | Cleanest § 3 reading, but two runs a week apart produce different ledgers with nothing saying so | |

**User's choice:** Resolve, record, flag drift.
**Notes:** Spec § 3 forbids silently substituting historical EMS artifacts when newer authority exists, which argues directly against pin-and-refuse.

---

## The 80-control population source

Claude presented a measured table first: four tracked, clean, 80-ID candidates that are **not**
interchangeable — `control_catalog.yaml` (real names, `PROVISIONAL`), `control_scope_registry.yaml`
(placeholder names, `APPROVED`), `archive_assessment_applicability_authority.json` (applicability
vocabulary), `wave2d/scope.json` (wave INCLUDE/EXCLUDE decisions).

### Q1 — What does the AUTH-03 gate bind to?

| Option | Description | Selected |
|--------|-------------|----------|
| Primary + corroborator | `control_catalog.yaml` primary (only source with real names, which § 5 requires); a second named source must agree on the ID set; disagreement is BLOCKED | ✓ |
| Single pinned source | Simplest gate, but rests the ledger on one file's ID set — the file marked PROVISIONAL — with nothing able to notice drift | |
| Discover, refuse if ambiguous | Most honest about the 15+ candidates, but "presents as a catalog" is itself a judgment the tool must encode | |

**User's choice:** Primary + corroborator.

### Q2 — Is a committed, clean file declaring `classification_status: PROVISIONAL` PUBLISHED?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes — git decides, status is its own field | PUBLISHED = committed object, mechanically derivable. Content status recorded separately, same non-collapsing discipline CTRL-06 will demand | ✓ |
| Yes, and PROVISIONAL blocks eligibility | Strictest reading, but flagged as likely driving `demo_eligible_count` to zero across all 80 rows — settling Phase 16's headline number here | |
| No — content status can demote | Arguably the vocabulary's real intent, but PUBLISHED stops being derivable from git alone | |

**User's choice:** Yes — git decides, status is its own field.
**Notes:** Keeps `PUBLISHED` testable, which was the stated reason for the ruling. Phase 16 inherits the eligibility question with the fact already recorded.

### Q3 — Which source corroborates the 80-ID population?

| Option | Description | Selected |
|--------|-------------|----------|
| `registry/wave2d/scope.json` | Most recent (2026-08-13 vs the catalog's 2A vintage), which § 3's newer-authority rule points at; self-declared `scope_count: 80` gives a declared-vs-derived comparison for free | ✓ |
| `registry/control_scope_registry.yaml` | Closest sibling, same vintage and shape — but corroborates the era rather than the present | |
| Three-way agreement | Strongest fail-closed, but every added source is another way to cry wolf | |

**User's choice:** `registry/wave2d/scope.json`.
**Notes:** Claude named the tension openly — § 3 favours recency, yet the primary is the older file. Resolved as: recency governs corroboration, definitional richness governs primacy, since `scope.json` is a decision list rather than a definition catalog.

### Q4 — How is the population gate proved to actually refuse?

| Option | Description | Selected |
|--------|-------------|----------|
| Mutation kill over the real catalog | Programmatic mutants against the real file; SC3's five cases become registry instances; absence and emptiness are mutation operators | ✓ |
| Checked-in fixture catalogs | Literally what SC3 says, easy to read — but it is a count of forms, the shape that overclaimed in 14-09, 14-10 and 14-12 | |
| Both — registry plus fixtures | Most complete, but adds a drift-pin that can itself rot | |

**User's choice:** Mutation kill over the real catalog.
**Notes:** Decided by citing plan `14-14`'s own record: the guarantee rests on mutation kill and structural gates, **never on a count of delimiter forms** — reached after three consecutive overclaims and one leg found to pass with the feature fully disabled.

---

## ACTIVATED semantics and source classification

Claude searched before asking and found the premise was wrong in an interesting way: `ACTIVATED` has
zero occurrences in `src/` or `schemas/`, but real EMS precedent exists —
`APPROVED_PROCESS_NOT_YET_ACTIVATED`, `EVIDENCE_ACCESS_ACTIVATION`, `CREDENTIAL_BOUNDARY_ACTIVATION`.
Both files carrying it are **untracked**, therefore CANDIDATE, so § 6's "already-published" escape
hatch does not open.

### Q1 — What does ACTIVATED mean?

| Option | Description | Selected |
|--------|-------------|----------|
| Defined, and provably unoccupied | Define it, record that no published activation record exists, back it with a named test asserting the partition is empty — one that fails if anything claims the state | ✓ |
| Hayes-side definition | Anchored to observable local state, but the partition is empty too — same outcome via a definition the spec never asked for | |
| Adopt the candidate EMS vocabulary | Richer and closer to EMS thinking, but treats a CANDIDATE source as published authority — the exact inversion AUTH-02 and REUSE-03 forbid | |

**User's choice:** Defined, and provably unoccupied.

### Q2 — What happens to a source path fitting none of the three states?

| Option | Description | Selected |
|--------|-------------|----------|
| Fourth state UNRESOLVED, blocks the row | Deliberate, recorded addition; blocks per-row consistent with the earlier divergence ruling; preserves AUTH-02's non-conflation demand | ✓ |
| Refuse — BLOCKED | Plan 13-02's precedent exactly, but hands one gitignored path a veto over the whole ledger | |
| Default to CANDIDATE | Only three states as AUTH-02 words it, but conflates "unknown" with "candidate" — AUTH-02's literal first sentence forbids that | |

**User's choice:** Fourth state UNRESOLVED, blocks the row.

### Q3 (addendum) — Is a committed, clean, draft-named file PUBLISHED or CANDIDATE?

Raised by Claude after verifying AUTH-02's draft clause actually bites: `../ems/config/license_compliance_policy.draft.yaml` is tracked and clean.

| Option | Description | Selected |
|--------|-------------|----------|
| CANDIDATE — draft clause wins | AUTH-02 lists draft-naming as its third CANDIDATE trigger; stays derivable from path plus git, so PUBLISHED remains testable; matcher catches both `_draft` and `.draft` | ✓ |
| PUBLISHED — git wins uniformly | Consistent with the earlier ruling and affects one file, but reads a clause out of AUTH-02 | |
| CANDIDATE, and flag the collision | Most transparent, but costs a field and a precedence record for a one-file condition | |

**User's choice:** CANDIDATE — draft clause wins.
**Notes:** The file is `.draft.yaml`, not `_draft` — a matcher written to AUTH-02's literal wording would miss it silently. CONTEXT.md requires the filename be pinned by name so the rule is provably non-vacuous.

---

## Tooling and output home

Claude measured what each location inherits before asking: the line-length gate auto-enrols anything
tracked under `src/` or `tests/` via `git ls-files`; the enforced-claim gate globs only
`portfolio_*.py` and `stream_*.py`.

### Q1 — Where does the tooling live?

| Option | Description | Selected |
|--------|-------------|----------|
| `src/hayes_verify/demo0_*.py` + extend the claim gate | Auto-enrolled in the line-length gate; `_SWEPT_MODULE_STEM_GLOBS` widened so the new code falls under the control this milestone's thesis depends on | ✓ |
| `src/hayes_verify/demo0/` subpackage | Cleaner namespace, same coverage, but a new structural convention this repo has not used | |
| `scripts/` | Visibly separate, but the ungated remainder where `ruff check .` already fails; would disturb Phase 12's pinned floor | |

**User's choice:** `src/hayes_verify/demo0_*.py` + extend the claim gate.
**Notes:** Widening the pinned tuple is an edit to a drift-asserted constant. Recorded as strengthening (widening coverage), which TEST-03 permits.

### Q2 — What artifact does Phase 15 write?

| Option | Description | Selected |
|--------|-------------|----------|
| Standalone precursor | `generated/demo/demo_0_authority_record.json`, complete and self-contained; Phase 19 builds the summary from it | ✓ |
| Write `demo_0_summary.json` directly | The spec's named file exists from phase one, but leaves a half-populated summary in the tree for four phases — the placeholder state OUT-03 forbids | |
| Precursor plus a summary skeleton | Early home for the named artifact without placeholders, but two artifacts to keep from drifting | |

**User's choice:** Standalone precursor.
**Notes:** `generated/demo/` fits the existing `generated/<workstream>/` convention, so OUT-01's deviation clause is not needed.

### Q3 — 17 components (spec § 4) or 14 (AUTH-04)?

| Option | Description | Selected |
|--------|-------------|----------|
| 17 — expand back to the spec | The spec is normative and the decomposition is lossy; four AA4 modules have genuinely different statuses and Phase 18 needs them separated | ✓ |
| 14 — follow the requirement | Keeps requirement, roadmap and artifact in lockstep, but one row must describe four modules | |
| 17 rows grouped under the 14 labels | Satisfies both documents literally, at the cost of a grouping field | |

**User's choice:** 17 — expand back to the spec.
**Notes:** Claude verified the arithmetic (17 − 4 + 1 = 14) to confirm this is deliberate summarisation, not a dropped item. CONTEXT.md requires the reconciliation be written down so a later auditor does not read the count difference as an omission.

### Q4 — How is a component decided "found at" a path, and "absent"?

| Option | Description | Selected |
|--------|-------------|----------|
| Declared signature, independent discovery, compared | Components declare what they *are*, discovery searches for it, result pinned `==` against a declared path; mismatch is `moved` with both paths | ✓ |
| Hand-written path ledger + existence check | Fast and legible, but the shape SC4 names and rejects — a moved component reads as absent, a same-named replacement reads as found | |
| Pure search, no declared paths | Most literal reading of § 4, but the heuristics become the assumption, relocated somewhere harder to audit | |

**User's choice:** Declared signature, independent discovery, compared.
**Notes:** Matches this repo's house pattern — the enforced-claim gate's `_discovery_drift` and the line-length gate's `git ls-files` derivation both declare-then-discover-then-pin.

---

## Claude's Discretion

Offered to the user and explicitly left to Claude at the closing gate:

- **Dirty-path count filtering** — whether AUTH-01's count is raw-116 or filters the 8 `.pytest-*`
  scratch directories. CONTEXT.md requires that whichever is chosen, both numbers are recorded.
- **Read failure vs genuine absence** — distinguishing "could not read `../ems`" from "this source
  does not exist". CONTEXT.md routes a read failure to the `UNRESOLVED` class, not to `absent`.
- **Full-suite run budget** — whether Phase 15 needs its own run, given 8.5–30 minute measured
  variance. CONTEXT.md requires any run be explicitly budgeted in the plan, per Phases 12–14.

## Deferred Ideas

- **What `classification_status: PROVISIONAL` does to `demo_eligible`** — Phase 16 (CTRL-03).
  Deliberately not decided here; the ruling plausibly zeroes `demo_eligible_count` across all 80 rows.
- **Reconciling the Hayes published/candidate registry split in both directions** — Phase 16 (CTRL-05).
- **Whether a control-name mismatch between `control_catalog.yaml` and `wave2d/scope.json` is itself
  a finding** — raised, not pursued. The gate compares ID sets only.
- **Extracting a shared hardened git-reader core** — offered and declined for this phase. Genuine
  refactor candidate, out of scope in a measuring milestone.
