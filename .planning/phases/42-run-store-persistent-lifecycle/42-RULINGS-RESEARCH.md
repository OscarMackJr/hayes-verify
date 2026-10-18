---
phase: 42-run-store-persistent-lifecycle
date: 2026-10-18
source: the orchestrator's own AskUserQuestion, one question per call, in the /gsd-plan-phase 42 session
covers: R42-01..R42-05, the open questions of 42-RESEARCH.md (Open Questions 1-4 and Assumption A5); R42-06, the planner's revision-1 observation on roots under a junction; and nothing else
---

# Phase 42 — developer rulings on the research open questions

The researcher raised these as developer stops or confirmations. Each ruling covers only what its
own question named. Every selection was the option marked "(Recommended)", which was the
orchestrator's recommendation; selecting it is the developer's ruling.

## R42-01, header "OQ1 unlink" (verbatim)

**Question:** D42-06 requires the temporary file to be removed after the os.link publish, and both
precedents remove it with os.unlink. D42-08's SC3 AST gate bans `unlink`. How should the conflict be
resolved?

**Options offered:** "One gated unlink site (Recommended)" — The gate allows exactly one os.unlink,
inside _remove_temporary, applied only to the name mkstemp returned. Planted controls turn red on any
other unlink, a second unlink site, os.remove, Path.unlink, rmtree, replace, rename,
write_bytes/write_text, or a w/a/+ open. Writes go through an os.write loop, so there is no "wb"
literal. / "Drop the temp file" — Write directly with os.open(final, O_CREAT|O_EXCL|O_WRONLY|O_BINARY),
so no unlink exists anywhere. This changes D42-06: a crash can leave a partial file at the final name.

**Selection (verbatim):** "One gated unlink site (Recommended)"

## R42-02, header "OQ2 clock" (verbatim)

**Question:** evaluate_request can fail in two ways that are caller errors, not request refusals:
SVC_CLOCK_INSTANT_INVALID (the injected `now` is invalid) and a TypeError for a non-frozenset ledger. A
journal entry cannot record an invalid entered_at_utc. How should the store treat them?

**Options offered:** "Raise, never journal (Recommended)" — Both are raised before anything is
written. The journal's reason_code enum is then exactly 20 codes: REQUEST_REFUSAL_CODES (12) +
PROFILE_REFUSAL_CODES (3) + AUTHORIZATION_DEFECT_CODES (5). / "Journal the clock code" — Journal
SVC_CLOCK_INSTANT_INVALID too. The entry would need a different instant source or a nullable
entered_at_utc, which changes D42-20.

**Selection (verbatim):** "Raise, never journal (Recommended)"

## R42-03, header "OQ3 auth id" (verbatim)

**Question:** D42-20 says a journal entry records "the authorization id, when one was present and
well-formed". Which id is that? The two candidates differ only in the SVC_AUTHORIZATION_ABSENT
mismatch case.

**Options offered:** "Request's run_authorization_id (Recommended)" — Recorded when the request is a
dict and the value matches AUTHORIZATION_ID_PATTERN; otherwise null. It is what the requester claimed,
available even when no record matches. / "Record's authorization_id" — The id from the authorization
record that was supplied, when it is well-formed; otherwise null.

**Selection (verbatim):** "Request's run_authorization_id (Recommended)"

## R42-04, header "Chain tail" (verbatim)

**Question:** A backward hash chain cannot see its own tail: deleting or rewriting the LAST event
leaves verify_chain at () (measured). Under SC2, the planted removed and altered controls would target
a middle event. How should Phase 42 handle the tail?

**Options offered:** "Accept now, anchor in 43 (Recommended)" — SC2's plants target a middle event.
Tail truncation and last-event alteration become `accept` threat rows, with the limit stated in the
module docstring. A head anchor (the terminal record citing the head) is left to Phase 43's
terminal-record design. / "Add a head anchor now" — Phase 42 adds a head mechanism so tail loss is
detectable now. This is new design that the CONTEXT does not cover, and it may constrain Phase 43.

**Selection (verbatim):** "Accept now, anchor in 43 (Recommended)"

## R42-05, header "OQ4 roots" (verbatim)

**Question:** Under the D42-01 refusal set, a store root under the real .git/, src/ or tests/ is
ACCEPTED (measured). Any root inside the repository other than evidence/, generated/, .planning/ and
the repository root itself is allowed, because tmp_path lives under the in-repo .pytest-temp. Keep the
set as ruled?

**Options offered:** "Keep D42-01 as ruled (Recommended)" — No change. SC3's no-new-file test and §
Scope ensure nothing durable is created in the repository. / "Also refuse .git/" — Add a refusal code
for a root at or under .git/, under every spelling, with its own leg test. This is a new ruling,
D42-21.

**Selection (verbatim):** "Keep D42-01 as ruled (Recommended)"

## R42-06, header "Under-link" (verbatim)

Raised by the planner's revision 1, not by the research.

**Question:** D42-01 refuses a store root that IS a link or junction. Measured: a root that is not
itself a link but sits UNDER a junction (e.g. <junction to repo root>/docs) is accepted, for both the
real and the fake repository. Protected targets reached through a junction (…/evidence, …/.planning,
the root itself) are still refused, because the walk resolves identity. How should this be ruled?

**Options offered:** "Accept as ruled, pin it (Recommended)" — This is D42-01 as written: only the
final component is checked for being a link, and identity resolution still catches protected trees.
Add the measured row (<junction>/docs gives None) to the pre-registered table, plus an `accept` threat
row. / "Refuse any link on the path" — New ruling D42-21: refuse a root if any ancestor component
is a link or junction, with its own code and leg test. tmp_path itself is under the in-repo
.pytest-temp; that path is not a link, but this has to be measured.

**Selection (verbatim):** "Accept as ruled, pin it (Recommended)"
