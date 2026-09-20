# Phase 24: Target Resolution & Fixture Acquisition - Discussion Log

**Date:** 2026-09-20
**Mode:** discuss (default), questions batched one per area rather than four turns per area

Human reference only. Downstream agents read `24-CONTEXT.md`, not this file.

## Area selection

Presented four phase-specific gray areas, each annotated with what the orchestrator had already
measured in the codebase. Developer selected **all four**, verbatim: *"Acquisition naming,
Platform-evidence seam, Identity-failure taxonomy, Guard-work sequencing"*.

## Area 1 — Acquisition naming

**Why it was a gray area.** `collect_repository_evidence` is the natural name for this phase's
central function and is a banned discovery token, because `demo0_component_discovery.py` classifies
components on exactly these tokens. Measured before asking: the token already appears in 6 files /
11 occurrences under `src/`. Plan 23-03 pinned a banned token and the DEMO-0 regression caught it
only at execution — this is why the question was asked before planning rather than after.

**Options presented:** `acquire_repository_evidence` (recommended) · `read_repository_evidence` ·
`repository_evidence_at_contracted_sha`.

**Selected, verbatim:** *"acquire_repository_evidence (Recommended)"*

**Recorded as:** D24-01, with module `demo1a_evidence_acquisition.py` and the full banned-token set
restated as binding on every plan in the phase.

## Area 2 — Platform-evidence seam

**Why it was a gray area.** Platform evidence must come only from authored, recorded fixture
responses behind a transport-agnostic seam. An existing aa4 provider pair
(`aa4_fixture_evidence_provider.py`, 307 lines, plus `aa4_evidence_contract.py`) already does this
work — but it is aa4-named, and therefore sits outside every demo1a sweep's glob, which is exactly
SEC-23-01's blind spot.

**Options presented:** new demo1a seam (recommended) · reuse `aa4_fixture_evidence_provider` ·
thin demo1a adapter over aa4.

**Selected, verbatim:** *"New demo1a seam (Recommended)"*

**Recorded as:** D24-02 and D24-03. The trade accepted is re-implementation over reuse, bought in
exchange for inheriting every existing Phase 23 guard without widening SEC-23-01's exposure.

## Area 3 — Identity-failure taxonomy

**Why it was a gray area.** A moved ref, a short SHA, a substituted repository and a missing object
are each a governed stop. Whether each gets its own refusal code determines whether each stop is
independently provable and independently reachable.

**Options presented:** one code per failure mode (recommended) · a shared code with a detail field.

**Selected, verbatim:** *"One code per failure mode (Recommended)"*

**Recorded as:** D24-04, with Phase 23's 11-code first-match-wins chain named as the shape to follow,
and Phase 23's SEC-23-02/SEC-23-03 cited as the reason per-code reachability analysis is worth the
extra constants.

## Area 4 — Guard-work sequencing

**Why it was a gray area.** Three guard items were carried into this phase by the Phase 23 close, and
all three concern paths this phase is about to create. Sequencing determines whether a window exists
in which a module is live and its guard is not.

**Options presented:** dedicated guard plan first (recommended) · folded into the plans that create
the paths · dedicated guard plan last.

**Selected, verbatim:** *"Dedicated guard plan, first (Recommended)"*

**Recorded as:** D24-05, with all three inherited items written out in full — T-23-105/AR-4 (widen
the composed walk and populate the declared set, in the same phase), VER-23-01 (widen
`_consumes_a_profile`, already ruled by the developer on 2026-09-20), and SEC-23-01 (the boundary
sweeps' `demo1a_*` glob scope).

## Scope creep

None. All four areas clarified how to implement what the ROADMAP already scopes; no new capability
was proposed by either side.

## Deferred

Recorded in `24-CONTEXT.md` `<deferred>`: Phase 23's open IN-02/03/05/07 information items, the stale
governance declared-sets (12 undeclared documents, all still swept by the live glob), and the ROADMAP
criterion-2 rewording, which is an orchestrator edit rather than a plan task.

## Claude's discretion

Module decomposition beyond the two fixed names, the internal shape of the provider seam, concrete
refusal-code spellings, wave count and plan boundaries beyond "guards first", and fixture repository
layout.
