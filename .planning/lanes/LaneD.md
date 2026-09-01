# Lane D — Five `mitigate` rows that name no enforcing check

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

**If Option A:**

- [ ] A gate exists that reads all seven `06-*-PLAN.md` files and asserts zero bare-`python`
      invocations.
- [ ] It has been **observed failing** on a synthetic offending plan; the output is in the summary.
- [ ] Negative arm and empty-input arm both ship as permanent controls in the same commit.
- [ ] All five rows (`T-6-20/32/44/58/70`) cite the new gate **by name**, stay `mitigate`, and move
      to `closed`.
- [ ] Each row states the residual: what the gate covers and what it does not.

**If Option B:**

- [ ] All five rows are re-disposed to `accept` with a written rationale each.
- [ ] An `accepted_risks` block follows AR-01's shape, with `accepted_by` and `accepted` carrying a
      **real ruling that was actually given**.
- [ ] If no ruling was obtained, the record says the ruling has not been performed — and nothing in
      the tree claims otherwise.

**Both options:**

- [ ] `T-6-10`'s disposition string is an admitted literal (`accept`), and the false
      "before any artifact is committed" sentence is corrected to match the ancestry
      (`a316230f3d` precedes `b169a27ca8`).
- [ ] `open_threats:` and `threats_open:` in the frontmatter agree with the row states below them.
- [ ] Suite passes at **765 + (tests you added)**, 0 failed; offline run gives the identical count.
- [ ] Every verification command used the `./.venv/Scripts/python.exe` binding.
- [ ] `git status --short` totals return to 7 modified tracked / 248 untracked plus this lane's
      intended changes only.

## 9. Out of scope

`T-6-84` (Lane C). Any other phase's register. `WR-03`/`WR-04`'s prose in
`docs/aa4-d8-corrected-readiness-declaration.md` — those are false statements in **shipped governance
records**, cannot be made true by strengthening a gate, and are awaiting human disposition. Do not
edit them here.
