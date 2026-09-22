"""EVALUATE-01's collector half: the twenty-one profiled controls' narrow evidence bundles.

**Import allowlist, and why it is narrower than D25-04's ruling text alone would allow.** This
module's only first-party import is `hayes_verify.demo1a_evidence_acquisition`, called exactly
once per run through its public entry point, `acquire_repository_evidence`. Orchestrator decision
OQ1 (2026-09-22, taken under the developer's standing ruling of 2026-09-17 -- not a developer
ruling) keeps this module out of `hayes_verify.demo1a_contracts` as well: that module's own
transitive closure reaches a filesystem-capable call site (`aa4_run_record_sink.open`), which is
transitively reachable capability this layer's whole purpose -- capability-free evidence
consumption -- exists to not carry. This module therefore spells the vocabulary tokens it needs
(the governed-stop codes below) as pinned local constants rather than importing them, and the test
module -- which imports `demo1a_contracts` freely -- proves by membership that nothing here needs
what it does not import. The three enforcing tests are
`test_the_collector_direct_first_party_imports_are_the_declared_seam`,
`test_the_collector_import_closure_is_allowlisted` and
`test_the_collector_does_not_import_its_providers`, all in
`tests/test_demo1a_control_collectors.py`. As with every zero-argument-seam module in this phase,
an import-closure check alone does not prove zero capability -- the four seams
`acquire_repository_evidence` declares are injected, zero-argument callables whose own contract is
proven in `tests/test_demo1a_evidence_acquisition.py`; this module's own claim rests on that proof
together with the import-set check, not on the import-set check alone.

**One seam call per run (D25-04).** `assemble_control_evidence` calls
`acquisition.acquire_repository_evidence` exactly once, looked up as a module attribute at call
time so a test can count the calls, and reads only its public return value: `records`,
`missing_paths`, `acquired_controls` and `unacquired_controls`. It never re-derives what that seam
already computed.

**Stated limit, carried from Phase 24 and not widened here.** Records associate with a control by
evidence-source class, not per control: two sibling controls of the same class receive identical
record tuples. Deciding which record answers which control is an evaluator concern for a later
phase; nothing here claims per-control coverage.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_control_collectors.py
"""

from __future__ import annotations

from typing import Final

from hayes_verify import demo1a_evidence_acquisition as acquisition

MODULE_NAME: Final[str] = "demo1a_control_collectors"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "FIXTURES_ONLY"
