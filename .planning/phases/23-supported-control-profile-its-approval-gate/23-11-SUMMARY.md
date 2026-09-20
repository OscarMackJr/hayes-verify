---
phase: 23-supported-control-profile-its-approval-gate
plan: 11
status: complete
subsystem: demo1a-profile
tags: [profile, approval-gate, WR-01, IN-01, PROFILE-02, T-23-92, T-23-93, T-23-94, T-23-95, T-23-96, T-23-97, gap-closure]
requires:
  - src/hayes_verify/demo1a_profile_consumption_gate.py (Phase 21: profile_consumption_refusal, blob_at_commit, RULING_SECTION_HEADING_PATTERN, NOT_YET_RULED_SENTINEL, REFUSAL_CODES; read only, byte-unchanged under override 28)
  - .planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md (the developer's ruling record; read at PROFILE_RULING_RECORD_COMMIT, never edited, override 39)
  - docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json (23-08; read only, byte-unchanged)
provides:
  - src/hayes_verify/demo1a_profile_approval_gate.py - PROFILE_ID_NOT_AS_RULED, PROFILE_APPROVED_ON_NOT_AS_RULED, approved_on_from_record, _PROVENANCE_ITEM, _PROVENANCE_PREFIX, _PROVENANCE_DATE_RE, _profile_id_as_ruled, _approved_on_as_ruled, _ruled_options_all_approving, _APPROVAL_CHECKS, _LOADER_REFUSAL_CODES; a derived APPROVAL_GATE_REFUSAL_CODES of eleven codes; fifteen capability pairs
  - tests/test_demo1a_profile_approval_gate.py - six new items (48 collected); a dated SYNTHETIC provenance line
  - tests/test_demo1a_profile_checkpoint_record.py - _approved_on_from_record delegating to the module (16 collected, unchanged)
affects: [24, 25, 26, 27]
tech-stack:
  added: []
  patterns:
    - "a constant the module declares but no predicate reads is not a control; binding it means calling it from the chain, and proving that with a leg that removes it"
    - "a governance date is read mechanically from one line of the developer's own record, or refused -- never defaulted, normalised or supplied by an agent"
    - "the declared order and the enforced order are one object, so drift is impossible rather than discouraged; a reordering of that object must be observed changing the answer, or the derivation proves nothing"
    - "one parser of a human record, in the module, with the test tree delegating to it -- two parsers of the same record are one too many"
    - "an arity change to shared predicates is bounded by an ast sweep for the predicate NAMES across the whole tree, not for a shared builder"
key-files:
  created:
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-11-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_profile_approval_gate.py
    - tests/test_demo1a_profile_approval_gate.py
    - tests/test_demo1a_profile_checkpoint_record.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "WR-01 is closed at two of its three paragraphs BY DESIGN. `profile_id` and `approval.approved_on` are now bound; `load_approved_profile`'s working-tree read is NOT closed and is recorded as a stated limit in the module docstring."
  - "The date reader matches the provenance line by the `**Provenance:** ` prefix, not by the test tree's `.*AskUserQuestion.*` pattern, because the SYNTHETIC records in the gate's test file carry a provenance line that must never mention `AskUserQuestion`. Over the real record the two readings return the same single line -- measured before anything was written."
  - "The identity check sits immediately after the record-commit check and the date check immediately after the ruled-option check, both for stated reasons recorded in a comment beside `_APPROVAL_CHECKS`."
  - "`::test_the_refusal_precedence_is_first_match_wins` keeps its literal eleven-name tuple. It is the human-readable statement of the order and must not become a tautology; it compares that literal against the DERIVED tuple, so a reordering of `_APPROVAL_CHECKS` fails it."
  - "The uniform `(profile, text)` call shape gave five predicates a `_text` parameter they ignore. Five neutralising lambdas became `lambda *_args: True` and three direct one-argument call sites took `\"\"`. No leg's assertion changed."
metrics:
  started: 2026-09-20
  completed: 2026-09-20
  tasks: 2
  files: 5
---

# Phase 23 Plan 11: The Profile's Own Identity, Its Governance Date, and One Declared Refusal Order

A supported-control profile can no longer pass the Phase 23 gate under an identity the ruling
never named, or claiming a governance date the developer's own record does not carry; and the
refusal order the module declares is now the order it enforces, by construction rather than by a
reader's good intentions. The developer's ruling record was read and never written.

## WR-01 is closed at two of its three paragraphs, by design

State this plainly, because a SUMMARY reader should not have to open the plan to learn it.

`23-REVIEW.md` WR-01 makes three observations. Two are closed here:

1. **`profile_id` was unbound.** `PROFILE_ID` was declared in the module and referenced only by
   `approved_profile_from_candidate`, never by a predicate the gate called. Two documents carrying
   different ids and the same ruled controls were both consumable, so a Phase 24+ consumer keying
   on the id could be handed either. **Closed** by `_profile_id_as_ruled`, refusing
   `PROFILE_ID_NOT_AS_RULED`.
2. **`approval.approved_on` was unbound.** It was free text within the schema's date shape,
   including a date before the ruling commit. **Closed** by `_approved_on_as_ruled`, refusing
   `PROFILE_APPROVED_ON_NOT_AS_RULED` for any date but the one `approved_on_from_record` reads
   from M2's own provenance line in the record at the pinned commit.

The third is **not** closed, and is not claimed to be:

3. **`load_approved_profile` reads the working tree, not a committed object**, while D23-03 and
   D23-04 bind every other Phase 23 read to a commit. This remains **open**. It is recorded as a
   stated limit in the module docstring -- stated as a limit, never as a reassurance -- named
   beside the checks that bound the exposure: the controls digest, the identity check, the date
   check, the version fill and the class projection, each pinning a field to something outside the
   document, so an uncommitted edit to any of them is refused rather than consumed. The docstring
   names `::test_load_approved_profile_refuses_an_absent_or_non_strict_document` as the item that
   exercises the loader. Changing the loader to read a committed object is out of scope (override
   40) and would change what that item exercises over a `tmp_path` root with no repository.

`23-REVIEW.md` itself states the concrete exposure as "now settable by an uncommitted edit in a
dirty worktree", naming exactly the two fields this plan binds. That exposure is closed. The
structural observation behind it is not, and a later phase that wants it closed should reckon with
the loader's `tmp_path` contract first.

## The record's own date, measured before anything was written (override 13)

The plan required this measurement before a line of the fix, through the gate's own
`_ruling_record_text` path at `PROFILE_RULING_RECORD_COMMIT`. M2's ruling body, exactly as the
module's `_item_sections` and `_ruling_spans` return it -- seven lines:

    0|
    1|**Option selected (verbatim):** "R1: 21 controls"
    2|
    3|**Free-text notes (verbatim):** none
    4|
    5|**Provenance:** asked and answered on 2026-09-19 through the orchestrator's own AskUserQuestion call in the main session; not relayed through any subagent; recorded verbatim, with no paraphrase, normalisation or translation.
    6|

- Lines in that body beginning `**Provenance:** `: **1**.
- Dates in that line at the word boundary after `on`: **`['2026-09-19']`**, exactly one.
- Provenance lines in the whole record: **7**, every one the identical text.
- The committed profile's `profile_id`: `PROFILE-demo1a-supported-controls`, equal to the module's
  `PROFILE_ID`. Its `approval.approved_on`: `2026-09-19`, equal to the record's date.

**The two parsers agree, so the decision the plan reserved was not needed.** The plan required a
stop if the module-side reader (built on `_ruling_spans`) saw zero provenance lines where the
test-side `_approved_on_from_record` saw one. Measured: both return the **same single line**, and
the test-side reader returned `2026-09-19` before the delegation was written.

One reading difference is deliberate and recorded in the module: the module matches the line by
the `**Provenance:** ` prefix, while the test tree's `_PROVENANCE_LINE_RE` additionally requires
`AskUserQuestion`. The SYNTHETIC records in the gate's test file carry a provenance line that is
explicitly *not* a developer ruling and must never mention `AskUserQuestion`; over the real record
the two agree, which is what the measurement shows.

## IN-01: the declared order is now the enforced order

`APPROVAL_GATE_REFUSAL_CODES` was referenced nowhere in the module. Nothing derived the `if` chain
from it, so the two could drift and a code could be declared there and wired nowhere -- the shape
`tests/test_demo1a_profile_consumption_gate.py`'s CR-02 item was written for in Phase 21.

`_APPROVAL_CHECKS` is now the single declaration: nine `(code, predicate name)` pairs in the
enforced order. `approved_profile_refusal` reads the record text once and walks it, resolving each
predicate **by name in the module's own namespace at call time**, so a rebinding of a predicate or
of the tuple itself is observed. `APPROVAL_GATE_REFUSAL_CODES` is derived as the two loader codes
followed by the chain's codes.

The enforced order of all eleven, printed from the module:

| # | Code | Raised by |
|---|------|-----------|
| 0 | `PROFILE_DOCUMENT_ABSENT` | `load_approved_profile` (loader's own) |
| 1 | `PROFILE_DOCUMENT_UNREADABLE` | `load_approved_profile` (loader's own) |
| 2 | `PROFILE_EMS_PIN_NOT_CONFIRMED` | `_pin_confirmed` |
| 3 | `PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE` | `_record_path_is_phase_twenty_three` |
| 4 | `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT` | `_record_commit_is_the_ruled_commit` |
| 5 | **`PROFILE_ID_NOT_AS_RULED`** (new) | `_profile_id_as_ruled` |
| 6 | `PROFILE_RULED_OPTION_NOT_APPROVING` | `_ruled_options_all_approving` |
| 7 | **`PROFILE_APPROVED_ON_NOT_AS_RULED`** (new) | `_approved_on_as_ruled` |
| 8 | `PROFILE_CONTROLS_DIGEST_NOT_AS_RULED` | `_digest_as_ruled` |
| 9 | `PROFILE_VERSION_FILL_NOT_AS_RULED` | `_version_fill_as_ruled` |
| 10 | `PROFILE_SOURCE_CLASSES_NOT_AS_RULED` | `_source_classes_as_ruled` |

Rows 2-10 are `_APPROVAL_CHECKS` in order. Rows 0-1 are `_LOADER_REFUSAL_CODES`, named in the
module as the loader's own and proved so with `ast`: no top-level function but
`load_approved_profile` names either constant. The eight Phase 21 codes precede all eleven and are
deliberately not restated.

The identity code sits immediately after the record-commit check because a document's own identity
is more fundamental than the content of the ruling it cites. The date code sits immediately after
the ruled-option check because the date is read from the same record text that check has just
proved approving. Both placements are recorded in a comment beside the tuple.

## The real committed profile still passes

Confirmed after each task, through the module's own loader and gate at the resolved HEAD:

    refusal: None
    profile_id: PROFILE-demo1a-supported-controls | approved_on: 2026-09-19
    codes: 11 | gates: 15

and `git diff --quiet` over `23-CHECKPOINT-PROFILE-REVIEW.md`, `23-REVIEW-PACKET.md`,
`23-RULING-OUTCOME.md` and `docs/demo1a/` printed `EXIT=0` at both task boundaries: the record was
read and never written. Nothing in the profile, the record or the ruling was edited to make
anything green.

Mutating either newly-bound field on a deep copy of that same profile now refuses with its named
code -- `PROFILE_ID_NOT_AS_RULED` for each of three schema-valid alternative ids,
`PROFILE_APPROVED_ON_NOT_AS_RULED` for `1999-01-01`, `2026-09-18` and `2026-09-20`. Each copy is
still consumed by the unchanged Phase 21 gate, which is what makes the refusal this gate's own.

## Every measured figure, against what was pre-registered

| Figure | Pre-registered | Measured | Line |
|--------|----------------|----------|------|
| Task 1 RED | `4 failed, 42 passed` | as written | `4 failed, 42 passed in 49.35s` |
| Task 1 green, gate file | `46 passed` | as written | `46 passed in 56.55s` |
| checkpoint record file | `16 passed` | as written | `16 passed in 2.12s` |
| Task 1 DEMO-0 regression | `1133 passed` | as written | `1133 passed in 1808.05s (0:30:08)` |
| Task 2 RED | `2 failed, 46 passed` | as written | `2 failed, 46 passed in 57.78s` |
| Task 2 green, gate file | `48 passed` | as written | `48 passed in 66.58s (0:01:06)` |
| Task 2 DEMO-0 regression | `1133 passed` | as written | `1133 passed in 1816.92s (0:30:16)` |
| plan-end `tests/test_demo1a_*.py` glob | `1130 passed`, 30 files | as written | `1130 passed in 1198.85s (0:19:58)`, 30 files |
| `len(APPROVAL_GATE_REFUSAL_CODES)`, `len(_APPROVAL_CHECKS)`, `len(CAPABILITY_CONTROL_GATES)` | `11 9 15` | as written | `11 9 15` |
| threat-row audit | `(12, [])` | as written | `(12, [])` over six parsed STRIDE rows |
| line-length gate | `1 failed, 7 passed` | as written | `1 failed, 7 passed`, `arrived:` naming only `src/hayes_verify/demo1a_reconciliation.py` |
| porcelain at each task boundary | `265` | as written | `265` after both commits |

**No pre-registered figure diverged.** Nothing was fitted to the plan.

## Deviations, each with its reason

1. **`::test_the_refusal_precedence_is_first_match_wins`'s literal tuple grew in Task 1, not Task
   2.** The plan places that edit in Task 2 part B, but Task 1 inserts both codes into
   `APPROVAL_GATE_REFUSAL_CODES`, so Task 1's first green run read a measured `1 failed, 45
   passed` with that literal's own assertion failing at index 5. The literal was extended to the
   eleven the plan pre-registers, in their chain positions, and the run then read `46 passed`. It
   remains a literal -- the human-readable statement of the order -- and Task 2's requirement that
   it compare against the *derived* tuple is satisfied once the derivation lands. Recorded in
   `23-RED-OBSERVATIONS.md` under Task 1.

2. **Five neutralising lambdas and three direct call sites were adapted to the uniform call
   shape.** Task 2 part A requires every chain predicate to take `(profile, text)`. Five
   predicates therefore gained a `_text` parameter, and five existing `*_is_load_bearing` legs
   whose neutralised form was `lambda _profile: True` would have raised `TypeError` rather than
   observing anything. They were rewritten to `lambda *_args: True` -- arity-agnostic,
   input-ignoring, asserting exactly what they asserted before; `_digest_as_ruled`'s
   `lambda _profile, _text: True` was made uniform with them. Three direct one-argument call sites
   (`tests/test_demo1a_profile_approval_gate.py:717`, `:785`, `:786`) were given the empty string
   as the text they ignore. T-23-96's six legs all still run and all still pass.

3. **The record text is now read before the pin, path and commit checks, not after.** The plan's
   "read the record text once, then walk `_APPROVAL_CHECKS`" requires it. For a profile citing
   another path or commit, `blob_at_commit` returns `None` and the reader yields `""`, so every
   check still fires in its declared order; the only cost is one extra blob read on a path that is
   about to be refused anyway.

4. **The three scratch plugins of override 30 were run rather than declined.** Plan 23-09's
   precedent declined them where the real and neutralised answers coincide. They do not coincide
   here -- the real answer is a refusal code, the neutralised answer is `None` -- so both families
   were run for Task 1's two legs and both for Task 2's, each printing its `[p23-11] installed`
   line. The reordered-chain plugin also plants IN-01's own drift and both Task 2 items report it.

## What was NOT done, and why

- `23-CHECKPOINT-PROFILE-REVIEW.md`, `23-REVIEW-PACKET.md`, `23-RULING-OUTCOME.md` and every
  `docs/demo1a/` record: **read only**, byte-unchanged (override 39). No ruling was asked, written,
  re-ruled or interpreted; the date is read mechanically from one provenance line or refused.
- The five override-28 files, every schema, `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`: untouched;
  the pinned-revision `git diff --quiet` printed `EXIT=0` at both task boundaries.
- IN-02, IN-03, IN-05 and IN-07 of `23-REVIEW.md`: deliberately not closed (override 40). No task
  widened scope.
- No `state.*`, `roadmap.*`, `requirements.*` or `phase.complete` helper was called (override 38);
  tracking is the orchestrator's, by hand.
- `23-RED-OBSERVATIONS.md`: append-only, `0` deleted lines in both commits (93 + 161 added under
  Task 1's two appends, 112 under Task 2's).

## Commits

| Commit | Subject |
|--------|---------|
| `f840b3a7c5` | `fix(23-11): bind the profile's identity and its approval date to the ruling record (WR-01)` |
| `a0ffffafb0` | `refactor(23-11): derive the declared refusal order from the enforced one (IN-01)` |

The commit that adds this SUMMARY cannot name itself, so it is not in the table; it is the commit
immediately following `a0ffffafb0` on `planning/aa4-d8-milestone`.

## Threat Flags

None. No file this plan touched introduces a network endpoint, an auth path, a new file-access
pattern or a schema change at a trust boundary. The one surface the plan touches -- the reading of
the developer's ruling record -- is narrowed, not widened: the record is now parsed by one reader
in the module instead of two, and the date it yields is refused rather than defaulted whenever the
record does not support exactly one reading.

## Self-Check

- `src/hayes_verify/demo1a_profile_approval_gate.py` carries `PROFILE_ID_NOT_AS_RULED`,
  `PROFILE_APPROVED_ON_NOT_AS_RULED`, `approved_on_from_record`, `_profile_id_as_ruled`,
  `_approved_on_as_ruled` and `_APPROVAL_CHECKS`: FOUND (`11 9 15` printed from the module).
- `tests/test_demo1a_profile_approval_gate.py` collects 48 and
  `tests/test_demo1a_profile_checkpoint_record.py` 16: FOUND.
- Commits `f840b3a7c5` and `a0ffffafb0`: FOUND in `git log`, each listing exactly its own files in
  `git show --name-status --format= HEAD`.

**Self-Check: PASSED.**
