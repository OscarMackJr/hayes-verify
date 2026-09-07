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
| Full suite result | `./.venv/Scripts/python.exe -m pytest -q` | **Not run in this task.** This row is measured by plan `13-08` Task 2, after this phase's last test file lands, so that §1 reflects everything Phase 13 itself landed rather than a mid-phase tree. The last figure known in this tree is 1291 passed / 0 failed / 0 errors at commit `ca043e7122` (Phase 12's close); that figure is Phase 12's, not this document's, and is not carried forward as if it were current |

That every figure above was genuinely *re-measured* in this task, rather than correctly copied from
an earlier document, is not itself a checkable property — a correctly-copied figure is byte-identical
to a re-measured one. What is checkable, and is checked by plan `13-08`'s copy-and-scope sibling gate,
is *attribution*: every row above names the command it claims to have been measured with, so a reader
can re-run any one of them and a wrong figure is falsifiable in one command.
