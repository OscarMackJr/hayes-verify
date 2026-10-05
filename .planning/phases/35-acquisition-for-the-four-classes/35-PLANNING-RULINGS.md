# Phase 35 — Planning-time rulings

Asked by the plan-phase orchestrator at its own AskUserQuestion in the main session on 2026-10-05,
after research surfaced two developer stops. Selections are recorded verbatim. The question text is
the orchestrator's; nothing beyond the selected option is inferred.

## R35-P1 — SEC-23-01 outside-glob pin (forced assertion change, D35-16 stop)

**Question:** Each new src/hayes_verify/demo2_* module forces the SEC-23-01 pin in
test_demo1a_profile_boundaries.py (len(outside) == 45, plus the new_since_phase_23 set and the derived
35) to change in the same commit. That is a forced change to an existing assertion, which D35-16 makes a
developer stop. How should Phase 35 handle it?

**Selected (verbatim):** "Bump 45→47, two modules (Recommended)"

**Option as offered:** Exactly two new modules: demo2_evidence_acquisition.py (pure orchestrator) and
demo2_supplied_artifact_seam.py (one parametrised seam, hashlib only). The plan bumps 45→47 and adds both
names to new_since_phase_23 in the creating commit, as Phases 29-31 and 34 did (Phase 34: e40dd7f0fd,
44→45).

**Scope of this ruling:** only the change it names. `len(outside) == 45` becomes `== 47`, and the two
named modules are added to `new_since_phase_23` (so the derived `== 35` is unchanged). It does not
authorise a third `src/hayes_verify` module or any other assertion edit. Either of those is a new stop.

## R35-P2 — Observations channel content (D35-13 vs D35-15)

**Question:** D35-13 says observations are populated 'where content is actually read (the repository
and platform providers)'. But the certified providers return only digests and metadata, not parsed
content, and their repository reads go through demo1a_git_reader→subprocess, which D35-15 bans from any
demo2_* import closure. What should the observations channel carry in Phase 35?

**Selected (verbatim):** "Digest reference for all six (Recommended)"

**Option as offered:** Every class's observation is an opaque reference (record id + content_sha256),
digest-bound to its six-field record. Fact extraction for repository/platform is deferred to Phase 36
collectors. The certified providers are not edited, and no demo2 module imports them (injection only).
