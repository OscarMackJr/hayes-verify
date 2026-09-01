# Lane A — Vacuous byte gates

> ## ✅ EXECUTED AND MERGED — 2026-09-01
>
> Merged at `5ec76de811`. Primary tree: **767 passed, 0 failed**, identical under the network block.
> Worktree and `debt/lane-a` torn down. Sweep record: [`LaneA-TRIAGE.md`](./LaneA-TRIAGE.md).
>
> **Three findings closed, not two.** N1, N2, and a third the lane surfaced: the contract freeze pin
> hashed two unpinned schemas, so it passed only on a machine whose copies happened to be LF.
>
> **Two things this spec got wrong, corrected in place below.** (1) N2 was *not* a one-line fix —
> that claim was inherited from the audit and was true only of the primary working tree. (2) The
> `read_text` count was a grep line count; the AST-verified figure is lower. Both corrections are
> marked **⚠︎ CORRECTED** where they appear.
>
> Kept as a worked example: the failing-first evidence, the mutation tests, and the sweep method are
> the reusable parts.

**Audit ids:** N1, N2 (+ the WR-02 sweep the original remediation skipped)
**Source:** `.planning/milestones/v1.0-MILESTONE-AUDIT.md`, tech-debt items N1 and N2
**Owns:** `tests/test_aa4_run_orchestration.py`, `tests/test_aa4_suite_structural_map.py`,
`tests/fixtures/aa4_suite/aa4_suite_governance_map.json`, `.gitattributes`
**Must not touch:** `src/hayes_verify/aa4_run_orchestration.py` (Lane B),
`.planning/phases/06-*/06-SECURITY.md` (Lanes C/D)
**Prerequisite:** read `.planning/lanes/README.md` § Shared Rules first.

---

## 1. Spec

Two gates in the suite assert a property about **bytes** while reading their input through
`Path.read_text()`. `read_text` opens in text mode with `newline=None`, so Python applies
universal-newline translation *before* the assertion sees the data. Both gates therefore pass
regardless of the property they name.

This is the WR-02 defect. It was diagnosed and fixed once, in Phase 6, and the remediation was not
swept across its siblings.

### N2 — a CRLF guard that cannot fire

`tests/test_aa4_run_orchestration.py:636-643`

```python
def test_no_reserved_fixture_prefix_leaked_into_the_golden_record():
    text = GOLDEN_PATH.read_text(encoding="utf-8")   # <-- translates CRLF to LF
    assert "FIXTURE-NOT-A-GRANT-" not in text
    assert "\r" not in text                          # <-- can never be true-negative
    assert text.endswith("\n")
```

`GOLDEN_PATH` = `tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json`
(defined at `tests/test_aa4_run_orchestration.py:34-35`).

**⚠︎ CORRECTED — this was wrong, and the error was inherited from the audit.**

The original text read: *"Phase 4's golden is pure LF today, so nothing is currently wrong… Fix:
`read_bytes().decode("utf-8")`. Genuinely one line."*

It is not one line, and the golden is not pure LF. It is pure LF **in the primary working tree
only**. Measured on a fresh worktree, this artifact checks out at **67 CRLF / 0 bare LF** from a
blob of **0 CRLF / 67 LF** — so swapping the reader alone turns the test *red*, exactly as it does
for N1. N2 needs the same three-part fix: the `-text` pin, the byte rewrite, then the reader.

The lesson generalises past this row: **"pure LF today" is never a property of a repository, only of
one checkout of it.** Any claim of that shape should be re-measured in a clean worktree before being
written down.

### N1 — a byte-for-byte comparison that is not one

`tests/test_aa4_suite_structural_map.py:100-109`

```python
    produced = first_build
    golden = GOLDEN_PATH.read_text(encoding="utf-8")   # <-- translates CRLF to LF
    if produced != golden:
        raise AssertionError(_diverging_map_message(produced, golden))
```

`GOLDEN_PATH` = `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` (defined at
`tests/aa4_suite_structural_map.py:71`).

**N1 is not a one-line fix, and a team that treats it as one will land a red suite.** Measured
against the tree:

| Fact | Value | How to re-derive |
|---|---|---|
| On-disk bytes | **172 CRLF, 0 bare LF** — fully CRLF | byte-count the file |
| Committed blob | **0 CRLF, 172 LF** — pure LF | `git cat-file blob HEAD:tests/fixtures/aa4_suite/aa4_suite_governance_map.json` |
| `core.autocrlf` | `true` | `git config core.autocrlf` |
| `.gitattributes` coverage | **none for this path** | read `.gitattributes` — it covers only `schemas/aa4_d8_closure_record.json` |
| BOM | none (first bytes `7B 0D 0A`) | byte-inspect |
| `git status` on the path | clean | `git status --short <path>` |

The generator emits LF. The on-disk file is CRLF. The comparison passes *only* because `read_text`
hides the difference. Swapping to `read_bytes()` without also pinning the checkout turns this test
**red**.

**Fix — three parts, one commit:**

1. Add to `.gitattributes`, following the existing entry's deliberate one-path scoping:
   `tests/fixtures/aa4_suite/aa4_suite_governance_map.json -text`
2. Rewrite the on-disk bytes to LF. **Do this in Python** — read bytes, replace `b"\r\n"` with
   `b"\n"`, write bytes. `git checkout --` is forbidden by T-1-11 and must not be used to
   re-materialise the file.
3. Change line 106 to `golden = GOLDEN_PATH.read_bytes().decode("utf-8")`.

Because the committed blob was always LF, the artifact's **stored bytes are unchanged by this fix**
and `git status --short` on that path must remain clean afterwards. Say so in the commit message.

### The sweep — the part WR-02 skipped

**⚠︎ CORRECTED.** The original text said `read_text` appears "126 times across 33 test files". That
was a grep line count including comments and prose. The AST-verified figure is **110 actual call
sites across 32 files**, plus 15 comment mentions.

Most are legitimate parse sites (`json.loads(p.read_text(encoding="utf-8-sig"))`) where translation
is harmless. Triage all of them and convert only those where the surrounding assertion makes a claim
about **bytes, CRLF, line endings, trailing newlines, or byte-for-byte equality**. Record the triage
— every site, kept or converted, with a one-word reason. A sweep whose scope is not written down
cannot be audited, and this lane exists because the last one wasn't.

**Result (see [`LaneA-TRIAGE.md`](./LaneA-TRIAGE.md)):** 2 convert, 108 keep. The audit's N1/N2
identification was exactly right — no third `read_text` site makes a byte claim. The sweep's real
yield was a *second axis* the audit did not name: which artifacts are pinned in `.gitattributes`.
That axis is what made both fixes three-part, and what surfaced the freeze-pin finding.

One rule the triage established, worth carrying forward: **a gate asserting bytes must read bytes,
but a forbidden-pattern scanner should keep normalisation** — it makes the scanner stricter, since a
stray CR can break a line-anchored match and let a real offender through. "Convert every `read_text`"
would have been the wrong sweep.

## 2. Reference implementation — copy this, do not reinvent it

`tests/test_d8_closure_structural_map.py:128-157` is the already-shipped, already-reviewed form of
exactly this fix, including the explanatory comment that names the mechanism and the measured
pre-fix numbers. `.gitattributes` carries its rationale header, including *why* the entry is scoped
to one path rather than `* text=auto` (a repo-wide normalisation would rewrite line endings across
the protected worktree — T-1-11).

Match that shape. Your comment should name: the mechanism (`newline=None` translation), the measured
pre-fix state of *your* file, and the fact that stored bytes are unchanged.

## 3. Testing

**Every fix in this lane must be observed failing first.** Both properties hold today, so a green
run after the change proves nothing on its own.

| Fix | How to demonstrate red |
|---|---|
| N2 | Write a synthetic CRLF copy of the golden to a temp path, point the predicate at it, confirm the *pre-fix* form passes and the *post-fix* form fails |
| N1 | Apply part 3 (`read_bytes`) *before* parts 1–2 and run the test — it goes red against the CRLF working file. That red run is your evidence; then apply parts 1–2 and watch it go green |
| Sweep | For each converted site, the same treatment: a synthetic CRLF input that the pre-fix form accepts |

**Do not delete the demonstration after using it.** Add a permanent negative control per converted
gate: a test that drives the predicate with CRLF bytes and asserts it *rejects* them. Ship it in the
same commit as the gate (Shared Practice 5). Without it, the next team has the same problem you did —
a gate that is green in both directions.

**Regression commands:**

```
./.venv/Scripts/python.exe -m pytest -q
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
./.venv/Scripts/python.exe -m ruff check tests/test_aa4_run_orchestration.py tests/test_aa4_suite_structural_map.py
```

## 4. Design practices

- **`read_bytes().decode()` over `read_text()` in any assertion about bytes.** This is now a
  repository pattern, not a preference. Universal-newline translation silently defeated two
  "byte-for-byte" gates and one CRLF guard in v1.0.
- **Scope `.gitattributes` entries to exact paths.** A repo-wide `* text=auto` is forbidden here.
- **Never re-materialise a file with `git checkout --`.** Rewrite bytes in Python.
- **Keep the `-sig` where it is.** Parse sites using `utf-8-sig` are handling a possible BOM; the
  byte-comparison sites here have no BOM and use plain `utf-8`. Do not homogenise them.
- **Preserve the diagnosable failure message.** `_diverging_map_message` exists so a mismatch is
  readable; do not reduce it to a bare `assert produced == golden`.
- **Do not widen any other phase's gate** while you are in these files. Copy-and-scope.

## 5. Acceptance criteria

- [ ] `tests/test_aa4_run_orchestration.py:640` reads bytes; the `"\r"` assertion is demonstrably
      capable of failing, proven by a committed negative control.
- [ ] `tests/test_aa4_suite_structural_map.py:106` reads bytes; the test is green.
- [ ] `.gitattributes` carries a `-text` entry for
      `tests/fixtures/aa4_suite/aa4_suite_governance_map.json`, scoped to that one path.
- [ ] The on-disk fixture is LF (0 CRLF), and `git status --short` on that path is **clean** —
      proving stored bytes were not altered.
- [ ] A written triage of all 126 `read_text` sites exists, each marked converted or kept-with-reason.
- [ ] Every converted gate ships a negative control in the same commit.
- [ ] A failing-before-the-fix run is pasted into the lane summary for each finding.
- [ ] **⚠︎ CORRECTED — where the suite check runs.** Suite passes at **765 + (tests you added)**, 0
      failed, offline run identical — **in the primary tree, after merge**. This is *not* checkable
      in a lane worktree: measured there, the suite collects **719** with **5 pre-existing
      failures**, because 46 of the 765 read untracked or gitignored content that exists only in the
      primary tree. In the worktree the bar is your own before/after delta and *no new failure*.
      Lane A's record: `719 / 5 failed` → `721 / 4 failed` → merged → `767 / 0 failed`. See
      `lanecookbook.md` § 1a and § 7.
- [ ] Ruff clean on exactly the files touched. No repo-wide ruff was run.
- [ ] `git status --short` totals return to 7 modified tracked / 248 untracked plus this lane's
      intended changes only.

## 6. Out of scope

Phase 4's `W1` single-site schema validation, `W3`/`W4` tier-set interlock, `W6` lint surface, `W7`
hand-maintained set drift. Any change to `src/`. Any change to a governance record in `docs/`.
