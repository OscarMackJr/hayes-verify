# Phase 89 — close rulings (R89-C1, R89-C2)

**Sitting:** 2026-12-17, during the Phase 89 close-out. It followed verification passed (0fae0224ab) and code review
(db54ce2c3a: 0 Critical, 6 Warning, 13 Info).
**Ruled by:** the developer, by selection in the orchestrator's question dialog. These are developer rulings, not agent
picks. Each one covers only what its question named.

## R89-C1 — CR89-WR-01..06

**Question (summarised from the dialog):** Verification passed. None of the six review Warnings disproves a written
criterion. The question listed each one:
- WR-01: the cookie is not tied to the port;
- WR-02: a foreign malformed cookie locks the reviewer out (reproduced);
- WR-03: a non-ASCII approver name is refused as a bad form;
- WR-04: the Target page states something false when the kind cannot be read;
- WR-05: the header test does not cover the 89-05 routes;
- WR-06: two guard mutants survive.

It asked how they should be handled.

**Selection (verbatim):** "Gap plan now, all six (Recommended)".

**The option as presented:**

> Plan and execute a Phase 89 gap plan, RED-first: port in the cookie name plus an accept threat row (WR-01), a
> hand-written Cookie parser (WR-02), strict UTF-8 form decoding (WR-03), a truthful page when the kind is unreadable
> (WR-04), header test over every route (WR-05), and tests that kill both mutants (WR-06). Then re-review, re-verify and
> close. The 13 Info items are carried.

## R89-C2 — 89-04 closure-pin STOP handled as a deviation

**Question (summarised):** 89-04's measured server closure differed from its pin after the feat commit (`re.compile`
counted as a dynamic call). The executor fixed the module (a60ed4f74c, `re.fullmatch`) without touching the pin, and
disclosed it rather than stopping. Does the developer accept that handling after the fact?

**Selection (verbatim):** "Accept as deviation (Recommended)".

**Effect:** the handling of 89-04 Deviation 2 stands. No code change follows.

## Not ruled

- The content of the gap plan beyond the option text above. The planner's choices are agent picks under v8.0 Q8.
- The 13 Info items (CR89-IN-01..13) are carried. The option text names this, but no separate disposition was asked.
- The phase is not closed. ROADMAP, REQUIREMENTS and STATE stay unticked until the gap plan is executed and re-verified.

## R89-C3 — CR89G-WR-01/02 after the gap re-review

**Question (summarised):** The gap re-review (5b3e993383) confirms CR89-WR-01..06 closed and found 0 Critical, 2 new
Warnings: CR89G-WR-01, where the T-89-81 accept rationale is wrong because a local service can POST with no Origin
header and is accepted, or can plant a lockout cookie (reproduced); and CR89G-WR-02, where two cookie-parser mutants
survive. It was the second review round on the same surface. The developer was asked how Phase 89 should proceed.

**Selection (verbatim):** "Carry both to Phase 90, close (Recommended)".

**The option as presented:**

> Stop the gap loop here, since there are no Criticals. Name CR89G-WR-01/02 and the 5 Info items as must-consider
> items in the Phase 90 context. Phase 90 adds more routes to this same server, so requiring Origin or Sec-Fetch-Site on
> every POST and correcting T-89-81 fit there. Then re-verify and close Phase 89 by hand.

**Effect:** the gap loop for Phase 89 ends. CR89G-WR-01/02 and CR89G-IN-01..05 are carried to Phase 90 as
must-consider items. T-89-81's rationale is disclosed as inaccurate until Phase 90 corrects it.
