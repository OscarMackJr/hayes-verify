# Project instructions — hayes-verify

Read by the GSD planner, plan-checker, and executor, and by Claude Code generally.

## Threat models: a mitigation must name what enforces it

**Rule.** In any plan's `<threat_model>` STRIDE register, every row's **Mitigation Plan** cell must
either:

1. **name the executable check that enforces it** — a test function name, a schema constraint, or a
   specific command a reader can run; or
2. **carry `accept` as its Disposition**, with a rationale for why the risk is taken.

A row with `mitigate` as its disposition and no named enforcing check is not a mitigation. It is a
description of an intention, and it must not be written.

**Why this rule exists.** Phase 1 shipped three threats whose mitigation text asserted an enforcing
gate that was never written — a grep gate (T-1-19), an AST gate (T-1-22), and a blocking human
checkpoint that an agent auto-approved with an invented ruling (T-1-07). All three invariants
happened to hold, so nothing failed and nothing noticed. The security audit found them only by
going looking for the named mechanism and not finding it. Prose asserting a control reads exactly
like a control until someone checks.

### What satisfies the rule

- **A named test.** `test_no_key_material_in_repository` sweeps the phase files for six patterns.
- **A structural constraint.** `additionalProperties: false` at the schema root, with the negative
  control that proves rejection fires.
- **A named command with its assertion.** `git diff --quiet -- pyproject.toml` exits 0.
- **Proof by absence — but only when a test proves the absence.** "The module imports only
  `__future__` and `typing`" is a claim; `test_launcher_import_closure_is_allowlisted` applying
  `assert_pure` to it is the mitigation. Cite the test, not the absence.

### What does not satisfy it

- "X is absent by grep gate" where no grep gate exists in any test file.
- "An AST gate asserts Y" where no AST inspection exists anywhere.
- "The design makes Z impossible" with nothing executable behind it. If it is genuinely structural,
  name the test that would fail if someone changed the structure.
- A gate the plan describes but does not create. If the mitigation needs a new check, a task in
  **that same plan** must create it, and the Mitigation Plan cell should say which task.

### Human checkpoints

A `checkpoint:human-verify` gate is a valid mitigation, and for judgements no test can settle it is
the only valid one. But:

- It is **never** satisfied by agent-authored text. An agent may prepare a recommendation; it may
  not rule, and it may not record a ruling that was not given.
- It is **never** auto-approvable, regardless of `workflow.auto_advance`.
- A partial ruling closes only the part ruled on. Do not infer approval of the remainder.

If a checkpoint has not been performed, the correct record is that it has not been performed.

### For the plan-checker

Treat a `mitigate` row with no named enforcing check as an issue to report, in the same class as a
task missing its `verify` field. Check that named tests and gates actually exist — either already in
the tree, or created by a task in the plan under review.

## Environment invariants

Two constraints that any plan touching this repository must respect. Both have already caused real
problems here.

**Interpreter binding.** Always invoke Python as `./.venv/Scripts/python.exe`, never bare `python`.
A sibling worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on
the system interpreter, so bare `python` silently analyses and tests the *wrong repository*. This is
tracked as threat T-1-28 and is not hypothetical — it was measured.

**Protected worktree.** This working tree carries modified tracked paths and a large number of
untracked paths belonging to unrelated Wave 2D work. Never run `git clean`, `git reset`, `git
stash`, or `git checkout --`. Never run `ruff check --fix` or repo-wide `ruff check src tests`.
Lint only the files the current task edits. Tracked as threat T-1-11.

## Scope

No live run, live evidence acquisition, result persistence, GitHub App use against the target
repository, workflow dispatch, push, merge, or binding activation is authorized in any phase of this
milestone. The one-run authorization `AA4-BLUTO-ONE-RUN-002` expired unused. Every success criterion
must be checkable by fixture test, code inspection, or written record.

## Critical anti-patterns

Migrated from Phase 2's
`.planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md` § Critical
Anti-Patterns, written 2026-08-28. That carrier is retired by Lane E under Option 1 — preserve the
content, remove the stale carriers — and this section is now its durable home. Severities are
carried over from the source table.

### Bare `python` in any command

**Severity: advisory.**

The threat itself is covered in full by § Environment invariants → **Interpreter binding** (T-1-28)
above, and is deliberately not restated here. The increment this entry carries is operational: the
GSD workflow's own default build/test sniff emits bare `python`, and it had to be overridden
throughout the Phase 2 session. When a workflow step hands you a `python -m ...` command,
substitute `./.venv/Scripts/python.exe` before running it.

### Trusting the code-review git-diff fallback

**Severity: advisory.**

The code-review workflow's Tier-3 scoping greps commit messages for the padded phase number. This
repository contains large amounts of unrelated vendored history that matches, so the fallback
returns far more than the phase surface — Phase 2 observed a 1.1MB file list including
`app/assets/fonts/*` and `Gemfile.lock`.

**Prevention.** Scope explicitly. Enumerate the phase surface from the known phase commits, or pass
`--files`. Do not accept the fallback's file list as the phase's surface.

### Bash cwd persistence across tool calls

**Severity: advisory.**

A `cd` issued inside one compound command persisted into a later call, so a relative-path
spot-check reported that files did not exist when they did. This nearly produced a false failure
report.

**Prevention.** Use absolute paths in verification commands, or re-pin cwd at the start of each
check.

## Scope amendment — v4.1 DEMO-1B one-run acceptance

Appended 2026-09-27 at v4.1's opening, per the developer's SCOPE ruling "Adopt as drafted"
(`.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` § SCOPE)
and the v4.1 start rulings (`.planning/v4.1-MILESTONE-START-RULINGS.md`). The adopted wording is in
`27-REVIEW-PACKET.md` § SCOPE and § AUTHZ; below, its placeholders are bound mechanically to the
verbatim ruled values and nothing is added to what was ruled. It applies to milestone v4.1 only. §
Scope above is not edited; it stands for every other milestone, and for v4.1 in everything this
amendment does not permit.

**Permitted, exactly once.** One DEMO-1B run against `https://github.com/oscarmackjr-twg/RiskMVP` at
`42aa362c76980a934fbaa470e603b48c7ef4b0b7`, owner approval evidenced by "Developer is the sole owner
and committer; approval is this ruling. Dated.", under "Full profile: 21 controls" and "All six
classes". Read-only GitHub API access to that repository only. One local, non-promoted assessment
package under `evidence/demo1a_runs/`.

**Bounds.** No push, merge, workflow dispatch, binding activation, evidence promotion or target
mutation. The authorization is consumed by the first run started under it, whatever its outcome, and
expires at the close of milestone v4.1 (start ruling Q3), used or not. Everything else § Scope
forbids stays forbidden, including any second run.

**Who starts it** (start ruling Q4). The developer runs the agent-prepared command with
`! <command>`, supplying the read-only credential in the developer's own environment. No agent holds
the credential or starts the run, and no run starts before the blocking go/no-go checkpoint is
performed by the developer. Until then every v4.1 phase is fixture-only, as § Scope requires.

## v6.7 scope amendment -- one-run acceptance of RiskMVP at 42aa362c

Appended in Phase 73 of milestone v6.7, in the gate sitting of 2026-12-06, per the developer's
RGATE-02 ruling "Adopt as shown" (`73-CHECKPOINT-WORDING.md` in
`.planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/`), after the owner
approval recorded in `73-CHECKPOINT-OWNER.md` there (RGATE-01, asked again under the v6.6 close
ruling C8). It is appended after the committed 8091-byte base of this file, sha256
`0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`; no byte of that base is
edited. It applies to milestone v6.7 only. § Scope above is not edited; it stands for every other
milestone, and for v6.7 in everything this amendment does not permit. No run starts under it
before the developer's go/no-go (RGATE-03) is recorded as Go.

**Permitted, exactly once.** One run against `https://github.com/oscarmackjr-twg/RiskMVP` at
`42aa362c76980a934fbaa470e603b48c7ef4b0b7`, owner approval evidenced by the statement "Developer is the sole owner and committer; approval is the RGATE-01 ruling recorded in 73-CHECKPOINT-OWNER.md, dated 2026-12-06.",
under the 2.0.3 approved profile (digest
`7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`, 21 controls) and the run
authorization "RSA-V67-RISKMVP-42AA362C". Read-only GitHub API access to that repository only,
by the fetch command of `docs/v67_run_package/RUN_PACKAGE.md`. One local run store under the
developer's chosen absolute store root, separate from the retained-set parent.

**Bounds.** No push, merge, workflow dispatch, binding activation, evidence promotion or target
mutation. The authorization is consumed by the first run started under it, whatever its outcome, and
expires at the close of milestone v6.7, used or not. The first run start under this authorization
writes the consumption record `.planning/v6.7-RISKMVP-CONSUMPTION.json`; once it exists no new run
starts and the fetch refuses. Everything else § Scope forbids stays forbidden, including any
second run.

**Who starts it.** The developer runs the agent-prepared commands with `! <command>`, supplying the
read-only credential in the developer's own environment. No agent holds the credential or starts
the run, and no run starts before the blocking go/no-go checkpoint is performed by the developer.
