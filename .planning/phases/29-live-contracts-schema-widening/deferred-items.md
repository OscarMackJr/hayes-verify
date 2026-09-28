# Phase 29 -- Deferred Items and Rulings

## DI-29-01-01: SEC-23-01's outside-glob module-count tripwire (35 -> 36)

**Found by:** the 29-01 executor, during Task 3's wave-1 regression sampling, on 2026-09-28.
`tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`
failed with `assert 36 == 35`, `1 failed, 22 passed`. The orchestrator reproduced it: `1 failed, 22
passed in 2.23s`.

**Cause.** The test pins how many `src/hayes_verify` modules fall outside the `demo1a_*.py` glob.
Its docstring calls the pin "a tripwire for a later non-`demo1a_` module".
`src/hayes_verify/demo1b_contracts.py` (29-01, `9deeb26684`) is exactly that module. In the same
run, the consumer-bypass sweep over every module passed, so the new module does not bypass the
Phase 23 profile gate.

`29-RESEARCH.md`'s pin inventory did not list this pin: it audited the `demo1a_`-keyed patterns,
and this count is not keyed to `demo1a_`.

**Developer ruling (verbatim selection).** Asked through the orchestrator's own AskUserQuestion in
the main session on 2026-09-28: "Bump to 36, pin the name (Recommended)".

**Applied** in `c3a816a0a3`, which touches only `tests/test_demo1a_profile_boundaries.py` (+9/-2):
- `len(outside) == 36`;
- `"demo1b_contracts.py" in outside`;
- `len(outside - {"demo1b_contracts.py"}) == 35`;
- a docstring note citing the ruling.

After the change the file reads `23 passed`, and the line-length test `8 passed`.

**For Phase 30 (orchestrator note, not a ruling).** Every new non-`demo1a_` module under
`src/hayes_verify` will trip this pin again, one ruling each, as designed. Phase 30's plans should
pre-register it.
