# Phase 13 — Governance Coverage: GOV-03 Disclosure Record

**Status:** Closed disclosure record. Every frontmatter edit plan `13-05` made to the 24 v2.0 plan
SUMMARYs (Phases 7, 8, 9), recorded per D13-11's explicit instruction that a governance-sensitive
edit to shipped planning prose is disclosed, not silently applied. Follows
`10-BOUNDARY-DECISIONS.md`'s and `11-CONTROL-DECISIONS.md`'s standalone-disclosure shape, section
for section. It also carries the coverage arithmetic ROADMAP Success Criterion 3 asks for (Section
7) and the two requirement-document corrections D13-09/D13-12 make (Section 8).

**Rule applied throughout.** Per `CLAUDE.md` § *Threat models*, a row asserting that something is
enforced names the executable check that enforces it. A row with no named check says so plainly.
This record follows that rule about itself: Section 5 states plainly that no gate checks the one
judgement every fill in Section 2 rests on.

---

## Section 1 — Why this record is standalone

Three reasons, the same shape D13-11 gives and `11-CONTROL-DECISIONS.md` Section 1 already used for
a smaller edit set:

1. **The disclosure spans 24 files across three phases, not one.** No single one of those 24
   SUMMARYs can speak for the population as a whole, and a reader auditing GOV-03 needs the whole
   picture — which files were filled, which stayed empty and why, and which carry a fill sitting
   next to their own body's disclaimer — in one place, not scattered across 24 files each written by
   a different plan for a different purpose.
2. **`10-BOUNDARY-DECISIONS.md` and `11-CONTROL-DECISIONS.md` are both standalone files, not
   sections of a plan SUMMARY.** D13-11 names both as precedent. Following a precedent's shape and
   not its placement would be following half a precedent.
3. **A governance-sensitive edit to another phase's shipped record should be citable at a stable
   path**, findable without knowing which of 24 SUMMARYs happens to carry the disclosure, or without
   assuming the reader already has plan `13-05`'s own SUMMARY open.

---

## Section 2 — Per file

Sixteen files: the fourteen this plan's predecessor, plan `13-05`, actually edited, plus the two
(`09-02-SUMMARY.md`, `09-06-SUMMARY.md`) it visited, evaluated, and deliberately left unedited under
its own Task 3. `13-05-PLAN.md`'s own `files_modified` list names all sixteen; this section carries
one entry per file in that list, confirmed by direct comparison:

```
./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('.planning/phases/13-governance-coverage/13-05-PLAN.md').read_text(encoding='utf-8'); m=re.search(r'files_modified:\n((?:  - .*\n)+)', t); files=re.findall(r'- (.*)', m.group(1)); print(len(files))"
```
→ `16`. Section 2 below carries exactly sixteen `### ` entries — one per file in that list, in the
same order the list gives them.

### 07-01-SUMMARY.md — `[ADAPT-02]`

**Before:** `ABSENT` — no `requirements-completed` key existed anywhere in frontmatter.
**After:** `requirements-completed: [ADAPT-02]`
**Evidence rested on:** `07-VERIFICATION.md`'s Requirements Coverage row for `ADAPT-02` (Source
Plans: `07-01, 07-08, 07-09`; Status: SATISFIED), admitted as evidence under D13-17. This file's own
body carries no `ADAPT` mention and no "contributes to" disclaimer at all (confirmed by a full-text
grep of the committed file) — the fill rests entirely on the phase-verification row, not on this
file's own prose.

### 07-04-SUMMARY.md — `[ADAPT-03]`

**Before:** `requirements-completed: []`
**After:** `requirements-completed: [ADAPT-03]`
**Evidence rested on:** `07-VERIFICATION.md`'s Requirements Coverage row for `ADAPT-03` (Source
Plans: `07-04, 07-07`; Status: SATISFIED).
**Disclaimer (quoted verbatim, this file's own "Note on requirements" paragraph):** *"per this
plan's own frontmatter and the orchestrator's bookkeeping rule, `ADAPT-03` is a requirement this
plan contributes to, not one it completes -- it is also carried by plan 07-07. `REQUIREMENTS.md` is
left untouched (no `[x]` marks); completion is settled at phase verification once every contributing
plan has landed."* **Overridden by** `07-VERIFICATION.md`'s `ADAPT-03` row cited above — that row
*is* the phase verification this disclaimer defers completion to, and it records `ADAPT-03` as
satisfied.

### 07-05-SUMMARY.md — `[ADAPT-04]`

**Before:** `requirements-completed: []`
**After:** `requirements-completed: [ADAPT-04]`
**Evidence rested on:** `07-VERIFICATION.md`'s Requirements Coverage row for `ADAPT-04` (Source
Plans: `07-05, 07-07`; Status: SATISFIED).
**Disclaimer (quoted verbatim, this file's own "Note on requirements" paragraph):** *"per this
plan's own frontmatter and the orchestrator's bookkeeping rule, `ADAPT-04` and `REF-01` are
requirements this plan contributes to, not ones it completes. `ADAPT-04` is also carried by plan
07-07; `REF-01` by plans 01, 02, 03, 06, 08, 09 and 10. `REQUIREMENTS.md` is left untouched (no
`[x]` marks); completion is settled at phase verification once every contributing plan has
landed."* **Overridden by** the `ADAPT-04` row cited above. (`REF-01` is not written into this
file's `requirements-completed` — it is already homed, non-empty, in `07-02-SUMMARY.md`, and
D13-17's widening does not spread it here; see Section 3.)

### 07-06-SUMMARY.md — `[ADAPT-05]`

**Before:** `requirements-completed: []`
**After:** `requirements-completed: [ADAPT-05]`
**Evidence rested on:** `07-VERIFICATION.md`'s Requirements Coverage row for `ADAPT-05` (Source
Plans: `07-06, 07-07`; Status: SATISFIED).
**Disclaimer (quoted verbatim, this file's own "Note on requirements" paragraph):** *"per this
plan's own frontmatter and the orchestrator's bookkeeping rule, `ADAPT-05` and `REF-01` are
requirements this plan contributes to, not ones it completes. `REF-01` is also carried by plans 01,
02, 03, 05, 08, 09 and 10. `REQUIREMENTS.md` is left untouched (no `[x]` marks); completion is
settled at phase verification once every contributing plan has landed."* **Overridden by** the
`ADAPT-05` row cited above. (`REF-01` again stays home in `07-02-SUMMARY.md`, unwidened.)

### 07-07-SUMMARY.md — `[ADAPT-03, ADAPT-04, ADAPT-05]`

**Before:** `requirements-completed: []`
**After:** `requirements-completed: [ADAPT-03, ADAPT-04, ADAPT-05]`
**Evidence rested on:** `07-VERIFICATION.md`'s Requirements Coverage rows for `ADAPT-03`,
`ADAPT-04` and `ADAPT-05` — `07-07` is named as a Source Plan on all three rows.
**Disclaimer (quoted verbatim, this file's own "Note on requirements" paragraph):** *"per this
plan's own frontmatter and the orchestrator's bookkeeping rule, `ADAPT-01`, `ADAPT-03`, `ADAPT-04`,
and `ADAPT-05` are requirements this plan contributes to, not ones it completes -- `ADAPT-01` is
also carried by plans 07-08 and 07-10, and `REQUIREMENTS.md` is left untouched (no `[x]` marks).
Completion is settled at phase verification once every contributing plan has landed."* **Overridden
by** the three rows cited above, each naming `07-07` as a Source Plan. **`ADAPT-01` is named in this
same disclaimer sentence but is deliberately not written into this file's `requirements-completed`**
— it stays home in `07-02-SUMMARY.md`, which already carries it non-empty; D13-17's widening is
scoped to `ADAPT-02..05` only and does not reach `ADAPT-01`/`REF-01` (see Section 3).

### 07-08-SUMMARY.md — `[ADAPT-02]`

**Before:** `requirements-completed: []`
**After:** `requirements-completed: [ADAPT-02]`
**Evidence rested on:** `07-VERIFICATION.md`'s Requirements Coverage row for `ADAPT-02` (Source
Plans: `07-01, 07-08, 07-09`; Status: SATISFIED).
**Disclaimer (quoted verbatim, this file's own "Note on requirements" paragraph):** *"per this
plan's own frontmatter and the orchestrator's bookkeeping rule, `ADAPT-01`, `ADAPT-02`, and `REF-01`
are requirements this plan contributes to, not ones it completes -- all three are also carried by
plans 07-09 and 07-10, and `REQUIREMENTS.md` is left untouched (no `[x]` marks). Completion is
settled at phase verification once every contributing plan has landed."* **Overridden by** the
`ADAPT-02` row cited above. `ADAPT-01` and `REF-01` are again named in the disclaimer but not
written here — both stay home in `07-02-SUMMARY.md`.

### 07-09-SUMMARY.md — `[ADAPT-02]`

**Before:** `ABSENT` — no `requirements-completed` key existed anywhere in frontmatter.
**After:** `requirements-completed: [ADAPT-02]`
**Evidence rested on:** `07-VERIFICATION.md`'s Requirements Coverage row for `ADAPT-02` (Source
Plans: `07-01, 07-08, 07-09`; Status: SATISFIED), admitted as evidence under D13-17. This file's own
body carries no `ADAPT` mention and no "contributes to" disclaimer at all (confirmed by a full-text
grep of the committed file) — the fill rests entirely on the phase-verification row, exactly as
`07-01-SUMMARY.md`'s does above.

### 08-01-SUMMARY.md — left `[]`

**Before:** `ABSENT`.
**After:** `requirements-completed: []`.
**Reasoning:** no REQ-ID is named anywhere in this file's body (confirmed by a full read). What it
delivered instead: a code-review remediation repairing `stream_adapter_cpp3.py`'s `declared_fields`
construction — a bug fix, not a v2.0 requirement's completion. See Section 3.

### 08-02-SUMMARY.md — left `[]`

**Before:** `ABSENT`.
**After:** `requirements-completed: []`.
**Reasoning:** no REQ-ID is named anywhere in this file's body (confirmed by a full read). What it
delivered instead: the per-stream `identity` schema field and the `IDENTITY_SOURCES` constants —
scaffolding that `IDENT-01`/`IDENT-02` build on, not itself a completion sentence for either. See
Section 3.

### 08-03-SUMMARY.md — `[IDENT-01]`

**Before:** `ABSENT`.
**After:** `requirements-completed: [IDENT-01]`
**Evidence rested on:** this file's own opening body sentence, unhedged: *"IDENT-01 is now
executable: 16 new tests across the three adapter test files re-read every declared identity
value..."* — a clean, unhedged completion statement, D13-10 applied unmodified (no phase-9-style
disclaimer exists in this file).

### 08-04-SUMMARY.md — `[IDENT-02]`

**Before:** `ABSENT`.
**After:** `requirements-completed: [IDENT-02]`
**Evidence rested on:** this file's own opening body sentence: *"IDENT-02's MERGED and COLLAPSED
verbs are now executable without any portfolio aggregate being built..."* — a delivery statement for
two of `IDENT-02`'s three verbs. `AVERAGED` is explicitly left to `08-05` per this file's own "Next
Phase Readiness" section, so `IDENT-02` is written here (the two delivered verbs are real delivery)
and again at `08-05` (where the third verb closes it).

### 08-05-SUMMARY.md — `[IDENT-02]`

**Before:** `ABSENT`.
**After:** `requirements-completed: [IDENT-02]`
**Evidence rested on:** this file's own "Next Phase Readiness" section, an explicit completion
sentence: *"IDENT-02 is now fully closed: MERGED (08-04), COLLAPSED (08-04), and AVERAGED (this
plan) each have their own named, non-vacuous, observed-red-first control.
`.planning/REQUIREMENTS.md`'s `IDENT-02` checkbox and traceability row are marked complete by this
plan..."*

### 08-06-SUMMARY.md — `[IDENT-03]`

**Before:** `ABSENT` in `requirements-completed` (this file already carried `provides_requirements:
[IDENT-03]` — see Section 4).
**After:** `requirements-completed: [IDENT-03]`
**Evidence rested on:** this file's own "Next Phase Readiness" section: *"IDENT-03 is now backed by
a real, pure, callable predicate: `Claim`, `Verdict`, `derive_authority_stream`, `evaluate_claim`,
and the four refusal-reason constants are all exported from
`src/hayes_verify/stream_identity_authority.py`. `.planning/REQUIREMENTS.md`'s `IDENT-03` checkbox
and traceability row are marked complete by this plan..."*

### 08-07-SUMMARY.md — `[REF-02, REF-03]`

**Before:** `ABSENT` in `requirements-completed` (this file already carried `provides_requirements:
[REF-02, REF-03]` — see Section 4).
**After:** `requirements-completed: [REF-02, REF-03]`
**Evidence rested on:** this file's own "Next Phase Readiness" section: *"Phase 8 (Identity
Preservation & Non-Substitution) is complete: IDENT-01 (08-03), IDENT-02 (08-04 + 08-05), IDENT-03
(08-06), REF-02 and REF-03 (this plan) each have their own named, non-vacuous, observed-red-first
control. `.planning/REQUIREMENTS.md`'s `REF-02` and `REF-03` checkboxes and traceability rows are
marked complete by this plan..."* **`IDENT-01`/`IDENT-02`/`IDENT-03` are named in this same
sentence but explicitly attributed to earlier plans, not this one — deliberately not written into
this file's `requirements-completed`.**

### 09-02-SUMMARY.md — left `[]`

**Before:** `requirements-completed: []`.
**After:** unchanged — `requirements-completed: []`.
**Reasoning:** the only body-level `CERT-01` passage in this file reads: *"`.planning/REQUIREMENTS.md`'s
CERT-01/02/03 checkboxes are deliberately left untouched by this plan (matching 09-01's own
precedent) -- CERT-01 is not yet fully discharged; plans 09-03 and 09-04 still owe the
fusion/vocabulary gates and the certification gate itself before that box can be marked complete."*
This is an explicit non-completion disclaimer — Phase 9's equivalent of Phase 7's "contributes to"
pattern — but D13-17's widening is scoped to Phase 7's `ADAPT-02..05` and does not reach Phase 9
(`CERT-01` is not orphaned; it is already homed, non-empty, in `09-01-SUMMARY.md` and
`09-03-SUMMARY.md`). Left `[]`. See Section 3.

### 09-06-SUMMARY.md — left `[]`

**Before:** `requirements-completed: []`.
**After:** unchanged — `requirements-completed: []`.
**Reasoning:** `CERT-03` appears in this file **only** inside its frontmatter `tags:` list — no
body sentence names `CERT-03` at all (confirmed by grep: exactly one hit, the tags line). The
closest body statement reads: *"nothing in it has been ruled on; § 6 is explicitly marked 'adopt
only if you rule.'"* — describing the prepared recommendation this plan built, not a completion of
`CERT-03` (whose own text requires the layer to prepare-never-rule; this plan built one
instrumental piece, not the requirement's full discharge, which is also homed at `09-01` and
`09-07`). Left `[]`. See Section 3.

---

## Section 3 — Left empty, and why

Six files across the 24-file v2.0 population carry `requirements-completed: []` after plan `13-05`
(the other eighteen carry at least one REQ-ID). Each is named here with what it delivered instead —
this is the section that makes the record worth reading, per D13-11's own explicit ask:

- **`07-03-SUMMARY.md`** and **`07-10-SUMMARY.md`** — not in plan `13-05`'s `files_modified` list at
  all, because both were already confirmed byte-identical before this population existed: their
  only candidate table rows are `ADAPT-01`/`REF-01`, already homed non-empty in
  `07-02-SUMMARY.md`. Nothing to fill; `git diff --quiet` on both exits 0.
- **`08-01-SUMMARY.md`** — no REQ-ID named anywhere in body. Delivered: CR-01's repair to
  `stream_adapter_cpp3.py`'s `declared_fields` construction — a code-review remediation, not a v2.0
  requirement's completion.
- **`08-02-SUMMARY.md`** — no REQ-ID named anywhere in body. Delivered: the per-stream `identity`
  schema field and the `IDENTITY_SOURCES` constants — scaffolding `IDENT-01`/`IDENT-02` build on,
  not itself a completion sentence for either.
- **`09-02-SUMMARY.md`** — its own body states `CERT-01` is "not yet fully discharged" by this
  plan. Delivered: 26 new tests (10 schema + 11 module + 5 purity) proving no `jsonschema` import
  exists under `src/hayes_verify/` and the coverage matrix's schema is sound — a component `CERT-01`
  needs, not `CERT-01` itself.
- **`09-06-SUMMARY.md`** — `CERT-03` appears only in `tags:`, never in body prose stating delivery.
  Delivered: the anti-fabrication leg proving `09-CERTIFICATION-RECOMMENDATION.md` records no
  ruling — one instrumental piece of `CERT-03`'s eventual discharge, not the discharge itself.

**Some v2.0 plans genuinely completed no requirement because they built schemas, fixtures, or test
scaffolding for later plans to complete against** — `08-01`/`08-02` are the clearest instances: both
are real, substantive work, and neither claims a REQ-ID it did not deliver. A silently-complete
24-of-24-non-empty coverage table would have manufactured a claim for exactly these six files. It
does not exist; these six carry `[]`, named here.

---

## Section 4 — The third key

`08-06-SUMMARY.md` and `08-07-SUMMARY.md` each already carried a **third**, independent
requirement-tracking key before plan `13-05` ran: `provides_requirements: [IDENT-03]` and
`provides_requirements: [REF-02, REF-03]` respectively — neither the hyphen spelling
(`requirements-completed`) nor the underscore spelling that appeared (until this plan) in
`REQUIREMENTS.md`/`ROADMAP.md`.

Plan `13-05` **added** `requirements-completed` to both files **without touching
`provides_requirements`** — confirmed by `grep -c "provides_requirements"` returning `1` on each
file, unchanged from its pre-plan value. The two keys now agree in content (the same REQ-IDs, on
both files) but remain textually distinct keys.

**This is a deliberate non-conflict, not an oversight.** GOV-03 reads neither key as authoritative
over the other. `provides_requirements` was not deleted, renamed, or reconciled into
`requirements-completed`, because D13-09 corrects the requirement *documents*
(`REQUIREMENTS.md`/`ROADMAP.md`), not the tree — rewriting a shipped SUMMARY's pre-existing key to
match a spelling GOV-03 only just settled would be exactly the kind of retroactive tree-edit D13-09
declined. Two requirement-tracking keys sitting on the same two files with no note would read as an
oversight; this section is what makes it a recorded, deliberate choice instead.

---

## Section 5 — What no gate enforces

**No gate checks whether a SUMMARY's body genuinely evidences a REQ-ID written into its
frontmatter.** D13-10's rule — *a REQ-ID is written into a SUMMARY's frontmatter only when that
file's own body, prose, or tags already name it and state what it delivered* — is an editorial
judgement over prose. No predicate decides it, and none is claimed to.

`13-RESEARCH.md`'s per-file Delivery? column was an input to that judgement, flagged MEDIUM
confidence by its own author. It was not, and is not, a substitute for reading each file's own body
— which is what plan `13-05` did, and what this record's Section 2 entries cite by name, per file.

The only control this record names is the per-file citation in Section 2: sixteen entries, each
naming the exact passage (this file's own sentence, or a phase's `*-VERIFICATION.md` row) the fill
rests on. **Re-checking any of these sixteen fills means re-reading the cited passage, not re-running
a script.** Nothing in this record, and nothing plan `13-05` or `13-06` shipped, claims otherwise —
per CLAUDE.md's own rule against asserting an enforcing check that does not exist, no test, no
script, and no review step keeps this honest going forward. It is honest today because it was read
today, once, by the plan that wrote it.

---

## Section 6 — The no-collateral-change proof, named and run

Two commands, named rather than merely asserted, both run against the range from `4ef5cad225` (the
commit immediately before plan `13-05` touched any of the three phase directories) to `6cc8dfe253`
(the last commit plan `13-05` produced):

```
git diff -U0 4ef5cad225 6cc8dfe253 -- .planning/phases/07-stream-evidence-readers/ .planning/phases/08-identity-preservation-non-substitution/ .planning/phases/09-coverage-matrix-portfolio-certification-gate/
```

Reduced to a Python assertion that every added or removed line in that diff contains the literal
substring `requirements-completed`:

```
./.venv/Scripts/python.exe -c "import subprocess;d=subprocess.run(['git','diff','-U0','4ef5cad225','6cc8dfe253','--','.planning/phases/07-stream-evidence-readers/','.planning/phases/08-identity-preservation-non-substitution/','.planning/phases/09-coverage-matrix-portfolio-certification-gate/'],capture_output=True,text=True).stdout;bad=[l for l in d.splitlines() if (l.startswith('+') or l.startswith('-')) and not l.startswith(('+++','---')) and 'requirements-completed' not in l];added=[l for l in d.splitlines() if l.startswith('+') and not l.startswith('+++')];removed=[l for l in d.splitlines() if l.startswith('-') and not l.startswith('---')];print('bad lines:',bad);print('added count',len(added));print('removed count',len(removed))"
```

→ `bad lines: []`; `added count 14`; `removed count 5`. Fourteen files changed (matching plan
`13-05`'s own reported `git diff --stat`: 14 files, 14 insertions, 5 deletions — the five deletions
are the five present-but-empty-to-filled replacements at `07-04`, `07-05`, `07-06`, `07-07`,
`07-08`). Every added or removed line is a `requirements-completed:` line; nothing else in either
phase directory moved.

**Raw-byte line-ending comparison, run in Python, confirming no unrelated line's terminator moved.**
This record's own two requirement-document edits (Section 8) were each independently verified this
same way, against `git show HEAD:<path>`, split on `b"\n"`, using `difflib.SequenceMatcher` to
isolate exactly the changed line ranges:

- `.planning/REQUIREMENTS.md`: exactly one opcode range changed (`replace`, the two-line `GOV-03`
  spelling-and-note block), every other line's bytes — content and line-ending — confirmed
  identical to `git show HEAD:.planning/REQUIREMENTS.md`.
- `.planning/ROADMAP.md`: exactly one opcode range changed (`replace`, SC3's field-name and
  "non-empty" clause), every other line's bytes — content and line-ending — confirmed identical to
  `git show HEAD:.planning/ROADMAP.md`, including the CRLF terminator on every unchanged line in a
  file this project's own CLAUDE.md flags as a prior silent-CRLF-to-LF hazard site. SC3's own
  load-bearing third line (*"confirms all 14 v2.0 REQ-IDs (ADAPT/IDENT/REF/CERT) appear across the
  set with none orphaned."*) is one of the confirmed-identical lines — it was not re-typed, only
  shifted down by the four inserted lines ahead of it, and the `SequenceMatcher` comparison proves
  its bytes did not change.

---

## Section 7 — Coverage arithmetic

**Derivation, one-shot, not a standing gate.** The 24-file population plan `13-05` filled is closed
and will not grow; a permanent fixture over it would pin a fossil, and — per this plan's own
environment invariant 3 — a new tracked `scripts/*.py` file would move
`test_lint_line_length_regression.py`'s pinned ungated-surface figures (137 files / 345 violations /
94 files, two independent routes agreeing) and turn
`test_the_gate_surface_and_the_ruff_config_reach_agree` red. This derivation is therefore recorded
here, verbatim, as a `./.venv/Scripts/python.exe -c "..."` invocation and its output — never a new
script file, never a new pytest fixture.

**The invocation, run against the tree at this plan's own commit:**

```
./.venv/Scripts/python.exe -c "import re,glob,pathlib; fs=sorted(glob.glob('.planning/phases/07-stream-evidence-readers/07-*-SUMMARY.md')+glob.glob('.planning/phases/08-identity-preservation-non-substitution/08-*-SUMMARY.md')+glob.glob('.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-*-SUMMARY.md')); assert len(fs)==24,len(fs); milestone=pathlib.Path('.planning/milestones/v2.0-REQUIREMENTS.md').read_text(encoding='utf-8'); defined=set(re.findall(r'(?:ADAPT|IDENT|REF|CERT)-0[0-9]', milestone)); assert defined, 'empty defined set -- vacuous derivation'; claimed=set(); [claimed.update(re.findall(r'(?:ADAPT|IDENT|REF|CERT)-0[0-9]', re.search(r'^requirements-completed:\s*(\[.*?\])', re.match(r'^---\n(.*?)\n---\n', pathlib.Path(f).read_text(encoding='utf-8'), re.S).group(1), re.M).group(1))) for f in fs]; assert claimed, 'empty claimed union -- vacuous derivation'; orphans=defined-claimed; undefined=claimed-defined; print('defined size', len(defined)); print('claimed size', len(claimed)); print('orphans', sorted(orphans)); print('undefined', sorted(undefined))"
```

**Output, verbatim:**

```
defined size 14
claimed size 14
orphans []
undefined []
```

**The size, 14, was read out of `.planning/milestones/v2.0-REQUIREMENTS.md` by regex — `(ADAPT|IDENT|REF|CERT)-0[0-9]`
— never hand-listed.** The derivation would raise `AssertionError` before printing anything if
either the defined set or the claimed union came back empty (both `assert ... , 'vacuous
derivation'` guards), so an empty-both-sides false pass is not a shape this invocation can produce.
The two difference sets — REQ-IDs the milestone document defines that no SUMMARY claims (`orphans`),
and REQ-IDs a SUMMARY claims that the milestone document does not define (`undefined`) — are both
`[]`. **All 14 v2.0 REQ-IDs appear across the 24-SUMMARY set, with none orphaned.**

---

## Section 8 — Corrections to the requirement documents

Both edits below follow D11-07's edit-shipped-prose-and-disclose route, the same route D13-05 used
for GOV-02's two `-k` counts. That route applies here rather than the "supersede with a dated
addendum" alternative D12-12 chose elsewhere, because in both cases below **the text as written is
false about the work, not merely under-specified** — the distinction D12-12 itself drew: the
underscore spelling names a field that has never once existed on disk in six phases of shipped
SUMMARYs, and SC3's "non-empty" clause demands something six of the 24 v2.0 SUMMARYs (Section 3)
correctly do not do.

### Site 1 — `.planning/REQUIREMENTS.md`, the `GOV-03` bullet

**Before:**
```
- [ ] **GOV-03**: Every v2.0 plan SUMMARY declares the requirement IDs it completed in its
      `requirements_completed` frontmatter, so that field becomes a usable coverage signal. Only 5
      of 14 REQ-IDs are currently named and Phase 8 declares none
```

**After:**
```
- [ ] **GOV-03**: Every v2.0 plan SUMMARY declares the requirement IDs it completed in its
      `requirements-completed` frontmatter, so that field becomes a usable coverage signal. Only 5
      of 14 REQ-IDs are currently named and Phase 8 declares none. *(Dated note, 2026-09-07, plan
      13-06: the underscore-joined spelling this bullet previously used above was a
      transcription slip and was never the field on disk -- the hyphen form,
      `requirements-completed`, is carried by every SUMMARY across six phases including all of
      Phases 10-12. This corrects only the spelling; the "Only 5 of 14 REQ-IDs ... declares
      none" clause is a statement of the state at requirement-definition time, 2026-09-03, and
      is left exactly as written -- that state is now closed by plans 13-05/13-06; see
      `13-COVERAGE-RECORD.md`.)*
```

Two changes and no more: the field-name spelling, and an appended dated note. **The historical
clause about 5 of 14 REQ-IDs and Phase 8 declaring none is left exactly as written** — it is a
statement of the state at requirement-definition time (2026-09-03), not a present-tense claim, and
retro-editing it into present tense would misrepresent it as something it never was.

### Site 2 — `.planning/ROADMAP.md`, Phase 13 Success Criterion 3

**Before:**
```
  3. Every v2.0 plan SUMMARY (all plans across Phases 7, 8, and 9) carries non-empty
     `requirements_completed` frontmatter naming real v2.0 REQ-IDs, and a written coverage check
     confirms all 14 v2.0 REQ-IDs (ADAPT/IDENT/REF/CERT) appear across the set with none orphaned.
```

**After:**
```
  3. Every v2.0 plan SUMMARY (all plans across Phases 7, 8, and 9) carries `requirements-completed`
     frontmatter, filled with what its own body or its phase's `*-VERIFICATION.md` Requirements
     Coverage row supports -- a plan that completed no requirement carries an empty list, named
     in `13-COVERAGE-RECORD.md` with what it delivered instead -- and a written coverage check
     confirms all 14 v2.0 REQ-IDs (ADAPT/IDENT/REF/CERT) appear across the set with none orphaned.
```

**SC3's load-bearing second half is unchanged, character for character:** *"a written coverage check
confirms all 14 v2.0 REQ-IDs (ADAPT/IDENT/REF/CERT) appear across the set with none orphaned."* —
confirmed by the raw-byte `SequenceMatcher` comparison in Section 6, which shows this exact line
unchanged, only shifted down by the inserted text ahead of it. D13-12 preserved this half
deliberately and D13-17 was taken specifically so it would still be met; neither "all 14" nor "none
orphaned" is softened, and no qualifier is added. Only the first half — the "non-empty" demand every
one of the 24 SUMMARYs was supposed to meet, which six genuinely could not without manufacturing a
claim (Section 3) — is corrected, to the evidence-gated form D13-12 establishes, citing this record
by name.

---

*Phase: 13-governance-coverage*
*Written: 2026-09-07, as part of plan 13-06*
