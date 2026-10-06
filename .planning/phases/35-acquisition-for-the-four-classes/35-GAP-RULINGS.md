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
