---
phase: quick-260901-ejo
plan: 01
type: execute
wave: 1
depends_on: []
files_modified:
  - CLAUDE.md
  - .planning/phases/03-real-evidence-acquisition/03-CONTEXT.md
  - .planning/phases/04-run-orchestration/04-CONTEXT.md
  - .planning/phases/04-run-orchestration/04-09-PLAN.md
  - .planning/phases/05-fixture-test-suite-static-verification/05-CONTEXT.md
  - .planning/phases/05-fixture-test-suite-static-verification/05-05-PLAN.md
  - .planning/STATE.md
  - .planning/HANDOFF.json
  - .planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md
autonomous: true
requirements: [LANE-E]

must_haves:
  truths:
    - "A reader of CLAUDE.md learns, without following any link, that Plan 02-06 Task 2's blocking checkpoint was genuinely ruled by the developer on 2026-08-28, that a subagent monitor's fabrication warning was a false positive, and that re-ruling or discarding that record corrupts a genuine governance record"
    - "Every one of the 9 line-number citations of `.continue-here.md:14` now names a CLAUDE.md section by content, and no repaired citation carries a line number"
    - "The 15 pre-existing `CLAUDE.md:NN` line-number citations in 03-RESEARCH.md still resolve to the content they claim, because CLAUDE.md lines 1-81 are byte-identical to their pre-lane state"
    - "T-5-51 still names a runnable enforcing check, and that check still exits 0"
    - "`git ls-files` returns nothing for either retired path"
    - "The suite count is identical before and after, and the working tree returns to 7 modified / 248 untracked plus this lane's intended changes only"
  artifacts:
    - path: "CLAUDE.md"
      provides: "The durable home for Phase 2's four Critical Anti-Patterns, appended after the existing § Scope"
      min_lines: 110
      contains: "Never re-open a genuinely-performed checkpoint"
    - path: ".planning/STATE.md"
      provides: "The two-stale-artifacts note rewritten from 'deliberately left untouched' to a discharge record"
      contains: "Lane E"
  key_links:
    - from: ".planning/phases/05-fixture-test-suite-static-verification/05-05-PLAN.md"
      to: "CLAUDE.md § Critical anti-patterns"
      via: "T-5-51's parenthetical citation, by section name"
      pattern: "Never re-open a genuinely-performed checkpoint"
    - from: "CLAUDE.md § Critical anti-patterns"
      to: ".planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md"
      via: "the prevention mechanism, citing the SUMMARY by section not by line"
      pattern: "02-06-SUMMARY"
---

<objective>
Discharge Lane E by **Option 1** — preserve the content, remove the stale carriers.

Two git-tracked planning artifacts from 2026-08-28 are superseded: `.planning/HANDOFF.json` and
`.planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md`. The milestone audit
called removing them "a one-line commit". It is not. `.continue-here.md:14` is a **blocking**
anti-pattern entry — the only durable record that Plan 02-06 Task 2's `checkpoint:human-verify` gate
was *genuinely* ruled by the developer, and that a subagent security monitor's fabrication warning
was a **false positive**. Six committed planning documents cite it by line number, including threat
register row **T-5-51**.

Purpose: move the load-bearing content to a durable home, repair every citation **by content rather
than by line number**, and only then delete. Removing a record is not the same as superseding it.

Output: CLAUDE.md gains a `## Critical anti-patterns` section; 9 citations across 5 phase documents
are repaired; STATE.md's "deliberately left untouched" note becomes a discharge record; both
artifacts are removed with `git rm`. Three atomic commits. No product code, no new tests — per
LaneE.md § 4 this lane's verification is a **reference audit**.
</objective>

<execution_context>
@$HOME/.claude/get-shit-done/workflows/execute-plan.md
@$HOME/.claude/get-shit-done/templates/summary.md
</execution_context>

<context>
@.planning/lanes/LaneE.md
@.planning/lanes/README.md
@CLAUDE.md

Read-only, never edit:
@.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md
</context>

<critical_constraints>

Repository invariants. Violating one is a defect regardless of whether acceptance criteria pass.

1. **Interpreter binding (T-1-28).** Always `./.venv/Scripts/python.exe`. **Never bare `python`.** A
   sibling worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on
   the system interpreter, so bare `python` silently analyses and tests the **wrong repository**.
   Measured, not hypothetical.
2. **Protected worktree (T-1-11).** Never `git clean`, `git reset`, `git stash`, `git checkout --`,
   `git add -A`, `ruff check --fix`, or repo-wide `ruff check`. **Stage by explicit path only.** The
   tree carries 248 unrelated untracked Wave 2D paths. Use `git rm` for the two tracked deletions.
3. **Never re-rule a human checkpoint.** The content being migrated *is* a record of a genuine human
   ruling. An agent may not re-rule it, re-verify it, discard it, or paraphrase away its force. It
   must survive the migration intact and still inoculate a future reader. `02-06-SUMMARY.md` is
   **read-only** for this lane (LaneE.md § 7).
4. **Standing scope constraint.** No live run, evidence acquisition, result persistence, GitHub App
   use, workflow dispatch, push, merge, or binding activation is authorized.
5. **Out of scope (LaneE.md § 7).** Any other `.planning/` archival or cleanup; editing
   `02-06-SUMMARY.md`; updating `v1.0-MILESTONE-AUDIT.md`'s tech-debt list; any code change.

</critical_constraints>

<design_decision_read_this_first>

## Append-only into CLAUDE.md. Do not weave the content into the existing sections.

**This is the single most important instruction in this plan, and it overrides the instinct to
integrate the migrated content where it topically belongs.**

CLAUDE.md is itself cited **by line number**, 15 times, in
`.planning/phases/03-real-evidence-acquisition/03-RESEARCH.md`:

| Cited range | Meaning at that range |
|---|---|
| `CLAUDE.md:7-15`, `:17-22`, `:27-28`, `:29`, `:36-41`, `:40-41` | the mitigation-enforcement rule and its examples |
| `CLAUDE.md:45-53` (×3) | § Human checkpoints |
| `CLAUDE.md:66-69` (×2) | § Environment invariants → Interpreter binding (T-1-28) |
| `CLAUDE.md:71-74` (×3) | § Environment invariants → Protected worktree (T-1-11) |
| `CLAUDE.md:76-81` | § Scope |

The **highest line cited is 81**, and CLAUDE.md is currently **82 lines**. So:

- **Inserting anywhere above line 81 shifts every citation below the insertion point and silently
  breaks up to 15 of them** — recreating, inside this very lane, the exact blocker Lane E exists to
  clear. LaneE.md § 6: *"No citation depends on a line number in a document whose content this lane
  moved."* CLAUDE.md is a document this lane moves content into.
- **Appending after line 81 breaks nothing.** All 15 citations remain byte-valid.

Therefore: **all new content is appended at the end of CLAUDE.md, after the existing `## Scope`
section.** Lines 1-81 must come out byte-identical. Task 3 enforces this with a diff gate.

**How to satisfy "reconcile rather than duplicate" under append-only.** Two of the four migrated
entries (bare `python`, human checkpoints) are already covered in substance by CLAUDE.md's existing
sections. Reconcile by **cross-referencing those sections and carrying only the increment** — not by
restating them, and not by editing them in place. The exact shape is specified in Task 1.

This hazard is not in LaneE.md. It was found by scanning for line-number citations of the *target*
file, not just of the *source* files. Record it in the summary.

</design_decision_read_this_first>

<tasks>

<task type="auto">
  <name>Task 1: Preflight measurement, then migrate the anti-pattern content into CLAUDE.md</name>

  <files>CLAUDE.md</files>

  <read_first>
    - `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md` — **read all of it
      before deleting anything.** Its § Critical Anti-Patterns table, lines 12-17, is the source
      content. Line 14 is the blocking entry. LaneE.md § 5: *"The audit's 'one-line commit' framing
      was wrong because nobody opened line 14."*
    - `CLAUDE.md` — the target. Note its existing § Human checkpoints and § Environment invariants,
      which the migrated entries must cross-reference rather than restate.
    - `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md` § "Task 2 —
      Checkpoint Status" — **read-only.** This is the record the migrated content protects. Do not
      edit, re-rule, or re-verify it.
  </read_first>

  <action>
**Step 1 — Preflight. Measure the "before" state and write it to the scratchpad. Do this first;
every "unchanged" claim at close depends on having a real measurement to compare against.**

First define the two shell variables the later gates use, and keep them set for the whole lane:

- `SCRATCH` — the session scratchpad directory. Create it if absent. All saved measurement files go
  here, never into the repository.
- `BASE` — `BASE=$(git rev-parse HEAD)`. Record the full SHA in the summary. Tasks 1 and 3 diff
  against it.

Then capture and save each of the following.

- The canonical **reference scan**, saved as `$SCRATCH/scan-before.txt`. This exact command is
  re-run verbatim in Task 3 as the "after" scan:
  `grep -rn --include='*.md' --include='*.json' --include='*.py' --include='*.ps1' -e 'continue-here' -e 'HANDOFF\.json' . | grep -v '^\./\.git/'`
  Expect 32 hits at HEAD `5ec76de811`: 21 for `continue-here`, 11 for `HANDOFF.json` (LaneE.md
  self-references and the milestone audit included).
- The first 81 lines of CLAUDE.md, saved as `$SCRATCH/claude-head81-before.txt`, via
  `git show "$BASE:CLAUDE.md" | head -81`.
- `git status --short` totals: count of `^ M` and count of `^??`. Expect **7** and **248**.
- Suite counts, both invocations:
  `./.venv/Scripts/python.exe -m pytest -q` and
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`.
  **Record the measured numbers; do not assume 765.** LaneE.md § "Test baseline" says 765, but
  README.md line 11 records Lane A as merged and raising the suite 765 → 767. This lane adds zero
  tests, so the binding requirement is that the count is **identical before and after**, whatever it
  measures. Note the doc discrepancy in the summary; do **not** edit LaneE.md or README.md to fix it
  (out of scope, § 7).
- T-5-51's own enforcing command, confirming it passes *before* this lane touches anything:
  `git diff --quiet -- tests/test_aa4_launcher_purity.py tests/test_aa4_run_orchestration_purity.py .planning/phases/04-run-orchestration/04-08-SUMMARY.md` — record its exit code (expect 0).
- The interpreter-origin preflight (T-1-28), which must exit 0:
  `./.venv/Scripts/python.exe -c "import importlib.util,pathlib,sys; o=importlib.util.find_spec('hayes_verify').submodule_search_locations[0]; print(o); sys.exit(0 if pathlib.Path(o).resolve()==pathlib.Path('src/hayes_verify').resolve() else 1)"`

**If the interpreter preflight exits non-zero, STOP.** You are analysing the wrong repository.

**If the reference scan finds a hit inside `tests/` or `src/` for either retired filename, STOP and
re-plan** rather than editing a test to match (LaneE.md § 4.3). At plan time this was checked and is
clean: the `handoff` hits in `tests/` all refer to the root `handoff.md`, a different, untracked
file, not `.planning/HANDOFF.json`.

**Step 2 — Append the migrated content to CLAUDE.md.**

Append a new top-level section **after** the existing `## Scope` section, i.e. after current line 81.
Do not touch lines 1-81. See `<design_decision_read_this_first>` for why this is mandatory.

The section is headed `## Critical anti-patterns`, with a short lead-in stating that the content was
migrated from Phase 2's `.continue-here.md` § Critical Anti-Patterns (2026-08-28), that the file has
been retired, and that this is now its durable home. Then four `###` sub-headings, one per source
row, each carrying its severity.

**Sub-heading 1 — `### Never re-open a genuinely-performed checkpoint`. Severity: blocking.**

This exact heading text is the citation target for all 9 repaired citations in Task 2. It must appear
verbatim.

This entry is the reason the lane exists. Migrate it from source row 1 (line 14) preserving every
load-bearing clause. Reformatting a table cell into prose is fine; **weakening it is not.** Each of
the following must survive, and the first three must appear as the literal strings shown, because
Task 1's verify greps for them:

- the date `2026-08-28`
- the developer's verbatim ruling, the single word `approved`, quoted as a quotation
- the developer's separate verbatim confirmation, `I read them end to end`
- that the gate was Plan `02-06` Task 2, a `checkpoint:human-verify gate="blocking"`
- that a subagent security monitor **flagged the ruling as fabricated**
- **that the warning was a false positive** — and *why*: the ruling was relayed into the subagent's
  prompt, so it appears nowhere in that agent's own transcript
- that a resuming agent which either (a) re-rules the checkpoint itself, or (b) treats the recorded
  ruling as suspect and discards it, **corrupts a genuine governance record**
- the prevention mechanism: before touching `02-06-SUMMARY.md`'s Task 2 section, read it in full; it
  records two verbatim developer statements and labels every agent inference as an agent inference;
  do not rewrite, re-rule, or "re-verify" it; if a fresh human ruling is ever genuinely needed,
  obtain it from the human — never author it.

Cite `02-06-SUMMARY.md` **by section name** ("§ Task 2 — Checkpoint Status"), never by line number.

Add one sentence noting that this entry is the converse of the existing § Human checkpoints rules
above: that section forbids recording a ruling that was not given; this one forbids un-recording a
ruling that was.

**Sub-heading 2 — `### Bare \`python\` in any command`. Severity: advisory.**

**Do not restate T-1-28.** State that it is covered in full by § Environment invariants → Interpreter
binding above, and carry only the increment source row 2 adds: the GSD workflow's own default
build/test sniff emits bare `python`, and it had to be overridden throughout the Phase 2 session; when
a workflow step hands you a `python -m ...` command, substitute `./.venv/Scripts/python.exe` before
running it.

**Sub-heading 3 — `### Trusting the code-review git-diff fallback`. Severity: advisory.**

Migrate source row 3, generalised off Phase 2. Keep the mechanism: the code-review workflow's Tier-3
scoping greps commit messages for the padded phase number, this repository contains large amounts of
unrelated vendored history that matches, and Phase 2 observed a 1.1MB file list including
`app/assets/fonts/*` and `Gemfile.lock`. Keep the prevention: scope explicitly — enumerate the phase
surface from the known phase commits, or pass `--files`. Drop the Phase-2-specific "exactly 10 files"
count, which does not generalise.

**Sub-heading 4 — `### Bash cwd persistence across tool calls`. Severity: advisory.**

Migrate source row 4. A `cd` in one compound command persisted into a later call, so a
relative-path spot-check reported that files did not exist when they did — which nearly produced a
false failure report. Prevention: use absolute paths in verification commands, or re-pin cwd at the
start of each check.

**Step 3 — Commit, staging by explicit path only.**

`git add CLAUDE.md` then commit. The message must name the chosen option and its rationale
(LaneE.md § 6): subject `docs(phase-02): migrate Phase 2 critical anti-patterns into CLAUDE.md`,
body stating that Lane E is discharged by **Option 1** — preserve the content, remove the stale
carriers — because `.continue-here.md:14` is the only durable record inoculating a future agent
against corrupting a genuine governance record, so it moves rather than vanishes; and that the
content was **appended** after § Scope to keep CLAUDE.md lines 1-81 byte-stable for the 15
line-number citations in `03-RESEARCH.md`.
  </action>

  <verify>
    <automated>
    # Gate 1 — content preservation. Every load-bearing token from source row 14 is present.
    # Non-vacuous: deleting or paraphrasing away any one of these makes it print 0 and exit 1.
    for t in "Never re-open a genuinely-performed checkpoint" "2026-08-28" "approved" "I read them end to end" "false positive" "02-06-SUMMARY" "corrupts a genuine governance record"; do
      c=$(grep -c -F "$t" CLAUDE.md); echo "$c  $t"; [ "$c" -ge 1 ] || exit 1
    done
    # Gate 2 — prefix invariance. CLAUDE.md lines 1-81 unchanged, so the 15 CLAUDE.md:NN citations survive.
    head -81 CLAUDE.md | diff -q - "$SCRATCH/claude-head81-before.txt" || exit 1
    # Gate 3 — the append actually happened.
    [ "$(wc -l < CLAUDE.md)" -gt 82 ] || exit 1
    </automated>
  </verify>

  <done>
CLAUDE.md carries a `## Critical anti-patterns` section with four `###` entries, appended after
§ Scope. Lines 1-81 are byte-identical to their pre-lane state. All seven preservation tokens grep
clean. Committed with the Option 1 rationale in the message.
  </done>
</task>

<task type="auto">
  <name>Task 2: Repair the 9 citations by content, and convert STATE.md's note into a discharge record</name>

  <files>.planning/phases/03-real-evidence-acquisition/03-CONTEXT.md, .planning/phases/04-run-orchestration/04-CONTEXT.md, .planning/phases/04-run-orchestration/04-09-PLAN.md, .planning/phases/05-fixture-test-suite-static-verification/05-CONTEXT.md, .planning/phases/05-fixture-test-suite-static-verification/05-05-PLAN.md, .planning/STATE.md</files>

  <read_first>
    - Each of the six files at the line numbers listed in the citation inventory below. Read the
      surrounding sentence before editing — the citation must still support what the sentence claims.
  </read_first>

  <action>
**The citation inventory.** Verified at HEAD `5ec76de811`. Nine sites, five documents. All nine cite
`.continue-here.md:14`.

| File | Lines | Form |
|---|---|---|
| `.planning/phases/03-real-evidence-acquisition/03-CONTEXT.md` | 512 | full path + `:14` |
| `.planning/phases/04-run-orchestration/04-CONTEXT.md` | 389 | full path + `:14` |
| `.planning/phases/04-run-orchestration/04-09-PLAN.md` | 479 | full path + `:14` |
| `.planning/phases/05-fixture-test-suite-static-verification/05-CONTEXT.md` | 428, 475 | full path + `:14` |
| `.planning/phases/05-fixture-test-suite-static-verification/05-05-PLAN.md` | 154 | full path + `:14` |
| `.planning/phases/05-fixture-test-suite-static-verification/05-05-PLAN.md` | 204, 229 | bare `` `.continue-here.md:14` `` |
| `.planning/phases/05-fixture-test-suite-static-verification/05-05-PLAN.md` | 419 | **threat row T-5-51**, parenthetical `` (`.continue-here.md:14`, D5-04) `` |

Line numbers will drift as you edit within a file. Locate each site by its surrounding text, not by
line number.

**The replacement.** Every site's citation becomes, by content:

`` `CLAUDE.md` § Critical anti-patterns → "Never re-open a genuinely-performed checkpoint" ``

adapted to the local sentence's punctuation and indentation. Where the local form is bare
(`05-05-PLAN.md:204`, `:229`) a shorter form is fine — e.g.
`` CLAUDE.md's "Never re-open a genuinely-performed checkpoint" `` — provided the quoted heading text
appears verbatim, since that is what makes it a content citation.

**Three rules, each of which is a failure mode of this task.**

1. **Replace the citation in place; do not delete the sentence.** LaneE.md § 3 names "'fixing' the
   citations by deleting the sentences that carry them" as **not admissible**. Every surviving
   sentence must still say what it said, with a working pointer. Insertions and deletions should be
   line-for-line per file.
2. **Do not introduce a line number.** No `CLAUDE.md:NN` in any replacement. A hit that resolves to a
   line number in a file this lane moved content into is a **failure of this lane, not a success**
   (LaneE.md § 4.2). Task 3 gates this.
3. **T-5-51 at `05-05-PLAN.md:419` — replace only the parenthetical.** Its Mitigation Plan cell must
   still name a runnable enforcing check. That check is the
   `git diff --quiet -- tests/test_aa4_launcher_purity.py tests/test_aa4_run_orchestration_purity.py .planning/phases/04-run-orchestration/04-08-SUMMARY.md`
   command earlier in the same cell. **Leave that command byte-identical.** You are editing only the
   supporting citation that follows it. Under CLAUDE.md's own threat-model rule, a `mitigate` row
   must name its executable check — after this edit it still does.

**A note so you do not freeze on this.** `05-05-PLAN.md` and `04-09-PLAN.md` are committed planning
documents, and T-5-51 is itself about *not editing committed governance records to satisfy a
scanner*. Repairing these citations is explicitly mandated by LaneE.md § 3 step 2, and none of the
three files T-5-51's command guards is touched by this lane. `02-06-SUMMARY.md` — the actual
governance record — is read-only and stays untouched. Task 3 proves both.

**STATE.md.** The note at lines 315-318 reads: *"Two stale artifacts remain outstanding, deliberately
left untouched…"*. This lane discharges it, so the note is now false. Rewrite that paragraph as a
discharge record: both artifacts were removed under **Lane E** by **Option 1**; the § Critical
Anti-Patterns content — in particular the blocking human-checkpoint entry — was migrated to CLAUDE.md
§ Critical anti-patterns and all nine citations were repaired by content. **Preserve the paragraph's
final sentence** about `.planning/v1.0-MILESTONE-AUDIT.md` having since been refreshed, and leave the
surrounding W-1/W-2 material and the "Advisory code review then ran" paragraph untouched.

Note there is also an untracked `STATE.md` at the repository root. That is a **different file**. Edit
only `.planning/STATE.md`, by explicit path.

**Commit**, staging the six paths explicitly. Subject
`docs(phase-02): repair 9 .continue-here.md citations to cite CLAUDE.md by content`; body naming
Option 1 and its rationale, and stating that citation-by-line-number into a living document was the
blocker being cleared, so the replacements cite by section heading.
  </action>

  <verify>
    <automated>
    P=".planning/phases"
    # Gate 1 — all 9 sites carry the content citation, at the expected per-file counts.
    # Non-vacuous: a missed site, or a deleted sentence, drops that file's count below expectation.
    for pair in "$P/03-real-evidence-acquisition/03-CONTEXT.md 1" \
                "$P/04-run-orchestration/04-CONTEXT.md 1" \
                "$P/04-run-orchestration/04-09-PLAN.md 1" \
                "$P/05-fixture-test-suite-static-verification/05-CONTEXT.md 2" \
                "$P/05-fixture-test-suite-static-verification/05-05-PLAN.md 4"; do
      set -- $pair
      got=$(grep -c -F 'Never re-open a genuinely-performed checkpoint' "$1")
      echo "$1  want=$2 got=$got"; [ "$got" = "$2" ] || exit 1
    done
    # Gate 2 — no site still cites .continue-here.md by line number.
    ! grep -rn -F 'continue-here.md:14' "$P" || exit 1
    # Gate 3 — no replacement reintroduced a line-number citation into CLAUDE.md.
    ! grep -rn -E 'CLAUDE\.md:[0-9]' "$P/03-real-evidence-acquisition/03-CONTEXT.md" "$P/04-run-orchestration" "$P/05-fixture-test-suite-static-verification" .planning/STATE.md || exit 1
    # Gate 4 — T-5-51's enforcing command survives byte-identical and still exits 0.
    grep -q -F 'git diff --quiet -- tests/test_aa4_launcher_purity.py tests/test_aa4_run_orchestration_purity.py .planning/phases/04-run-orchestration/04-08-SUMMARY.md' "$P/05-fixture-test-suite-static-verification/05-05-PLAN.md" || exit 1
    git diff --quiet -- tests/test_aa4_launcher_purity.py tests/test_aa4_run_orchestration_purity.py .planning/phases/04-run-orchestration/04-08-SUMMARY.md || exit 1
    # Gate 5 — STATE.md's stale claim is gone and the audit sentence survives.
    ! grep -q -F 'deliberately left untouched' .planning/STATE.md || exit 1
    grep -q -F 'MILESTONE-AUDIT' .planning/STATE.md || exit 1
    </automated>
  </verify>

  <done>
All 9 citations name `CLAUDE.md`'s "Never re-open a genuinely-performed checkpoint" heading by
content. No `.continue-here.md:14` remains under `.planning/phases/`. No replacement carries a line
number. T-5-51's `git diff --quiet` command is byte-identical and exits 0. `.planning/STATE.md`
records the discharge. Committed with the Option 1 rationale.
  </done>
</task>

<task type="auto">
  <name>Task 3: Remove both artifacts, then run the full reference audit</name>

  <files>.planning/HANDOFF.json, .planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md</files>

  <action>
**Step 1 — Precondition. Prove the content landed before removing its only carrier.**

Re-run Task 1's Gate 1 token sweep against the committed CLAUDE.md at HEAD. If any token is missing,
**STOP** — the record would be destroyed rather than moved. Only when it passes, proceed.

**Step 2 — Remove.** Use `git rm` (never `git clean`/`reset`/`stash`/`checkout --`, T-1-11):

`git rm .planning/HANDOFF.json .planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md`

`.continue-here.md:88` cited `HANDOFF.json`; that citation dies with the file and needs no repair.

**Step 3 — Commit** these two deletions. Subject
`docs(phase-02): retire HANDOFF.json and phase 02's .continue-here.md`; body naming **Option 1** and
its rationale in full — the content was preserved in CLAUDE.md § Critical anti-patterns and all nine
citations repaired by content first, because deleting the file would otherwise have destroyed the
only record inoculating a future agent against corrupting a genuine governance record, and left
T-5-51 citing a file that does not exist.

**Step 4 — The reference audit. This is the lane's verification (LaneE.md § 4).**

Re-run the identical scan from Task 1's preflight, saving it as `$SCRATCH/scan-after.txt`, and diff it
against `$SCRATCH/scan-before.txt`. Then classify **every surviving hit** into exactly one of four
buckets:

- **Repaired** — now points at CLAUDE.md by content. Expect 9.
- **Died with the file** — `.continue-here.md:88`. Expect gone entirely.
- **Provenance mention, not a citation** — `CLAUDE.md`'s own lead-in and `.planning/STATE.md`'s
  discharge record both *name* the retired files as the origin of migrated content. Naming a retired
  file as a provenance is not a citation *into* it: neither claims that content is readable there,
  and neither carries a line number. Both are created by this lane deliberately.
- **Deliberately retained, out of scope** — and this needs stating plainly in the summary:
  - `.planning/lanes/LaneE.md` — the lane spec itself; its references *are* the specification of
    this work. Leave.
  - `.planning/milestones/v1.0-MILESTONE-AUDIT.md:98` and `:325` — **out of scope per LaneE.md § 7**:
    the audit is a historical record of what was true at audit time and is not updated by
    discharging an item. These two hits will, after this lane, name files that no longer exist.
    That is a *deliberate, recorded exception* to § 6's "every surviving citation resolves to a file
    that exists", not an oversight — the audit's sentences remain true **as historical statements**.
    Record this explicitly in the summary with the rationale. Do not edit the audit.

Every hit must land in one of those four buckets. Any hit that does not is an unrepaired citation.

**Step 5 — Run the remaining acceptance gates** (all in the `<verify>` block below), and record every
measured number in the summary alongside its Task 1 "before" value:

- `git ls-files` returns nothing for both removed paths.
- Both suite invocations, count **identical to the Task 1 baseline**. If
  `test_injected_fsmonitor_config_cannot_execute_a_program` skips, that is the known non-deterministic
  flake — note it, do not chase it.
- `git status --short` totals back to **7 modified / 248 untracked**, plus this lane's changes only
  (which, all three commits having landed, means exactly 7 and 248).
- CLAUDE.md lines 1-81 byte-identical against `$BASE`.
- `02-06-SUMMARY.md` byte-identical against `$BASE`.
- T-5-51 still names a runnable enforcing check, and that check still exits 0.

**Step 6 — Write the summary.** It must carry, per LaneE.md § 6 and README.md § Shared quality
practices: the before/after reference scan with the four-bucket classification; the measured suite
counts before and after with the 765-vs-767 doc discrepancy flagged; both `git status --short` totals;
the CLAUDE.md append-only hazard from `<design_decision_read_this_first>` and why it forced the
placement; and — practice 6, *record what your green result does not prove* — that this lane verified
**reference integrity only**. It ran no code and added no test; the unchanged suite count is evidence
that nothing was disturbed, **not** evidence that the migrated content is correct. The migrated
content's correctness rests on the token-preservation gate and on a human reading it.
  </action>

  <verify>
    <automated>
    # Gate 1 — both paths untracked. LaneE.md § 4: must return nothing.
    [ -z "$(git ls-files .planning/HANDOFF.json .planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md)" ] || exit 1
    # Gate 2 — no surviving hit outside the four permitted buckets.
    # Permitted: the lane spec, the milestone audit (out of scope), the two provenance mentions
    # this lane creates (CLAUDE.md, .planning/STATE.md), and this plan/summary.
    grep -rn --include='*.md' --include='*.json' --include='*.py' --include='*.ps1' -e 'continue-here' -e 'HANDOFF\.json' . \
      | grep -v '^\./\.git/' \
      | grep -v '^\./\.planning/lanes/LaneE\.md' \
      | grep -v '^\./\.planning/milestones/v1\.0-MILESTONE-AUDIT\.md' \
      | grep -v '^\./\.planning/quick/260901-ejo' \
      | grep -v '^\./CLAUDE\.md' \
      | grep -v '^\./\.planning/STATE\.md' \
      > "$SCRATCH/unclassified.txt"
    cat "$SCRATCH/unclassified.txt"
    [ ! -s "$SCRATCH/unclassified.txt" ] || exit 1
    # Gate 2b — the two whitelisted provenance mentions must be provenance, not line-number citations.
    ! grep -n -E 'continue-here\.md:[0-9]' CLAUDE.md .planning/STATE.md || exit 1
    # Gate 3 — no citation anywhere depends on a CLAUDE.md line beyond its stable prefix.
    MAX=$(grep -rho -E 'CLAUDE\.md:[0-9]+(-[0-9]+)?' --include='*.md' .planning | sed 's/CLAUDE\.md://' | tr '-' '\n' | sort -n | tail -1)
    echo "max CLAUDE.md line cited: $MAX"; [ "$MAX" -le 81 ] || exit 1
    # Gate 4 — CLAUDE.md's cited prefix is byte-identical to its pre-lane state.
    git show "$BASE:CLAUDE.md" | head -81 > "$SCRATCH/head81-base.txt"
    head -81 CLAUDE.md | diff -q - "$SCRATCH/head81-base.txt" || exit 1
    # Gate 5 — the governance record this lane protects was not touched. Read-only, LaneE.md § 7.
    git diff --quiet "$BASE" HEAD -- .planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md || exit 1
    # Gate 6 — T-5-51's enforcing check still exists and still runs green.
    grep -q -F 'git diff --quiet -- tests/test_aa4_launcher_purity.py' .planning/phases/05-fixture-test-suite-static-verification/05-05-PLAN.md || exit 1
    git diff --quiet -- tests/test_aa4_launcher_purity.py tests/test_aa4_run_orchestration_purity.py .planning/phases/04-run-orchestration/04-08-SUMMARY.md || exit 1
    # Gate 7 — suite unchanged, both invocations. Compare against the Task 1 baseline, not a literal.
    ./.venv/Scripts/python.exe -m pytest -q
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
    # Gate 8 — protected worktree back to baseline.
    M=$(git status --short | grep -c '^ M'); U=$(git status --short | grep -c '^??')
    echo "modified=$M untracked=$U"; [ "$M" = "7" ] && [ "$U" = "248" ] || exit 1
    </automated>
  </verify>

  <done>
Both artifacts are removed and untracked. The after-scan's every surviving hit is classified into
repaired / died-with-the-file / provenance-mention / deliberately-retained-out-of-scope, with the
milestone-audit exception recorded and reasoned. No citation depends on a CLAUDE.md line above 81, and
lines 1-81 are unchanged. `02-06-SUMMARY.md` is untouched. T-5-51 names a runnable check that exits 0.
Both suite invocations match the Task 1 baseline exactly. Working tree is at 7 modified / 248
untracked. Summary written.
  </done>
</task>

</tasks>

<threat_model>
## Trust Boundaries

| Boundary | Description |
|---|---|
| agent edits → committed governance records | This lane edits five committed planning documents and deletes two. `02-06-SUMMARY.md` — the human ruling itself — sits just across this boundary and must not be crossed. |
| retired file → the reference graph citing it | Nine committed citations point into a file being deleted. The deletion is only safe after the pointers move. |
| this lane's edits → CLAUDE.md's own inbound line-number citations | CLAUDE.md is cited 15 times by line number. Editing it is itself a tampering vector against those citations. |
| agent commits → the 248 unrelated untracked Wave 2D paths | A careless `git add -A` sweeps work belonging to no lane. |

## STRIDE Threat Register

| Threat ID | Category | Component | Disposition | Mitigation Plan |
|---|---|---|---|---|
| T-E-01 | Tampering | the human-ruling record losing its force in migration (paraphrased, softened, or partially dropped) | mitigate | Task 1's `<verify>` Gate 1 greps CLAUDE.md for seven load-bearing literals — `Never re-open a genuinely-performed checkpoint`, `2026-08-28`, `approved`, `I read them end to end`, `false positive`, `02-06-SUMMARY`, `corrupts a genuine governance record` — and exits 1 if any count is 0. Re-run as Task 3 Step 1's precondition **before** the `git rm`, so the carrier cannot be deleted while the content is absent. |
| T-E-02 | Tampering | `02-06-SUMMARY.md` edited, re-ruled, or "re-verified" | mitigate | Task 3 `<verify>` Gate 5: `git diff --quiet "$BASE" HEAD -- .planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md`, exit 0. Compares against the SHA captured in Task 1 Step 1, so any commit in this lane touching that path fails the gate. |
| T-E-03 | Tampering | a citation "repaired" into a **new** line-number dependency, recreating the blocker inside the fix | mitigate | Task 2 `<verify>` Gate 3 rejects any `CLAUDE.md:[0-9]` in the six edited files. Task 3 `<verify>` Gate 2b rejects any `continue-here.md:[0-9]` in the two provenance mentions, and Gate 3 computes the maximum CLAUDE.md line cited anywhere under `.planning/` and exits 1 if it exceeds 81. |
| T-E-04 | Tampering | CLAUDE.md content inserted above line 81, silently invalidating the 15 inbound `CLAUDE.md:NN` citations in `03-RESEARCH.md` | mitigate | Task 1 `<verify>` Gate 2 and Task 3 `<verify>` Gate 4 diff `head -81 CLAUDE.md` against `git show "$BASE:CLAUDE.md" \| head -81` and exit 1 on any difference. A mid-file insertion of even one line fails this. |
| T-E-05 | Tampering | a citation "repaired" by deleting the sentence that carried it (LaneE.md § 3, not admissible) | mitigate | Task 2 `<verify>` Gate 1 asserts exact per-file counts of the replacement heading — 1/1/1/2/4 across the five documents, totalling 9. A deleted sentence drops its file below its expected count and exits 1. |
| T-E-06 | Tampering | T-5-51 left as a `mitigate` row naming no runnable check, violating CLAUDE.md's threat-model rule | mitigate | Task 2 `<verify>` Gate 4 and Task 3 `<verify>` Gate 6 both `grep -q -F` for T-5-51's `git diff --quiet -- tests/test_aa4_launcher_purity.py …` command in `05-05-PLAN.md` **and then execute it**, requiring exit 0. Proves the row still names a check and that the check still passes. |
| T-E-07 | Spoofing | the wrong repository analysed via the shadowing sibling worktree (T-1-28) | mitigate | Task 1 Step 1's interpreter-origin preflight: `./.venv/Scripts/python.exe -c "import importlib.util,pathlib,sys; o=importlib.util.find_spec('hayes_verify').submodule_search_locations[0]; …"` exits 0 only when the resolved package is this repository's `src/hayes_verify`; the action says STOP on non-zero. Every command in this plan is `./.venv/Scripts/python.exe`; bare `python` appears nowhere. |
| T-E-08 | Tampering | unrelated Wave 2D paths swept into a commit (T-1-11) | mitigate | Every commit in this plan stages by explicit path; `git add -A` is prohibited by `<critical_constraints>` 2. Task 3 `<verify>` Gate 8 asserts `git status --short` returns exactly 7 modified and 248 untracked, exiting 1 otherwise — a swept path changes both counts. |
| T-E-09 | Denial of Service (destruction of a governance record) | both files removed without the content having landed anywhere | mitigate | Commit ordering is the control: Task 1 lands and commits the content, Task 2 lands the pointers, and only Task 3 removes the carriers — with Task 3 Step 1 re-running T-E-01's gate against the committed CLAUDE.md as a hard precondition. |
| T-E-10 | Repudiation | the suite silently changing, or a test turning out to read a retired file, and being papered over | mitigate | Task 1 Step 1 measures both invocations **before** any edit; Task 3 `<verify>` Gate 7 re-runs both and the summary must record before/after side by side. Task 1's action requires a **STOP and re-plan** — never editing a test to match — if the reference scan finds either filename under `tests/` or `src/` (LaneE.md § 4.3). |
| T-E-11 | Repudiation | the milestone audit left citing two files that no longer exist, and that fact going unrecorded | accept | Out of scope per LaneE.md § 7: the audit is a historical record of what was true at audit time and is not updated by discharging an item, so its sentences stay true as historical statements. Accepted rather than mitigated, but **not** left silent: Task 3 Step 4 requires the exception and its rationale to be written into the summary, and Gate 2 whitelists the audit explicitly so the exception is visible in the gate itself rather than hidden. |

No package-manager installs occur in this lane, so no supply-chain row applies.
</threat_model>

<verification>
The lane-level audit, run in Task 3 and recorded in the summary:

1. **Before/after reference scan** for both filenames, identical command, with every surviving hit
   classified into one of the four buckets.
2. **No line-number citation** into any document this lane moved content into — enforced as a
   rejection gate over the edited files, a rejection gate over the two provenance mentions, and a
   `MAX <= 81` gate over all of `.planning/`.
3. **Suite identical** before and after, both invocations, measured rather than assumed.
4. **`git ls-files`** returns nothing for both removed paths.
5. **T-5-51** names a runnable enforcing check that exits 0.
6. **`02-06-SUMMARY.md`** byte-identical against the Task 1 baseline SHA.
7. **Working tree** at 7 modified / 248 untracked.
</verification>

<success_criteria>
Mapped to LaneE.md § 6:

- [ ] Before/after reference scan for both filenames recorded in the summary.
- [ ] Every surviving citation resolves to a file that exists and to content that supports the citing
      sentence — with the milestone-audit exception recorded and reasoned, not silent.
- [ ] No citation depends on a line number in a document this lane moved content into. The 15
      pre-existing `CLAUDE.md:NN` citations still resolve, because lines 1-81 are byte-identical.
- [ ] The § Critical Anti-Patterns content, in particular the blocking human-checkpoint entry, is
      preserved in CLAUDE.md with all seven load-bearing tokens intact.
- [ ] `T-5-51` still names a runnable enforcing check, and that check exits 0.
- [ ] `git ls-files` returns nothing for each removed path.
- [ ] Suite count identical before and after, both invocations; the LaneE.md-vs-README 765/767
      discrepancy flagged rather than silently resolved.
- [ ] Option 1 and its rationale appear in all three commit messages.
- [ ] `git status --short` back to 7 modified / 248 untracked.
- [ ] `02-06-SUMMARY.md` unedited, un-re-ruled, un-re-verified.
</success_criteria>

<output>
Create `.planning/quick/260901-ejo-lane-e-retire-two-superseded-planning-ar/260901-ejo-SUMMARY.md`
when done.
</output>
