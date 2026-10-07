# Phase 35 gap-closure rulings (R35-G1..G3)

Given by the developer on 2026-10-05, at the orchestrator's own AskUserQuestion, after the Phase 35
code review (`35-REVIEW.md`, 2 Critical, 10 Warning, 5 Info, finding ids CR35-01..CR35-17). The
answers below are the developer's verbatim selections. The question text is the orchestrator's,
quoted in summary. Nothing here is an agent ruling.

## R35-G1 — scope of gap closure

Question: two Critical findings (CR35-01: any well-formed `slot_id` is ACQUIRED while the schema pins
one design slot per class, masked by 35-04's autouse fixture; CR35-02: provenance values such as
`" Jane"` or `"a\nb"` are ACQUIRED but schema-rejected) plus ten Warnings. The fix needs src edits to the
two demo2 modules and a change to an existing assertion (`BASELINE` expects `S_SYNTHETIC_SLOT` to be
ACQUIRED).

Option text as offered: "Write a gap-closure plan (35-06) that makes the orchestrator and seam refuse
everything the schema rejects: slot pinned per class, provenance/disclosure/premise/unreadable
patterns, acquisition_form checked, AGREE recomputed, control-char guard (CR35-01..07, 09). Also
tighten the scanners and the acceptance-implies-schema test (CR35-10..12). The forced BASELINE
assertion change (synthetic slot → design slot) is authorized by this answer. A re-review round
follows."

Developer selection, verbatim: **"Gap-close Crit + Warn (Recommended)"**

Scope boundary: this ruling covers CR35-01 through CR35-12 and the BASELINE slot assertion change
it names. It does not cover CR35-13 through CR35-17 (Info), any other change to an existing
assertion, or any file outside the two demo2 modules, the Phase 35 test files and the schema
builder/schema. Anything else forced is a new developer stop.

## R35-G2 — CR35-08 plan text versus decisions

Question: the cross-class record-id uniqueness check counts records from classes that are
themselves SOURCE_UNAVAILABLE, wrong-class or malformed. The 35-01 plan text says "against every
record id any other class's seam returned". D35-09 and D35-11 say one class's failure never changes
another class's result.

Option text as offered: "Uniqueness counts only records of classes that keep their records
(two-pass check). Add a test where an unavailable class's records collide with an ACQUIRED class,
and that class stays ACQUIRED."

Developer selection, verbatim: **"Decisions govern (Recommended)"**

## R35-G3 — the in-flight shard 1 run

Option text as offered: "Finish shard 1 as an interim no-regression reading of everything outside
demo2, don't start shards 2/3, and run all three shards fresh after gap closure. Gap-closure
executors wait for shard 1 (no concurrent pytest)."

Developer selection, verbatim: **"Let shard 1 finish (Recommended)"**

## R35-G4 — round-2 review (`35-REVIEW-R2.md`, CR35R2-*)

Given by the developer on 2026-10-06, at the orchestrator's own AskUserQuestion, after the round-2
review found 0 Critical, 4 Warning and 4 Info. In the question's summary, the Warnings were:
- CR35R2-W1: two-pass uniqueness still lets a class whose only defect is an internal duplicate id
  knock out another class, which contradicts R35-G2.
- CR35R2-W2: `acquire_six_class_evidence` can raise (`repr()` on a hostile or deeply nested
  unreadable item).
- CR35R2-W3: the D35-05 artifact-byte AST scan can be bypassed by six planted forms.
- CR35R2-W4: the fixture sweep has gaps in non-JSON files.

Option text as offered: "One more gap plan (35-08) closing W1-W4, with a third review round
after. Shards rerun at the end anyway, since src changes. The Info items (I1-I4) are recorded as
debt."

Developer selection, verbatim: **"Gap-close all 4 Warnings (Recommended)"**

Scope boundary: CR35R2-W1 through CR35R2-W4 only. CR35R2-I1 through I4 and CR35-13 through 17
are recorded debt. Any change to an existing assertion is a new developer stop, as is any
file outside the two demo2 modules, the Phase 35 test files, the schema builder and the schema.

## R35-G5 — 35-09 disarm R-W4a was killed by a different node than registered

Given by the developer on 2026-10-06, at the orchestrator's own AskUserQuestion. The question in
summary: 35-09 registered that disarm R-W4a (both case-insensitive `.json` suffix checks reverted)
would be killed by
`tests/test_demo2_fixture_sweep.py::test_the_fixture_sweep_fires_on_a_json_shaped_issuer_outside_a_json_file[uppercase-json-suffix]`.
That node still passed, because the text-path rule reports the same issuer. The disarm was killed
by `...::test_the_fixture_sweep_recognises_an_ems_class_declared_outside_a_json_file[uppercase-json-suffix]`
instead (census `json_files` 0 != 1). No test or figure was changed. Rule 14 makes a differing
registered figure a developer stop.

Option text as offered: "Accept as measured: the mutant is killed, just by a different node. The
issuer [uppercase-json-suffix] case is redundant, not a gap. Record the ruling (R35-G5) and the
corrected kill node in the ledger; the round-3 review also assesses it."

Developer selection, verbatim: **"Record and continue (Recommended)"**

## R35-G6 — round-3 review (`35-REVIEW-R3.md`, CR35R3-*)

Given by the developer on 2026-10-06, at the orchestrator's own AskUserQuestion, after the round-3
review found 0 Critical, 3 Warning and 5 Info. In the question's summary, the Warnings were:
- CR35R3-W1: a 35-08 regression. `_plain` has a depth limit but no work limit, so shared
  references blow up as 2^n, and a hang or a MemoryError escapes the never-raise contract.
- CR35R3-W2: the reach scan lets `state` into a table-dispatched helper, so the seam docstring's
  claim is unenforced.
- CR35R3-W3: a list-valued EMS issuer or class declaration slips past the fixture sweep.

Option text as offered: "One more gap plan (35-10): memoise/budget `_plain` and wrap it (with a
shared-DAG hostile case); close W2 by checking dispatched helpers or by narrowing the docstring
to what is enforced; catch list-valued declarations; fix the T-35-104 citation. Then a round-4
review, the shards and verification. I1-I5 recorded as debt."

Developer selection, verbatim: **"Gap-close W1-W3 (Recommended)"**

Scope boundary: CR35R3-W1 through W3 and the T-35-104 citation correction only. CR35R3-I1 through
I5 are recorded debt. Any change to an existing assertion is a new developer stop, as is any
file outside the two demo2 modules, the Phase 35 test files, the schema builder and the schema.

## R35-G7 — the 35-10 Task 2 test-first RED registration

Given by the developer on 2026-10-06, at the orchestrator's own AskUserQuestion, after the 35-10
executor halted at a rule-14 stop with Task 2 unedited. The question in summary: 35-10 registered
a test-first RED in which `_dispatch_reach_problems` is stubbed to `([], 0)` and
`tests/test_demo2_supplied_artifact_seam.py::test_the_dispatch_scan_fires_on_each_helper_reach_form[tuple-index-dispatch]`
fails on its `!= []` assertion. That node first asserts that the real seam source reads `([], 1)`,
so a `([], 0)` stub fails on that precondition (`assert ([], 0) == ([], 1)`) and never reaches
`!= []`. The count node `test_the_shared_state_reaches_only_the_registered_predicates` fails as
registered (`assert 0 == 1`).

Option text as offered: "Use a `([], 1)` stub for the `[tuple-index-dispatch]` RED, which then
fails on its own `!= []` assertion, and a `([], 0)` stub for the count node, which fails on
`0 == 1`. Each RED proves its own named assertion fires. Record the corrected registration as
R35-G7 in the rulings and the ledger, then resume Task 2."

Developer selection, verbatim: **"Two stubs (Recommended)"**

## R35-G8 — round-4 review (`35-REVIEW-R4.md`, CR35R4-*)

Given by the developer on 2026-10-06, at the orchestrator's own AskUserQuestion, after the round-4
review found 0 Critical, 2 Warning and 4 Info. In the question's summary, the Warnings were:
- CR35R4-W1: the 35-10 `_plain` memo is keyed by id only, so verdicts depend on dict key order
  (fails closed; fix by keying on `(id, depth)`).
- CR35R4-W2: the byte scan allows an `{"artifact_bytes": ...}` dict literal anywhere, which
  falsifies the D35-05 "hashed and nothing else" mitigation claim.

Option text as offered: "One small gap plan (35-12): (id, depth) memo key with the key-order cases
as tests; restrict the artifact_bytes dict literal to the single `state = {...}` in __call__, with
the review's two bypasses planted. Then a narrow verification of just those two fixes (not a full
round-5 review), the shards and goal verification. Info I1-I4 recorded as debt."

Developer selection, verbatim: **"Close W1+W2, targeted re-check (Recommended)"**

Scope boundary: CR35R4-W1 and W2 only. CR35R4-I1 through I4 are recorded debt. Any change to an
existing assertion is a new developer stop, as is any file outside the two demo2 modules and the
Phase 35 test files. After 35-12, a narrow verification of the two fixes replaces a full round-5
review.

## R35-G9 — how D35-05 is enforced, and the 35-12 planner's two readings

Given by the developer on 2026-10-06, at the orchestrator's own AskUserQuestion, after the 35-12
planner's probes found two more D35-05 bypasses that pass every gate before and after the planned
W2 fix:
- PF-1: `self._copy = self._artifact_bytes; return self._copy[:4] == b"%PDF"`
- PF-2: `box["artifact_bytes"] = self._artifact_bytes; return _peek(box)`

### Q1 — enforcing D35-05

Option text as offered: "Change the seam so it computes the sha256 and the is-bytes check once,
in __call__, and never stores or passes the bytes anywhere (not in `state`, not on `self`).
Parsing then becomes impossible by construction, and a test asserts the bytes are not reachable
from `state`/`self`. This needs a seam-module edit and changes existing scan-count assertions
(e.g. `allowed >= 6`); this answer authorizes exactly those count changes. Folded into 35-12
alongside W1."

Developer selection, verbatim: **"Structural: drop the bytes (Recommended)"**

Scope boundary: this authorizes a seam-module edit and changes to existing scan-count
assertions only. Any other existing assertion that the structural change forces is a new
developer stop, to be listed before execution.

### Q2 — the planner's readings of R35-G8

The two readings: (1) the W2 fix may be two lines inserted into the existing
`_scan_artifact_bytes`, with no line removed and no assertion changed; (2) all three of the
review's forms across the two routes are planted.

Developer selection, verbatim: **"Confirm both (Recommended)"**

## R35-G10 — where the two facts are computed (refines R35-G9 Q1)

Given by the developer on 2026-10-06, at the orchestrator's own AskUserQuestion. The question in
summary: R35-G9 said the facts are computed "once, in __call__" and that the bytes are never
stored on `self`. Both cannot hold, because the bytes arrive only as an `__init__` keyword and
`__call__` takes only `self` (two existing tests pin that signature).

The revised 35-12 computes the two facts in `__init__`: whether the artifact is exactly `bytes`,
and its sha256 when it is. It keeps only those two facts and never the bytes. Every check and
refusal still runs in `__call__`.

The only forced change to an existing line is the scan count that R35-G9 authorized,
`tests/test_demo2_supplied_artifact_seam.py:375`, from `assert allowed >= 6, allowed` to
`assert allowed == 2, allowed`.

Option text as offered: "Record as R35-G10 and dispatch 35-12 as revised."

Developer selection, verbatim: **"Accept __init__ split (Recommended)"**
