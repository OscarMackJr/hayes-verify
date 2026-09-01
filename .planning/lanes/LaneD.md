# Lane D — Five `mitigate` rows that name no enforcing check

> ## ✅ EXECUTED — 2026-09-01
>
> **Option A. No ruling was sought and none was recorded.** The five rows closed by enforcement:
> `tests/test_d8_closure_interpreter_binding.py` (`df191bf889`), register updated (`1659dd11f7`).
> `accepted_risks` in `06-SECURITY.md` remains `[]`. Phase 6 goes from **7 open → 1 open**; only
> T-6-84, which is Lane C's, is left.
>
> **The demonstrated red, from step 2 of § 4** — the real gate function driven against a copy of the
> seven plans with one bare invocation appended to `06-02-PLAN.md`:
>
> ```
> AssertionError: bare `python` invocation(s) found:
>   06-02-PLAN.md:355: Run `python -m pytest -q` to verify.
> ```
>
> That arm ships permanently as
> `::test_the_real_gate_goes_red_on_a_plan_set_carrying_one_bare_invocation`, which repoints
> `PHASE_DIR` and **calls the real gate function** rather than re-implementing its predicate — the
> T-4-45 / T-6-52 shape the spec's § 7 warns about.
>
> **What the spec did not anticipate, and what it cost.**
>
> 1. **The word scan the spec describes would have false-positived nine times.** § 4 says "match
>    invocations, not the word", which is right, but the audit's own measurement is the reason it is
>    load-bearing: the plans contain nine non-prefixed `python` occurrences and **every one is
>    prose** — the threat rows describing the threat. The matcher therefore requires an argument
>    (a flag or a `.py` path) after the executable token. `::test_prose_naming_bare_python_is_not_read_as_an_invocation`
>    drives that narrowing against the real prose forms, so it cannot silently widen back.
> 2. **The gate's counts do not match C-1's grep counts, and should not.** The gate finds 89
>    invocations; `grep -c 'venv/Scripts/python'` finds 99 occurrences. The 10-occurrence gap is the
>    binding written as a *path* with no argument after it — inside T-6-09's own grep pattern, and in
>    prose naming the binding. Those are mentions, not commands. A reader comparing the two numbers
>    should find that stated rather than infer a defect.
> 3. **§ 5's T-6-10 correction cannot be made inside the file § "Owns" names.** Both defects — the
>    `accept in this plan` string and the false "before any artifact is committed" — are authored at
>    `06-01-PLAN.md:462`, a completed phase's plan. `06-SECURITY.md` was already *correct* about both
>    (that is what C-2 and C-3 are). Discharging § 5 and its acceptance criterion — "T-6-10's
>    disposition string **is** an admitted literal" — required editing the plan cell, which the
>    "Owns" line does not list. **I edited it**, kept C-2 and C-3 visible and annotated as corrected,
>    and left the row's status and finding untouched. A lane owner who disagrees should read that as
>    a spec conflict, not as a licence to edit plans generally.
> 4. **A seventh row was corrected, outside the six.** `T-6-52`'s status cell still read `OPEN`
>    although the frontmatter has counted it closed since the 2026-08-31 remediation. § 8 asks that
>    the frontmatter and the rows agree; they could not while that cell stood. It now reads `closed`
>    with a pointer to that remediation. No finding was weakened and the § Open Threats subsection
>    that raised it is retained unedited — but it is a row this lane did not own, and it is disclosed
>    here rather than folded in silently.
>
> 5. **An eighth row was corrected, in a later pass, and it is also outside the six.** `T-6-83`'s
>    mitigation cell said its five siblings "name nothing and **are OPEN**" — true when the audit
>    wrote it, false from the moment `df191bf889` landed, and carrying no correction marker, so a
>    reader hitting that row today read a false present-tense claim about rows this lane had closed.
>    It now reads as the audit-time state. **No finding was weakened and this row's own status is
>    unchanged.** Same disclosure as item 4: a row this lane did not own, corrected because leaving it
>    would have left the register contradicting itself, and stated here rather than folded in
>    silently. Made 2026-09-01 in a follow-up pass, not in the lane's own commit.
>
> **What the green result does not prove.** The gate reads the seven `06-*-PLAN.md` documents and
> nothing else — not this phase's SUMMARYs, not other phases' plans, not the `docs/` records, and
> **not any command a future operator actually types at a shell**. T-6-83's origin preflight remains
> the check on the *executing* interpreter. The two are complements; citing T-6-83 for these five
> rows would have resolved perfectly and enforced nothing, which is the trap § 2 warns about.
>
> **Measurements.** Suite **768 → 776 passed**, 0 failed, 0 skipped; **776 identical** under
> `-p tests.aa4_suite_netblock`. Ruff clean on the one file added. Worktree opened and closed at
> **7 modified tracked / 248 untracked**. Every command ran under `./.venv/Scripts/python.exe`;
> origin preflight confirmed `hayes_verify.__file__` in this repository before any of them.
>
> **Note on the baseline.** § 8 asks for "765 + (tests you added)". The tree had already moved: Lane
> A took it to 767 and Lane B to 768. Measured immediately before this lane, 768; after, 776. Lane C
> landed after this lane and took the tree to **778**, which is the count a reader will measure today.
>
> **One phantom failure was observed, and it is the cookbook's § 6 hazard, not a defect in the gate.**
> `::test_the_real_gate_goes_red_on_a_plan_set_carrying_one_bare_invocation` failed once in a full
> run taken while the concurrent Lane C session was running its own suite in this same tree. It is
> the `.pytest-temp` shared-basetemp collision `lanecookbook.md` § 6 already documents: the fixed,
> relative `--basetemp` means a second pytest process's numbered-directory cleanup deletes a live
> `tmp_path` out from under a running test. In this test's case the seven staged plan copies vanish,
> `_plan_files` raises "found 0" instead of the offender assertion, and the message check fails. The
> same run produced the hazard's cousin symptom on a test this lane did not write — a `(rm_rf)
> [WinError 145]` on `.pytest-temp`. It did not reproduce: three consecutive serial full runs, plus
> the offline run taken minutes after the failure, all report **778 passed, 0 failed**. Per the
> cookbook's triage table, the collided count is not recorded as the result.

**Audit ids:** T-6-20, T-6-32, T-6-44, T-6-58, T-6-70 (the T-4-66 class) + T-6-10 (register hygiene)
**Source:** `.planning/phases/06-d8-gate-closure/06-SECURITY.md`
**Owns:** the **six named rows only** in `.planning/phases/06-d8-gate-closure/06-SECURITY.md`; a new
gate file if Option A is chosen
**Shares:** the `open_threats:` frontmatter list at `06-SECURITY.md:20` — see § 6
**Human ruling required:** **yes, if Option B is chosen.** Read § 3 before starting.
**Prerequisite:** read `.planning/lanes/README.md` § Shared Rules first.

---

## 1. Spec

`CLAUDE.md` states the rule this lane enforces:

> A row with `mitigate` as its disposition and no named enforcing check is not a mitigation. It is a
> description of an intention, and it must not be written.

Five Phase 6 rows violate it. Each reads, in substance, *"every command invokes
`./.venv/Scripts/python.exe`"* — with **no test, no schema constraint, and no runnable command**.

Representative row, `06-SECURITY.md:166`:

> **T-6-20** | **Spoofing** | bare `python` resolving from the shadowing worktree | **OPEN — the row
> names no test, no schema constraint and no runnable command.** The property holds (measured: 0
> bare-`python` invocations in `06-02-PLAN.md`, 15 `./.venv/Scripts/python` references)

The property is true. Nothing enforces it. The threat is real and was measured, not hypothesised:
bare `python` resolves `hayes_verify` from the sibling worktree at
`C:\temp\standars\hayes-aa4-runtime-promotion\src`, so a gate run that way silently measures the
**wrong repository** (T-1-28).

The register itself already knows the answer. `T-6-83` — same family, same plan set — is **closed**,
because it names a runnable command. The audit's own note: *"The plan author demonstrably knew how to
name this check."*

## 2. Two admissible outcomes

Under `CLAUDE.md` a `mitigate` row must name an executable check **or** carry `accept` with a
rationale. Both are available here; they are not equally good.

### Option A — write the gate (recommended, no ruling required)

Add a test that reads the seven `06-*-PLAN.md` files and asserts **zero bare-`python` invocations**.
This makes all five rows genuinely `mitigate`, closes them by enforcement rather than by judgement,
and needs no human decision — an agent may write a test; it may not author a ruling.

Design constraints:

- The gate must **fail** on a plan containing `python -m pytest` without the `./.venv/Scripts/`
  prefix. Prove it (see § 4).
- It must not false-positive on the string `python` inside prose (`./.venv/Scripts/python.exe`
  contains it; so does "the Python interpreter"). Match invocations, not the word.
- Failing must be **loud on a missing input**: if a `06-*-PLAN.md` disappears, the gate fails rather
  than scanning an empty set. A gate over zero files passes vacuously — the exact defect class this
  milestone kept producing.
- Do not reuse `T-6-83`'s command as the citation for these five. It checks
  `hayes_verify.__file__` at runtime; it does **not** scan the plans, so citing it for these rows
  would resolve perfectly and still enforce nothing — the trap Phase 4's audit fell into.

### Option B — re-dispose to `accept` (requires a human ruling)

The identical question was already settled once on Phase 4: T-4-66 was re-disposed from `mitigate`
to `accept` **by the developer** on 2026-08-31 and recorded as **AR-01**. The precedent and its
record shape are at `.planning/phases/04-run-orchestration/04-SECURITY.md:17-26`:

```yaml
accepted_risks:
  - id: AR-01
    threat: T-4-66
    category: Repudiation
    accepted_by: developer
    accepted: 2026-08-31
    summary: "<what is accepted, why it is bounded, and what would trigger revisiting>"
```

## 3. The checkpoint — read this before you start

**Choosing `accept` is a human judgement and this lane may not make it.** An agent or contractor
working this lane may **prepare** an acceptance record — the row edits, the `accepted_risks` block
with `accepted_by`/`accepted` left unfilled, and a written rationale — and present it. It may not
sign it, may not fill in the grantee, and may not record a ruling that was not given.

If the ruling is not obtained, the correct record is that it has not been performed. Do not infer
approval from the AR-01 precedent: that ruling covered T-4-66 and nothing else. A partial ruling
closes only the part ruled on.

This is why Option A is recommended: it needs nobody's signature.

## 4. Testing

**Option A must be observed failing before it is believed.** All seven plans are clean today, so:

1. Write the gate.
2. Point it at a synthetic plan file containing `python -m pytest -q`. It must **fail**, and the
   message must name the file and the offending line.
3. Point it at a synthetic plan containing only `./.venv/Scripts/python.exe -m pytest -q`. It must
   **pass** — the negative arm, without which the predicate could call everything an offender and the
   real assertion would be unfalsifiable.
4. Point it at an empty input set. It must **fail**, not pass vacuously.
5. Ship (2), (3) and (4) as permanent controls in the same commit as the gate.

Paste the red run from step 2 into the lane summary. "A test that would fail" is not evidence; one
demonstrated red is.

**Option B has no test** — that is the point of an acceptance, and it is why the rationale must state
what is being given up and what would trigger revisiting it.

**Regression commands:**

```
./.venv/Scripts/python.exe -m pytest -q
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
./.venv/Scripts/python.exe -m ruff check <only the files you added or edited>
```

Note the irony and honour it: run these with the `./.venv/Scripts/` prefix. A lane about bare
`python` that is verified with bare `python` has measured the wrong repository.

## 5. T-6-10 — register hygiene (independent, doc-only)

Two defects in a row that is otherwise correctly **closed** (`06-SECURITY.md:151`, caveats C-2/C-3):

1. **Non-standard disposition string.** It reads `accept in this plan`, which is neither admitted
   literal. The vocabulary is `mitigate` / `accept`. Correct it to `accept`; put the scoping
   ("in this plan") in the rationale where it belongs.
2. **A false rationale.** It claims the risk was closed *"before any artifact is committed"*. False
   by ancestry: the artifact `schemas/aa4_d8_closure_record.json` was committed at `a316230f3d`, and
   its guard landed at `b169a27ca8` — **two commits later**. Rewrite the sentence to state what
   actually happened: the guard passes on an already-committed artifact.

Do not restate the guard's three controls as closed-by-prose; they exist and pass
(`test_the_committed_record_carries_no_volatile_measurement` `:590`,
`test_the_volatility_exemption_is_load_bearing` `:600`,
`test_a_volatile_value_outside_the_exemption_is_caught` `:620`). The row's *status* is right; only
its disposition string and one sentence are wrong. **Correcting a record's prose is not the same as
weakening its finding** — keep the caveat visible.

## 6. Coordination with Lane C

Lane C edits the `T-6-84` row in **this same file** and also touches `open_threats:` at line 20. Edit
only your six rows plus your entries in that list. Whichever lane commits second re-reads the file
and reapplies its own change — never resolve by overwriting the other lane's rows.

## 7. Design practices

- **Never write a `mitigate` row without naming its enforcing check.** This lane exists because five
  were written.
- **A citation that resolves is not a mitigation that enforces.** Phase 4 marked all 74 rows
  `present` by checking cited names existed; two of the four real defects found later came from rows
  whose citations resolved perfectly.
- **A gate over an empty set passes and proves nothing.** Assert the input is non-empty.
- **An `accept` is a success, not a shortfall** — nine rows ended as honest `accept` across v1.0. An
  honest `accept` beats a dishonest `mitigate` every time.
- **Re-derive registers at close, not from plan time.** Rows written before their checks exist are
  predictions.
- **Record what the outcome does not prove.** If Option A ships, say plainly that it gates the *plan
  documents* and not every command a future operator might type.

## 8. Acceptance criteria

**If Option A:** — **this is the option taken.**

- [x] A gate exists that reads all seven `06-*-PLAN.md` files and asserts zero bare-`python`
      invocations. — `tests/test_d8_closure_interpreter_binding.py` (`df191bf889`).
- [x] It has been **observed failing** on a synthetic offending plan; the output is in the summary.
      — the red is pasted in the banner above; the arm is
      `::test_the_real_gate_goes_red_on_a_plan_set_carrying_one_bare_invocation`.
- [x] Negative arm and empty-input arm both ship as permanent controls in the same commit.
      — `::test_a_bound_invocation_is_not_reported`, `::test_the_gate_fails_on_an_empty_plan_set`,
      plus `::test_every_plan_contributes_at_least_one_bound_invocation` and
      `::test_prose_naming_bare_python_is_not_read_as_an_invocation`.
- [x] All five rows (`T-6-20/32/44/58/70`) cite the new gate **by name**, stay `mitigate`, and move
      to `closed`.
- [x] Each row states the residual: what the gate covers and what it does not. — T-6-20 states it in
      full; the other four cite it as "Residual as T-6-20".

**If Option B:** — **not taken.** Option A shipped, so no acceptance was created, `accepted_risks`
remains `[]`, and no ruling was sought or recorded. These boxes are correctly unticked.

- [ ] All five rows are re-disposed to `accept` with a written rationale each.
- [ ] An `accepted_risks` block follows AR-01's shape, with `accepted_by` and `accepted` carrying a
      **real ruling that was actually given**.
- [ ] If no ruling was obtained, the record says the ruling has not been performed — and nothing in
      the tree claims otherwise.

**Both options:**

- [x] `T-6-10`'s disposition string is an admitted literal (`accept`), and the false
      "before any artifact is committed" sentence is corrected to match the ancestry
      (`a316230f3d` precedes `b169a27ca8`). — `06-01-PLAN.md:462`; C-2 and C-3 retained.
- [x] `open_threats:` and `threats_open:` in the frontmatter agree with the row states below them.
- [x] Suite passes at **765 + (tests you added)**, 0 failed; offline run gives the identical count.
      — measured 768 → 776 at lane close; see § Note on the baseline.
- [x] Every verification command used the `./.venv/Scripts/python.exe` binding.
- [x] `git status --short` totals return to 7 modified tracked / 248 untracked plus this lane's
      intended changes only.

**Ticked 2026-09-01, after the fact**, by re-verifying each box against the tree rather than from the
banner's own account. Re-measured at that point: gate file 8 tests green, five rows `closed` citing
the gate by name, frontmatter `threats_closed: 79` + `threats_accepted: 6` = 85, suite **778 passed,
0 failed** (768 → 776 was Lane D's own close; Lane C's `565415233d` added the two since), worktree
7 modified / 248 untracked. One stale cell was found and fixed in the same pass — `T-6-83`'s
mitigation cell still said the five siblings "are OPEN" in the present tense; it now reads as the
audit-time state, with the observation retained.

## 9. Out of scope

`T-6-84` (Lane C). Any other phase's register. `WR-03`/`WR-04`'s prose in
`docs/aa4-d8-corrected-readiness-declaration.md` — those are false statements in **shipped governance
records**, cannot be made true by strengthening a gate, and are awaiting human disposition. Do not
edit them here.
