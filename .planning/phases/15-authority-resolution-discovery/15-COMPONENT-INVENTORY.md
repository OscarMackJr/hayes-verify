# Phase 15 Plan 06: The DEMO-0 Component Inventory

Spec § 4 (`DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md`, lines
76-99) names 17 Hayes components to reconcile and closes with an explicit instruction: *"Do not
assume these exact paths still exist. Discover their current equivalents if repository structure
has changed."* This document is that discovery's written record.

Four of the 17 declared signatures could not be pinned from research alone and are resolved here
first (§ 1), before the declared table `src/hayes_verify/demo0_component_discovery.py` is typed
from is finalised. § 2 reconciles spec § 4's 17-item list against AUTH-04/ROADMAP SC4's 14-item
summary (D15-14). § 3 records the two written-record obligations this phase owes beyond SC4's own
three-state vocabulary: the `UNRESOLVED` fourth state (D15-11) and the six component statuses. § 4
(written in Task 3, from the discovery function's own output) is the measured inventory ROADMAP
SC4 grades.

All commands below were run from the repository root, `C:\temp\standars\hayes-verify`, using
`./.venv/Scripts/python.exe` per this repository's interpreter-binding rule (T-1-28) — never bare
`python`.

---

## 1. Signature resolution record

### Component 2 — orchestration (A1)

**Question.** Spec § 4 lists "orchestration" as its own item, distinct from "AA4 run
orchestration" (item 10). Three files in this tree have "orchestration" in their name or role:
`src/hayes_verify/orchestration.py`, `src/hayes_verify/pilots/orchestration.py`, and
`src/hayes_verify/aa4_run_orchestration.py`. Which one does the plain "orchestration" phrase mean?

**Searches run and their output.**

```
$ ./.venv/Scripts/python.exe -c "import re,pathlib; print([m for m in re.finditer(r'^def run_evaluation', pathlib.Path('src/hayes_verify/orchestration.py').read_text())])"
```
confirms `src/hayes_verify/orchestration.py:7` defines `def run_evaluation(bundle, request: dict) -> dict:`.

```
$ grep -n "^from\|^import\|run_evaluation" src/hayes_verify/cli.py
1:from __future__ import annotations
3:import argparse
4:import json
5:from pathlib import Path
7:from hayes_verify.contracts import ContractBundle
8:from hayes_verify.orchestration import run_evaluation
22:    result = run_evaluation(bundle, payload)
```
`cli.py:8` imports `run_evaluation` from `hayes_verify.orchestration` and calls it at line 22.

```
$ grep -n "^def run_pilot\|^def " src/hayes_verify/pilots/orchestration.py | head -10
23:def run_pilot(
```
`pilots/orchestration.py` defines `run_pilot`, not `run_evaluation` — a different symbol entirely,
confirming it is not the file `cli.py` imports from.

```
$ head -5 src/hayes_verify/aa4_run_orchestration.py
"""AA4 run orchestration: a pure, capability-free decision that seals a complete
`EXECUTION_BLOCKED` run record and returns a governed envelope alongside it. ...
```
`aa4_run_orchestration.py` is its own module with its own docstring identity — spec item 10's own
separate entry, not this one.

**Resolution.** The declared signature is *"module defining `run_evaluation` and imported by
`cli.py`"*, resolving to `src/hayes_verify/orchestration.py`. The second clause is load-bearing:
without it a reader relying on filename alone (`*orchestrat*`) would face three candidates with no
principled way to choose among them, which is exactly Pitfall 1's loose-signature failure —
`aa4_run_orchestration.py` is already spec item 10's own entry, and `pilots/orchestration.py`
exists in the same directory tree under a colliding stem. Anchoring the signature to the specific
symbol `cli.py` actually imports and calls removes the ambiguity structurally, not by convention.

### Component 9 — AA4 live evaluator (D15-16)

**Question.** Research's own narrow search (`*live_evaluat*` filename glob plus a `live_evaluat`
content grep, both scoped to `src/hayes_verify/*.py` only) found nothing. D15-16 forbids recording
`absent` on the strength of that search alone: *"the discovery task must open `aa4_live_runtime.py`
in full and run a broader search... then record `found`/`moved`/`folded-into-sibling`/`absent` from
what it actually finds."*

**Searches run and their output — four independent legs, none narrowed to the prior session's
single filename guess.**

**Leg 1 — filename sweep, `*evaluat*`, across the whole `src/hayes_verify/` tree (broader than the
prior session's `*live_evaluat*`):**
```
$ find src/hayes_verify -iname "*evaluat*"
src/hayes_verify/evaluators.py
src/hayes_verify/evaluator_families
src/hayes_verify/evaluator_registry.py
src/hayes_verify/pilots/github_evaluators.py
src/hayes_verify/pilots/__pycache__/github_evaluators.cpython-312.pyc
src/hayes_verify/__pycache__/evaluators.cpython-312.pyc
src/hayes_verify/__pycache__/evaluator_registry.cpython-312.pyc
```
Every hit is a generic evaluator-registry component (spec item 4) or its pilot equivalent — none
is AA4-specific, none is a "live evaluator".

**Leg 2 — content grep, `live_evaluat`, across every `.py` file under `src/hayes_verify/`:**
```
$ grep -rl "live_evaluat" src/hayes_verify --include="*.py"
(no output; exit code 1)
```
Zero hits.

**Leg 3 — content grep, `evaluator` (the bare noun, not the verb "evaluate"), scoped to every
`aa4_*.py` module specifically — the AA4-prefixed surface this component would live in if it
existed:**
```
$ grep -rn "evaluator" src/hayes_verify/aa4_*.py
(no output; exit code 1)
```
Zero hits across `aa4_evidence_contract.py`, `aa4_fixture_evidence_provider.py`,
`aa4_git_object_provider.py`, `aa4_github_app_launcher.py`, `aa4_live_runtime.py`,
`aa4_real_evidence.py`, `aa4_run_orchestration.py`, `aa4_run_record_sink.py` — all eight AA4
modules.

**Leg 4 — full read of `src/hayes_verify/aa4_live_runtime.py`, all 809 lines, the file D15-16
specifically names.** Read in full this task. Its own module docstring states its public surface
exhaustively: "the six-parameter `build_ctrl039_runtime_binding` plus the four public helpers
(`reconstruct_frozen_target_binding`, `build_live_environment_source`, `build_evidence_request`,
`describe_frozen_target_binding`, `describe_live_environment_source`)". Grepping the file for
`evaluat` finds exactly one hit, at line 672: `"""... Every check below is evaluated
unconditionally ..."""` — the verb "evaluated" describing the module's own four governance checks
(`tuple_reconstruction`, `revision_match`, `request_method`, `identity_collision`), not an
"evaluator" as a distinct component or noun. The module reconstructs a frozen target binding and
validates a runtime request; it contains no evaluator logic of its own and cites none.

**Resolution: `absent`.** Four independent searches — two broader than the prior session's single
narrow one, one scoped specifically to the AA4-prefixed module surface where the component would
live, and a full read of the one file D15-16 named by name — all match nothing. Unlike component 3
(onboarding/applicability), which *is* found folded into a sibling file (`orchestration.py`
literally contains the token `applicability_state`), no AA4 module anywhere contains the word
"evaluator" as anything other than a generic verb form. There is no sibling file whose content
carries the capability under a different name; this is a genuine absence, not a search-budget gap.
The declared signature in `demo0_component_discovery.py` reproduces all three of these searches at
runtime (a broad `*live_evaluat*` glob, a `live_evaluat` content grep, and an `evaluator` grep
scoped to `aa4_*.py`), so the module's own `absent` finding is reproducible by anyone re-running
`discover_all_components`, not merely asserted here from a point-in-time read.

### Component 12 — evaluation status vocabulary (A3)

**Question.** Research's own search — a grep for `MACHINE_READY`/`EVALUATION_STATUS` inside
`aa4_run_orchestration.py`, scoped only to `src/hayes_verify/*.py` — found nothing and flagged the
search as too narrow.

**Search run and its output — the declared registry-key signature (a JSON file carrying top-level
`result_states` **and** `evaluation_states`), run across `contracts/`, `schemas/` and `generated/`:**
```
$ ./.venv/Scripts/python.exe -c "
import json
from pathlib import Path
hits = []
for d in ('contracts','schemas','generated'):
    base = Path(d)
    if not base.is_dir():
        continue
    for p in sorted(base.rglob('*.json')):
        try:
            parsed = json.loads(p.read_text(encoding='utf-8'))
        except Exception:
            continue
        if isinstance(parsed, dict) and 'result_states' in parsed and 'evaluation_states' in parsed:
            hits.append(str(p))
print('component12 hits:', hits)
"
component12 hits: ['contracts\\registry\\evaluation_status_vocabulary.json']
```
Exactly one match, across all three directories: `contracts/registry/evaluation_status_vocabulary.json`.

**Confirming its own top-level keys:**
```json
{
  "wave": "2D",
  "contract_version": "1.0",
  "applicability_states": ["APPLICABLE", "NOT_APPLICABLE"],
  "evaluation_states": ["NOT_STARTED", "IN_PROGRESS", "COMPLETE", "BLOCKED"],
  "evidence_states": ["NOT_COLLECTED", "COLLECTED", "INSUFFICIENT", "SUFFICIENT"],
  "result_states": ["NOT_EVALUATED", "PASS", "WARNING", "FAIL", "NOT_APPLICABLE"],
  "promotion_states": ["NOT_PROMOTED", "QUALIFIED_NOT_PROMOTED", "PROMOTED"],
  "fail_closed_rules": [ ... ]
}
```
Both `result_states` and `evaluation_states` are present as top-level keys, exactly as the declared
signature requires.

**Corroboration that research's narrow grep could not have found this file:**
```
$ grep -n "evaluat" src/hayes_verify/aa4_run_orchestration.py | sed -n '1,5p'
...
293:# asserted against contracts/registry/evaluation_status_vocabulary.json by a test, so Gate B-2
297:    ("EXECUTION_BLOCKED", "evaluation_states", "BLOCKED"),
```
`aa4_run_orchestration.py:293-296` names `contracts/registry/evaluation_status_vocabulary.json` by
path in its own comment and maps its own three run states onto that file's frozen vocabulary
(`RUN_STATE_FROZEN_VOCABULARY_MAP`). Research's search was scoped to `src/hayes_verify/*.py`
content only — a file resident in `contracts/` could never appear in that result set no matter how
the content grep was phrased. This is a search-scope gap, not an absence: the file was always
there; the search that would have found it was never run.

**Resolution: `found`, one match, `contracts/registry/evaluation_status_vocabulary.json`.**

### Component 16 — readiness certifications (A2)

**The disposition.** Spec § 4's phrase "readiness certifications" has four plausible referents
measured in this tree:

1. `src/hayes_verify/portfolio_certification_gate.py` — the gate module (code, not a model).
2. `schemas/portfolio_certification_outcome.schema.json` — the outcome schema.
3. `docs/aa4-d8-corrected-readiness-declaration.md` — a written declaration (prose, not a
   certification artifact).
4. `generated/pilot-live-certification/EMS-CTRL-*/**/live_evaluation_certification.json` — the
   per-control instance files (many, not one).

**The chosen referent: (2), the outcome schema.** Three reasons, all given at plan time and
confirmed here rather than re-derived:

- It is the *model* of a certification, matching what spec § 4's other single-phrase items are (a
  manifest, a vocabulary, an authorization model) — never the code that emits one nor a narrative
  document about one.
- It resolves to exactly one path under a `$id` signature, satisfying Pitfall 1's one-or-zero rule.
  A gate-module-plus-schema *pair* would not resolve to a single signature without an arbitrary
  extra rule for which of the two "wins".
- The per-control instances (referent 4) are many — one `found`/`absent` answer cannot honestly
  stand for dozens of per-control files without collapsing them, which is the same collapsing
  D15-14 § 2 below refuses to do for the four AA4 modules.

**This is a judgement about an ambiguous spec phrase, recorded as a judgement — not a measurement.**
No search could have settled which of the four candidates spec § 4 "means"; a human plan-time
ruling settled it, and this paragraph is that ruling's record.

**Confirming the chosen `$id` exists:**
```
$ grep -n "\$id" schemas/portfolio_certification_outcome.schema.json
  "$id": "https://hayes-verify.local/schemas/portfolio_certification_outcome.schema.json",
```
Confirmed present, and confirmed unique among the 16 schema files under `schemas/` (no other file's
`$id` matches).

**Resolution: `found`, one match, `schemas/portfolio_certification_outcome.schema.json`.**

---

## 2. The 17-vs-14 component reconciliation (D15-14)

Spec § 4's verbatim 17-item list:

| Item | Spec § 4 phrase |
|---|---|
| Item 1 | CLI |
| Item 2 | orchestration |
| Item 3 | onboarding/current-policy applicability |
| Item 4 | evaluator registry |
| Item 5 | evaluator families |
| Item 6 | generic collectors |
| Item 7 | AA4 real-evidence support |
| Item 8 | AA4 live runtime |
| Item 9 | AA4 live evaluator |
| Item 10 | AA4 run orchestration |
| Item 11 | evidence/result schemas |
| Item 12 | evaluation status vocabulary |
| Item 13 | consumer manifest |
| Item 14 | published AA4 authorities |
| Item 15 | AA4 authority candidates |
| Item 16 | readiness certifications |
| Item 17 | one-run execution authorization model |

AUTH-04's (and ROADMAP SC4's) 14-item list, same order, collapse marked:

| Item | AUTH-04 phrase |
|---|---|
| Item 1 | CLI |
| Item 2 | orchestration |
| Item 3 | current-policy applicability |
| Item 4 | evaluator registry |
| Item 5 | evaluator families |
| Item 6 | generic collectors |
| Item 7 | **"the AA4 modules"** ← collapses spec items 7, 8, 9, 10 |
| Item 8 | evidence/result schemas |
| Item 9 | evaluation status vocabulary |
| Item 10 | consumer manifest |
| Item 11 | published AA4 authorities |
| Item 12 | AA4 candidates |
| Item 13 | readiness certifications |
| Item 14 | one-run authorization model |

**The arithmetic: 17 − 4 + 1 = 14.** Exactly four spec items — 7 (AA4 real-evidence support), 8
(AA4 live runtime), 9 (AA4 live evaluator), 10 (AA4 run orchestration) — collapse into AUTH-04's
single phrase *"the AA4 modules"*. Every other item maps 1:1. The one wording trim that is **not**
a collapse: spec's "onboarding/current-policy applicability" (item 3) → AUTH-04's "current-policy
applicability" — a shorter label for the identical single component, not a dropped item.

**Why the inventory expands back to 17 rather than following AUTH-04's 14.**

- The spec is normative (`.planning/REQUIREMENTS.md`'s own "Where these come from" table ranks it
  above the requirement decomposition), so where the decomposition is lossy, the spec wins.
- The four collapsed items are distinct modules at four distinct paths, and this task's own § 1
  measurement shows they carry genuinely different statuses: three are `found` (items 7, 8, 10)
  and one is genuinely `absent` (item 9). One "absent" or "found" answer cannot honestly stand for
  all four — the collapsed AUTH-04 phrasing would have hidden item 9's real absence entirely behind
  three real presences.
- Phase 18's REUSE-01 needs the four separated regardless of what this phase's own inventory does,
  so collapsing them here would only defer the same work.

**Why this is written down at all.** So the count difference between spec § 4 (17) and
AUTH-04/ROADMAP SC4 (14) never reads to a later auditor as a dropped item. It is deliberate
summarisation, confirmed by the arithmetic above, not an omission.

---

## 3. The `UNRESOLVED` fourth state and the six component statuses

### `UNRESOLVED`: a fourth state added to a three-state requirement (D15-11)

AUTH-02 requires every source path the reconciliation cites to carry exactly one of three
publication classifications: `PUBLISHED`, `CANDIDATE`, `ACTIVATED`. D15-11 adds a fourth,
`UNRESOLVED`, for a cited source path fitting none of the three — a `.gitignore`d file, a path
fetched via spec § 3's read-only GitHub option, a cited path that does not exist. It blocks
`demo_eligible` for every row citing it, naming the path in `blocking_reason`, without terminating
the run (consistent with D15-02's per-row-not-per-run discipline).

**Precedent cited, as required:** plan `13-02`'s enforcement-kind classifier
(`tests/test_governance_coverage_phase_seven_security.py::_block_enforcement_kind`), built
fail-closed on the unclassifiable — its own default arm is always a named `unclassified` state,
never a best guess, exactly as `UNRESOLVED` is here.

**Why defaulting to `CANDIDATE` was rejected.** That would conflate "unknown" with "candidate", and
AUTH-02's own literal first sentence is that source classifications must be *"distinguishable and
never conflated."* An unreadable or absent path is not evidence of any particular publication
state; recording it as `CANDIDATE` would assert a fact ("this exists, uncommitted") the read
failure never established.

### The six component statuses against SC4's three

SC4 (component discovery specifically, distinct from AUTH-02's source classification above) names
three states: `found`, `moved`, `absent`. This phase's discovery module (§ 4, and
`src/hayes_verify/demo0_component_discovery.py`) adds three more, each for its own stated reason:

| Status | Trigger | Reason for the addition |
|---|---|---|
| `found` | signature resolves; resolved path set == declared path set | SC4's own vocabulary |
| `moved` | signature resolves, but to a different path; both recorded | SC4's own vocabulary |
| `absent` | signature searched for, matched nothing, no sibling folding | SC4's own vocabulary |
| `folded-into-sibling` | no standalone artifact, but the capability is discovered inside a named sibling's own file | **D15-16** names this outcome explicitly as one the discovery task must be able to record — and § 1 above shows it is not hypothetical: component 3 (onboarding/applicability) genuinely resolves this way, folded into component 2's own file |
| `unresolved` | the search itself failed (an `OSError`, a `JSONDecodeError`) | The **Claude's-Discretion** ruling in `15-CONTEXT.md`: *"a read failure is an `UNRESOLVED`-class condition ..., not an `absent` finding"* — made executable here so a failed search can never silently collapse into a claim of genuine absence |
| `signature_ambiguous` | a `one`-cardinality signature resolved to two or more paths | `15-RESEARCH.md` **Pitfall 1**: a signature loose enough to match several files, with a discovery function silently picking the first it iterated, would produce a `found` result that is actually wrong. Recording ambiguity as its own state is the alternative to a silent first-match |

---

## 4. The measured inventory

**Produced by:**

```
./.venv/Scripts/python.exe -c "
from pathlib import Path
import hayes_verify.demo0_component_discovery as d
r = d.discover_all_components(repository_root=Path('.'))
for c in r['components']:
    print(c['spec_item'], c['spec_phrase'], c['status'], c['declared_paths'], c['discovered_paths'])
print(r['status_counts'])
"
```

run **2026-09-10** against `src/hayes_verify/demo0_component_discovery.py` at this plan's Task 2
commit. Re-running this exact command against an unchanged tree reproduces the same 17 rows.

| # | Spec § 4 phrase | Signature kind | Signature | Declared path(s) | Discovered path(s) | Status | Notes |
|---|---|---|---|---|---|---|---|
| 1 | CLI | module_symbol | `main()`, named by `pyproject.toml`'s `hayes-verify` entry | `src/hayes_verify/cli.py` | `src/hayes_verify/cli.py` | found | |
| 2 | orchestration | module_symbol | `run_evaluation`, imported by `cli.py` | `src/hayes_verify/orchestration.py` | `src/hayes_verify/orchestration.py` | found | |
| 3 | onboarding/current-policy applicability | source_token | `applicability_state` (standalone search, siblings excluded) | *(none — no standalone module expected)* | `src/hayes_verify/orchestration.py` | folded-into-sibling | No standalone onboarding module exists anywhere in the Hayes tree; the token was searched for and found only inside component 2's own file (and, non-declared, inside `pilots/orchestration.py`) |
| 4 | evaluator registry | module_symbol | `EvaluatorRegistry` | `src/hayes_verify/evaluator_registry.py` | `src/hayes_verify/evaluator_registry.py` | found | **Untracked** in this branch's HEAD — see the disclosure paragraph below |
| 5 | evaluator families | directory_shape | `evaluator_families/` package, ≥2 sibling modules | `src/hayes_verify/evaluator_families` | `src/hayes_verify/evaluator_families` | found | 9 family modules measured; directory is **untracked** — see the disclosure paragraph below |
| 6 | generic collectors | module_symbol | `collect_repository_evidence` | `src/hayes_verify/collectors.py` | `src/hayes_verify/collectors.py` | found | |
| 7 | AA4 real-evidence support | module_symbol | stem `aa4_real_evidence` | `src/hayes_verify/aa4_real_evidence.py` | `src/hayes_verify/aa4_real_evidence.py` | found | Collapsed into AUTH-04's "the AA4 modules" (D15-14) |
| 8 | AA4 live runtime | module_symbol | stem `aa4_live_runtime` | `src/hayes_verify/aa4_live_runtime.py` | `src/hayes_verify/aa4_live_runtime.py` | found | Collapsed into AUTH-04's "the AA4 modules" (D15-14) |
| 9 | AA4 live evaluator | module_symbol | broad `*live_evaluat*` glob + `live_evaluat` content grep + `evaluator` grep scoped to `aa4_*.py` | `src/hayes_verify/aa4_live_evaluator.py` *(no such file — declared path is a placeholder for the never-built module)* | *(none)* | absent | Searched for and genuinely not found — see § 1's four-leg search record, including the full 809-line read of `aa4_live_runtime.py`. Collapsed into AUTH-04's "the AA4 modules" (D15-14), the one of the four that is genuinely absent |
| 10 | AA4 run orchestration | module_symbol | stem `aa4_run_orchestration` | `src/hayes_verify/aa4_run_orchestration.py` | `src/hayes_verify/aa4_run_orchestration.py` | found | Collapsed into AUTH-04's "the AA4 modules" (D15-14) |
| 11 | evidence/result schemas | schema_id | `$id` contains `result` or `evidence`, under `schemas/` or `contracts/schemas/` | `contracts/schemas/wave2d_evaluation_result.schema.json`, `contracts/schemas/wave2d_evidence_record.schema.json`, `schemas/aa4_governed_result.schema.json` | same 3 paths | found | Measured 3, not the 2 the plan's own example list named "among them" — see § 1's component 11 correction note in `demo0_component_discovery.py`'s own `DECLARED_COMPONENTS` entry |
| 12 | evaluation status vocabulary | registry_key | top-level `result_states` and `evaluation_states` | `contracts/registry/evaluation_status_vocabulary.json` | `contracts/registry/evaluation_status_vocabulary.json` | found | A3 resolved (§ 1) |
| 13 | consumer manifest | registry_key (filename stem) | stem `consumer_manifest` under `contracts/` | `contracts/consumer_manifest.json` | `contracts/consumer_manifest.json` | found | |
| 14 | published AA4 authorities | file_content | `record_kind == "AUTHORIZATION_OF_RECORD"` | `schemas/aa4_one_run_authorization.json` | `schemas/aa4_one_run_authorization.json` | found | `AA4-BLUTO-ONE-RUN-002`, expired unused |
| 15 | AA4 authority candidates | filename | `*.candidate.json` under `generated/` | `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json` | same path | found | **Untracked**, consistent with its own name — see the disclosure paragraph below |
| 16 | readiness certifications | schema_id | `$id == https://hayes-verify.local/schemas/portfolio_certification_outcome.schema.json` | `schemas/portfolio_certification_outcome.schema.json` | `schemas/portfolio_certification_outcome.schema.json` | found | A2 resolved as a recorded judgement (§ 1) |
| 17 | one-run execution authorization model | schema_id | `$id == https://hayes-verify.local/schemas/aa4_one_run_authorization.schema.json` | `schemas/aa4_one_run_authorization.schema.json` | `schemas/aa4_one_run_authorization.schema.json` | found | Readers: `aa4_fixture_evidence_provider.py`, `stream_adapter_aa4.py` |

**Status counts: `{'found': 15, 'folded-into-sibling': 1, 'absent': 1}` — sums to 17.**

**Every non-`found` row, in full.**

- **Component 3 (`folded-into-sibling`).** Searched for a standalone module reading
  `request["applicability_state"]` and guarding on `"APPLICABLE"`, excluding the two files already
  known to carry it (`orchestration.py`, `pilots/orchestration.py`) from the primary search — zero
  matches on that primary search, as expected, since no such standalone module exists. The
  discovery function then checked component 2's own discovered file
  (`src/hayes_verify/orchestration.py`) for the same token and found it at line 10
  (`if request["applicability_state"] != "APPLICABLE":`), producing `folded-into-sibling` with
  component 2's path recorded as the carrier.
- **Component 9 (`absent`).** Four searches, none matching: (1) a `*live_evaluat*` filename glob
  across the whole `src/hayes_verify/` tree — zero; (2) a `live_evaluat` content grep across every
  `.py` file there — zero; (3) an `evaluator` (bare noun) content grep scoped to every `aa4_*.py`
  module specifically — zero across all eight AA4 modules; (4) a full 809-line read of
  `aa4_live_runtime.py`, which names its own public surface exhaustively in its module docstring
  and contains no evaluator logic. See § 1 for the exact commands and their verbatim output.

*(No `moved`, `unresolved`, or `signature_ambiguous` rows exist against the real tree — all
`ambiguous_components` and `unresolved_components` are empty, confirmed by
`tests/test_demo0_component_discovery.py::test_all_seventeen_declared_components_resolve_to_a_declared_status`.)*

**Disclosure: three `found` paths are untracked in this branch's HEAD (repository override 3).**
`discover_all_components` is a pure filesystem search — it reports whether a signature resolves to
a path that exists on disk, never whether that path is committed. Checking the same three paths
against `git ls-files` (a read, not a mutation) shows:

```
$ git ls-files --error-unmatch src/hayes_verify/evaluator_registry.py    # component 4
error: pathspec ... did not match any file(s) known to git
$ git ls-files --error-unmatch src/hayes_verify/evaluator_families        # component 5
error: pathspec ... did not match any file(s) known to git
$ git ls-files --error-unmatch generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json   # component 15
error: pathspec ... did not match any file(s) known to git
```

All three are **untracked** — present in the working tree, absent from `planning/aa4-d8-milestone`'s
own committed history. `git log --all --oneline -- src/hayes_verify/evaluator_registry.py` shows
the file *was* committed, but only on unrelated Wave 2D feature branches (e.g.
`4c1f29a26e "publish Wave 2D evaluator registry v1.8 and certify Priority-2 completion"`), never on
this branch. Component 15's untracked status is unsurprising given its own name ("AA4 authority
candidates" — a `.candidate.json` file is a candidate by construction); components 4 and 5 are the
more consequential finding, since `PROJECT.md`'s own "Existing engine" paragraph names
`evaluator_registry.py` and "a nine-family evaluator package" as part of the pre-existing baseline
engine, without flagging that neither is currently tracked on this branch.

**Disposition, per repository override 3's instruction to classify rather than silently include or
exclude.** This module's `found`/`moved`/`absent`/etc. vocabulary answers SC4's question ("does the
signature resolve to a path, and does that path match the declared one") and is deliberately
git-unaware — `demo0_git_reader.py` and `demo0_source_classifier.py` (plans `15-01`–`15-03`) are the
modules that own `PUBLISHED`/`CANDIDATE`/`ACTIVATED`/`UNRESOLVED` source classification, and
re-deriving that logic here would duplicate an already-shipped control. The three paths therefore
keep their `found` status — the signature does resolve, unambiguously, to exactly the declared
path — but the fact that three of the seventeen "current Hayes components" exist only as untracked
working-tree files, not as committed history on this branch, is recorded here rather than silently
smoothed over. Any Phase 16 row citing components 4, 5, or 15 as an `ems_authority_source`-adjacent
Hayes-side artifact should apply AUTH-02's classification to that citation and expect `CANDIDATE`,
not `PUBLISHED`, for all three.
