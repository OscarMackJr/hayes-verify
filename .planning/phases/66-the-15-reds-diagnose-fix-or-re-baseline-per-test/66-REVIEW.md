---
phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test
reviewed: 2026-11-28T00:00:00Z
depth: standard
files_reviewed: 7
files_reviewed_list:
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_ems_v2_decision_reader_purity.py
  - tests/test_v62_closing_packet.py
  - tests/v62_closing_packet.py
  - tests/test_v66_ruled_reds.py
  - tests/suite_shards.json
  - .planning/v6.6-RULED-REDS.json
findings:
  critical: 1
  warning: 11
  info: 3
  total: 15
status: issues_found
---

# Phase 66: Code Review Report

**Reviewed:** 2026-11-28
**Depth:** standard
**Files Reviewed:** 7
**Status:** issues_found
**Diff base:** `1902c6b3f0afb89b4bbc872d00c638f04144cbf7..HEAD` (`81b1b99af7`)

## Summary

I reviewed the Phase 66 diff in the seven files, and read in full the new record checker
`tests/test_v66_ruled_reds.py` and the record it parses.

**What I ran:**
- `./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider` on `tests/test_v66_ruled_reds.py`, the
  F7a and F8a nodes, and the two test-side not-wired nodes of the purity file. Result: 18 passed. No
  other pytest was running.
- An in-memory probe script, kept outside the repository
  (`C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/80fbdb5a-1b5a-406b-b3e2-dc0c17dd12c2/scratchpad/probe66.py`).
  It imports the test module and feeds its checkers mutated copies of the record and source texts.
  Nothing on disk was changed.

**What holds:**
- The committed record passes every check.
- The shard manifest sums to 9440, which equals `unsharded_collected`.
- Shard 6's +14 matches the 14 nodes of the new file (5 tests plus 9 parametrised plants).
- All 303 manifest files exist, and no `tests/test_*.py` file is missing from the manifest.

**What does not hold:**
- The checker fails open in four places, each shown by the probe. One of them lets the standing rule
  R66-D13 pass when its ruling section is missing, which is exactly the class CLAUDE.md forbids.
- Several of its checks have no planted control proving they can fail.
- The F14a fix fixes `render_packet` to the previous packet commit, and gives a writer no way to
  override it.
- F7a and F8a now measure two different populations (HEAD versus the working tree).

All proposed fixes below edit test files. Some of those files are byte-pinned elsewhere (see
`64-WOUT-EDITS.json`), so every fix is for the developer to rule on. None was applied.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR66-01: R66-D13 standing-rule check passes with no ruling section when the record's label is null

**File:** `tests/test_v66_ruled_reds.py:230`
**Issue:** `sections.get("R66-D13", ("", None))[1] != rule["selected_label"]` uses `None` as the
default selection. Suppose the rulings record has no `## R66-D13` section (unruled, removed or
renamed) and the record's `selected_label` is `null`. Then the comparison is `None != None`, and no
problem is reported. `form_problems` never checks value types, so a `null` label is still canonical
and has the closed key set. The probe (P1) renamed the heading to `## X66-D13 --` and set the label
to `None`, and `ruling_problems` returned `[]`. The description check (line 232) still passes,
because it only looks in 66-03-PLAN.md, which offers the option whether or not it was ruled.

So the gate records a standing rule as ruled when no ruling exists. CLAUDE.md § Human checkpoints
forbids exactly this ("If a checkpoint has not been performed, the correct record is that it has not
been performed"). No plant in `_PLANTS` exercises the standing-rule branch, so the gap is invisible.
**Fix:**
```python
d13 = sections.get("R66-D13")
if d13 is None:
    problems.append("the rulings record has no section R66-D13")
elif not isinstance(rule["selected_label"], str) or d13[1] != rule["selected_label"]:
    problems.append("R66-D13's selected label is not its verbatim selection")
```
Also add two plants to `_PLANTS`: `d13_section_absent` (with a `null` label) and
`d13_label_differs`. Also check that the D13 section's subject is `tests/suite_shards.json durability`
(see IN66-01).

## Warnings

### WR66-01: Diagnosis cross-check passes when a 66-DIAGNOSIS.md field line is missing and the record holds `null`

**File:** `tests/test_v66_ruled_reds.py:276-283` (with `diagnosis_rows` at 245-253)
**Issue:** `diagnosis_rows` only adds a key when its line is present. `diagnosis_problems` then
compares with `found.get(key) != mine`. A missing `- Cluster:` or `- Location:` line gives `None`, and
a record value of `null` equals it. The probe (P2) deleted both lines from diagnosis row #1, set both
record fields to `None`, and got `[]`. The evidence check fails open on missing evidence.
**Fix:** Require every key to be present:
`if key not in found: problems.append(f"#{n}: 66-DIAGNOSIS.md #{n} has no {key} line"); continue`.
Also require every evidence field in `form_problems` to be a non-empty `str`.

### WR66-02: Malformed BASE65 prefix line in the diagnosis becomes `""` and matches an empty record prefix

**File:** `tests/test_v66_ruled_reds.py:254-256`
**Issue:** `fields["base65_prefix"] = parts[2] if len(parts) == 4 else ""`. A prefix line that does
not have four parts silently becomes `""`, and a record value of `""` then agrees with it. The probe
(P3) cut row #1's line to two parts, set the record prefix to `""`, and got `[]`.
**Fix:** Report a malformed line as a problem instead of substituting `""`. Also pin the prefix form
in `form_problems`: `re.fullmatch(r"[0-9a-f]{16}", value)`.

### WR66-03: `base65_eline_sha256_prefix` is checked only against agent-authored text, never against BASE65

**File:** `tests/test_v66_ruled_reds.py:261-283`; `.planning/v6.6-RULED-REDS.json` (every row's `base65_eline_sha256_prefix`)
**Issue:** The module docstring presents the prefix as "BASE65 E-line digest prefix as its
evidence". However:
- `65-WREG-BASELINE.txt` holds only outcome lines. It has no E lines (P5: 0 `^E ` lines).
- None of the 16-hex prefixes appears in any committed Phase 65 file.

The only check is record against `66-DIAGNOSIS.md`, and both were written in Phase 66. A wrong prefix
written consistently into both passes. The field therefore cannot fail against the record it names.
**Fix:** Either recompute the prefix from a committed, sha-pinned BASE65 E-line source, or rename the
field and the docstring to say it is the diagnosis's own claimed prefix (so nobody reads it as
verified against BASE65).

### WR66-04: Duplicate ruling sections: the last one silently wins

**File:** `tests/test_v66_ruled_reds.py:187-191`
**Issue:** `ruling_sections` overwrites `found[id]` for each repeated `## R66-Cnn --` chunk, so a
later amended or appended section replaces the earlier verbatim selection without warning. The probe
(P6) appended a second `## R66-C01` section and got `[]`. `diagnosis_rows` (line 257) has the same
last-wins behaviour for a repeated `## #n`. In a record of verbatim rulings, a duplicated id should
be refused, not resolved.
**Fix:** `if head.group(1) in found: raise/collect "ruling id {id} has two sections"`. Do the same in
`diagnosis_rows`. Also treat a `## R66-...` chunk with no `Selected (verbatim)` line as a problem,
rather than skipping it.

### WR66-05: Most checks have no planted control

**File:** `tests/test_v66_ruled_reds.py:405-415`
**Issue:** `test_the_record_check_is_load_bearing` plants only population, disposition and ruling-id
mutations. None of the following has a negative control, so any of them could be disarmed with the
suite staying green:
- the whole of `diagnosis_problems`: evidence mismatch, node not FAILED in BASE65, missing
  FIXDIGEST, and the BASE65 sha pin;
- the R66-D13 branch (CR66-01);
- the subject-differs branch (line 215) and the selected-label-differs branch (line 217);
- `expected_outcome` against disposition (line 172);
- fix_id-iff-FIXED (line 179);
- the order check (line 160);
- the numbering check (line 131);
- the `baseline`, source-path and `record_kind` pins (lines 119-125);
- the closed row and rule key sets.

This is the subset-verification hazard recorded in project memory.
**Fix:** Add one plant per branch above, each asserting the exact problem string, in the same
in-memory style.

### WR66-06: `ruled_red_nodes` hands consumers an expected-red set from an unvalidated record

**File:** `tests/test_v66_ruled_reds.py:305-308`
**Issue:** The docstring says consumers (the TARGETED66 compare and Phase 69's classifier) treat
REBASELINED nodes as expected-red. `ruled_red_nodes` parses the bytes and returns the set without
calling `all_problems`. The probe (P9) set row 1's `ruling_id` to `None`, and it still returned 10
expected-red nodes. Any consumer that imports this helper gets a fail-open expected-red allowlist,
and a red that has no ruling becomes "expected".
**Fix:**
```python
def ruled_red_nodes(raw: bytes) -> frozenset[str]:
    problems = all_problems(raw)
    if problems:
        raise ValueError(f"the ruled-reds record is not valid: {problems}")
    ...
```

### WR66-07: Row field types are unchecked (`n: true` passes as row 1)

**File:** `tests/test_v66_ruled_reds.py:127-132`
**Issue:** `[row["n"] for row in rows] != list(range(1, len(rows)+1))` is satisfied by `True`,
because `True == 1`. The probe (P4) found the canonical record with `"n": true` passes
`form_problems`. More generally, no row or rule value is type-checked, which makes CR66-01, WR66-01
and WR66-02 possible. A `node` of the wrong type crashes (`TypeError` in `set(...)`) instead of being
reported as a problem.
**Fix:** In `form_problems`, require `type(row["n"]) is int`, every string field to be a non-empty
`str`, and `fix_id` to be `str | None`. Report a mismatch as a problem.

### WR66-08: F14a fixes `render_packet`'s code section to the previous packet commit, with no override

**File:** `tests/v62_closing_packet.py:1736` (with `packet_commit` at 1811-1818 and `code_figure_lines` at 251-253)
**Issue:** `render_packet` now always computes the code figures at `packet_commit(root)`, the last
commit that touched the packet. The section comment at 1760-1763 says `render_packet` is the packet's
only writer. If the packet is ever re-rendered:
1. The rendering uses the old packet commit's TERMINAL and ENTRY sources, not the tree being
   committed.
2. Once the new packet is committed, `packet_commit()` moves to the new commit.
3. `test_the_committed_packet_is_the_render_of_the_committed_inputs` then fails if either source
   changed in between.

A first render raises `PacketNotCommittedError`. The carry texts can be passed in through `inputs`
(plan 55-05 builds them at HEAD before committing), but the code-section commit cannot. The change
also makes `render_packet`'s docstring false (IN66-02).

v6.2 is closed, so this is latent. But the fix replaced a parameterised dependency with a fixed one.
**Fix:** Pass the commit in as an input, for example
`render_code_section(inputs.get("code_commit") or packet_commit(root))`, set
`code_commit=packet_commit(root)` in `head_inputs`, and let a writer pass `"HEAD"`.

### WR66-09: F7a measures HEAD's tree; the pin and every sibling scope test read the working tree

**File:** `tests/test_demo1a_profile_boundaries.py:1138-1153, 1185`; `:1052-1058`
**Issue:** F7a intersects the three sets with HEAD's `src/hayes_verify` tree. Two consequences:

- **The pin can only be checked after committing.** The pin itself (`== 61`) is read from the
  working tree. A change that adds a module and bumps the pin in the same commit (the D45-09
  discipline in this docstring) is red until it is committed. A commit of the module that forgets
  the bump is green until it is committed.
- **F8a was not given the same treatment.** `test_the_outside_glob_routing_exemptions_are_the_measured_set`
  still runs `_fallback_bypasses` over the working-tree `_outside_glob_module_names()`. That
  population currently includes the untracked Wave 2D module `src/hayes_verify/evaluator_registry.py`,
  the module the docstring says the old pin of 60 counted. If any untracked Wave 2D module names a
  control-outcome literal, F8a turns red for the same environmental reason F7a was fixed for.

**Fix:** Pick one population for all three module-scope tests, and say which one in one place.
Either filter F8a's `outside` by the same tracked set (through a shared `_tracked_module_names()`
helper), or document that F7a is HEAD-scoped and F8a is working-tree-scoped, with the reason.

### WR66-10: F8a's exemption rationale for `ems_v2_decision_reader.py` has no enforcing check

**File:** `tests/test_demo1a_profile_boundaries.py:548-563`
**Issue:** The comment admits the module because "the module builds no control result from it", but
nothing executable backs that claim:
- **The exemption covers the whole module.** `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` is compared to the
  bypass set by equality, so once a module is exempt it can gain any number of outcome literals
  (`"PASS"`, `"FAIL"`, `CONTROL_OUTCOMES` references) and the gate never sees them.
- **It is currently a single literal.** The module's only control-outcome literal is
  `"NOT_APPLICABLE"` at `src/hayes_verify/ems_v2_decision_reader.py:93`. No test pins that.

This is the "mitigation asserted in prose" pattern CLAUDE.md names.
**Fix:** Add a pin, for example
`test_the_decision_reader_names_only_the_not_applicable_outcome`. It would collect the non-docstring
string constants of the module that are in `contracts.CONTROL_OUTCOMES`, assert they are exactly
`["NOT_APPLICABLE"]`, and assert the module names none of `_OUTCOME_COLLECTION_NAMES`. Give it an
in-memory plant.

### WR66-11: Admitting the boundaries file to READER_NAMERS_TESTS lets it import the reader unnoticed

**File:** `tests/test_ems_v2_decision_reader_purity.py:261-268`
**Issue:** The not-wired gate (`files_naming_the_reader`, line 116) matches bytes, so it cannot tell
these apart:
- naming the reader as data, which is all the boundaries file does: the exemption string at line 562
  and the comments at 548 and 1136;
- importing it.

Admitting `tests/test_demo1a_profile_boundaries.py`, a ~1200-line file, means a later
`from hayes_verify import ems_v2_decision_reader` added to it passes WGATE-01 silently. The other
five admitted files are the reader's own tests, so this is the first admission of a file that only
mentions the reader in passing.
**Fix:** Add an AST check for admitted files outside the reader's own test set: no `Import` or
`ImportFrom` naming `ems_v2_decision_reader`, and no `importlib` or `__import__` with it. Give it an
in-memory plant. Alternatively, build the exemption string in that file so it does not carry the
contiguous token, as `PROCESS_MODULE` does at purity line 198.

## Info

### IN66-01: R66-D13 subject and 66-03 offered labels are not checked

**File:** `tests/test_v66_ruled_reds.py:224-233`, `:195-201`
**Issue:**
- For rows, the subject is matched against the node. For R66-D13, the subject
  (`tests/suite_shards.json durability`) is never checked.
- No row's `selected_label` is checked to be one of the options 66-03 offered for that node.
- `label_agrees` uses `startswith("Re-baseline: environmental")`, so it also accepts
  `"Re-baseline: environmentalXYZ"`.

**Fix:** Pin the D13 subject. Check each label against the `Offered options (66-03)` line of its
diagnosis row. Anchor the cause word with `(?:$|[ ,])`.

### IN66-02: `render_packet` docstring is stale after F14a

**File:** `tests/v62_closing_packet.py:1727-1729`
**Issue:** The docstring still says it is "pure over `inputs` ... and the committed source blobs".
It now also depends on `git log` of the packet path, and raises `PacketNotCommittedError` when no
commit touches the packet.
**Fix:** Update the docstring, or resolve this as part of WR66-08.

### IN66-03: `render_packet(root=...)` mixes the `root` and `REPO_ROOT` repositories

**File:** `tests/v62_closing_packet.py:1736`, `:251-254`
**Issue:** `packet_commit(root)` resolves the commit in `root`, but `code_figure_lines` always reads
blobs from `REPO_ROOT`. Any call with a non-default `root` resolves a commit in one repository and
reads it from another. Today every caller uses the default.
**Fix:** Thread `root` through `render_code_section` and `code_figure_lines`.

---

_Reviewed: 2026-11-28_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
