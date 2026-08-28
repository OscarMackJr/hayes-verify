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
