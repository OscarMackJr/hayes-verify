# D18-15 Adversary Contradiction — Checkpoint Record

## What D18-15 says

`18-CONTEXT.md`, decision D18-15, in full:

> **D18-15: REUSE-03's named test discovers the AA4 candidate surface mechanically and pins it `==`,
> failing on drift in both directions.** The surface is derived at test time (e.g. `*.candidate.json`
> under `generated/`, plus untracked paths inside the AA4 surface) and pinned `==` against a declared
> list, so the test fails when a candidate appears **or** disappears. Every member must classify
> `CANDIDATE` and must not occupy any row's published-authority position.
>
> **The real adversary, per D15-10 — not a synthetic fixture:**
> `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json`
> is a genuine untracked candidate already in this tree (Phase 15 component 15).
>
> **Why declared-list-only was rejected:** a candidate added later would be invisible to the test,
> so the gate silently narrows over time — *"nothing failed"* is not evidence that a control works.
> **Why property-only was rejected:** it passes vacuously if no row happens to cite a candidate.

The named adversary path is:

```
generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json
```

and the invariant it must satisfy, as written, is: **"Every member must classify `CANDIDATE`."**

## What the classifier returns

**Run date:** 2026-09-12
**Repository HEAD at run time:** `92281ab83a0c260a8f1723819a3a5133470d1be9`

### Command 1 — the two artifacts side by side

```
./.venv/Scripts/python.exe -c "
from pathlib import Path
from hayes_verify.demo0_git_reader import path_git_state
from hayes_verify.demo0_source_classifier import classify_from_git_state, eligibility_authority_admission
r = Path('.').resolve()
ps = ['generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json','schemas/aa4_release_approver_authority.schema.json']
for p in ps:
    st = path_git_state(p, repository_root=r)
    cls = classify_from_git_state(p, st)
    adm = eligibility_authority_admission(cls['classification'], source_path=p)
    print(p)
    print('  git_state:', st)
    print('  classification:', cls)
    print('  admission:', adm)
"
```

Verbatim stdout:

```
generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json
  git_state: {'path': 'generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json', 'exists': True, 'tracked': False, 'modified': False, 'ignored': True, 'provider_error': None}
  classification: {'classification': 'UNRESOLVED', 'reason': 'SOURCE_PATH_GITIGNORED', 'facts': {'exists': True, 'tracked': False, 'modified': False, 'ignored': True, 'draft_named': False, 'read_failed': False}}
  admission: {'admitted': False, 'refusal_reason': 'AUTHORITY_REFUSED_UNRESOLVED_SOURCE: generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json', 'classification': 'UNRESOLVED', 'source_path': 'generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json'}
schemas/aa4_release_approver_authority.schema.json
  git_state: {'path': 'schemas/aa4_release_approver_authority.schema.json', 'exists': True, 'tracked': False, 'modified': True, 'ignored': False, 'provider_error': None}
  classification: {'classification': 'CANDIDATE', 'reason': 'SOURCE_UNTRACKED', 'facts': {'exists': True, 'tracked': False, 'modified': True, 'ignored': False, 'draft_named': False, 'read_failed': False}}
  admission: {'admitted': False, 'refusal_reason': 'AUTHORITY_REFUSED_CANDIDATE_SOURCE: schemas/aa4_release_approver_authority.schema.json', 'classification': 'CANDIDATE', 'source_path': 'schemas/aa4_release_approver_authority.schema.json'}
```

**Side by side:**

| Artifact | Classification | Reason | Admitted |
|---|---|---|---|
| `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json` (D18-15's named adversary) | `UNRESOLVED` | `SOURCE_PATH_GITIGNORED` | `False` |
| `schemas/aa4_release_approver_authority.schema.json` (18-RESEARCH.md's proposed replacement) | `CANDIDATE` | `SOURCE_UNTRACKED` | `False` |

### Command 2 — the reproduction command from `18-RESEARCH.md` § Critical Finding

```
./.venv/Scripts/python.exe -c "
from pathlib import Path
from hayes_verify.demo0_git_reader import path_git_state
from hayes_verify.demo0_source_classifier import classify_from_git_state
p = 'generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json'
state = path_git_state(p, repository_root=Path('.').resolve())
print(state)
print(classify_from_git_state(p, state))
"
```

Verbatim stdout:

```
{'path': 'generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json', 'exists': True, 'tracked': False, 'modified': False, 'ignored': True, 'provider_error': None}
{'classification': 'UNRESOLVED', 'reason': 'SOURCE_PATH_GITIGNORED', 'facts': {'exists': True, 'tracked': False, 'modified': False, 'ignored': True, 'draft_named': False, 'read_failed': False}}
```

This exactly reproduces `18-RESEARCH.md`'s own recorded output for the named adversary. No drift
since research time.

### Full AA4-surface enumeration (for completeness — this is the surface Task 3 will derive from)

Enumerating `src/hayes_verify/aa4_*.py`, `schemas/aa4_*`, everything under `generated/aa4/`,
`tests/test_aa4_*.py`, every `*.candidate.json` under `generated/`, plus the two roadmap-named
contract paths produced **48** paths total. **5** do not classify `PUBLISHED` with `admitted True`:

| Path | Classification | Reason | Admitted |
|---|---|---|---|
| `contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json` | `UNRESOLVED` | `SOURCE_PATH_ABSENT` | `False` |
| `contracts/authority_candidates/aa4/aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json` | `UNRESOLVED` | `SOURCE_PATH_ABSENT` | `False` |
| `generated/aa4/d2-reviewer-authority-preparation/aa4_d1_reviewer_identity_and_access_verification.json` | `UNRESOLVED` | `SOURCE_PATH_GITIGNORED` | `False` |
| `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json` | `UNRESOLVED` | `SOURCE_PATH_GITIGNORED` | `False` |
| `schemas/aa4_release_approver_authority.schema.json` | `CANDIDATE` | `SOURCE_UNTRACKED` | `False` |

This matches `18-05-PLAN.md`'s own plan-time measurement (46 paths from the first four legs, 43
`PUBLISHED`, 3 not; plus 2 absent contracts = 48 total, 5 non-published-admitted) exactly, with no
drift between plan time and this run. **Zero of the 48 paths has a non-`PUBLISHED` classification
together with `admitted True`.**

## Why

`.gitignore:11` is a bare, unnegated line:

```
generated/
```

confirmed against the named adversary path via `git check-ignore -v`:

```
$ git check-ignore -v -- generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json
.gitignore:11:generated/	generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json
```

`src/hayes_verify/demo0_source_classifier.py`'s `classify_source` precedence order (docstring rows,
lines 293-402) checks `ignored` at **row 3** (`demo0_source_classifier.py:333` docstring,
`demo0_source_classifier.py:390-391` implementation) **before** `not tracked` at **row 5**
(`demo0_source_classifier.py:341` docstring, `demo0_source_classifier.py:401-402`
implementation). Because the named adversary is both `ignored=True` and `tracked=False`, row 3
fires first and the path lands `UNRESOLVED` / `SOURCE_PATH_GITIGNORED`. It never reaches row 5,
which is the row that would have produced `CANDIDATE` / `SOURCE_UNTRACKED`. This is by design
(D15-11's own stated purpose: never conflate "unknown" with "candidate").

Phase 15's own committed `generated/demo/demo_0_authority_record.json` already records this exact
outcome for this exact path, `component_inventory[14].notes`, quoted verbatim:

> "Git tracking status of discovered path(s), not committed/published:
> generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json:
> UNRESOLVED (SOURCE_PATH_GITIGNORED, via demo0_git_reader.path_git_state +
> demo0_source_classifier.classify_from_git_state)."

This is not a fresh discovery this plan is making; Phase 15 measured and recorded the same fact
about the same path.

## The two options

**Option A — keep D18-15's wording, change the adversary.** The REUSE-03 test asserts against
`schemas/aa4_release_approver_authority.schema.json` (measured `CANDIDATE` this run) as its
`CANDIDATE` adversary. The gitignored file
(`ems_aa4_release_approver_authority_1.0.0.candidate.json`) is still recorded as a surface member,
but carries its real `UNRESOLVED` classification rather than being asserted to classify `CANDIDATE`.
**What this costs:** D18-15's own text names a specific path as "the real adversary... not a
synthetic fixture", and Option A departs from naming that exact path as the `CANDIDATE` proof —
though the same path stays in the surface, just with its measured status rather than the predicted
one. **What it changes about the record:** none of D18-15's invariant wording changes; only which
file is cited as satisfying the "must classify `CANDIDATE`" leg.

**Option B — keep D18-15's named adversary, amend the invariant.** The adversary stays
`ems_aa4_release_approver_authority_1.0.0.candidate.json`. D18-15's invariant is amended from
*"every member must classify `CANDIDATE`"* to *"no member is admitted as published authority"* —
i.e., every member fails `eligibility_authority_admission` (`admitted: False`), which a mix of
`CANDIDATE` and `UNRESOLVED` members satisfies without contradiction, including D18-16's two absent
contracts (both `UNRESOLVED`) as non-contradictory members of the same surface. **What this costs:**
a locked decision's normative sentence changes wording — D18-15's text as written ("must classify
`CANDIDATE`") would otherwise be measurably false the moment the surface is derived mechanically,
since the derivation necessarily discovers `UNRESOLVED` members (the gitignored file, the two absent
contracts) alongside `CANDIDATE` ones. **What it changes about the record:** the invariant's
normative sentence in `18-CONTEXT.md` reads differently going forward; the underlying REUSE-03
requirement text ("no AA4 candidate or proposed artifact is classified as published authority") is
unaffected either way — both options satisfy it.

Both options leave the same "zero members reach published-authority admission" fact true. They
differ only in which specific file is asserted to be `CANDIDATE`, and whether D18-15's own wording
is corrected to match what a mechanical, honest derivation can actually produce.

## Agent recommendation (not a ruling)

This is an agent recommendation, not a ruling. Option B — amend D18-15's invariant to "no member is
admitted as published authority" while keeping the named adversary — more directly matches what
REUSE-03's requirement text actually demands, and it is the only option that lets D18-16's two
existing `UNRESOLVED` absent-contract members and the gitignored file's real, measured
classification coexist in the same surface without any of them being a "wrong prediction." Option A
is also fully defensible and changes strictly less text (no normative wording is touched), at the
cost of quietly retiring the exact path D18-15 named as "not a synthetic fixture" from the role it
was named for.

## Provenance

**Run date:** 2026-09-12
**Repository HEAD:** `92281ab83a0c260a8f1723819a3a5133470d1be9`

The measurements in `## What the classifier returns` above were produced by the commands shown,
run against this repository's actual working tree this session, and pasted unedited. No value in
this section was inferred, rounded, or reconstructed from memory of a prior run.

## Developer ruling (verbatim)

**Form of this ruling:** the developer did not supply free-form prose. The orchestrator presented
Q1 and Q2 below as an interactive two-question prompt with pre-defined option choices, and the
developer answered by selecting one option per question. What follows is the developer's selected
option labels, recorded exactly as selected, not paraphrased into a sentence the developer did not
say.

**Date:** 2026-09-12

**Q1 — Which artifact does the REUSE-03 test assert against as its `CANDIDATE` adversary?**
SELECTED: "Keep the named adversary (Option B)"

**Q2 — Is D18-15's invariant amended from "every member must classify `CANDIDATE`" to "no member
is admitted as published authority" (`authority_admitted: False`)?**
SELECTED: "Amend it"

**Effect of this ruling, stated as the orchestrator relayed it, not as agent interpretation added
here:** the adversary named in D18-15
(`generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json`)
stays the named adversary; the `schemas/` path is not substituted as the adversary. D18-15's
invariant is amended so the surface's governing test asserts `authority_admitted == False` for
every member, replacing `classification == CANDIDATE`. This ruling answers only Q1 and Q2; it does
not authorize changing the git state of any AA4 candidate artifact, editing `.gitignore`, altering
`demo0_source_classifier`'s precedence order, or touching the wave-3 yardstick constants in
`demo0_runtime_gap_matrix.py`.
