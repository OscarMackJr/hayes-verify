---
phase: 91-human-journey-checkpoint-end-suite
reviewed: 2026-12-19T04:02:05Z
depth: deep
files_reviewed: 1
files_reviewed_list:
  - .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt
scope: "git diff e1689213c8 c8816794d7 -- 91-PREREG-CHECK.py.txt (plan 91-09, R91-E04)"
findings:
  critical: 0
  warning: 2
  info: 5
  total: 7
status: issues_found
---

# Phase 91: Code Review Report, CHECK91 R2 (R91-E04 diff)

**Reviewed:** 2026-12-18
**Depth:** deep (one diff, with the code it calls: `red_case`, `ruled`/`by_node`, `parse_run_rulings`, `derived_problems`, the tally and COUNTS)
**Files Reviewed:** 1
**Status:** issues_found

## Summary

The diff changes one line in the `reason_changed` branch of `classify83` (:845). It now calls
`red_case(...)` where it used to call `finds.append(...)`. It also adds six self-test cases
(:1729-1760) and a header note (:8-10). `--self-test` with `./.venv/Scripts/python.exe -B` gives
`SELF-TEST 163/163`.

**What the change does, as ruled.** `red_case` reads `ruled`. That map holds only rulings that name
a node, and only nodes named by exactly one ruling (:800). So these keep `P91.reason_changed`:

- a node ruled twice (any mix of Accept and Fix),
- a scope-only ruling with no `**Node:**` line,
- a ruling of kind "Other",
- a ruling on another node.

A Fix ruling gives `P91.ruled_fix_still_red`. A scratch probe confirmed each of these against the
old bytes (e1689213c8) and the new bytes (c8816794d7). The probe was in the scratchpad and touched
no repository file. `rprobs` and the twice-named problem still give `P91.ruling_malformed` as
before. The change adds no new tally key, and no COUNTS check reads the per-key totals. No
Critical issue was found.

**What it makes worse.** Two places where an Accept now clears more than the ruled question
covered:

- WR-01: the pass-2 binding.
- WR-02: an Accept is not tied to the reason it was asked about.

## Warnings

### CR91R-WR-01: the pass-2 `reason` pin is now unreachable, because the binding Accept itself clears a reason change

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:845` (with `:537-555` and `:832-834`)

**Issue:** `derived_problems` (:537-555) requires that every pass-2 red of a `_PASS2` record:

- is bound to exactly one Accept ruling in `RUN_RULINGS`,
- has the same node (`hits[0]["node"] == e.get("node")`),
- has a well-formed `reason` (`reason_ok`).

That binding ruling is therefore always in `ruled[node]` with kind Accept, unless the node is also
named by a second ruling, which is a separate malformed finding. After this diff,
`reason_problem` on a pass-2 red can never produce a finding. The changed reason is sent to
`red_case`, which finds the red's own binding Accept and prints `CLASS83 RULED`. The `reason`
field that `reason_ok` requires for pass-2 reds is still checked for form, but its content is no
longer enforced.

A scratch probe shows this. The setup was a `_PASS2` record whose `expected_red[1]` has
`scope: pass-2`, `id`/`source` bound to the Accept `R91-E09` on its node, and a first E line
changed to `ImportError: cannot import name 'x'`:

- old code: `P91.reason_changed`
- new code: no finding (RULED)

The R91-E04 question asked about pass-1 registered reds whose reason changed after the developer
had seen that change. It did not ask about the pass-2 binding, so this goes past what the
question named. No self-test case covers pass 2 (all six new cases use the pass-1 `synthetic_rec`).

**Fix:** keep the reason pin for an entry whose clearing ruling is its own registration ruling,
and add a pass-2 case:
```python
            else:
                r = ruled.get(n)
                if e.get("scope") == "pass-2" and r is not None and r["id"] == e.get("id"):
                    # the binding Accept registered this red with this reason; it does not
                    # accept a different reason (R91-E04 named pass-1 reds only)
                    finds.append((f"{n} {e['id']} {o}, {why}", "P91.reason_changed"))
                else:
                    red_case(n, o, f"{n} {e['id']} {o}, {why}", "P91.reason_changed")
```
Self-test: a `_PASS2` record whose pass-2 red is bound to Accept `R91-E09` on its node and has a
changed E line expects `["P91.reason_changed"]`. Seen RED against c8816794d7. If the developer
does want pass-2 reds cleared this way, record that as a ruling and disclose that the pass-2
`reason` is form-only.

### CR91R-WR-02: an Accept clears any later reason on that node, not just the reason it was asked about, including across re-runs and pass 2

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:845` (with `:821-829`)

**Issue:** each R91-E01/E02 question quoted one specific reason change. The quoted line was
`class 'AssertionError' sha256 41f4c64b0db4 vs registered ... d301f692e2fa`, with the cause "only
the count of stale fields changed". But `red_case` matches on the node alone. The matching ruling
stays in the same `RUN_RULINGS` file (`91-RUN-RULINGS.md`, :222) for every later classification
in the phase:

- the D86-06 touched-shard re-run,
- the D86-05 all-six pass 2 (a `_PASS2` record still classifies `pass-1` entries, :832),
- the 91-07 reclassification.

So R66-C02/C03 now classify RULED whatever their first E line is. That includes an unrelated
failure (an import error, a different assertion, or a collection-time `ERROR`, since `o` may be
`ERROR`), and the developer never sees it.

A probe of a pass-1 entry with Accept `R91-E01` and E line
`ModuleNotFoundError: No module named 'hayes_verify'` gave:

- old code: `P91.reason_changed`
- new code: no finding

This matches `red_case`'s existing treatment of unregistered reds, and the ruling's wording ("an
Accept run ruling naming the node clears it") allows it. That is why this is a Warning, not a
Blocker. Still, the change turns a registered red's content check into a node-only check, and the
91-09 disclosures do not say so.

**Fix:** pick one of these.
- (a) Bind the Accept to the observed reason. The ruling body already carries the sha12 in the
  quoted FINDING line. Have `parse_run_rulings` keep the body, and clear a `reason_changed` red
  only when the current `why` text, sha12 included, appears in that ruling's
  `**Question as asked:**`:
  ```python
  def red_case(n, o, text, sid, must_quote=None):
      r = ruled.get(n)
      if r is not None and r["kind"] == "Accept" and (must_quote is None or must_quote in r.get("body", "")):
          line("RULED", n, o, r["id"])
      ...
  ```
- (b) At minimum, disclose in the 91-09 SUMMARY and the 91-06/91-07 run record that after
  R91-E04 a registered red with an Accept is cleared whatever its reason, in every later pass of
  the phase.

## Info

### CR91R-IN-01: case 6 is named "tallied" but checks neither the tally nor the absence of a finding

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:1749-1760`
**Issue:** case 6 discards `finds` and the returned `st["tally"]`, and checks only that exactly one
`CLASS83 RULED <red[1]> FAILED ## R91-E91` line exists. It also rebuilds `judge`'s record and
base set by hand (`rec6`, `base6`), so those can drift from `judge`. Case 1 covers "no finding",
so the six cases together do discriminate. Each of cases 1, 2, 3 and 6 fails on the old code;
cases 4 and 5 pass on both and are regression guards, which matches the header's "four seen RED
first".
**Fix:** also assert `st["tally"]["RULED"] == 1`, `st["tally"]["PRE"] == 1` (red[0]) and
`finds == []`, taking `st` from the `classify83` return.

### CR91R-IN-02: COUNTS meaning changes: a registered red can now count as RULED instead of failing

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:818, :1049`
**Issue:** before this diff, `RULED` counted only unregistered reds and expected-pass reds. Now
registered reds whose reason changed are counted there too. So `PRE + RULED` no longer splits as
"registered" plus "unregistered". No code compares the tallies, so nothing breaks. But prose that
compares COUNTS with the 86 baseline (`91-RESEARCH.md:526`, `COUNTS PRE 11 ... RULED 2`) will read
differently.
**Fix:** state in the 91-06/91-07 record that RULED now includes R66-C02/C03.

### CR91R-IN-03: the Fix finding text drops the registered id and the reason detail

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:826`
**Issue:** when a Fix ruling is present, `red_case` ignores `text` and prints only
`{n} {o}, ruled Fix (id) and still red`. The `e['id']` (R66-Cxx) and the `why` (sha
before/after) are lost from the finding line.
**Fix:** `finds.append((f"{text}; ruled Fix ({r['id']}) and still red", "P91.ruled_fix_still_red"))`.
This is cosmetic, and it changes the inherited unregistered-red text too.

### CR91R-IN-04 (pre-existing, outside the diff): any selection that starts with "Accept" is parsed as Accept

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:384-385`
**Issue:** `kind = "Accept" if sel.startswith("Accept")`. A probe with the selection
`"Acceptance withheld; Fix it"` gave RULED=1 with no finding. The diff extends this parser's
reach to registered reds. In practice the risk is low, because selections are the verbatim option
labels.
**Fix:** `kind = "Accept" if re.fullmatch(r"Accept(?: \(Recommended\))?", sel) else ...`, and the
same for Fix.

### CR91R-IN-05 (pre-existing, outside the diff): a Fix ruling on a registered red whose reason is unchanged is silently PRE

**File:** `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt:843-844`
**Issue:** the `why is None` path prints `PRE` without reading `ruled`. A developer Fix on such a
node is ignored, which is asymmetric with the new `reason_changed` handling.
**Fix:** consult `ruled` on the PRE path too, and send a Fix to `P91.ruled_fix_still_red`.

---

_Reviewed: 2026-12-18_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
