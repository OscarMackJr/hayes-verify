# Phase 13 — re-put portfolio certification recommendation — **RECOMMENDATION ONLY**

> ## ⚠︎ NO RULING IS RECORDED IN THIS DOCUMENT
>
> This is an agent-prepared recommendation, authored 2026-09-07, re-putting CERT-03 alone (D13-13 —
> the developer's 2026-09-07 scoping selection). Per `CLAUDE.md` § Human checkpoints, an agent **may
> prepare a recommendation; it may not rule, and it may not record a ruling that was not given.**
> Nothing here sets an outcome, nothing here ticks a box in any checkpoint SUMMARY, and nothing here
> changes any prior governance record.
>
> The decision belongs to the developer. If it is not made, the correct record is that it has not
> been made.

---

## 1. What is actually true today, re-measured rather than restated

Every figure below was re-measured in this worktree on 2026-09-07 under `./.venv/Scripts/python.exe`,
with the interpreter binding preflighted first (row 1). No figure below is copied from
`09-CERTIFICATION-RECOMMENDATION.md`, `13-CONTEXT.md`, or `13-RESEARCH.md`; each was obtained by
running the command in its own row, in this task, against the current tree — the repaired
certification gate (Phases 10–12's three fail-open closures plus everything the envelope-boundary,
controls-that-actually-enforce and lint-enforcement phases landed on top).

| Fact | Bound command | Measured |
|---|---|---|
| Interpreter-binding preflight (T-1-28) — proves every row below reads this repository, not the sibling worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` | `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` — resolves under this worktree's `src\hayes_verify`, confirming every other row rests on the correct tree |
| Certification gate outcome and refusal codes over the three real envelopes | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_certification_gate import evaluate_portfolio_certification; import json; print(json.dumps(evaluate_portfolio_certification(*read_all_streams())))"` | `outcome: "BLOCKED"`, `refusals: [{"stream_id": "aa4", "code": "CERTIFICATION_STREAM_BLOCKED"}, {"stream_id": "ruby", "code": "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"}, {"stream_id": "cpp3", "code": "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"}]` — the same outcome and the same three refusal codes `09-CERTIFICATION-RECOMMENDATION.md`'s row recorded on 2026-09-03, but the JSON now also carries `"schema_version": "1.0.0"` and `"outcome_kind": "portfolio_certification_outcome"` keys the Phase 9 output did not have. The verdict did not move; the shape did — Phases 10–12 added these fields to the envelope/outcome schema |
| AA4's `read_state`, transcribed `status`, and `(reachable_from_ref, is_ancestor_of_head)` | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; e=read_all_streams()[0]; s=[x for x in e['stream_recorded_state'] if x['field_path']=='status'][0]['value']; print(e['read_state'], s, e['anchor_status']['reachable_from_ref'], e['anchor_status']['is_ancestor_of_head'])"` | `RESOLVED, expired, (True, True)` — byte-identical to the Phase 9 document's 2026-09-03 row; no change |
| Ruby's `read_state`, transcribed `status`, and `(reachable_from_ref, is_ancestor_of_head)` | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; e=read_all_streams()[1]; s=[x for x in e['stream_recorded_state'] if x['field_path']=='status'][0]['value']; print(e['read_state'], s, e['anchor_status']['reachable_from_ref'], e['anchor_status']['is_ancestor_of_head'])"` | `RESOLVED, CERTIFIED, (False, False)` — byte-identical to the Phase 9 document's 2026-09-03 row; no change |
| CPP3's `read_state`, transcribed `status`, and `(reachable_from_ref, is_ancestor_of_head)` | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; e=read_all_streams()[2]; s=[x for x in e['stream_recorded_state'] if x['field_path']=='status'][0]['value']; print(e['read_state'], s, e['anchor_status']['reachable_from_ref'], e['anchor_status']['is_ancestor_of_head'])"` | `RESOLVED, COMPLETE, (False, False)` — byte-identical to the Phase 9 document's 2026-09-03 row; no change |
| AA4's coverage-matrix citation counts and identity-presence map | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_coverage_matrix import build_coverage_matrix; e=read_all_streams(); m=build_coverage_matrix(*e); c=m['streams']['aa4']['cells']; print(c['citations']['value'], c['identity_presence']['value'])"` | `{'pinned': 0, 'resolved': 0}`, `{'target': 'DECLARED', 'authorization': 'DECLARED', 'reviewer': 'DECLARED_NULL', 'evidence': 'NOT_DECLARED', 'certification': 'DECLARED'}` — byte-identical to the Phase 9 document's 2026-09-03 row; no change |
| Ruby's coverage-matrix citation counts and identity-presence map | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_coverage_matrix import build_coverage_matrix; e=read_all_streams(); m=build_coverage_matrix(*e); c=m['streams']['ruby']['cells']; print(c['citations']['value'], c['identity_presence']['value'])"` | `{'pinned': 2, 'resolved': 2}`, `{'target': 'NOT_DECLARED', 'authorization': 'NOT_DECLARED', 'reviewer': 'NOT_DECLARED', 'evidence': 'DECLARED', 'certification': 'DECLARED'}` — byte-identical to the Phase 9 document's 2026-09-03 row; no change |
| CPP3's coverage-matrix citation counts and identity-presence map | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_coverage_matrix import build_coverage_matrix; e=read_all_streams(); m=build_coverage_matrix(*e); c=m['streams']['cpp3']['cells']; print(c['citations']['value'], c['identity_presence']['value'])"` | `{'pinned': 7, 'resolved': 7}`, `{'target': 'NOT_DECLARED', 'authorization': 'DECLARED', 'reviewer': 'DECLARED', 'evidence': 'DECLARED', 'certification': 'NOT_DECLARED'}` — byte-identical to the Phase 9 document's 2026-09-03 row; no change |
| `pyproject.toml` and `src/hayes_verify/contracts.py` unmodified since the Phase 9 checkpoint | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exits `0` — clean, no drift, same as the Phase 9 document's row |
| Modified-tracked path count in this worktree | `git status --porcelain \| grep -vc "^??"` | `7` — unchanged from the Phase 9 document's 2026-09-03 figure |
| Untracked path count in this worktree | `git status --porcelain \| grep -c "^??"` | `250` — **drifted from the Phase 9 document's 249** (2026-09-03). This tree moves; the count is re-measured here, not copied, exactly as `13-RESEARCH.md` flagged this row as the worked example of why |
| Full suite result | `./.venv/Scripts/python.exe -m pytest -q` | **1304 passed, 0 failed, 1 skipped** in 385.46s (0:06:25) — measured 2026-09-07 by plan `13-08` Task 2, at commit `2e0ab09f62`, after this phase's last test file (`tests/test_governance_coverage_certification_recommendation.py`) landed. The one skip is that same file's own checkpoint gate, correctly reporting `13-09-SUMMARY.md` as not yet executed. This row previously read **Not run in this task**, deferred here by plan `13-07`; the last figure known before this measurement was 1291 passed / 0 failed / 0 errors at commit `ca043e7122` (Phase 12's close). No other row changed. **Post-measurement note, added without a second full-suite run:** a later commit (`4de7854d98`) introduced a self-inclusion defect confined to `13-08-SUMMARY.md`'s own prose (it quoted `RULING_HEADING`'s literal value, which the gate this same plan shipped sweeps every Phase 13 `*-SUMMARY.md` for), turning that one gate file red between that commit and its fix. This row's figure was measured at `2e0ab09f62`, before `13-08-SUMMARY.md` existed, so it never itself witnessed the red state and remains an accurate reading of the tree at that commit. Confirmed green again, without re-running the full suite, by `./.venv/Scripts/python.exe -m pytest tests/test_governance_coverage_certification_recommendation.py tests/test_governance_coverage_phase_seven_security.py -q` (11 passed, 1 skipped, 0 failed). |

That every figure above was genuinely *re-measured* in this task, rather than correctly copied from
an earlier document, is not itself a checkable property — a correctly-copied figure is byte-identical
to a re-measured one. What is checkable, and is checked by plan `13-08`'s copy-and-scope sibling gate,
is *attribution*: every row above names the command it claims to have been measured with, so a reader
can re-run any one of them and a wrong figure is falsifiable in one command.

## 2. What Phase 9 built, and what Phases 10-12 then changed

Phase 9 built the same two artifacts `09-CERTIFICATION-RECOMMENDATION.md` describes: the coverage
matrix's stream-indexed report, carrying no portfolio-level row or column at all, and the distinct,
fail-closed certification-gate decision built on top of it — the matrix reports, the gate decides.
The gate's outcome vocabulary is still exactly the same two members it always was, and neither is
affirmative; nothing since 2026-09-03 has widened it, and no third value exists for a future consumer
to read as a `PASS`.

What changed is the gate underneath that vocabulary, all after the Phase 9 document was put to its
checkpoint on 2026-09-03:

- **The same day, before Phase 10 began.** Phase 9's own post-phase code-review gate found three
  critical fail-open paths in the certification gate — an indeterminable anchor treated as durable,
  `read_state` left unconstrained by the schema enum, and `module` left unbound from the stream
  actually being evaluated. All three were fixed the same day the checkpoint was held, in commits
  `5e60ddf61d`, `9a07ef8ac2` and `e19566e534`; each carries its own driving test observed red against
  the unrepaired gate, and the composite mutation table that originally exposed all three now refuses
  on every row. The `BLOCKED` outcome the developer was shown at the checkpoint rested on the real,
  undegraded envelopes and reproduces identically today — §1 above re-confirms it, byte for byte.
- **The envelope-boundary-agreement phase** closed nine findings against the boundary the gate and
  the coverage matrix share: a call-graph-derived, independently pinned boundary surface; a widened,
  branch-aware single-route detector plus a structural return-form exclusion; a widened field-read
  collector covering five prior silent-drop forms; a cross-file citation resolver; a directional
  field-read asymmetry allowlist; and the permissive mirror gate brought back into lockstep with the
  real gate's own strict union, enforced by a non-drift test over forty degradation cases.
- **The controls-that-actually-enforce phase** closed three controls that previously asserted more
  than they enforced: the reason-vocabulary prefixes are now doubly derived and pinned to the adapters
  that actually emit them; the `enforced-by` marker convention's claim-text analyser resolves every
  marker against a real, called constant rather than trusting the comment; and a claim about the
  identity-authority module's absence from production callers is now a named, non-vacuity-controlled
  test rather than an unenforced docstring assertion.
- **The lint-enforcement phase** shipped the project's first live line-length gate and the `ruff`
  configuration it enforces, closing 234 real violations across 53 tracked files and four further
  gap-closure waves' worth of regressions the gate's own first version missed. Neither the
  certification gate nor the coverage matrix needed a substantive rewrite for this; both were already
  within the enforced line length.

None of this changed what the gate decides against the three real envelopes — §1 above shows the same
`BLOCKED` outcome and the same three refusal codes today as on 2026-09-03. What changed is how much of
the surface around that decision is now itself enforced rather than merely asserted, which is why
re-measuring §1 is not a row refresh: every fact in it now rests on more of the tree actually being
checked than it did when the Phase 9 document was written.

## 3. Prior judgements, closed

Three questions have been genuinely presented to the developer and genuinely declined, and one
scoping question has since been genuinely presented and answered. **None of the three declined
judgements is re-presented here.** This section is a citation of what already happened, not a fresh
question, and nothing outside this section names any of the three identifiers below.

- **D4-15** — the Phase 4 write capability and the `PASS`-capable aggregation. Presented at Phase 6's
  GATE-02 on 2026-08-31 and recorded under its own heading in `06-07-SUMMARY.md` as a checkpoint the
  developer explicitly chose to leave unperformed rather than rule on the substance. Terminal, not
  pending, and untouched by this document.
- **D5-13** — reason-vocabulary completeness. Presented separately and unmerged at the same GATE-02
  on 2026-08-31 and recorded under its own distinct heading in `06-07-SUMMARY.md` the same way,
  independently. Terminal, not pending, and untouched by this document.
- **D7-02** — creating local anchor refs for the Ruby and C++ commits. Presented at Phase 7's own
  blocking checkpoint on 2026-09-02 and recorded in `07-10-SUMMARY.md` as a decline, with no reason
  stated and none inferred. The developer separately re-opened this one specific question themselves
  on 2026-09-03 and selected "Enforce, don't repair — create no ref," which is recorded and enforced
  by a continuous guard test; the exposure itself remains unrepaired. Terminal, not pending, and
  untouched by this document.

**The scope of this re-put.** `09-07-SUMMARY.md` records the developer's 2026-09-03 decline in these
words: *"I will decline to rule on all four. These decisions will be deffered until a future
maintainance/cleanup milestone."* This maintenance/cleanup milestone is that future milestone, which
made the scope of "all four" a genuine question — did it mean CERT-03 alone, or all four of the
judgements above together? That question was put to the developer on 2026-09-07, and they selected
**"CERT-03 only — the written scope holds."** This is a scoping selection, not a ruling on any of the
four judgements, and no agent inferred it. The three judgements named above therefore stay exactly as
recorded — terminal, not re-opened, not re-argued — and only CERT-03 is put again, below.

## 4. What is not true today, and what a reader should know before ruling

- The certification gate's non-refusing outcome is still proven only capable of firing in fixture
  tests; it has never fired against the three real envelopes, which have never produced anything but
  `BLOCKED` (§1 above). Ruling on CERT-03 does not change that — the gate still reads real, current
  state, and a ruling settles only what record this milestone keeps about the state §1 measured, not
  the state itself.
- No live run, live evidence acquisition, result persistence, GitHub App use against the target
  repository, workflow dispatch, push, merge, or binding activation is authorized in this milestone.
  Ruling on CERT-03 would not authorize any of these; the one-run authorization that would have been
  required for a live run expired unused, and nothing in this document or a ruling on it revives it.
- The exposure recorded in Phase 7's own governance record stands: two of the three streams' pinned
  commits are reachable from no ref, and a sibling worktree remains load-bearing for keeping both
  alive. That is one of the three prior judgements closed in §3 above; it is restated here only as a
  condition a reader should know before ruling on CERT-03, not as a fresh question, and this document
  does not ask it again.
- Phase 7's post-review Warnings — fail-open citation classification when a `resolution_state` is
  unrecognised or missing, case-sensitive string-equality hash comparison in the Ruby adapter, and the
  manifest's per-citation `object_type` cross-checked only by a pytest fixture rather than the running
  composition root — remain open Phase 7 debt, not folded into any phase since.
- A ruling on CERT-03 settles only whether `BLOCKED` is accepted as the terminal record for v2.0's
  portfolio certification, or whether the milestone's evidence base should change before that record
  is taken as final. It does not settle any of the three judgements named in §3 — those stay exactly
  as recorded regardless of what happens here — and it does not repair anything: no code in the
  certification gate or the coverage matrix changes as a consequence of a ruling either way.
- §1's figures are attributed to the command that produced them, and that attribution is gated by
  plan `13-08`'s copy-and-scope sibling of the Phase 9 attribution gate. That each figure was
  genuinely re-measured, rather than correctly copied from an earlier document, is not gated and is
  not claimed as gated — a reader who wants certainty beyond attribution should re-run the named
  commands directly.

## 5. Recommendation

**Rule on portfolio certification: given today's re-measured state — AA4 blocked by its own recorded
status, and Ruby and CPP3 both refused as incomplete because neither's anchor is durable, exactly as
on 2026-09-03 — is `BLOCKED` still the correct terminal record for v2.0's portfolio certification, or
should something in this repository's evidence base change first?**

1. Read §1 in full, and re-run at minimum the certification-gate row and the three per-stream rows
   yourself, under `./.venv/Scripts/python.exe`.
2. Decide whether `BLOCKED` — the only outcome the gate has ever produced against real data, on
   2026-09-03 and again today — is the correct terminal record for this milestone, or whether
   portfolio certification should be revisited once a stream's own recorded state changes (e.g. a
   fresh AA4 authorization, or a durable anchor for Ruby or CPP3).
3. If you rule, record your ruling **verbatim**, under its own heading, in plan `13-09`'s checkpoint
   SUMMARY — exactly as the developer's responses to the judgements named in §3 were recorded under
   their own headings.
4. If you decline to rule, say so plainly, using the same standing not-performed convention
   `06-07-SUMMARY.md`, `07-10-SUMMARY.md` and `09-07-SUMMARY.md` all already use, with your stated
   reason or none. **That is a complete and correct record — not a placeholder awaiting a later
   answer.**

**Why present this now.** CERT-03 requires this layer to prepare a recommendation on portfolio
certification and never record a ruling of its own. The gate's `BLOCKED` outcome is real, measured,
and fail-closed by construction (§2) — it is not a defect awaiting a fix, but the honest account of
three streams in their current recorded states, now re-measured against a gate with three additional
fail-opens closed and three phases' worth of further hardening on top of the state the developer was
shown on 2026-09-03. A reader is entitled to know exactly what that outcome rests on before deciding
whether the milestone's record needs anything further.

**Why not rule unconditionally, ever.** This document is agent-authored. Per `CLAUDE.md` § Human
checkpoints, an agent may prepare a recommendation; it may not rule, and it may not record a ruling
that was not given. Nothing above is a ruling, nothing above should be read as one, and
`workflow.auto_advance` does not change that regardless of its configured value — the checkpoint this
recommendation feeds is held inline by the orchestrating session in plan `13-09`, never delegated to
an executor subagent, exactly so that no relayed paraphrase can be mistaken for the developer's own
words.

## 6. Proposed replacement text

**Adopt only if you rule. Recording your response, under its own heading, in plan `13-09`'s
checkpoint SUMMARY — never in this document — is the ruling.**

This document deliberately does not reproduce the checkpoint SUMMARY's own marker vocabulary here —
referred to by constant name (`VERBATIM_MARKER`, `NOT_PERFORMED_MARKER`), never by literal value, per
this plan's own output instruction. Spelling those markers out in a document a future anti-fabrication
sweep may scan would recreate the exact self-inclusion problem such a sweep exists to catch — a
template that spells the marker it polices reads, to a text sweep, exactly like the marker being
asserted. `06-07-SUMMARY.md`, `07-10-SUMMARY.md` and `09-07-SUMMARY.md` all already ship both
permissible shapes in full: a heading naming the checkpoint, followed by either the developer's own
words captured under this repository's standing verbatim-response convention, or the standing
not-performed convention together with the developer's stated reason or none.

Whichever shape the developer's actual response takes, it belongs under a heading naming this
checkpoint in plan `13-09`'s own checkpoint SUMMARY — never in this file, and never inferred from
silence. Nothing else belongs there either: no inferred rationale, no summary of what was "probably
meant," and no box checked on the developer's behalf.

## 7. What I did not do

I did not rule on portfolio certification, and I did not put the checkpoint question to the
developer — that is plan `13-09`'s own task, held inline per the developer's standing precedent for
this class of checkpoint. I did not tick a box, did not set an outcome field, and did not write
`BLOCKED` or `RECOMMENDATION_PREPARED` anywhere as a decision rather than as a measured fact reported
in §1. I did not modify the certification gate, the coverage matrix, either module's schema,
`pyproject.toml`, or any Phase 7, 8, 9, 10, 11 or 12 artifact — confirmed by `git diff --quiet -- src/
tests/ pyproject.toml schemas/` in both of this plan's tasks. I did not edit
`09-CERTIFICATION-RECOMMENDATION.md`, `09-07-SUMMARY.md`, or the Phase 9 certification-record test
module — confirmed byte-identical by `git diff --quiet` against all three in both tasks. I did not
re-present, re-rule, or re-open any of the three prior judgements named in §3 above — each is cited
as closed there, and nowhere else in this document. I did not create a ref, run a live evaluation,
acquire evidence, persist a result, use the GitHub App against the target repository, dispatch a
workflow, push, or merge. I did not run the full test suite in this plan — that single run belongs to
plan `13-08` Task 2, after this phase's last test file lands.
