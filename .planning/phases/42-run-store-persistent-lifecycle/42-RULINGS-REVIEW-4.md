# Phase 42 — round-4 review ruling (R4 strategy)

Recorded 2026-10-19. The selection below was made by the developer at the orchestrator's own
AskUserQuestion. Source report: `42-REVIEW-4.md` (commit 27bba66bb3). Before asking, the
orchestrator reproduced three of the reviewer's inputs with `record_mutation_problems`:
`from os import system as s; s('del ' + path)`, `tempfile._os.system('del ' + path)` and
`globals().get('_remove_' + 'temporary')(path)` each returned `[]`. The info items R4-IN42-01..03
were not asked about individually and carry no ruling beyond what the option text names.

## Q1, header "R4 strategy" (verbatim)

**Question:** Round 4: every ruled rule still has bypasses in its own class (I reproduced `from os
import system as s`, `tempfile._os.system(...)`, `globals().get('_remove_'+'temporary')(path)` → [];
the reviewer ran five and they deleted a real file). Rounds 3 and 4 each found new forms after the last
were closed — a static AST gate can't be complete against deliberate obfuscation inside the store. The
store itself is clean today. How should SC3's gate be settled?

**Options offered:** "Close plain forms, accept the rest (Recommended)" / "Close all 5 warnings" /
"Accept all residuals now"

**Selection (verbatim):** "Close plain forms, accept the rest (Recommended)"

Meaning of the selected option as offered: One more test-only plan for the cheap, plausible-by-accident
forms: `from os import` limited to the 7 allowlisted names; any attribute named `os`/`_os` fails;
namespaces only as `globals()[...]` (no .get/.copy/.update/aliasing). Then an `accept` row: deliberate
obfuscation (runtime rebinding of dispatch tuples, match/default shadowing, module __getattr__,
walrus/for/if-block public aliases, builtin `open` renamed) is beyond a static gate, guarded by review;
T-42-48..51 reworded to say exactly what is enforced. SC3 judged on that.

## Q2, header "R4 clarify" (verbatim)

Asked before any plan was written. The orchestrator saw that the Q1 wording, read strictly, conflicts
with the store's own `namespace = globals()` (run_service_store.py:202 and :321).

**Question:** R4 clarify: the option you picked says namespaces are used only as `globals()[...]`,
with no aliasing. But the store itself does `namespace = globals()` once, at lines 202 and 321, and
then indexes `namespace[...]`. Your earlier Q2 ruling allowed 'a name bound to one'. Read strictly, the
new wording would fail the real store and need a source change. How should 'aliasing' be read?

**Options offered:** "One direct binding OK (Recommended)" / "Strict: subscript only (source)"

**Selection (verbatim):** "One direct binding OK (Recommended)"

Meaning of the selected option as offered: Test-only. A name bound once, directly, to `globals()`
stays allowed, matching Q2 and the store as it is. Fail: re-aliasing (`h = g`), a name bound more than
once, any method on a namespace (`.get`, `.copy`, `.update`, ...) and `globals()` used other than as a
subscript or a single direct binding.
