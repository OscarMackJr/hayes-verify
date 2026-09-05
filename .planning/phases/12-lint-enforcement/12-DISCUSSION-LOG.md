# Phase 12: Lint Enforcement - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-05
**Phase:** 12-lint-enforcement
**Areas discussed:** What proves E501 is live, Fix blast radius, The documented command, W6 disposition

---

## What proves E501 is live

### Form of LINT-01's proof

| Option | Description | Selected |
|--------|-------------|----------|
| Static pin + written record | A test asserts E501 is selected, plus a verbatim before/after command record showing 0 violations before the flip and N after. Executable check plus measured liveness, no subprocess in the suite. | ✓ |
| In-suite subprocess ruff gate | A test shells out to ruff over the derived surface and asserts exit 0. Strongest and permanently enforcing, but adds the environment dependency `aa4_suite_structural_map.py:92` deliberately excluded, and stays red until LINT-02 finishes. | |
| Written command record only | No new test; record verbatim output the way `05-04-SUMMARY.md` did. Satisfies LINT-01's literal wording but leaves nothing that fails if E501 is later removed. | |

**User's choice:** Static pin + written record → D12-01
**Notes:** The rejection of the subprocess gate rests on a measured fact, not a preference —
`ruff_version` is already listed in `VOLATILE_KEY_MARKERS` for exactly this reason.

### How E501 is turned on

| Option | Description | Selected |
|--------|-------------|----------|
| `extend-select = ["E501"]` | Additive; keeps ruff's default E4/E7/E9/F set. Not in either suppression-key tuple, so the existing config pin stays green. | ✓ |
| Explicit full `select` list | Declares the whole rule vocabulary so it is pinnable and cannot drift across ruff versions. Larger change to a shipped config; freezes the rule set. | |

**User's choice:** `extend-select` → D12-02
**Notes:** Surfaced during the question: a bare `select = ["E501"]` would *replace* ruff's defaults
and silently end `F` enforcement that nine phases of ruff criteria have relied on. Recorded in
CONTEXT.md as a trap, not just a preference. The rejected option was carried to Deferred Ideas.

### Non-vacuity control

| Option | Description | Selected |
|--------|-------------|----------|
| Yes — synthetic control | The house pattern, present in the very test this one sits beside (`:274-277`) and reaffirmed by D10-04 and D11-02. | ✓ |
| No — the 0→N flip is the control | The before/after measurement is itself proof the check discriminates. | |

**User's choice:** Yes → D12-03

### Where the pin lives

| Option | Description | Selected |
|--------|-------------|----------|
| Extend `tests/test_aa4_suite_lint.py` | Beside `test_ruff_configuration_carries_no_repository_wide_suppression_key:257`, which already loads pyproject and asserts `line-length == 100`. Same fact family, one place to look. | ✓ |
| New `test_aa4_lint_e501.py` | Cleaner phase attribution; must be named `test_aa4_*` to fall inside the lint surface. Splits the ruff-config pins across two files. | |

**User's choice:** Extend the existing file → D12-04
**Notes:** A concern was raised and then withdrawn on evidence: adding a new test file would *not*
break the frozen structural map, because `test_aa4_suite_structural_map.py:244-253` asserts
`lint_surface` is non-empty and names two members rather than pinning an exact set.

### Ordering

| Option | Description | Selected |
|--------|-------------|----------|
| Flip first, then fix | Captures the 0→N transition while it is observable. The command reports violations for the phase's duration — honest, and how ROADMAP SC1 is written. | ✓ |
| Fix first, then flip | Cleaner end state, but destroys the observable transition that is the evidence for liveness. | |

**User's choice:** Flip first → D12-05

### Home of the measurement record

| Option | Description | Selected |
|--------|-------------|----------|
| A dedicated phase artifact | `12-LINT-MEASUREMENT.md` — before/after output, ruff version, in-scope file list, T-1-11 confirmation. ROADMAP SC2 requires a written record naming exactly which files were in scope. | ✓ |
| In the plan SUMMARY.md | The `05-04-SUMMARY.md` precedent; keeps evidence attached to the plan that produced it. | |

**User's choice:** Dedicated artifact → D12-06

---

## Fix blast radius

### In-scope file set

| Option | Description | Selected |
|--------|-------------|----------|
| All 254 tracked lines / 55 files | The four measured groups and nothing else. Zero Wave 2D exposure (all untracked), zero legacy files (already compliant). No silent uncovered remainder; dissolves W6's debt half. | ✓ |
| AA4 surface + Phase 9 (185 / 34) | ROADMAP SC2's literal reading. Leaves `stream_*` (41) and `test_d8_*` (28) needing explicit disposition. | |
| AA4 lint surface only (138 / 26) | Smallest diff; makes the shipped documented command genuinely green. Leaves 116 lines across 29 files uncorrected. | |

**User's choice:** All 254 → D12-07
**Notes:** The option was only presentable because a scoped re-measurement first established that
"all tracked `src` + `tests`" is bounded and Wave-2D-free. The initial 346-line/65-file figure was
corrected to 254/55 once untracked files were excluded.

### Lines that resist reflow

| Option | Description | Selected |
|--------|-------------|----------|
| Restructure so no `noqa` is needed | D5-05's suppression gate asserts the *only* suppression in the tree is the one documented one; a second would turn that shipped Phase 5 gate red. | ✓ |
| Extend the documented-suppression allowlist | Honest about genuinely unsplittable lines, but widens a shipped Phase 5 gate, which the non-goals prohibit. | |
| Decide per site during execution | No blanket rule; escalate sites that resist. | |

**User's choice:** Restructure → D12-08

### Regression guard during editing

| Option | Description | Selected |
|--------|-------------|----------|
| Full suite per group, plus a final run | Four groups, four checkpoints, so a break is attributable. Costs wall-clock: the suite has measured 8.5–30 minutes in this tree. | ✓ |
| Targeted tests per file, full suite at the end | Much faster; cross-file breakage surfaces late and is hard to attribute. | |
| Full suite once at the end only | Fastest; assumes the edits have no semantic reach. | |

**User's choice:** Per group plus final → D12-09

### Formatter use

| Option | Description | Selected |
|--------|-------------|----------|
| Hand-made only | No `ruff format`, no `--fix`, at any scope. Most of the 254 lines are prose a formatter would not reflow anyway, and it keeps the T-1-11 confirmation unambiguous. | ✓ |
| `ruff format` on named files only | Faster for the code-line subset; produces large diffs across shipped reviewed files and still leaves comments and docstrings manual. | |

**User's choice:** Hand-made only → D12-10

---

## The documented command

**Framing note:** this area was expected to be a judgement call between ROADMAP SC1 and CLAUDE.md.
It was settled on evidence instead: `src/hayes_verify/evaluator_families/`,
`src/hayes_verify/evaluator_registry.py` and ~10 `tests/test_*_family.py` files are untracked Wave 2D
paths living inside `src/` and `tests/`, so `ruff check --select E501 src tests` demonstrably reaches
them. CLAUDE.md's prohibition is correct as written.

### The command itself

| Option | Description | Selected |
|--------|-------------|----------|
| `git ls-files`-driven | Structurally cannot reach an untracked path, so T-1-11 compliance is a property of construction. Covers all four in-scope groups. Follows the derive-don't-enumerate pattern of D10-01 / D11-02. | ✓ |
| Extend the four existing globs | Consistent with the shipped command, but a hand-written enumeration that drifts the moment a new module lands. | |
| Two commands: AA4 scoped, plus the rest | Copy-and-scope taken literally; two commands to keep consistent for no gain. | |

**User's choice:** `git ls-files`-driven → D12-11

### ROADMAP SC1's literal text

| Option | Description | Selected |
|--------|-------------|----------|
| Satisfy the existing qualifier, record the resolution | SC1 already says "scoped per the protected-worktree rule". A scoped command satisfies it as written; `12-LINT-MEASUREMENT.md` records why the parenthetical is not run verbatim. No planning document is edited. | ✓ |
| Correct SC1 in place and disclose it | The D11-07 / `10-BOUNDARY-DECISIONS.md` §6 precedent. One unambiguous statement rather than a criterion plus an explanation. | |
| Append a dated correction note | Phase 6's never-edit-the-record precedent; resolves by supersession. | |

**User's choice:** Satisfy the qualifier → D12-12
**Notes:** The distinguishing principle recorded in CONTEXT.md: in-place correction is reserved for
prose that is *false*. SC1 is under-specified, not false, and its own qualifier resolves it.

### Relationship to the shipped AA4 command

| Option | Description | Selected |
|--------|-------------|----------|
| Coexist — additive | The module docstring and `test_the_lint_command_reaches_every_derived_aa4_file:175` are untouched and stay green. Phase 12's wider command is documented alongside. | ✓ |
| Supersede — the wider command becomes canonical | One answer for a reader, but rewrites a shipped Phase 5 record and puts a passing gate's premise out of step with the prose above it. | |

**User's choice:** Coexist → D12-13

---

## W6 disposition

**Re-measurement performed before the questions were put,** as LINT-03 requires. The AA4 lint surface
is still 47 files and the `d8_*` files outside it are still 6 — both unchanged from the 2026-09-01
audit. But the *tracked* ungated set is 52 files, which the audit never stated: W6 understates by
8.7×. Separately, W6's load-bearing clause *"ruff on exactly those six passes today — no debt, only
no gate"* stops being true the moment E501 is selected, because those six carry 28 over-length lines.

### W6's gate half

| Option | Description | Selected |
|--------|-------------|----------|
| Gate the whole ungated set (52 files) | A copy-and-scope sibling gate over a derived surface. Closes W6 permanently rather than for six files. `_derive_aa4_lint_surface` untouched. | ✓ |
| Gate only W6's stated six `d8_*` files | Literal closure; leaves 46 tracked files ungated and rewrites W6 as smaller than the tree says. | |
| Discharge the debt half, accept the gate half | Cheap and honest; leaves the regression door open. | |

**User's choice:** Gate the whole set → D12-14

### What catches a new over-length line

| Option | Description | Selected |
|--------|-------------|----------|
| A pure-Python in-suite line-length check | Reads every file in the surface and asserts no line exceeds 100, with a non-vacuity control. No ruff subprocess, so D12-01's version-dependence objection does not apply; enforces the same invariant by a second independent route. | ✓ |
| Nothing in-suite — the documented command, by hand | Consistent with the existing model, but the mitigation text would then have to say plainly that enforcement is manual. | |
| Add the subprocess ruff gate after all | Post-LINT-02 it would be green from its first run, removing the earlier objection; still carries the environment dependency. | |

**User's choice:** Pure-Python check → D12-15

### How the check derives its surface

| Option | Description | Selected |
|--------|-------------|----------|
| Shell out to `git ls-files` | Wave 2D exclusion becomes structural; the gate and the documented command share one definition of the surface. A subprocess, but git returns a deterministic file list, unlike ruff's version-dependent diagnostics. | ✓ |
| Walk the tree, exclude by derived rule | No subprocess; but any Wave-2D-exclusion rule is a hand-written enumeration, and a new Wave 2D file named `test_something.py` would silently enter the surface. | |
| Walk the tree, fail closed on anything unclassified | Loudest about drift; makes unrelated Wave 2D work break this suite, which the non-goals exist to prevent. | |

**User's choice:** `git ls-files` → D12-16
**Notes:** Recorded explicitly in CONTEXT.md as *not* a reversal of D12-01, so a downstream agent does
not read a contradiction: D12-01 rejected a **ruff** subprocess for version-dependence; a git file
listing is deterministic.

### Where W6's disposition is recorded

| Option | Description | Selected |
|--------|-------------|----------|
| In `12-LINT-MEASUREMENT.md` | One artifact for every measurement this phase makes. No shipped governance record is edited. | ✓ |
| A separate `12-W6-DISPOSITION.md` | Cleaner attribution for Phase 14 to cite; two documents to keep consistent. | |
| Update the v1.0 audit's W6 entry in place | Corrects it where a v1.0-debt reader lands; edits a shipped, closed milestone audit. | |

**User's choice:** `12-LINT-MEASUREMENT.md` → D12-17

---

## Claude's Discretion

- **D12-18 — exact invocation form of the `git ls-files` command.** Cross-shell portability (Git Bash
  `xargs` vs PowerShell) and Windows argument-length limits are implementation concerns. What is
  locked is the property, not the syntax: the surface is derived from tracked files, never from a
  filesystem walk.
- **Symbol-form citations rather than line numbers** in any comment or docstring this phase writes —
  convention inherited from D11-04 / plan `10-10`, which is not enforced outside the Phase 10 test
  file.

## Deferred Ideas

- **Gating the 24 untracked Wave 2D `.py` files** under `src/` and `tests/` — named in
  REQUIREMENTS.md § Non-goals as an unrelated workstream. D12-16 makes the surface tracked-only
  precisely so this phase's gates can never reach them.
- **Pinning ruff's full rule vocabulary** — the rejected half of D12-02. Real value against
  cross-version drift, but a toolchain policy decision wider than LINT-01.
- **The remaining 10 v1.0 `tech_debt` items** — Phase 14's triage pass. Not pre-empted here.
- **`--fix`-based bulk remediation as a general practice** — permanently out while T-1-11 governs
  this worktree.
