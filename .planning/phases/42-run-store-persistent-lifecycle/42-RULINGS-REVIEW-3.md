# Phase 42 — round-3 review rulings (R3-WR42-01..04)

Recorded 2026-10-19. Each selection below was made by the developer at the orchestrator's own
AskUserQuestion, one question per call. Source report: `42-REVIEW-3.md` (commit 216c735c64). Before
asking, the orchestrator reproduced three of the reviewer's inputs with `record_mutation_problems`:
`k = os.remove; k(path)`, `os.system('del ' + path)` and `name = 'un' + 'link'; getattr(os,
name)(path)` each returned `[]`. R3-IN42-01 (`os.open` with write flags) was not asked about and
carries no ruling. The Q1 allowlist would also refuse `os.open`, because the store does not use it,
but that is a consequence of the ruling and not a ruling on R3-IN42-01.

## Q1, header "R3 rename" (verbatim)

**Question:** Round 3 (R3-WR42-01 and R3-WR42-04): the two forms you ruled on are now caught, but the
no-delete gate still matches on names, so a renamed function slips past it and past the closure gate.
I reproduced `k = os.remove; k(path)` returning []. The reviewer also found `Path.write_text` assigned
to a name, `map(os.remove, ...)`, and `os.system('del ' + path)`. Your Q1 option said 'imported or
renamed os functions'. How should this be closed?

**Options offered:** "Allowlist os attributes (Recommended)" / "Extend the name blacklist" / "Accept as
a threat row"

**Selection (verbatim):** "Allowlist os attributes (Recommended)"

Meaning of the selected option as offered: Test-only. Every `os.X` in the store must be one of the
seven it uses today (unlink, path, link, lstat, fsync, close, write). Any banned name used as an
attribute, called or not, fails, and so does `from os import *`. One rule closes renaming, map,
`__call__`, system, popen and spawn. Each gets a planted example. No source change.

## Q2, header "R3 lookups" (verbatim)

**Question:** R3-WR42-02: six lookup-by-string forms from round 2 are still open, because your Q1
question named only two forms: a computed name (`'un'+'link'` held in a variable, `''.join`, an
f-string), `getattr` assigned to a name, `os.__dict__[...]`, and a `globals()` loop. The store itself
dispatches through `namespace[predicate_name]` over the module constant `_ROOT_CHECKS` (that's how the
disarm legs patch it), so computed lookups can't simply be banned. How should these be closed?

**Options offered:** "Literal lookups only, test-only (Recommended)" / "Accept as a threat row" /
"Refactor the dispatch (source)"

**Selection (verbatim):** "Literal lookups only, test-only (Recommended)"

Meaning of the selected option as offered: A getattr or namespace lookup must use a string literal,
or a name drawn from a module-level tuple of string literals whose entries the gate checks for
mutating parts (which keeps the store's `_ROOT_CHECKS` dispatch). Any `__dict__` access and any
rebinding of getattr fail. Each form gets a planted example. No source change.

## Q3, header "R3 public" (verbatim)

**Question:** R3-WR42-03: `test_write_manifest_is_not_public` misses public routes to
`_write_manifest` under other names. The reviewer showed it still passes with `publish_manifest =
_write_manifest`, a public lambda, or a public function that goes through a private relay. The store is
correct today; the test behind T-42-47 is weaker than it claims. How should this be closed?

**Options offered:** "Strengthen the test (Recommended)" / "Accept, narrow the row"

**Selection (verbatim):** "Strengthen the test (Recommended)"

Meaning of the selected option as offered: Test-only. Every public name in the store is resolved
through aliases, lambdas and calls within the module, and only `submit_request` may reach
`_write_manifest`. The three bypasses each become a planted example that must fail.

## Q4, header "Q2 clarify" (verbatim)

Asked after the 42-05 executor stopped Task 2 as blocked, and after the orchestrator confirmed the
blocker: `_ROOT_CHECKS` (run_service_store.py:84) holds `"_root_unlinked"`, which contains `unlink`
as a substring. Tasks 1 and 3 had been committed at 01a5249078 and 0902739d30.

**Question:** R3-WR42-02 / Q2 can't be applied as worded. The option said dispatch-tuple entries are
'checked for mutating parts', but the store's own `_ROOT_CHECKS` contains `"_root_unlinked"` (the
is-not-a-link predicate), and the gate matches `unlink` as a substring, so the real store fails its own
rule. How should the dispatch entries be checked?

**Options offered:** "Exact names, test-only (Recommended)" / "Whole-token match, test-only" /
"Rename the predicate (source)" / "Exempt it by name"

**Selection (verbatim):** "Exact names, test-only (Recommended)"

Meaning of the selected option as offered: A dispatched or looked-up string fails only if it exactly
equals `_remove_temporary`, `unlink`, or a BANNED_CALLS name. That is sound: any other in-module
function that deletes is already caught in its own body by the AST gate, and os/Path functions by the
allowlist. No source change.
