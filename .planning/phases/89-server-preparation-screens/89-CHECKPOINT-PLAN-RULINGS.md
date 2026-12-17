# Phase 89 — planning rulings (R89-P1, R89-P2)

**Sitting:** 2026-12-17, during `/gsd-plan-phase 89`, after research (340f882343).
**Ruled by:** the developer, by selection in the plan-phase question dialog. These are developer
rulings, not agent picks. Each one covers only what its question named.

## R89-P1 — adapter extra-tops pin

**Question as asked:** "Phase 89 has two rulings that conflict. R88-C1/D89-03 pins the console adapter's extra import tops to exactly {"http","urllib"}. D89-07 requires escaping with html.escape, and that adds `html` as a third top (the researcher measured this). Which should give way?"

**Options offered:**
- Pin {html,http,urllib} (Recommended)
- Keep {http,urllib}
- Stop to re-word ruling

**Selection (verbatim):** "Pin {html,http,urllib} (Recommended)"

**Effect:** the adapter's extra closure tops are pinned to exactly `{"html","http","urllib"}`. D89-07's
`html.escape` stands. The plan and the SUMMARY disclose that this departs from R88-C1/D89-03's
two-top wording. R88-C1 and D89-03 are otherwise unchanged.

## R89-P2 — token comparison

**Question as asked:** "D89-04 calls for hmac.compare_digest to compare the token. secrets.compare_digest is the same function object (verified on Python 3.12.10), and using it avoids adding `hmac` as another top. Which should the plan use?"

**Options offered:**
- secrets.compare_digest (Recommended)
- hmac.compare_digest

**Selection (verbatim):** "secrets.compare_digest (Recommended)"

**Effect:** the token comparison uses `secrets.compare_digest`. `hmac` is not a top. The plan discloses
the equivalence (`secrets.compare_digest is hmac.compare_digest`).

## Not ruled here

Research open questions 2 (`read_review` in the core) and 3 (the result page after a restart) were
not asked. They remain agent picks under v8.0 Q8 and must be disclosed as picks.
