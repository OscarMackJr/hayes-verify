---
phase: 07-stream-evidence-readers
document: anchor-fragility recommendation
status: PREPARED, NON-BINDING -- NOT A RECORD OF ANY OUTCOME
prepared: 2026-09-02
prepared_by: Claude (/gsd:execute-phase 07)
gate: 07-10-PLAN.md Task 3 (checkpoint:human-verify, gate="blocking")
---

# D7-02 -- The Ruby And C++ Anchor Fragility: A Prepared Recommendation

## 1. What this document is

This is a prepared, non-binding recommendation, in the same form `.planning/phases/01-github-app-
launcher/01-INSPECTION-RECOMMENDATION.md` and `.planning/phases/06-d8-gate-closure/06-D4-15-
RECOMMENDATION.md` established. It records a measured fact and describes one option a human could
take in response. It does not decide anything, and it is not a record of any decision -- neither
this session's nor any prior one's.

Per `CLAUDE.md` section "Human checkpoints": an agent may prepare this kind of document, and may
not rule on it. Nothing below should be read as a position taken on the question this document
raises. The plan that produced this file (`07-10-PLAN.md`) carries a separate, blocking checkpoint
task whose own outcome -- whatever it turns out to be -- is recorded in that plan's own
`07-10-SUMMARY.md`, never here. This file stays exactly as written regardless of what happens at
that checkpoint; `07-10-PLAN.md`'s own acceptance criteria require a byte-identical comparison
against this file's first commit to prove that.

## 2. The measured facts

Every command below was executed read-only, against this repository's own object store, at
execution time -- not carried forward from any earlier plan's SUMMARY. Measured 2026-09-02.

- `git for-each-ref --contains b51c050f639b1c8dfe9440296021b928f6f8aec6` -- returned nothing. No
  ref in this repository contains the C++ (CPP3) stream's pinned commit.
- `git for-each-ref --contains 01954bdfa33b9413c1c279dd82eee15bc243d0ef` -- returned nothing. No
  ref in this repository contains the Ruby (RB6G18) stream's pinned commit.
- `git merge-base --is-ancestor 01954bdfa33b9413c1c279dd82eee15bc243d0ef HEAD` -- exit code `1`.
  The Ruby commit is not an ancestor of `HEAD`.
- `git merge-base --is-ancestor b51c050f639b1c8dfe9440296021b928f6f8aec6 HEAD` -- exit code `1`.
  The C++ commit is not an ancestor of `HEAD`.
- `git merge-base --is-ancestor 01954bdfa33b9413c1c279dd82eee15bc243d0ef
  b51c050f639b1c8dfe9440296021b928f6f8aec6` -- exit code `0`. The Ruby commit *is* an ancestor of
  the C++ commit, so both non-AA4 streams hang off one single line of history.
- `git worktree list` -- shows a worktree at `C:/temp/hayes-rb0-benchmark`, in a detached-HEAD
  state, checked out at `b51c050f63` (the C++ stream's own pinned commit, abbreviated). No branch
  or tag names that worktree's HEAD. It is the only entry in the worktree list touching either
  pinned commit's line of history; every other listed worktree in this environment sits on a
  distinct, unrelated line of history.
- `git rev-parse v1.0.1^{commit}` -- resolves to `c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b`, the
  AA4 stream's own pinned commit. `v1.0.1` is a real, committed tag. The AA4 stream is anchored by
  a ref; the other two are not.

Read together: the Ruby and C++ commits are reachable in this repository's object store today (as
`git rev-list --all` would confirm, since `rev-list --all` walks reflogs and every worktree's HEAD,
not merely refs), but neither is reachable through any ref. The only thing currently keeping either
object alive is the sibling worktree's detached HEAD.

## 3. The consequence, stated plainly

If the worktree at `C:/temp/hayes-rb0-benchmark` were ever removed, or if `git worktree prune` were
ever run against a repository state where that worktree no longer exists, both the Ruby and the
C++ pinned commits would become eligible for garbage collection the next time `git gc` runs against
this repository -- because nothing else references them. If that collection ever occurred, two of
this milestone's three evidence streams would no longer be readable from committed Git objects at
all, and every phase of v2.0 built on top of them -- this one, and the two that follow it -- would
have nothing left to read for those two streams.

The AA4 stream carries no equivalent exposure: its pinned commit is reachable through the `v1.0.1`
tag, a ref this repository already carries, and tags are not affected by worktree removal or
pruning.

## 4. What this layer did about it: nothing, deliberately

No tag, branch, or other ref was created by this phase to make the Ruby or C++ commit durable
against the exposure described above. That is not an oversight; it is the layer's own stated
identity (D7-02, `07-CONTEXT.md`): this layer references committed evidence and creates nothing.
Creating a ref is itself a write to this repository's ref namespace, and no ref-writing verb is on
the read-only provider's capability allowlist at all.

Two existing, independently-runnable checks make that statement checkable rather than merely
asserted:

- `tests/test_stream_git_object_provider.py::test_allowed_verbs_are_exactly_the_four_read_only_verbs`
  -- asserts the provider's entire verb allowlist is exactly four read-only verbs (`cat-file`,
  `rev-parse`, `for-each-ref`, `merge-base`), with `worktree` -- the one verb family that could
  create, move, or remove a worktree or its anchoring effect -- deliberately never admitted.
- `tests/test_stream_portfolio_reader.py::test_the_layer_created_no_ref_naming_any_pinned_stream_commit`
  -- runs the real reader against the real object store and asserts, afterward, that no ref in this
  repository names either non-AA4 pinned commit -- i.e. that running the reader did not itself
  change the fact recorded in section 2 above.

Both were re-run as part of producing this document and both passed, against the live tree, at the
same commit this document's own measurements above were taken against.

## 5. The option a human may consider

Creating local anchor refs -- for instance, a lightweight tag on each of the Ruby and C++ pinned
commits -- would make both objects reachable from a ref and therefore safe against the pruning
scenario in section 3, the same way `v1.0.1` already protects the AA4 commit. `07-CONTEXT.md`'s own
"Deferred Ideas" section records this same option and states plainly that acting on it is a human
governance decision, not something this phase's own layer performs.

What that option would cost: it is a write to this repository's ref namespace, made by someone
with the authority to do it, outside this read-only layer entirely -- this phase's provider has no
verb capable of performing it and none was added for the purpose. It would also mean this
repository, rather than a separate sibling worktree, becomes the sole thing keeping those two
stream commits alive, which is arguably a more legible place for that responsibility to live than
an unrelated worktree checked out for a different purpose.

What it would not change: neither stream's own recorded content, certification, or authority. It
is purely a durability measure over already-existing, already-committed objects -- it does not
touch what either stream says, only whether the object holding what it says can be lost.

This section describes the option; it does not take a position between taking it and leaving things
as they are.

## 6. Status of this question

No outcome is recorded in this document, for either side of the option described in section 5, and
none will ever be written into this file regardless of what is eventually recorded elsewhere. This
document is upstream of that question, not downstream of it -- it exists to make the question
askable with settled evidence behind it, and the place that question gets asked, and its outcome (if
any) gets written down, is `07-10-PLAN.md`'s own checkpoint task and that plan's own SUMMARY. If, at
the time a reader reaches this section, no one has yet been asked the question in section 5 at all,
that is the accurate and complete state to report -- this document does not anticipate, infer, or
stand in for whatever is eventually written there.
