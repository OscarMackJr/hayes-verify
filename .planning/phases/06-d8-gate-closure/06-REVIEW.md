---
phase: 06-d8-gate-closure
reviewed: 2026-08-31T20:21:12Z
depth: standard
files_reviewed: 9
files_reviewed_list:
  - docs/aa4-d8-corrected-readiness-declaration.md
  - docs/aa4-d8-implementation-review.md
  - schemas/aa4_d8_closure_record.json
  - schemas/aa4_d8_closure_record.schema.json
  - tests/d8_closure_structural_map.py
  - tests/test_d8_closure_checkpoint_d4_15.py
  - tests/test_d8_closure_checkpoint_d5_13.py
  - tests/test_d8_closure_records.py
  - tests/test_d8_closure_structural_map.py
findings:
  critical: 4
  warning: 8
  info: 4
  total: 16
status: issues_found
---

# Phase 6: Code Review Report

**Reviewed:** 2026-08-31T20:21:12Z
**Depth:** standard
**Files Reviewed:** 9
**Status:** issues_found

## Summary

Phase 6 ships two prose governance records, one committed JSON artifact with its schema, and five
`tests/` files whose entire job is to keep the records honest. All 38 tests in the four Phase 6 test
files pass (`38 passed in 0.46s`), and `ruff check` is clean on all five files. Every defect below
is live under that green suite.

The phase's founding constraint is `CLAUDE.md`'s rule that a mitigation must name the executable
check that enforces it. The defects here are the rule's own failure mode one layer down: the checks
were written, they are named accurately, and several of them do not enforce what their name, their
docstring, and the shipped prose say they enforce.

**Ten findings are proven by driving the predicate directly against the live tree, not inferred.**
The four most serious:

- **Both checkpoint classifiers report `PARTIAL` on the real `06-07-SUMMARY.md`**, where both
  rulings were declined outright. `_ruling_section` slices from its heading to *end of file*, so
  each classifier's "section" swallows the sibling's section and the whole `## Verification
  Evidence` body. Measured.
- **The same defect will classify an entirely unruled D4-15 as `RULED`** off a response given only
  to D5-13. Measured. This is the T-1-07 fabrication shape — an absent ruling read as a present
  one — reproduced against the gate written to prevent it.
- **The transcription-drift gate cannot detect a per-gap disposition contradiction.** Inverting
  `get_only_evidence` from `closed` to `explicitly still open` in the readiness prose, and deleting
  all four `**Disposition:**` lines outright, both report `_untranscribed(...) == []`. Measured.
- **GATE-04's counter cross-check — the one externally-anchored oracle in the entire phase — can
  return the pinned zeros against a note that states non-zero counters.** Measured.

Two structural facts a reader of these records should know, established during this review:

**On circularity (E).** Of the six artifact sections, only `authorization_ledger.derived` and
`authorization_ledger.pinned_counters` are checked against anything outside the generator.
`module_scope` and `prior_checkpoint_states` are derived from the tree and pinned only by the golden
comparison. `gap_dispositions` and `scope_confirmation` are Python literals in
`tests/d8_closure_structural_map.py`, and the golden comparison proves only that the artifact
matches those literals — editing the literal and re-running the documented regeneration command
leaves every gate green. Exactly **one** value in those two sections is independently anchored:
`gap_dispositions["sealed_blocked_record_persistence"]["disposition"] == "explicitly still open"`
(`test_d8_closure_structural_map.py:221`). Nothing else in either pinned section is. A reader of
`docs/aa4-d8-corrected-readiness-declaration.md:24-27` ("Its four gap dispositions and four ledger
counters are pinned … and gated by …") would reasonably conclude all four dispositions are gated.
One is.

**On the regeneration command.** Confirmed benign: `GOLDEN_PATH.write_text` appears only inside the
module docstring of `tests/d8_closure_structural_map.py:49`. No test path reaches it — the only
runtime uses of `GOLDEN_PATH` are `read_bytes()` (`test_d8_closure_structural_map.py:112`) and
`read_text()` (`:140`).

## Critical Issues

### CR-01: `_ruling_section` runs to end-of-file, so the two Phase 6 checkpoint sections cross-contaminate — an unruled judgement classifies as RULED

**File:** `tests/test_d8_closure_checkpoint_d4_15.py:85-89` and `:117-143`;
`tests/test_d8_closure_checkpoint_d5_13.py:94-98` and `:126-152`

**Issue:**
`_ruling_section` returns `text[text.index(RULING_HEADING):]` — everything from the heading to the
end of the file. Both Phase 6 checkpoints live in the *same* `PHASE_DIR` and, in practice, in the
*same file* (`06-07-SUMMARY.md`, D4-15 heading at line 108, D5-13 heading at line 114). Each
classifier's "section" therefore contains the other judgement's section plus every later section of
the document.

`_has_nonempty_line_after` was hardened under CR-03 to stop at the next `#` line — the marker's own
paragraph. `_ruling_section` was not. The scoping fix was applied one layer too late.

Two live consequences, both measured:

1. **The real record is already misclassified.** On the committed `06-07-SUMMARY.md`, where both
   rulings were declined:

   ```
   D4-15 classifier on the REAL 06-07-SUMMARY.md -> PARTIAL
   D5-13 classifier on the REAL 06-07-SUMMARY.md -> PARTIAL
   D4-15 section length (chars): 13589 of 20292
   verbatim in D4-15 section: True
   partial in D4-15 section: True
   ```

   The `DEVELOPER RESPONSE (VERBATIM):` and `PARTIAL RULING` strings at `06-07-SUMMARY.md:135` and
   `:137` are *prose about* the markers, inside `## Verification Evidence`. Both classifiers read
   them as the markers themselves and return `PARTIAL` — "a ruling was partly given" — for two
   judgements on which nothing was given. `06-07-SUMMARY.md:21` asserts the opposite: "recorded as
   `RULING NOT PERFORMED` under each classifier's own exact `RULING_HEADING` with nothing else in
   either section." The gate does not catch the contradiction because only `DEFECT` fails; `PARTIAL`
   passes silently.

2. **A response to one judgement is read as a ruling on the other.** Measured, on a SUMMARY where
   D4-15's own section is completely empty and only D5-13 carries a ruling:

   ```
   D4-15 state for a SUMMARY where D4-15 was never ruled on: RULED
   D5-13 state for the same text: RULED
   ```

`test_the_two_phase_six_ruling_headings_are_distinct`
(`test_d8_closure_checkpoint_d5_13.py:370-411`) names this exact mechanism in its own docstring
("`_ruling_section` slices from the first occurrence of its own heading onward with no further check
that the text belongs to the judgement it claims to") and then tests only the case where the sibling
heading appears *alone* — the one arrangement in which the bug cannot manifest. Adding the module's
own heading to that same control flips its verdict:

```
distinctness control asserts DEFECT for sibling-only text; with own heading present too -> RULED
```

**Why it matters here:** this is the T-1-07 failure mode — an agent-recordable state in which an
absent human ruling reads as a given one — inside the file written specifically to make that state
impossible. `RULED` is one of the four values the schema admits for
`prior_checkpoint_states[*].state`, so this class of misclassification is directly loadable into a
committed governance artifact.

**Fix:** bound the section at the next level-two heading that is not the ruling heading, and pass
that bounded slice to every downstream predicate:

```python
def _ruling_section(text: str) -> str | None:
    if RULING_HEADING not in text:
        return None
    start = text.index(RULING_HEADING) + len(RULING_HEADING)
    rest = text[start:]
    lines: list[str] = []
    for line in rest.splitlines():
        if line.startswith("## "):
            break
        lines.append(line)
    return RULING_HEADING + "\n" + "\n".join(lines)
```

Add a regression control constructed from *both* headings in one document — the arrangement the
real `06-07-SUMMARY.md` actually has — asserting `NOT PERFORMED` for each classifier, and a second
control with an empty own-section plus a ruled sibling asserting `DEFECT`.

### CR-02: The anti-fabrication sweep is suppressed by any later mention of the verbatim marker anywhere in the file

**File:** `tests/test_d8_closure_checkpoint_d4_15.py:146-159`;
`tests/test_d8_closure_checkpoint_d5_13.py:155-168`

**Issue:**
`_claims_ruling_without_verbatim_marker` returns `VERBATIM_MARKER not in section` — and `section`
is the same end-of-file slice as CR-01. The check is therefore satisfied by the marker string
occurring *anywhere* after the ruling heading, including in unrelated prose that explicitly says no
such response exists.

Measured, against a synthetic SUMMARY carrying a bare agent-authored `approved` under the D4-15
ruling heading with no marker of its own, plus a later section reading "No `DEVELOPER RESPONSE
(VERBATIM):` was recorded anywhere":

```
offender detected by D4-15 anti-fabrication sweep? False
D4-15 _summary_state on it: RULED
```

Both of the file's independent controls against fabrication — the state classifier and the prose
sweep — are defeated by the same input. This is not hypothetical prose: `06-07-SUMMARY.md:135`
already carries exactly that "no `DEVELOPER RESPONSE (VERBATIM):` was recorded" sentence, so the
suppressing condition is live in the tree today.

**Why it matters here:** this predicate exists to catch the precise shape of the Phase 1
fabrication (`01-06-SUMMARY.md:106-141`, struck in `055f37e936`). A gate that cannot fire on that
shape is the "prose asserting a control" case `CLAUDE.md` was written for.

**Fix:** consume the bounded section from CR-01's fix; additionally, require the marker to appear on
its own line rather than as a substring, so a sentence *about* the marker cannot satisfy it:

```python
def _claims_ruling_without_verbatim_marker(text: str) -> bool:
    section = _ruling_section(text)          # bounded, per CR-01
    if section is None:
        return False
    if not any(word in section.lower() for word in _APPROVAL_ASSERTION_WORDS):
        return False
    return not any(
        line.strip().startswith(VERBATIM_MARKER) for line in section.splitlines()
    )
```

Ship the control: the "later section merely mentions the marker" text above must be reported as an
offender.

### CR-03: The transcription-drift gate cannot detect a per-gap disposition that contradicts the pinned artifact

**File:** `tests/test_d8_closure_records.py:198-207` (`_untranscribed`), asserted at `:210-231`

**Issue:**
`_untranscribed` asks only whether each gap identifier and each disposition *string* appears
somewhere in the whole readiness document. Both vocabulary words already appear in the document's
own vocabulary sentence (`docs/aa4-d8-corrected-readiness-declaration.md:67-69`: "constrained to
exactly `closed` or `explicitly still open`"), and `closed` appears in ordinary prose throughout
("a closed phase's own documents", "gap is `closed`"). The check is therefore satisfied
unconditionally, and the *association* between a gap and its disposition — the only thing that
matters — is never checked.

Measured, twice:

```
tamper applied: True
_untranscribed on tampered text -> []          # get_only_evidence flipped closed -> explicitly still open in prose

disposition lines removed: 4
_untranscribed with all four disposition lines deleted -> []
'explicitly still open' still in stripped text: True
```

So the readiness record could state that `get_only_evidence` is `explicitly still open` while the
committed artifact says `closed` — or state no disposition at all for any gap — and
`test_the_readiness_record_transcribes_every_pinned_disposition` still reports a clean
transcription. The `assert "explicitly still open" in text` backstop at `:227-231` is satisfied by
the vocabulary sentence alone.

**Why it matters here:** `docs/aa4-d8-corrected-readiness-declaration.md:74-77` claims the gap
fields are "transcribed **verbatim** from `schemas/aa4_d8_closure_record.json`'s `gap_dispositions`
section" and `:24-27` claims those dispositions are gated. The EMS-facing prose record and the
committed artifact can drift apart in the one direction that matters — a gap reported closed when
the record says open, or open when the record says closed — with no gate firing. This is the
document half of the same permissive-outcome pattern the record itself (`:122-124`) says the project
"has caught repeatedly".

**Fix:** check the pairing, not the presence, by anchoring on each gap's own heading block:

```python
def _untranscribed(record: dict, text: str) -> list[str]:
    missing: list[str] = []
    for identifier, entry in record["gap_dispositions"].items():
        anchor = f"### `{identifier}`"
        if anchor not in text:
            missing.append(identifier)
            continue
        block = text[text.index(anchor) + len(anchor):]
        block = block.split("\n### ", 1)[0].split("\n## ", 1)[0]
        for field in ("roadmap_wording", "handoff_source_gap", "disposition"):
            if entry[field] not in block:
                missing.append(f"{identifier}.{field}")
    return missing
```

Add a control that drives a *tampered* copy of the real readiness text (one disposition inverted)
and asserts a non-empty result — the current control (`:234-245`) only drives the empty string,
which every implementation of this function passes.

### CR-04: `counters_from_note` takes the first regex match anywhere in the note, so a real ledger drift can parse as the pinned zeros

**File:** `tests/d8_closure_structural_map.py:194-205`, gated at
`tests/test_d8_closure_structural_map.py:331-348`

**Issue:**
Each label is compiled as `re.escape(label) + r"\s+(\d+)"` and applied with `pattern.search(note)` —
unanchored, case-sensitive, first match wins. If any sentence earlier in the note contains the same
label followed by digits, that sentence's number is read as the counter and the real counter is
never seen.

Measured:

```
hostile note parses to: {'issued_tokens': 0, 'evidence': 0, 'results': 0, 'executions': 0}
equals PINNED_LEDGER_COUNTERS (gate would pass): True
...while the note actually states results 3, executions 1
```

The hostile note was `"No results 0 and no executions 0 were carried over from run 001. This
authorization expired unused: issued tokens 0, evidence 0, results 3, executions 1."` — a wholly
plausible edit to a note that already contains six sentences of narrative before its counter
sentence.

The three existing controls (`:351-381`) all use single-sentence synthetic notes, so none of them
exercises the multi-occurrence path. The shadowing also works in the opposite direction (measured:
`'prior results 9 … results 0'` → `results: 9`), which merely fails loudly; the direction above is
the false green.

**Why it matters here:** this is the **only** field in the entire phase cross-checked against an
independent, externally frozen oracle. `docs/aa4-d8-corrected-readiness-declaration.md:171-174`
states the counters are "cross-checked against that note's text by
`…::test_pinned_counters_match_the_frozen_authorization_note`, which fails if the pinned values and
the note's text diverge." For this class of divergence it provably does not, and the claim it
underwrites is GATE-04's headline: "AA4 executions = 0".

**Fix:** parse only the counter sentence, and require every occurrence to agree:

```python
def counters_from_note(note: str) -> dict[str, int]:
    found: dict[str, int] = {}
    for label, key in _COUNTER_LABELS:
        pattern = re.compile(r"(?<![A-Za-z])" + re.escape(label) + r"\s+(\d+)")
        values = {int(m.group(1)) for m in pattern.finditer(note)}
        if len(values) > 1:
            raise ValueError(
                f"the frozen note states more than one value for {label!r}: {sorted(values)}"
            )
        if values:
            found[key] = values.pop()
    return found
```

Add a control with two occurrences of the same label carrying different values, asserting the raise.

## Warnings

### WR-01: `scope_confirmation`'s `confirmed` flag and `enforcing_evidence` have no non-emptiness guard anywhere — D6-05 is enforced for `gap_dispositions` only

**File:** `schemas/aa4_d8_closure_record.schema.json:114-123`;
`tests/test_d8_closure_structural_map.py:236-258`

**Issue:**
`test_the_committed_record_carries_the_expected_structural_properties` applies `.strip()`-based
non-emptiness to `gap_dispositions[*].enforcing_evidence` and `.residuals` (`:209`, `:215`) — the
correct, D-11-aware form. It applies nothing at all to `scope_confirmation`: only the key set
(`:241`) and `entailment_only_modules` (`:250`) are asserted. Grep confirms `confirmed` is never
referenced in any Phase 6 test file.

The schema's `minLength: 1` does not close the gap, because `minLength` counts characters, not
non-whitespace. Measured against the real schema and a tampered instance:

```
schema errors for whitespace-only evidence/wording: []
gap_dispositions strip checks still pass: True
```

The tampered instance carried `scope_confirmation.no_live_network_calls.enforcing_evidence = "   "`
plus whitespace-only `roadmap_wording` and `handoff_source_gap`. It validates cleanly and passes the
structural gate. A `"confirmed": true` verdict on "no live network calls" with whitespace for its
enforcing evidence is a bare verdict — the precise thing D6-05 exists to forbid — and nothing in
this phase would fail. `"confirmed": false` would likewise pass every gate while the review record
says "**Confirmed for all four modules**".

**Fix:** extend the structural test to `scope_confirmation`:

```python
for claim_id, claim in record["scope_confirmation"].items():
    assert claim["enforcing_evidence"].strip(), f"claim {claim_id!r} has whitespace-only evidence"
    assert claim["confirmed"] is True, f"claim {claim_id!r} is not confirmed"
```

and add `"pattern": "\\S"` alongside `minLength` on every `minLength: 1` string in the schema, with
a negative control asserting `"   "` is rejected.

### WR-02: `test_d8_closure_record_matches_the_golden_byte_for_byte` is not a byte comparison — the committed golden is CRLF and the serializer emits LF

**File:** `tests/test_d8_closure_structural_map.py:140`

**Issue:**
`GOLDEN_PATH.read_text(encoding="utf-8")` opens in text mode with `newline=None`, so Python applies
universal-newline translation before the comparison. The committed artifact is CRLF on disk;
`serialize_d8_closure_record` produces LF only. Measured:

```
CRLF count in committed golden: 131   LF count: 131
BOM: False
read_text on CRLF file yields repr: '{\n  "a": 1\n}\n'
-> universal-newline translation active: True
```

The comparison passes today only because the translation hides a real byte difference between the
generator's output and the file on disk. Two consequences: the gate does not enforce what its name
and `docs/aa4-d8-implementation-review.md:20,94` claim; and the CRLF branch of
`_diverging_map_message` (`:85-90`, "most likely a trailing-newline or CRLF difference") is
unreachable for the real artifact — its only exercise is the synthetic control at `:146-159`. There
is no `.gitattributes` in this repository, so the line-ending form of the committed artifact is
whatever the checking-out platform produces.

**Fix:** compare bytes, since that is what the name promises:

```python
golden = GOLDEN_PATH.read_bytes().decode("utf-8")
```

(or `read_text(..., newline="")`). Expect this to go red on the currently committed CRLF file; the
correct response is to normalise the artifact and pin it with a `.gitattributes` entry, not to relax
the comparison.

### WR-03: The Non-Goals section cites one gate for seven bullets, and the request-template extractor misses every non-`json`-fenced form

**File:** `docs/aa4-d8-corrected-readiness-declaration.md:282-284`;
`tests/test_d8_closure_records.py:382-400`, `:486-514`

**Issue:**
The readiness record states its seven non-goal bullets "are gated, not merely declared, by
`tests/test_d8_closure_records.py::test_no_one_run_request_artifact_was_produced`". That test
asserts three things: the `schemas/aa4_one_run_authorization*` glob yields exactly two names; no
`granted_to`/`granted_by` key exists in the closure record; and no JSON-literal populated-grantee
string appears in either doc. It gates bullet 3 and part of bullet 1. It does not gate bullet 2 (a
different, uncited test does), nor bullets 4, 5, 6 or 7 (the checkpoint files gate 7). This is the
`CLAUDE.md` shape: a named gate that covers materially less than the prose says it covers.

The gate that *does* cover bullet 2 is weak. Measured, on `_contains_request_template`:

```
jsonc fence                            flagged as request template? False
yaml fence                             flagged as request template? False
blank form, no authorization_id key    flagged as request template? False
markdown table form                    flagged as request template? False

populated-grantee regex on a table row: None
```

The "blank form" case is the one the bullet explicitly names ("no blank authorization form") —
`{"request_kind": "ONE_RUN_REQUEST", "granted_to": null, "window_start_utc": ""}` is exactly a blank
authorization form and is not flagged, because the extractor keys on `authorization_id` alone.
Separately, the `aa4_one_run_authorization*` glob is confined to `SCHEMAS_DIR`, so a request
artifact under `docs/`, at the repository root, or named `aa4_one_run_request*.json` escapes.

**Fix:** cite each non-goal bullet's own gate individually (or mark the ungated bullets `accept`
with a rationale, per `CLAUDE.md`); key `_contains_request_template` on a set of request-shaped keys
(`authorization_id`, `granted_to`, `granted_by`, `window_start_utc`, `record_kind`) rather than one;
accept any fence language; and widen the absence glob to `REPO_ROOT.rglob("*one_run*")` with an
explicit allowlist.

### WR-04: The readiness record's "transcribed verbatim … in that artifact's own key order" claim is false and ungated

**File:** `docs/aa4-d8-corrected-readiness-declaration.md:74-77`;
`schemas/aa4_d8_closure_record.json:19-46`

**Issue:**
`serialize_d8_closure_record` uses `sort_keys=True`, so the artifact's own key order for every gap
entry is alphabetical: `disposition`, `enforcing_evidence`, `handoff_source_gap`, `residuals`,
`roadmap_wording`. The record presents them as ROADMAP wording, source gap, Disposition, Enforcing
evidence, Residuals — a different order. The transcription is also not verbatim: the artifact's
`handoff_source_gap` reads `handoff.md:24, item 1 of 3: 'no dedicated GitHub App launcher'` while
the record renders it as `item 1 of 3: "no dedicated GitHub App launcher"` with the leading citation
moved into the field label and the quote characters changed. Neither the order claim nor the
verbatim claim is checked by any test (CR-03 shows the transcription gate checks neither), and the
same sentence introduces "**The four fields below**" and then enumerates five.

**Why it matters here:** a record that says "this section is verbatim, do not re-derive it" invites
a reader to treat the prose as equivalent to the artifact. It is not, and nothing enforces the
equivalence.

**Fix:** either state the transcription as "field for field, reordered for readability" and drop the
key-order claim, or make it true and gate it with CR-03's per-gap block check extended to
`enforcing_evidence` and `residuals`.

### WR-05: `prior_checkpoint_states` values are never pinned to an expected state — only to the four-value vocabulary

**File:** `tests/test_d8_closure_structural_map.py:266-271`;
`tests/d8_closure_structural_map.py:208-235`

**Issue:**
The structural gate asserts each checkpoint's `state` is one of `{RULED, NOT PERFORMED, PARTIAL,
DEFECT}` — it never asserts *which*. `sealed_blocked_record_persistence`'s disposition gets a
hard-coded anchor at `:221-227` precisely because it must not drift silently; the two checkpoint
states, which carry the same governance weight, get none. Their only protection is the golden byte
comparison, which the documented regeneration command overwrites.

CR-01 establishes that this classifier family can and does produce a wrong state from a well-formed
document. If Phase 4's or Phase 5's SUMMARY were edited such that its classifier returned `RULED`,
regenerating the artifact would bake `"state": "RULED"` into a committed governance record for a
judgement recorded as unperformed, with no gate objecting — while
`docs/aa4-d8-implementation-review.md:367` and `:377` continue to assert `RULING NOT PERFORMED`.

**Fix:** anchor both, in the same shape as the disposition anchor:

```python
for checkpoint_id in ("D4-15", "D5-13"):
    assert record["prior_checkpoint_states"][checkpoint_id]["state"] == "NOT PERFORMED", (
        f"{checkpoint_id}'s prior recorded state must change only alongside a verbatim ruling "
        "under that phase's own ruling heading, never as a side effect of regenerating this artifact"
    )
```

### WR-06: `_APPROVAL_ASSERTION_WORDS` misses the approval forms this repository's own records actually use

**File:** `tests/test_d8_closure_checkpoint_d4_15.py:66`;
`tests/test_d8_closure_checkpoint_d5_13.py:75`

**Issue:**
The sweep looks for exactly three lowercase substrings: `approved`, `ruling given`, `developer
confirmed`. Phase 1's *genuine* ruling, quoted in `docs/aa4-d8-implementation-review.md:234`, is
recorded as "Point 8 — **RULED** 2026-08-28 by the developer" — a form the sweep does not match. Nor
does it match "the developer approves", "approval granted", "sign-off", "accepted", "in scope",
"concur", or "no objection". An agent fabricating a ruling in prose has a large vocabulary of forms
that do not contain any of the three needles.

**Fix:** widen to a stemmed set (`approv`, `rul`, `sign-off`, `signed off`, `concur`, `accepted`,
`no objection`, `confirmed`) and add a control that drives each new needle through
`_claims_ruling_without_verbatim_marker` and asserts detection, so the widening is proved rather
than asserted.

### WR-07: The grantee-absence sweep sees only the JSON-literal form; a table row or prose naming escapes

**File:** `tests/test_d8_closure_records.py:379`, `:394-400`; `:255-283`

**Issue:**
`_POPULATED_GRANTEE_PATTERN` matches only `"granted_to": "value"`. Measured:
`_POPULATED_GRANTEE_PATTERN.search('| granted_to | Jane Doe |')` returns `None`. The readiness
record is markdown with several tables; a grantee named in a table cell, a definition list, or plain
prose passes. The complementary control is
`test_the_records_name_no_personal_identifier`, which is hard-coded to exactly two needles (one
account handle, one personal name) — it protects against re-naming *that specific* individual, not
against naming a grantee at all. Together they do not enforce
`docs/aa4-d8-corrected-readiness-declaration.md:176-180`'s "they must not be filled in".

**Fix:** add a second pattern for the markdown/prose form, e.g.
`re.compile(r"granted_(?:to|by)\s*[:|]\s*(?!null\b|`?null)\S+", re.IGNORECASE)`, with a control
driving both a table row and a prose sentence.

### WR-08: Bare `tests/*.py` references carry enforcing weight but are invisible to the citation resolver

**File:** `tests/test_d8_closure_records.py:292`; `docs/aa4-d8-implementation-review.md:108`;
`schemas/aa4_d8_closure_record.json:120`

**Issue:**
`_CITATION_PATTERN` requires `::test_<name>`, so a reference to a test *file* with no function name
is never resolved. Measured against the two records plus the artifact, exactly two such references
exist:

```
bare tests/*.py references with no ::test_ name (unverified by the gate):
    tests/d8_closure_structural_map.py
    tests/test_aa4_suite_offline.py
```

`tests/test_aa4_suite_offline.py` is not incidental: it is the fifth item of
`no_live_network_calls`'s `enforcing_evidence` in the committed artifact and is named as an
enforcing gate in the review record's own "No live network calls" verdict. If that file were renamed
or deleted, nothing in Phase 6 would notice. (Both files exist today — this is a gap in the gate, not
a broken citation.) The same regex also silently skips any citation a markdown line-wrap has split
across two lines, so an unresolvable citation can hide simply by being long.

**Fix:** add a second pass resolving bare `tests/[A-Za-z0-9_./]+\.py` references to file existence,
and normalise the record text (collapse runs of whitespace) before applying `_CITATION_PATTERN` so
wrapped citations are still matched.

## Info

### IN-01: A shipped governance record carries stale future-tense prose about a gate that now exists

**File:** `docs/aa4-d8-implementation-review.md:21-26`

The record states "That gate does not yet exist at the time this section is written — it is created
by plan 06-05 of this same phase." `test_every_test_citation_in_the_records_resolves_to_a_defined_function`
exists and passes. In an EMS-facing record that is explicitly not required to be read alongside
`.planning/`, mid-phase execution state should not be the shipped text. Restate as a completed fact,
or move the provenance note to the plan SUMMARY.

### IN-02: `_checkpoint_plans` discovers on a bare substring, while its own non-vacuity guard hard-codes a plan number

**File:** `tests/test_d8_closure_checkpoint_d4_15.py:69-82`, `:165-176` (and the D5-13 twin)

`_checkpoint_plans` matches any `*-PLAN.md` whose text merely *contains* `checkpoint:human-verify`
anywhere — including a future plan that only discusses the marker. Such a plan's SUMMARY would then
be required to carry a ruling heading and would classify `DEFECT`, turning the gate red for a reason
unrelated to any checkpoint. Meanwhile `test_phase_contains_at_least_one_checkpoint_plan` asserts
`06-07-PLAN.md` by name, contradicting `_checkpoint_plans`'s docstring claim that discovery is
"never hard-coded to a single plan number". Currently only `06-07-PLAN.md` matches (verified), so
neither is live. Prefer matching the structured task attribute (`type="checkpoint:human-verify"`)
over the bare substring.

### IN-03: `assert` is the only guard on the derived import-closure allowlist, and vanishes under `python -O`

**File:** `tests/d8_closure_structural_map.py:130-136`, `:168-171`

The module-level identity guards on `ALLOWED_IMPORTS` / `contains_volatile_measurement`, and
`_module_scope`'s check that each allowlisted module's derived closure stays within
`ALLOWED_IMPORTS`, are bare `assert` statements. Under `-O` they are stripped and
`build_d8_closure_record()` would silently derive a record against a violated allowlist. Raise an
explicit exception instead, or state the `-O` assumption where the generation command is documented.

### IN-04: `_sections` treats a `## ` line inside a fenced code block as a level-two heading

**File:** `tests/test_d8_closure_records.py:79-97`

No markdown parser is used (correctly — adding one would break the D-01 dependency pin), but the
splitter has no fence awareness. Both records contain fenced blocks; neither currently contains a
`## `-prefixed line inside one, so this is latent. A future record quoting markdown inside a fence
would silently gain a phantom section and could shift the stub check and the
`test_the_one_run_prerequisite_statuses_match_the_repository` table scan. A three-line fence-state
toggle in the loop closes it.

---

_Reviewed: 2026-08-31T20:21:12Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
_Findings CR-01, CR-02, CR-03, CR-04, WR-01, WR-02, WR-03, WR-07, WR-08 and IN-02 are proven by
direct execution against the live tree via `./.venv/Scripts/python.exe`; WR-04, WR-05, WR-06 and
IN-01, IN-03, IN-04 are analytical, established by reading the code and the committed artifact._
