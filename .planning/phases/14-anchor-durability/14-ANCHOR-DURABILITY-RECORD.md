# Plan 14-01 — anchor durability: before/after disclosure

Authorised by the developer on 2026-09-07, as a clause volunteered alongside — and explicitly
separate from — the CERT-03 ruling recorded in `.planning/phases/13-governance-coverage/13-09-SUMMARY.md`.
Their words: authorising "making the two floating anchors durable." That authorisation covers
creating local refs and updating the manifest to match. It does not cover pushing, live runs,
evidence acquisition, result persistence, GitHub App use, workflow dispatch, merge, or binding
activation. None of those are done here.

## 1. Before — measured 2026-09-07, prior to Task 2's mutation

Every figure below was measured in this worktree, under `./.venv/Scripts/python.exe`, before any tag
was created or any manifest byte changed. Each row names the command that produced it.

| Fact | Bound command | Measured |
|---|---|---|
| Ruby commit `01954bdfa33b9413c1c279dd82eee15bc243d0ef` anchor status | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_git_object_provider import anchor_status, REPOSITORY_ROOT; import json; print(json.dumps(anchor_status('01954bdfa33b9413c1c279dd82eee15bc243d0ef', repository_root=REPOSITORY_ROOT)))"` | `reachable_from_ref: False`, `containing_refs: []`, `is_ancestor_of_head: False`, `provider_error: None` |
| CPP3 commit `b51c050f639b1c8dfe9440296021b928f6f8aec6` anchor status | same command with cpp3's commit | `reachable_from_ref: False`, `containing_refs: []`, `is_ancestor_of_head: False`, `provider_error: None` |
| Manifest-recorded `anchoring_worktree` for both streams | `schemas/stream_manifest.json` §`streams.ruby.anchor.anchoring_worktree` / §`streams.cpp3.anchor.anchoring_worktree`, read directly | `"C:/temp/hayes-rb0-benchmark"` for both |
| Portfolio certification outcome and refusal codes | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_certification_gate import evaluate_portfolio_certification; import json; print(json.dumps(evaluate_portfolio_certification(*read_all_streams())))"` | `outcome: "BLOCKED"`, `refusals: [{"stream_id": "aa4", "code": "CERTIFICATION_STREAM_BLOCKED"}, {"stream_id": "ruby", "code": "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"}, {"stream_id": "cpp3", "code": "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"}]` |
| Ancestry relationship between the two commits | `git merge-base --is-ancestor 01954bdfa33b9413c1c279dd82eee15bc243d0ef b51c050f639b1c8dfe9440296021b928f6f8aec6` | exits `0` — ruby's commit **is** an ancestor of cpp3's commit; the single detached HEAD below is the only reachability root for both |
| Worktree list entry for `C:/temp/hayes-rb0-benchmark` | `git worktree list \| grep -i "rb0-benchmark"` | `C:/temp/hayes-rb0-benchmark  b51c050f63 (detached HEAD)` — present, detached at cpp3's commit, and it is this HEAD that also keeps ruby's commit (its ancestor) alive |
| Existing `evidence/*` tags before this plan | `git tag -l "evidence/*"` | *(empty — no output)*; full tag list is `hayes-verify-v0.1.0`, `v1.0`, `v1.0.1`, `v2.0` |

This is the "before" half of the disclosure. Task 3 appends the "after" half beside it, plus the
disclosure section itself.
