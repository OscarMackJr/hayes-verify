# Phase 9 — prepared portfolio certification recommendation — **RECOMMENDATION ONLY**

> ## ⚠︎ NO RULING IS RECORDED IN THIS DOCUMENT
>
> This is an agent-prepared recommendation, authored 2026-09-03. Per `CLAUDE.md` § Human
> checkpoints, an agent **may prepare a recommendation; it may not rule, and it may not record a
> ruling that was not given.** Nothing here sets `outcome:`, nothing here ticks a box in any
> checkpoint SUMMARY, and nothing here changes any prior governance record.
>
> The decision belongs to the developer. If it is not made, the correct record is that it has not
> been made.

---

## 1. What is actually true today, re-measured rather than restated

Every figure below was re-measured in the primary tree on 2026-09-03 under
`./.venv/Scripts/python.exe`, with the interpreter binding preflighted
(`hayes_verify.__file__` → `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`). No figure
below is copied from `09-CONTEXT.md`, `09-RESEARCH.md`, or any plan; each was obtained by running the
command in its own row, at authoring time, in this tree.

| Fact | Bound command | Measured |
|---|---|---|
| Full suite result | `./.venv/Scripts/python.exe -m pytest -q` | **1162 passed, 0 failed, 0 skipped** in 536.74s (0:08:56) — re-measured 2026-09-03 by plan 09-07 Task 3. This row read **1155 passed** in 408.62s when the document was put to the checkpoint; plan 09-07 Task 1 added seven tests, and the certification-record gate's unexecuted-plan skip became a pass once `09-07-SUMMARY.md` existed. No other row changed. |
| Certification gate outcome and refusal codes over the three real envelopes | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_certification_gate import evaluate_portfolio_certification; import json; print(json.dumps(evaluate_portfolio_certification(*read_all_streams())))"` | `outcome: "BLOCKED"`, `refusals: [{"stream_id": "aa4", "code": "CERTIFICATION_STREAM_BLOCKED"}, {"stream_id": "ruby", "code": "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"}, {"stream_id": "cpp3", "code": "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"}]` |
| AA4's `read_state`, transcribed `status`, and `(reachable_from_ref, is_ancestor_of_head)` | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; e=read_all_streams()[0]; s=[x for x in e['stream_recorded_state'] if x['field_path']=='status'][0]['value']; print(e['read_state'], s, e['anchor_status']['reachable_from_ref'], e['anchor_status']['is_ancestor_of_head'])"` | `RESOLVED, expired, (True, True)` |
| Ruby's `read_state`, transcribed `status`, and `(reachable_from_ref, is_ancestor_of_head)` | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; e=read_all_streams()[1]; s=[x for x in e['stream_recorded_state'] if x['field_path']=='status'][0]['value']; print(e['read_state'], s, e['anchor_status']['reachable_from_ref'], e['anchor_status']['is_ancestor_of_head'])"` | `RESOLVED, CERTIFIED, (False, False)` |
| CPP3's `read_state`, transcribed `status`, and `(reachable_from_ref, is_ancestor_of_head)` | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; e=read_all_streams()[2]; s=[x for x in e['stream_recorded_state'] if x['field_path']=='status'][0]['value']; print(e['read_state'], s, e['anchor_status']['reachable_from_ref'], e['anchor_status']['is_ancestor_of_head'])"` | `RESOLVED, COMPLETE, (False, False)` |
| AA4's coverage-matrix citation counts and identity-presence map | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_coverage_matrix import build_coverage_matrix; e=read_all_streams(); m=build_coverage_matrix(*e); c=m['streams']['aa4']['cells']; print(c['citations']['value'], c['identity_presence']['value'])"` | `{'pinned': 0, 'resolved': 0}`, `{'target': 'DECLARED', 'authorization': 'DECLARED', 'reviewer': 'DECLARED_NULL', 'evidence': 'NOT_DECLARED', 'certification': 'DECLARED'}` |
| Ruby's coverage-matrix citation counts and identity-presence map | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_coverage_matrix import build_coverage_matrix; e=read_all_streams(); m=build_coverage_matrix(*e); c=m['streams']['ruby']['cells']; print(c['citations']['value'], c['identity_presence']['value'])"` | `{'pinned': 2, 'resolved': 2}`, `{'target': 'NOT_DECLARED', 'authorization': 'NOT_DECLARED', 'reviewer': 'NOT_DECLARED', 'evidence': 'DECLARED', 'certification': 'DECLARED'}` |
| CPP3's coverage-matrix citation counts and identity-presence map | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_coverage_matrix import build_coverage_matrix; e=read_all_streams(); m=build_coverage_matrix(*e); c=m['streams']['cpp3']['cells']; print(c['citations']['value'], c['identity_presence']['value'])"` | `{'pinned': 7, 'resolved': 7}`, `{'target': 'NOT_DECLARED', 'authorization': 'DECLARED', 'reviewer': 'DECLARED', 'evidence': 'DECLARED', 'certification': 'NOT_DECLARED'}` |
| `pyproject.toml` and `src/hayes_verify/contracts.py` unmodified by Phase 9 | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exits `0` — clean, no drift |
| Modified-tracked path count in this worktree | `git status --porcelain \| grep -vc "^??"` | `7` |
| Untracked path count in this worktree | `git status --porcelain \| grep -c "^??"` | `249` |

That every figure above was genuinely *re-measured*, rather than correctly copied from an earlier
document, is not itself a checkable property — a correctly-copied figure is byte-identical to a
re-measured one (T-9-x, accepted explicitly rather than claimed as a control). What is checkable, and
is checked, is *attribution*: every row above names the command it claims to have been measured
with, so a reader can re-run any one of them and a wrong figure is falsifiable in one command (T-9-t).

## 2. What Phase 9 built, and what it deliberately did not

Two artifacts, two schemas, two purposes — **the matrix reports; the gate decides.**
`src/hayes_verify/portfolio_coverage_matrix.py::build_coverage_matrix` turns the three shipped
stream envelopes into a stream-indexed coverage matrix with no portfolio-level row or column at all;
`src/hayes_verify/portfolio_certification_gate.py::evaluate_portfolio_certification` is the distinct,
fail-closed decision Phase 9 builds on top of it. CERT-02's own word *distinct* is what forbids
merging the two, and D9-03's design deliberately gives the matrix nothing set-level to report, so
ROADMAP criterion 1 ("asserts no portfolio-level PASS") is trivially checkable: there is no
portfolio-level anything in the matrix to inspect.

The certification gate's outcome vocabulary — `CERTIFICATION_OUTCOMES` — has **exactly two members**,
`BLOCKED` and `RECOMMENDATION_PREPARED`, and **neither is affirmative**. There is no `PASS`, no
`CERTIFIED`, and no third value any future consumer could read as one. This makes ROADMAP criterion 4
("a test proves the layer cannot write a ruling") a **property of the type**, not a policy this
document or any test merely asserts about it: the best value the gate can ever hold is *"a
recommendation is prepared; no ruling has been performed."* Even against a fully clean, hypothetical
input (`tests/test_portfolio_certification_gate.py::test_the_non_refusing_arm_is_reachable_at_all`),
the gate returns `RECOMMENDATION_PREPARED` with an empty refusal list — never a verdict.

Phase 9 built no re-derivation, re-run, or re-certification of any stream result; no repair of Phase
7's own post-review debt; and no live run, evidence acquisition, result persistence, GitHub App use
against the target repository, workflow dispatch, push, merge, or binding activation. Every fact this
document states is checkable by fixture test, code inspection, or written record, per the milestone's
standing scope constraint.

## 3. Prior judgements, closed

Three questions have been genuinely presented to the developer and genuinely declined. **None is
re-presented here.** This section is a citation of what already happened, not a fresh question, and
nothing outside this section names any of the three identifiers below.

- **D4-15** — the Phase 4 write capability and the `PASS`-capable aggregation. Presented at Phase 6's
  GATE-02 on 2026-08-31 and recorded as `RULING NOT PERFORMED` under its own heading in
  `06-07-SUMMARY.md`, verbatim: *"The developer was presented with the prepared, non-binding
  recommendation at the GATE-02 re-presentation on 2026-08-31 and explicitly chose to leave this
  checkpoint unperformed rather than rule on the substance."* Terminal, not pending.

- **D5-13** — reason-vocabulary completeness. Presented separately and unmerged at the same GATE-02
  on 2026-08-31 and recorded as `RULING NOT PERFORMED` under its own distinct heading in
  `06-07-SUMMARY.md`, with the identical developer statement recorded independently for this
  question — neither section states anything about the other's outcome. Terminal, not pending.

- **D7-02** — creating local anchor refs for the Ruby and C++ commits. Presented at 07-10's blocking
  checkpoint on 2026-09-02; the developer's verbatim response, recorded in `07-10-SUMMARY.md`, was
  *"Decline to rule now."* No reason was stated, and none is inferred here. Terminal, not pending;
  the fragility itself stands reported and unrepaired.

**Why D4-15 does not recur, even though Phase 9 builds the milestone's only aggregate.** D4-15's
subject was a `PASS`-capable aggregation reachable through a write capability. § 2 above states the
structural fact that answers this directly: the certification gate's outcome vocabulary is
refusal-only — `BLOCKED` or `RECOMMENDATION_PREPARED`, never an affirmative value — so Phase 9 builds
no `PASS`-capable aggregation at all. D4-15's subject does not arise here; it is not that the same
question was asked again and answered differently, it is that the object the question was about has
no counterpart in what this phase built. Re-presenting D4-15 "because Phase 9 builds an aggregate"
would conflate an aggregate with a `PASS`-capable one, which this aggregate structurally is not.

## 4. What is not true today, and what a reader should know before ruling

- The certification gate's non-refusing outcome (`RECOMMENDATION_PREPARED`) and its unreadable
  refusal code (`CERTIFICATION_STREAM_UNREADABLE`) are both proven *capable* of firing
  (`tests/test_portfolio_certification_gate.py::test_the_non_refusing_arm_is_reachable_at_all`,
  `::test_the_unreadable_arm_is_proven_capable_of_firing`), but neither is exercised against real
  data today — § 1's second row shows `BLOCKED` is the only outcome the real portfolio has ever
  produced, driven entirely by AA4's own recorded `blocked`-class status and by Ruby's and CPP3's
  anchors both being unreachable from any ref.
- The exposure recorded in Phase 7's own governance record stands reported and unguarded: two of the
  three streams' pinned commits are reachable from no ref, and the sibling worktree
  `C:/temp/hayes-rb0-benchmark` remains load-bearing for keeping both alive. That question was
  genuinely presented and closed in the terminal way § 3 records; it is restated here only as a
  condition a reader should know before ruling on portfolio certification, not as a fresh question,
  and this document does not ask it again.
- Phase 7's three post-review Warnings — fail-open citation classification when a `resolution_state`
  is unrecognised or missing, case-sensitive string-equality hash comparison in the Ruby adapter, and
  the manifest's per-citation `object_type` cross-checked only by a pytest fixture rather than the
  running composition root — remain open Phase 7 debt, not folded into Phase 8 or Phase 9.
- § 1's figures are attributed to the command that produced them, and that attribution is gated
  (T-9-t, `tests/test_portfolio_certification_record.py::
  test_every_section_one_row_names_the_bound_command_it_was_measured_with`). That each figure was
  genuinely *re-measured*, rather than correctly copied from an earlier document, is **not** gated
  and is **not** claimed as gated (T-9-x) — a reader who wants certainty beyond attribution should
  re-run the named commands directly.

## 5. Recommendation

**Rule on portfolio certification: given today's measured state — AA4 blocked by its own recorded
status, and Ruby and CPP3 both refused as incomplete because neither's anchor is durable — is
`BLOCKED` the correct terminal record for v2.0's portfolio certification, or should something in this
repository's evidence base change first?**

1. Read § 1 in full, and re-run at minimum the certification-gate row and the three per-stream rows
   yourself, under `./.venv/Scripts/python.exe`.
2. Decide whether `BLOCKED` — the only outcome the gate has ever produced against real data — is the
   correct terminal record for this milestone, or whether portfolio certification should be revisited
   once a stream's own recorded state changes (e.g. a fresh AA4 authorization, or a durable anchor
   for Ruby or CPP3).
3. If you rule, record your ruling **verbatim**, under its own heading, in Phase 9's checkpoint
   SUMMARY — exactly as the developer's responses to each of the three prior judgements named in § 3
   were recorded under their own headings.
4. If you decline to rule, say so plainly, using the same standing not-performed convention
   `06-07-SUMMARY.md` and `07-10-SUMMARY.md` both already use, with your stated reason or none.
   That is a complete and correct record — not a placeholder awaiting a later answer.

**Why present this now.** CERT-03 requires this layer to prepare a recommendation on portfolio
certification and never record a ruling of its own. The gate's `BLOCKED` outcome is real, measured,
and fail-closed by construction (§ 2) — it is not a defect awaiting a fix, but the honest account of
three streams in their current recorded states. A reader is entitled to know exactly what that
outcome rests on before deciding whether the milestone's record needs anything further.

**Why not rule unconditionally, ever.** This document is agent-authored. Per `CLAUDE.md` § Human
checkpoints, an agent may prepare a recommendation; it may not rule, and it may not record a ruling
that was not given. Nothing above is a ruling, nothing above should be read as one, and
`workflow.auto_advance` does not change that regardless of its configured value.

## 6. Proposed replacement text

**Adopt only if you rule. Recording your response, under its own heading, in Phase 9's checkpoint
SUMMARY — not in this document — is the ruling.**

This document deliberately does not reproduce the checkpoint SUMMARY's own marker vocabulary here.
Spelling those markers out in a document this phase's own anti-fabrication gate sweeps would recreate
the exact self-inclusion problem that gate exists to catch (the same reason D9-08's detector is
assembled from fragments rather than written as a contiguous literal) — a template that spells the
marker it polices reads, to a text sweep, exactly like the marker being asserted. `06-07-SUMMARY.md`
and `07-10-SUMMARY.md` both already ship both permissible shapes in full: a heading naming the
checkpoint, followed by either the developer's own words captured under this repository's standing
verbatim-response convention, or the standing not-performed convention together with the developer's
stated reason or none.

Whichever shape the developer's actual response takes, it belongs under a heading naming this
checkpoint in Phase 9's own checkpoint SUMMARY — never in this file, and never inferred from silence.
Nothing else belongs there either: no inferred rationale, no summary of what was "probably meant,"
and no box checked on the developer's behalf.

## 7. What I did not do

I did not rule on portfolio certification. I did not tick a box, did not set an `outcome` field, and
did not write `BLOCKED` or `RECOMMENDATION_PREPARED` anywhere as a decision rather than as a measured
fact reported in § 1. I did not modify `src/hayes_verify/portfolio_certification_gate.py`,
`src/hayes_verify/portfolio_coverage_matrix.py`, either module's schema, or any Phase 7 or Phase 8
artifact. I did not re-present, re-rule, or re-open any of the three prior judgements named in § 3 —
each is cited as closed there, and nowhere else in this document. I did not create a ref, run
a live evaluation, acquire evidence, persist a result, use the GitHub App against the target
repository, dispatch a workflow, push, or merge. I did not modify `06-07-SUMMARY.md`,
`07-10-SUMMARY.md`, or any other prior phase's record.
