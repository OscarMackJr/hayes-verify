# Phase 76 gap rulings (review and verification findings)

- **Asked by:** the orchestrator, using its own `AskUserQuestion`, on 2026-12-07. No subagent sat in between.
- **Asked after:** 76-REVIEW.md (`da75b25096`) and 76-VERIFICATION.md (`1ffcc6a252`, status `gaps_found`, 3/5 SC).
- **Recording:** each selection is copied verbatim below. The developer added no free-text notes to any answer.
- **Scope:** these rulings bind the Phase 76 gap plan. A ruling covers only what its question named.

## G76-01: CR-01, evidence origin with a partial retained set (SC4 / D5LABEL-02)

**Question (verbatim):** "Phase 76 CR-01, which fails SC4 / D5LABEL-02. When a run has a retained set, every workflow slot (033, 039, 042) is labelled "target-fetched". The run service accepts a set that serves only some slots, and the verifier reproduced this: a SEALED run with a set serving only 039 labels 033 and 042 as fetched from the target, although they rest on synthetic records. If the set is supplied, the read model refuses instead. Either fix changes D76-17. How should origin be decided?"

**Options offered:**
- Per record, by digest (Recommended): A record counts as fetched only if its cited content digest differs from the base fixture's digest for that record. That is, the retained set actually replaced it. This works with or without the retained set supplied. A new plant tests a partial set (S039 only). Changes D76-17's rule.
- Require the set when its digest is set: If manifest.retained_set_sha256 is non-null and no retained set is supplied, refuse with a new coded refusal, and decide origins from the retained index. Phase 78 always supplies the set. Simpler, but no report can be built without the set.
- Accept as override: Record CR-01 as accepted: the one Phase 78 render uses the full v6.7 set, which serves all three slots. No code change, and partial sets remain mislabelled in principle.

**Selected (verbatim):** Per record, by digest (Recommended)

## G76-02: WR-02, condition-code resolution (SC1 / D5SEM-03)

**Question (verbatim):** "Phase 76 WR-02, which makes SC1 / D5SEM-03 partial. The read model resolves only the first condition code of each control through the ruled table. Every later code is accepted through R043 (the open trailing-code pattern), so a PASS carrying `EVIDENCE_TAMPERED` builds. For AUTHORITY_GAP and NOT_APPLICABLE rows the first code is never checked at all. How strict should condition-code resolution be?"

**Options offered:**
- Every code exact; R043 only for unruled trailing (Recommended): Each condition code must resolve to its own ruled row (outcome plus code). R043 applies only to a trailing code that has no exact row for that outcome, and never to a code ruled for a different outcome. AUTHORITY_GAP/NOT_APPLICABLE codes get looked up too. Plants for each.
- First code exact, trailing via R043 as now: Keep R043 as the trailing catch-all, but add the missing lookup of the first code for AUTHORITY_GAP and NOT_APPLICABLE. Smaller change; trailing codes stay unchecked.
- Accept as override: Record WR-02 as accepted; SC1 stays as built.

**Selected (verbatim):** Every code exact; R043 only for unruled trailing (Recommended)

## G76-03: WR-03 and WR-01, non-sealed binding and null control_result

**Question (verbatim):** "Phase 76 WR-03 and WR-01. WR-03: for FAILED and BLOCKED runs the read model never binds the fixture manifest to the run and never cross-checks placeholders. The failed fixture lists 3 placeholders against its label's 4, a test hides that, and an unbound manifest is accepted. WR-01: a sealed control with a null control_result crashes with an uncoded TypeError rather than a coded refusal. How should these two be handled?"

**Options offered:**
- Fix both in the gap plan (Recommended): Bind the fixture manifest and cross-check placeholders for every terminal state, and correct the test that compares against the clean corpus. Give a null control_result a coded refusal. Plants for each.
- Fix WR-03 only; carry WR-01: WR-03 affects SC4's placeholder clause; WR-01 fails closed already, so carry it to Phase 77.
- Carry both to Phase 77: Record both as carried debt; no gap plan work for them.

**Selected (verbatim):** Fix both in the gap plan (Recommended)

## G76-04: WR-04, consumption-record well-formedness (D5LABEL-01; amends R76-P2)

**Question (verbatim):** "Phase 76 WR-04: case c ("Authorized run under <authorization>, target <repo>@<sha>") is given to any consumption record that has the 7 keys and matches the run. record_kind, the schema_version value and the authorization_id pattern are not checked, so an id containing Markdown or the word "live" goes verbatim into the label. Your ruling R76-P2 set well-formedness as key set plus types. Tightening it means the synthetic test records need an accepted kind (a D76-18 point). What do you want?"

**Options offered:**
- Tighten: kind, version, id pattern (Recommended): A record whose record_kind or schema_version differs from the committed v6.7 record's, or whose authorization_id fails a strict pattern (no newline, Markdown or "live"), is malformed, so case b per R76-P2. The synthetic test records use the real record_kind. Amends R76-P2's well-formedness.
- Keep R76-P2 as ruled: Record WR-04 as accepted; key set plus types stays the check.
- Carry to Phase 77: Phase 77 renders the label; handle escaping there instead.

**Selected (verbatim):** Tighten: kind, version, id pattern (Recommended)

## Not ruled here

- **IN-01..IN-07** of 76-REVIEW.md: no question was asked about them.
- **The demo0 determinism timeouts:** these remain ruled as environment-bound debt by the 76-03 ruling.
- **D5SCH-02:** it stays partial under R76-P4.
