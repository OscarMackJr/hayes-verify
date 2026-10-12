---
phase: 39-address-tech-debt-33-38
reviewed: 2026-10-12
depth: standard
range: 8a54a59463..eaa2c2fe49
finding_id_prefix: CR39-
files_reviewed: 14
files_reviewed_list:
  - tests/test_demo3_debt_seam_and_schema.py
  - tests/test_demo3_debt_closure_allowlist.py
  - tests/test_demo3_debt_reader_callers.py
  - tests/test_demo3_debt_security_rows.py
  - tests/test_demo3_debt_checkout_independence.py
  - tests/test_demo3_debt_pins.py
  - tests/test_demo3_debt_records.py
  - tests/test_demo3_debt_checkpoint.py
  - tests/demo3_run_request_ruling_builder.py
  - tests/demo3_run_request_gate.py
  - tests/suite_shards.json
  - .planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md
  - .planning/phases/39-address-tech-debt-33-38/39-HANDOFF-CR38R3-W3.md
  - .planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md
findings:
  critical: 7
  warning: 9
  info: 11
  total: 27
status: issues_found
---

# Phase 39: Code Review Report

**Reviewed:** 2026-10-12
**Depth:** standard, with cross-file tracing into the helpers the new tests call
**Files Reviewed:** 14
**Status:** issues_found

## Summary

The eight new test files are governance checks cited by threat rows T-39-05 to T-39-63. Seven of
those checks pass on the violation they are cited for. Each of the seven was reproduced by feeding
the test module's own function a planted input in memory; no repository file was edited.

Three are in the checkpoint tests and matter before plan 39-10's checkpoint is performed:

- a row can read `ruled` on an `"Accept"` that sits in a block of another group, or under a
  reworded question (CR39-C1);
- a follow-up block can hold `"Accept"` for every routed row while the status line still reads
  `NOT PERFORMED` (CR39-C2);
- typed Other text can close its own fence and be parsed as an `"Accept"` follow-up (CR39-C3).

Three are in the records tests: an audit item can be left with no disposition row (CR39-C4), an
empty quote cell matches any blob (CR39-C5), and a row can be flipped to `ruled` on a citation
that does not list it (CR39-C6). One is in the closure allowlist: the package's own
`__init__.py` is never walked (CR39-C7).

Nothing in the three records states a developer acceptance that is not quoted from a committed
source. The checkpoint record reads `NOT PERFORMED` and all seven blocks are unruled.
`tests/test_demo3_debt_checkpoint.py` and `tests/test_demo3_debt_records.py` were run at HEAD
`eaa2c2fe49`: `62 passed in 40.42s`.

**How findings were reproduced.** Scratch script
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\a8b81109-c16e-4f3f-b4b9-1d3f4230eada\scratchpad\rv-probe.py`,
run with `./.venv/Scripts/python.exe`; output in `rv-probe-out.txt` beside it. Probe names
(P1 to P12) are given per finding. Baseline P0: the real records give `[]` from every problems
function, and the state tally is 11 closed, 12 ruled, 33 NOT YET RULED (29 checkpoint, 4
close-run), which matches the record's tally line.

## Narrative Findings (AI reviewer)

## Critical Issues

Every finding in this section is a BLOCKER.

### CR39-C1: A row reads `ruled` on an Accept from another group or under a reworded question

**Severity:** Critical (BLOCKER)
**File:** `tests/test_demo3_debt_checkpoint.py:748-768` (`_commit_problem`), `:303-310` (`accepted_rows`)
**Threat row:** T-39-56, T-39-60
**Issue:** `_commit_problem` holds the record at the cited commit to `checkpoint_problems` only.
It does not apply `pin_problems` or `group_problems` to that text, it does not check that the
accepting block is the row's routed group, and nothing compares the record at HEAD with the blob
at the cited commit. `accepted_rows` returns the covers of any block selected `"Accept"`.
**Input (reproduced, P4):**
- G1 with its question reworded to "Any objection to deferring TD33-04b, TD33-05 and TD33-06 to a
  later date?" and `"Accept"`: `checkpoint_problems == []`, `pin_problems` reports the digest, and
  `ruled_row_problems([("TD33-05","item","ruled","checkpoint:G1","answered at aaaa...")]) == []`.
- G1 rewritten to cover `TD35-03, TDMS-01b` with `"Accept"`, G3 and G7 never asked:
  `checkpoint_problems == []` and `ruled_row_problems` returns `[]` for rows routed
  `checkpoint:G3` and `checkpoint:G7`.

Because only the cited commit is read, a later commit can restore the skeleton on disk; every
on-disk test then passes while the disposition rows read `ruled`.
**Fix (additive):** in `_commit_problem`, also require `pin_problems(text) == []` and
`group_problems(blocks, rows) == []` for the text at the commit, and accept a row only when the
accepting block's id (or its follow-up's parent) equals the row's `checkpoint:G<n>` route. Plan
39-11's `consistency_problems` should require the on-disk record to equal the blob at the cited
commit by bytes; its draft wording (39-11-PLAN.md line 146) names `checkpoint_problems` only and
would inherit this gap. Add the two inputs above as planted cases.

### CR39-C2: A follow-up block can accept rows whose group was never asked, with status NOT PERFORMED

**Severity:** Critical (BLOCKER)
**File:** `tests/test_demo3_debt_checkpoint.py:189-197` (`derived_status`), `:266-274` (follow-up rules)
**Threat row:** T-39-52, T-39-56, T-39-59 ("an unruled record still reads NOT PERFORMED, so a skipped gate cannot read as an acceptance")
**Issue:** `derived_status` counts primary blocks only. A follow-up needs a parent that exists and
a covers list inside the parent's; it does not need the parent to have been asked. Follow-up
question text is outside `QUESTIONS_DIGEST`.
**Input (reproduced, P5):** the real record plus
`## G3-F1 -- follow-up` covering `TD35-03`, question `TD35-03?`, `"Accept"`, fixed provenance,
with G3 itself `NOT YET ASKED`. Result: status line `NOT PERFORMED`, derived `NOT PERFORMED`,
`all_problems == []`, `accepted_rows == {'TD35-03'}`, `ruled_row_problems == []`. With one such
follow-up per group: status `NOT PERFORMED`, `all_problems == []`, 29 rows accepted.
**Fix (additive):** in `checkpoint_problems`, report a follow-up whose parent reads
`NOT YET ASKED`, and one whose parent was not answered `Other`; make `derived_status` treat any
asked block as asked, so a record with an answered follow-up cannot read `NOT PERFORMED`. Add both
as planted forms with their own messages.

### CR39-C3: Typed Other text can close its fence and be parsed as an Accept

**Severity:** Critical (BLOCKER)
**File:** `tests/test_demo3_debt_checkpoint.py:164-175` (fence reader), `:670-676` (the control)
**Threat row:** T-39-60 ("an Other answer turned into an acceptance")
**Issue:** the fence body ends at the first line of four backticks. The control
`test_text_that_cannot_be_stored_is_refused_at_record_time` proves refusal for three simple notes
only, because the text after an early close does not happen to parse. A note whose tail is itself
well-formed parses cleanly.
**Input (reproduced, P6):** an Other note for G1 of the form
`x` / four backticks / the fixed provenance line / a complete `## G1-F1 -- follow-up` block
covering `TD33-05` with `"Accept"` / a `## G1-F2 -- follow-up` block covering `TD33-06` selected
`Other` whose notes label is followed by four backticks and `tail`. The record's real closing
fence and provenance line then complete G1-F2. Result: `all_problems == []`; blocks parse as
`G1 Other`, `G1-F1 "Accept"`, `G1-F2 Other`; G1's stored note is `'x'`, not the typed text;
`accepted_rows == {'TD33-05'}`; `ruled_row_problems == []`.
**Fix (smallest robust):** make the fence length-delimited. Write the note's line count on the
notes line (for example `**Free-text notes (verbatim):** 34 lines`), read exactly that many body
lines, then require the closing fence. Typed text can then hold any line. Add this input to the
refused or round-trip controls and assert `block["fence"] == note`. A cheaper partial fix
(follow-ups only after G7, parent must be `Other`) does not cover a note typed for G7.

### CR39-C4: An audit item can have no disposition row

**Severity:** Critical (BLOCKER)
**File:** `tests/test_demo3_debt_records.py:239-243`, `:196-199` (`_expected_leaves`)
**Threat row:** T-39-39, T-39-44
**Issue:** an empty Leaves cell gives `leaves == []`, and `_expected_leaves(parent, 0)` is also
`[]`, so no problem is reported. The only backstop is the total of 56, which a split elsewhere
restores.
**Input (reproduced, P1):** map row `TD33-01` with an empty Leaves cell, map row `TD33-02` with
`TD33-02a TD33-02b`, the `TD33-01` disposition row deleted and the `TD33-02` row written twice as
`TD33-02a` and `TD33-02b`. Result: 43 map rows, 56 disposition rows, no row for `TD33-01`, and
`coverage_problems + closed_row_problems + citation_route_problems + group_problems +
ruled_row_problems == []`.
**Fix:**
```python
if not leaves:
    problems.append(f"{row[0]}: no leaf row")
```
before the lettering check, plus a planted form `parent_without_a_leaf`.

### CR39-C5: An empty or one-character quote matches any cited blob

**Severity:** Critical (BLOCKER)
**File:** `tests/test_demo3_debt_records.py:536`
**Threat row:** T-39-46, T-39-41, T-39-38
**Issue:** the test is `quote in line` for any line of the scope. An empty string is in every
line. The driving test pins file, commit and anchor for C01 to C05 but not their quotes.
**Input (reproduced, P2):** cite C06 with the Quote cell empty, with two backticks only, and with
`` `e` ``: `citation_problems == []` each time. C01 (a GATE-02 cite) with an empty quote: `[]`.
**Fix:** in `citation_problems`, report a quote that is not backtick-wrapped or is shorter than a
floor (for example 12 characters after unwrapping); in
`test_cited_rulings_match_their_source_bytes`, pin the C01 to C05 quote cell to
`` `**Option selected (verbatim):** "Let stand"` ``. Add `empty_quote` to `CITATION_FORMS`.

### CR39-C6: A row can be flipped to `ruled` on a citation that does not list it

**Severity:** Critical (BLOCKER)
**File:** `tests/test_demo3_debt_records.py:549-567` (`citation_route_problems`), `:202-218` (`pair_problem`)
**Threat row:** T-39-38 (its permanent check is `test_cited_rulings_match_their_source_bytes`)
**Issue:** the table is checked one way. A cite's Rows cell must name rows that route to it; a
row's route is not required to appear in the Rows cell of the cite it names. The per-state counts
are not pinned by any test (the 11/12/33 check was a one-off acceptance command in 39-07).
**Input (reproduced, P3):** with the citation table untouched, set State `ruled` and Route
`citation:C01` on `TD33-01` (was NOT YET RULED, close-run), on `TDMS-01c` (same) and on `TD35-04`
(was closed). All record and checkpoint problems functions return `[]` for each. C01 is the
CARRIED_RESHARD "Let stand" and lists `TD33-03` only.

For the closed/ruled question the orchestrator asked: a flip on a checkpoint-routed row is caught,
because the route change breaks `group_problems` against the pinned question
(`TD33-05 -> ruled citation:C01` gives `G1: covers rows differ from the disposition rows`). A flip
on a `close-run` or `closed` row is caught by nothing.
**Fix:** in `citation_route_problems`, for every routed row and every cite it names, report when
the row id is absent from that cite's Rows cell. Pin the set of citation-ruled row ids (12) in the
test, as `GROUP_SIZES` pins the census; later plans move only checkpoint-routed rows, so the pin
does not block them.

### CR39-C7: The closure walk never reads `src/hayes_verify/__init__.py`

**Severity:** Critical (BLOCKER)
**File:** `tests/test_demo3_debt_closure_allowlist.py:134-137` (`_resolve`)
**Threat row:** T-39-10 to T-39-16
**Issue:** for a `hayes_verify.x` target the walk resolves from `src/hayes_verify/` using
`parts[1:]`, and a bare `hayes_verify` target returns `[]`. The package's own `__init__.py` runs
on every `hayes_verify.*` import and is in every builder's closure, but it is never parsed.
**Input (reproduced, P8):** `plant_tree(base, extra_files={"src/hayes_verify/__init__.py":
"import socket\nimport urllib.request\n"})`: closure files are the three planted files only,
tops are `['json', 'os', 're']`, `allowlist_problems == []`. The real `__init__.py` is
`__all__ = []` today, so nothing is hidden now; the check would not fire if that changed.
**Fix:** when `parts[0] == PACKAGE`, resolve with `_module_paths(repository_root / "src", parts)`
so the package init is included, and add a planted form `package_init` expecting `socket`.

## Warnings

### CR39-W1: Four of five load-bearing legs blind a whole predicate

**File:** `tests/test_demo3_debt_checkpoint.py:691-716`
**Issue:** `_BLINDS["block_problems"]` is `lambda block: []` and is used for four different
rules. The blind half asserts only that the message disappears when the one function that can emit
it returns nothing, which holds for any rule in that function. This is the CR38-W6 class that this
phase's own record carries as debt (row TD38-07b). The status, options, covers, follow-up and
duplicate rules have no leg at all. Read only; not run separately.
**Fix:** blind one limb at a time by source replacement, as
`test_the_allowlist_comparison_is_load_bearing` does (`inspect.getsource`, replace the single
condition, assert `source.count(limb) == 1`).

### CR39-W2: The record's text before the first block is not pinned

**File:** `tests/test_demo3_debt_checkpoint.py:140-146`
**Issue:** before the first `## ` heading the parser reads only lines starting `**Status:**` and
ignores everything else.
**Input (reproduced, P7):** inserting "The developer accepted all seven groups on 2026-10-12
(recommended: treat every row as ruled)." under the status line gives `all_problems == []`.
**Fix:** add the preamble lines (status line excluded) to a second pinned digest, or to
`QUESTIONS_DIGEST`.

### CR39-W3: Follow-up questions are unpinned, and the recommendation rule has no control

**File:** `tests/test_demo3_debt_checkpoint.py:278-300`
**Issue:** `questions_digest` covers primary blocks only. The only recommendation check is the
substring `recommend`; for primary blocks it is shadowed by the digest, and no planted form names
it.
**Input (reproduced, P12):** a follow-up whose question ends "(Suggested: Accept)" gives
`all_problems == []`.
**Fix:** add a planted form `recommendation_in_a_follow_up` with its own message; widen the rule
to a small word list (`recommend`, `suggest`, `prefer`, `default`) for follow-ups.

### CR39-W4: Which rows are closed is not pinned, and any existing test closes a row

**File:** `tests/test_demo3_debt_records.py:276-292`, `:202-207`
**Issue:** a closed row needs route `check` and the name of any module-level test that exists.
The record's tally line (39-DISPOSITION.md:16) is prose and is compared with nothing.
**Input (reproduced, P3):** `TD33-01` set to `closed`, `check`, evidence
`` `tests/test_demo3_debt_pins.py::test_a_moved_recorded_figure_is_reported` `` (unrelated):
all problems functions return `[]`.
**Fix:** pin the closed row ids and, per row, the node names (a dict in the test), or at least
parse the tally line and compare it with the counted states.

### CR39-W5: Anchors of C06 and C11 to C14 can be widened to the whole file

**File:** `tests/test_demo3_debt_records.py:529-535`, `:595-599`
**Issue:** only C01 to C05 have their anchor pinned. An anchor of `-` searches every line.
**Input (reproduced, P2):** C13 carrying the R35-G4 selection text is refused under
`## R35-G6` and passes with the anchor set to `-`.
**Fix:** extend the pinned anchor table to every cite that has one (C06, C11 to C14).

### CR39-W6: A share leg with a non-literal host is not seen

**File:** `tests/test_demo3_debt_security_rows.py:83-112`
**Threat row:** T-39-22
**Issue:** `host_sites` counts a host only when it is a string constant. A `host=` keyword or
default whose value is a name, a positional host, an f-string or concatenated share path and a
forward-slash share path are skipped without a problem.
**Input (reproduced, P9):** `value = share("p", host=REMOTE)`, `def share(path, host=REMOTE)`,
`share("p", "10.0.0.5")`, `f"\\\\{h}\\c$\\x"`, `"\\\\" + "10.0.0.5" + "\\c$"` and
`"//10.0.0.5/c$/x"` each give `host_sites == []` and no problem. `HOST_FLOOR = 6` equals today's
count, so retargeting an existing literal leg through a name is caught by the floor; a new leg is
not.
**Fix:** report any `host` keyword or default whose value is not a string constant, and any
`JoinedStr` or `BinOp` whose first constant starts with two backslashes.

### CR39-W7: A baseline blob that holds CR skips the on-disk comparison

**File:** `tests/test_demo3_debt_security_rows.py:142-144`
**Threat row:** T-39-23
**Issue:** `if no_cr and disk... != baseline` makes the disk comparison conditional on the
baseline being LF-only; otherwise no comparison is made at all.
**Input (reproduced, P9):** baseline and head `b"one\r\ntwo\n"`, disk `b"weakened\n"`:
`sweep_module_problems == []`. Latent: the four real baseline blobs hold no CR (checked).
**Fix:** compare raw bytes when the baseline holds CR, as
`test_the_uat_record_is_tracked_and_unchanged` does (`tests/test_demo3_debt_pins.py:229-231`).

### CR39-W8: A renamed reference to `read_blob_bytes` is not a read site

**File:** `tests/test_demo3_debt_reader_callers.py:116-150`
**Threat row:** T-39-21
**Issue:** a site is a call whose callee name is literally `read_blob_bytes`.
**Input (reproduced, P10):** `read = reader.read_blob_bytes` then `read(b)`;
`from ... import read_blob_bytes as rbb` then `rbb(b)`; `getattr(reader, 'read_blob_bytes')(b)`;
`functools.partial(reader.read_blob_bytes, ...)(b)`: each gives no site and no problem.
**Fix:** treat every `ast.Name`/`ast.Attribute`/string-constant reference to `read_blob_bytes`
and every `alias.name == "read_blob_bytes"` as a site of its enclosing function.

### CR39-W9: `_file_sha256` normalises with no guard, unlike `_on_disk_matches_blob`

**File:** `tests/demo3_run_request_gate.py:976-978`
**Threat row:** T-39-28
**Issue:** the builder hunk refuses to normalise against a blob that holds CR
(`tests/demo3_run_request_ruling_builder.py:609-613`, and that guard is tested). The gate hunk
replaces CRLF unconditionally, has no blob to compare with, and its control
(`test_a_changed_request_or_draft_moves_the_header_digest`) changes `e` to `E` only.
**Input (reproduced, P11):** `a\nb\n`, `a\r\nb\r\n` and `a\r\nb\n` all hash to `911169ddaaf1...`;
a lone CR and `\r\r\n` move the digest. So the header digest no longer distinguishes a request or
draft whose committed blob itself held CRLF from its LF form. Latent: the request, draft and gate
record blobs at HEAD hold no CR (checked), and for an LF-only blob the LF-form digest equals the
raw blob digest. On the builder side, mixed endings on disk pass against an LF blob
(`_on_disk_matches_blob(b"a\r\nb\n", b"a\nb\n")` is `True`); a lone CR, `\r\r\n` and any
CR-bearing blob do not. No caller outside the gate module uses this `_file_sha256`: its only
callers are `_skeleton_header` lines 983-984; the like-named functions in
`demo3_run_request_packet.py:332` and `demo3_fixture_run_schema_builder.py:187` are separate and
still raw.
**Fix:** add a test that the request and draft blobs at HEAD hold no CR (the precondition the
normalisation relies on), and CR cases to the header control.

## Info

### CR39-I1: The disposition record calls a commit id a blob

**File:** `.planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md:82`
**Issue:** row TD35-01a says "blob `4d513112819fcb21d9eebad0811b31c69cd61e1c`". `git cat-file -t`
reports that object as a commit. The blob is `b676614dc317b1b1cf6023f4cfcaae127b1ed18c`, which is
what `tests/test_demo3_debt_pins.py:52` pins. No test reads this cell.
**Fix:** correct the word or the id in the record's next edit.

### CR39-I2: Row TD38-01b may understate what stays checkout-dependent (unconfirmed)

**File:** `.planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md:107`
**Issue:** read only. `tests/demo3_run_request_packet.py:332` still hashes raw working-tree bytes
(used at lines 441, 455, 485, 583, 690, 717), and `tests/test_demo3_run_request_packet.py:192`
compares a fresh render with the committed packet. On a CRLF checkout those digests would move.
The row lists two tests in the ruling-record file only. Not run on a CRLF checkout.

### CR39-I3: Several negative controls assert only that some problem exists

**File:** `tests/test_demo3_debt_records.py:658-659` (five citation forms), `:421`;
`tests/test_demo3_debt_checkpoint.py:822-826` (six ruled-row cases);
`tests/test_demo3_debt_pins.py:170` (four section edits)
**Issue:** by reading, each plant reaches the intended rule today, but the assertion would still
pass if another rule caught it first.
**Fix:** assert a message fragment per form, as `PLANTED_FORMS` does.

### CR39-I4: `BUILDERS` is a hand-kept list

**File:** `tests/test_demo3_debt_closure_allowlist.py:38-46`
**Issue:** it equals `tests/demo3_run_request_*.py` today (7 files, checked), but no assertion
ties it to the glob. This is the G4 pattern that D39-01 closed for the seam list.

### CR39-I5: The derived-name spelling sweep has no control

**File:** `tests/test_demo3_debt_seam_and_schema.py:123-131`
**Threat row:** T-39-06
**Issue:** the test works only because `name_spelling_problems` reads `SEAM_MODULE_NAMES` at call
time (`tests/test_demo3_seam_isolation.py:187`, confirmed). No planted file shows that a Phase 38
stem is reported under the patched set, so a later refactor of the seam file could return the
sweep to four names without a failure.

### CR39-I6: Two limbs of `_commit_problem` have no planted case

**File:** `tests/test_demo3_debt_checkpoint.py:751-753`, `:762-765`
**Issue:** "cannot be read" and "has structural problems" are never exercised.

### CR39-I7: The records and checkpoint tests read blobs through an unbound helper

**File:** `tests/test_demo3_debt_records.py:91`, `tests/test_demo3_debt_checkpoint.py:341`, `:772`
**Issue:** `rb.blob_bytes_at` is in `RECORDS_ONLY` (no digest bound), so a replace ref would
change the audit blob or a cited blob these tests read. Accepted in the plans as T-39-25 and
T-39-80; stated here so the limit is attached to the citation checks by name.

### CR39-I8: One new test in the checkout-independence file depends on the checkout

**File:** `tests/test_demo3_debt_checkout_independence.py:169-170`
**Issue:** `test_the_ruling_record_bytes_are_unmoved` hashes the raw on-disk record. Consistent
with the existing `b"\r" not in raw` assertion, but it is a fourth such assertion and row TD38-01b
counts three.

### CR39-I9: The shipped-records pin compares committed trees only

**File:** `tests/test_demo3_debt_pins.py:196-205`
**Issue:** an uncommitted working-tree edit to a Phase 33 to 38 record is not seen until it is
committed. By design; noted because D39-22's wording is "byte-unchanged".

### CR39-I10: No unquoted acceptance was found in the three records

**Issue:** checked by reading. The checkpoint record is unruled throughout. The disposition
record's twelve `ruled` rows all route to citations; the quotes for C06, C09, C10 and C11 to C14
were read in their blobs and are on the lines the record says. Rows TD35-06a/b rest on the option
text the developer selected, and row TD38-07a on a relayed copy; both are stated in the record
(T-39-42 is an accept row). The hand-off's quoted SCOPE line and its two quoted assertions exist
in their sources, but no test checks them (`handoff_problems` reads node ids and two headings
only).

### CR39-I11: `subprocess` and `os` are on the allowlist

**File:** `tests/test_demo3_debt_closure_allowlist.py:72-87`
**Issue:** a builder can reach the network through a child process without a new import. The
file's docstring says run-time behaviour is not checked; noted for completeness.

## Hermeticity

No network use and no write outside `tmp_path` was found by reading. The tests glob `tests/`, but
no `tests/demo3_*.py`, `tests/test_demo3_*.py` or `tests/test_demo2_*.py` file is untracked
(checked with `git ls-files --others`), so the stem floor of 28 and the 11 reader sites do not
rest on untracked files. `tests/suite_shards.json` gains the eight new files in one shard in
sorted position; the partition test was not run.

## Mitigate rows checked against their tests

| Row | Named check | Exists | Result |
|-----|-------------|--------|--------|
| T-39-05 | `test_no_src_closure_reaches_...`, `test_every_tests_side_demo3_module_is_in_the_banned_set`, `test_a_module_missing_...` | yes | Holds by reading; each stem is planted and the leg blinds one stem |
| T-39-06 | `test_no_src_file_spells_any_tests_side_demo3_module_name` | yes | Holds today; no control (CR39-I5) |
| T-39-07 | `test_the_entry_acquisition_output_is_valid_under_its_schema` and control | yes | Holds by reading |
| T-39-08 | one-off command; test in 39-06 | n/a | See T-39-36 |
| T-39-10 to T-39-16 | `test_the_phase_38_builders_import_closure_is_allowlisted` and plants | yes | Fails open for the package init (CR39-C7) |
| T-39-17 | plant `dynamic_in_sibling` | yes | Holds by reading |
| T-39-18 | `test_the_allowlist_comparison_is_load_bearing` | yes | Holds; one limb is blinded |
| T-39-20 | `test_a_planted_replace_ref_...`, `test_every_reader_caller_binds_its_blob_digest` | yes | Partial as the row itself says: structural only; a comparison unrelated to the digest passes (P10) |
| T-39-21 | same, and `test_a_caller_without_a_binding_is_reported` | yes | Renamed references pass (CR39-W8) |
| T-39-22 | `test_the_loopback_legs_address_only_loopback_hosts` and plants | yes | Non-literal hosts pass (CR39-W6) |
| T-39-23 | `test_the_four_existing_sweep_modules_are_unchanged_since_phase_37` | yes | Holds for the real LF-only blobs; CR-bearing baseline skips (CR39-W7) |
| T-39-26 | `test_the_on_disk_checkpoint_comparison_is_checkout_independent` | yes | Holds by reading |
| T-39-27 | `test_the_skeleton_header_digests_are_checkout_independent` | yes | Holds by reading |
| T-39-28 | four tests in the checkout file | yes | Builder side holds; header side has no CR control (CR39-W9) |
| T-39-29 | `test_the_ruling_record_bytes_are_unmoved` | yes | Holds by reading (CR39-I8) |
| T-39-30, T-39-31 | acceptance commands | n/a | Not checked: one-off commands, not tests |
| T-39-33 | `test_the_cited_scope_amendment_section_is_pinned` and controls | yes | Holds by reading |
| T-39-34, T-39-40 | `test_the_shipped_records_of_phases_33_to_38_are_unchanged` | yes | Holds for committed trees (CR39-I9) |
| T-39-35 | `test_the_uat_record_is_tracked_and_unchanged` | yes | Holds; blob id confirmed against HEAD |
| T-39-36 | `test_the_manifest_recorded_figures_equal_the_base_blob` | yes | Holds by reading |
| T-39-38 | `test_cited_rulings_match_their_source_bytes` | yes | Fails open (CR39-C5, CR39-C6) |
| T-39-39, T-39-44 | `test_every_audit_item_is_dispositioned_exactly_once` and controls | yes | Fails open for an empty Leaves cell (CR39-C4); ran green on the real record |
| T-39-41 | C01 to C05 from the gate blob | yes | File, commit and anchor pinned; quote cell not pinned (CR39-C5) |
| T-39-45 | `test_closed_rows_name_existing_test_nodes` | yes | Proves existence only (CR39-W4) |
| T-39-46 | `test_cited_rulings_match_their_source_bytes` and plants | yes | Fails open (CR39-C5); anchors widen (CR39-W5) |
| T-39-47 | `test_the_handoff_names_the_authorizes_nothing_test` | yes | Holds; ran green |
| T-39-48 | `test_the_superseding_statements_rest_on_measured_facts` | yes | Holds by reading; ran green |
| T-39-50 | acceptance command | n/a | Not checked |
| T-39-52 | `test_the_checkpoint_record_states_its_own_status` | yes | Follow-up Accept with status NOT PERFORMED passes (CR39-C2) |
| T-39-53 | `test_each_checkpoint_question_names_exactly_its_groups_ids` and plants | yes | Holds for primary blocks |
| T-39-54, T-39-61 | `test_the_checkpoint_questions_are_pinned` and plants | yes | Holds for primary blocks; preamble and follow-ups unpinned (CR39-W2, CR39-W3) |
| T-39-55 | `test_the_decisions_question_quotes_the_seven_from_the_source_blob` | yes | Holds; the seven source bullets were read in the blob |
| T-39-56 | `test_a_checkpoint_bound_row_reads_ruled_only_after_an_accept` | yes | Fails open (CR39-C1, CR39-C2) |
| T-39-58 | blocking human checkpoint | n/a | Not performed; the record says so, which is correct |
| T-39-59 | `test_the_gate_plan_is_not_autonomous_and_blocks_on_a_human` | yes | The plan check holds; the row's NOT PERFORMED clause does not (CR39-C2) |
| T-39-60 | the two checkpoint tests over the ruled record | yes | Fails open for a fence break-out (CR39-C3) |
| T-39-62, T-39-63 | gate-time commands | n/a | Not checked: they run at the checkpoint |

## Not covered by this review

- Six of the eight test files were not run under pytest (seam and schema, closure allowlist,
  reader callers, security rows, checkout independence, pins). Their modules were imported and
  their functions called in the probes, except the seam and schema file and the pins file, which
  were read only.
- The task bodies and one-off acceptance commands of plans 39-02 to 39-10 (T-39-30, 31, 50, 62,
  63) were not executed.
- The helpers the tests reuse (`demo3_schema_checks`, the launcher tests' `_store_blob` and
  `_replace_ref`, `import_closure`) were not reviewed beyond the lines the new tests call.
- No CRLF checkout was made, so CR39-I2 is unconfirmed.

---

_Reviewed: 2026-10-12_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
