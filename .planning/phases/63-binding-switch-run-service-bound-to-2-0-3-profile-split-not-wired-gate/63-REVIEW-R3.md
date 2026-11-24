---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
round: 3
scope: gap plan 63-08 (diff de64820db1..5291675111; C63-8a 5291675111)
reviewed: 2026-11-24T00:00:00Z
depth: standard
files_reviewed: 1
files_reviewed_list:
  - tests/test_ems_v2_run_records_purity.py
findings:
  critical: 1
  warning: 4
  info: 3
  total: 8
status: issues_found
---

# Phase 63: Code Review Report, Round 3 (gap plan 63-08)

**Reviewed:** 2026-11-24
**Depth:** standard, plus read-only cross-reads of `src/hayes_verify/ems_v2_run_records.py` (the
pinned builder), `tests/test_aa4_launcher_purity.py:67-73,116` (`_require_in_repo`, the closure
reader), `tests/test_ems_v2_run_records.py:126-131` (the derivation test), 63-08-PLAN.md,
63-08-SUMMARY.md, 63-REVIEW-RULINGS.md § RV14-RV16, 63-REVIEW-R2.md, 63-REVIEW.md
**Files Reviewed:** 1, read in full against the diff `de64820db1..5291675111`
**Status:** issues_found

## Summary

All measurement was done in memory with `./.venv/Scripts/python.exe` (3.12.10). The builder and
the ruling record were only read. The scratch scripts are `63-R3-probe1.py`, `63-R3-probe2.py`,
`63-R3-probe3.py` and `63-R3-probe3b.py` in the session scratchpad. The purity file was run once,
by the exact command, after the process check printed 0: `59 passed in 1.27s`, exit 0.

**Baseline reproduced.** The builder's sha256 is `bedd48b5...ce9d3` and the purity file's is
`b8de37cd...7b35` (52492 B, 0 CR). The digest equals the pin, `_ruled_pin_lines` returns 1, and
every committed gate returns nothing on the committed builder. All seven route digest prefixes
equal the SUMMARY's table (8b589e34, ec2f8f3b, 9ba69ceb, 8d753805, fc387f60, c433bf20, b1e94975).
`rr.__file__` resolves to `MOD_PATH`, and the RV16 record in the working tree is byte-identical to
`HEAD`.

**The pin does not hold (CR63R3-CR-01).** `_mod_text()` always decodes the builder as UTF-8, and
`ast.parse` of a `str` ignores a PEP 263 coding declaration. The interpreter does not ignore it.
If you add `# coding: raw_unicode_escape` on line 1, a comment containing `\u000a` becomes real
code at import time. The UTF-8 parse that the pin, and every 63-07 gate, reads still sees a
comment. I re-expressed five of the seven pinned routes this way. The digest stayed equal to
`ca9abfc8...`, the runtime AST equalled the plain route's AST exactly, and hygiene, sweeps, scope,
construct and capability all returned nothing. The fix needs no re-pin: parsing the bytes, or
asserting that the source encoding is UTF-8, gives the same digest for the committed file.

**Everything else the brief asked about, refuted or confirmed:**
- **Edits that do change the digest.** Docstring, constant and `__future__` edits all change it.
- **Edits that leave the digest unchanged but cannot change behaviour.** `# type:` comments, CRLF
  and tabs leave the digest unchanged. They cannot change behaviour, and the hygiene gate catches
  CR and tab.
- **A BOM.** `ast.parse` raises on the BOM-prefixed text, so the test fails closed. The hygiene
  ASCII rule would also flag it.
- **Attributes.** No runtime-relevant field is lost by `include_attributes=False`; only line and
  column numbers are dropped.
- **File identity.** This is pinned, but by a sibling test (`:206`), not by the pin test.
- **The `.pyc` route.** It is open (CR63R3-WR-01).
- **Mutation from another module.** This is outside the 63-08 threat model as written, and only
  partly covered (CR63R3-WR-02).
- **The legs.** All of them are genuine and restore.
- **The interpreter assertion.** `BUILDER_AST_PYTHON` is honest.
- **The correction sentence.** It is attributed as agent-written, which is correct. Its claim is
  overstated (CR63R3-WR-04).
- **Lint.** `ruff check` on this one file reports "All checks passed!", and no line is longer
  than 100.

## Critical Issues

### CR63R3-CR-01: a coding declaration makes the pinned text differ from the code that runs; five of the seven pinned routes pass the pin and every gate

**File:** `tests/test_ems_v2_run_records_purity.py:60-61` (`_mod_text`), `:1163-1169`
(`_builder_ast_sha256`), and the docstring claim at `:1189-1191` that "any code edit changes the
digest"

**Issue:** The pin hashes `ast.dump(ast.parse(raw.decode("utf-8")))`. `ast.parse` on a `str` does
not apply a coding declaration, but `import` compiles the bytes and does apply it.

The `raw_unicode_escape` codec is ASCII-compatible, so the hygiene rules (ASCII, no CR, no tab,
length) all pass. It turns `\uXXXX` in a comment into real characters. The committed builder
contains no `\u` sequence, so adding the declaration alone changes nothing at runtime. That makes
the cover edit invisible.

Measured in memory:

- **P3.** I added `# coding: raw_unicode_escape` and the comment line
  `# note \u000aSTAMP = 'SMUGGLED'`. The UTF-8 digest equalled the pin. Hygiene, scope, construct,
  capability, sweeps, environment reach and first-party targets all reported nothing. Compiling
  the bytes gave `STAMP == 'SMUGGLED'`, and `build_records_bytes` produced different records
  containing `SMUGGLED`.
- **P3b.** I wrote a fully escaped `import os as _o`, which no text sweep can see. The digest
  equalled the pin. At runtime the module held `os`. That payload does not change the output, so
  `test_the_staged_records_equal_a_fresh_derivation` cannot see it either.
- **P13.** I wrote each additive pinned route as `# r\u000a<line>` comment lines.
  `cr63_wr01_module_list_append`, `cr63_wr02_exempt_self_rebind`, `rv4_nested_def_closure`,
  `cr63r2_wr01_import_as_self` and `u2_shadowed_super` all compiled. For each, the UTF-8 digest
  equalled `ca9abfc8...`, and the runtime AST had the same digest as the plain route's AST.
  Hygiene, sweeps and the capability gate on the pinned text all reported nothing. On the runtime
  text, the capability gate names `value:write_bytes`, `self-rebind` and `nested-def` where the
  route should trip them.
- **The two other routes.** `cr63r2_wr02_posonly_before_self` and `u1_unbound_init_without_super`
  rewrite or remove a line, so this plain additive form does not cover them. A smuggled
  re-definition after the class would still be additive.
- **P4.** `utf-7` and `unicode_escape` fail to compile this builder, and `latin-1` and `cp1252`
  are harmless under the ASCII rule. `raw_unicode_escape` is the working codec.

The plan's stated purpose (63-08-PLAN.md:60) is that WREC-01 "is protected against every route
that needs a builder edit". This is a builder edit that the pin does not refuse.

The acceptance leg proves that comments are ignored, and a coding declaration is a comment. The
legs are therefore consistent with the gap; they do not catch it.

**Fix:** Make the pin see what the interpreter sees. This needs no re-pin. P2 measured that
`ast.parse(MOD_PATH.read_bytes())` gives `ca9abfc8...` for the committed file and a different
digest for the smuggled one. `importlib.util.decode_source` equals the UTF-8 text for the
committed file and differs for the smuggled one. Keep `_mod_text` for the legs, and add these
lines to the pin test:

```python
import importlib.util, io, tokenize
raw = MOD_PATH.read_bytes()
assert tokenize.detect_encoding(io.BytesIO(raw).readline)[0] == "utf-8"
assert importlib.util.decode_source(raw) == _mod_text()
```

Add an eighth in-memory leg as well. The P3 text, with the declaration and a smuggled comment,
must keep the UTF-8 digest at the pin and fail the encoding assertion, so the leg shows that the
new check is what closes the gap. Hardening `_mod_text()` itself to
`importlib.util.decode_source(raw)` would also feed the decoded text to every 63-07 gate. The
`purity.import_closure` reader (`tests/test_aa4_launcher_purity.py:116`,
`read_text(encoding="utf-8")`) has the same blind spot.

## Warnings

### CR63R3-WR-01: the pin hashes the source file, but a planted `.pyc` in the ignored `__pycache__` runs instead, and no test covers it

**File:** `tests/test_ems_v2_run_records_purity.py:1163-1169`, with `:206` for the identity check

**Issue:** The question asked whether the test pins the file that actually runs.

- **What holds.** `rr.__file__` equals `MOD_PATH`. `test_the_builder_import_closure_is_allowlisted`
  asserts this through `purity._require_in_repo(...) == MOD_PATH.resolve()` (`:206`). That test
  refuses the T-1-28 sibling-worktree shadow, a same-name package directory, and an extension
  module, because each of those changes `__file__`.
- **What does not hold.** The code object can come from
  `src/hayes_verify/__pycache__/ems_v2_run_records.cpython-312.pyc`. That file exists, has flags
  0 (a timestamp pyc), and is git-ignored (`.gitignore:2`).
- **P9.** A `SourceFileLoader` was served, in memory, an unchecked-hash pyc of a modified builder,
  keyed to the real source's hash. It executed `STAMP == 'FROM_PYC'` while `__file__` equalled
  `MOD_PATH` and the source digest equalled the pin.
- **P9b.** A timestamp pyc stamped with the real file's mtime and size did the same.
- **Coverage.** Neither route edits the builder, and neither shows in `git status` or in the
  dispatch check's surface. This is outside the 63-08 threat model as written ("routes that need a
  builder edit"), and no existing test covers it.

**Fix:** Record it as an accepted or carried route, or add a runtime equivalence leg to the pin
test. For example, compile `_mod_text()` and compare `co_code` and `co_consts`, recursively by
`co_qualname`, against `rr`'s functions and methods. Also compare `rr`'s module-level `Final`
constants with the values parsed from the AST.

### CR63R3-WR-02: another module, a `.pth` file or `sitecustomize` can rebind builder attributes at import time; the only gate is a token walk that string concatenation evades

**File:** `tests/test_ems_v2_run_records_purity.py:1244-1262` (`_builder_name_problems`, not in the
diff)

**Issue:** This route needs no builder edit, so it is outside the 63-08/WREC-01 threat model as the
plan defines it (63-08-PLAN.md:60). I am not over-claiming it as a pin defect. Coverage today:

- **Another `src/hayes_verify` module.** `test_no_other_src_module_names_the_builder` is a
  substring walk for `ems_v2_run_records`. P10 measured that a module doing
  `importlib.import_module('hayes_verify.ems_v2_' + 'run_records').STAMP = 'X'` does not contain
  the token.
- **The builder's own first-party import target.** A rebind placed there would run inside the
  builder's own import. Only that module's own purity file governs it; this review does not cover
  it.
- **`.pth` and `sitecustomize`.** These live in the venv's site-packages, outside the repository.
  No test in this file or in the dispatch check inspects them.

**Fix:** Record this explicitly as out of scope or carried into Phase 64's threat model. If it is
kept in scope, the cheapest check is a runtime comparison at the end of the session: `rr`'s public
names and values against a fresh `exec` of the builder source in an isolated namespace, which also
covers WR-01.

### CR63R3-WR-03: the RV16 check reads the working tree, not the committed record, though the docstrings, T-63-89 and the SUMMARY all say "committed"

**File:** `tests/test_ems_v2_run_records_purity.py:1172-1174`, with the docstring at `:1173`;
`63-08-SUMMARY.md:29`; `63-08-PLAN.md:540`

**Issue:** `_rulings_text()` is `(REPO_ROOT / RULINGS_RECORD).read_bytes().decode("utf-8")`, a
working-tree read. An uncommitted `**Ruled pin value:**` line passes the test. This protected
worktree routinely carries hundreds of uncommitted paths (T-1-11), and local runs are the gate in
practice, so "needs a new committed ruling" is not what the code enforces. Today the working tree
equals `HEAD` byte for byte (P11), so there is no live defect.

The other failure modes were measured or read:
- A missing file raises `FileNotFoundError` and a non-UTF-8 file raises `UnicodeDecodeError`; both
  fail closed.
- A duplicate line counts 2 and fails closed (T-63-98).
- A CRLF re-encode still counts 1, because `startswith` ignores the trailing `\r`.
- An indented or `>`-quoted line counts 0.

**Fix:** Either read the committed blob, or correct the wording. To read it, use
`git show HEAD:<RULINGS_RECORD>` through `subprocess`. The `subprocess` module is allowed in a test
but adds a git dependency, so also assert that `git diff --quiet -- <RULINGS_RECORD>` exits 0. To
correct the wording instead, change the docstring, T-63-89 and the SUMMARY to "the ruling record
in the working tree".

### CR63R3-WR-04: 63-08-SUMMARY.md states closures that the code does not deliver

**File:** `63-08-SUMMARY.md:27-29`, `:127`, `:131-139`

**Issue:**
- **Line 27.** "pins the run-records builder by the sha256 of its parsed code" is true only of the
  UTF-8 parse, not of the code Python runs (CR-01).
- **Line 127, the correction sentence.** It says "CR63-WR-02 is now closed by the builder pin
  under RV15". P13 re-expressed the CR63-WR-02 route `cr63_wr02_exempt_self_rebind` with the
  digest unchanged, and the runtime capability gate names `self-rebind` and `value:write_bytes`.
  So the claim is overstated in exactly the way the sentence corrects 63-07 for.
- **Lines 131-139.** The threat rows T-63-80, T-63-81, T-63-82, T-63-83 and T-63-86 have the same
  problem for their routes.

The attribution is correct: line 128 marks the correction as agent-written, not ruled, and
63-07-SUMMARY.md, 63-07-PLAN.md and 63-REVIEW-RULINGS.md are unchanged.

**Fix:** Do not edit the committed SUMMARY. After CR-01 is fixed, record in the gap-closure
SUMMARY that CR63-WR-02 and the five routes were closed only once the encoding assertion landed,
and attribute that sentence as agent-written as well.

## Info

### CR63R3-IN-01: the ruled-pin line is not bound to a ruling section, and the record's path and prefix are constants in the same file as the pin

**File:** `tests/test_ems_v2_run_records_purity.py:1156-1160`, `:1177-1183`

**Issue:** Any line in the record that starts with the prefix counts, under any heading. P11
measured that `## RV99 anything` followed by the prefix line counts as 1.

The edit that changes `BUILDER_AST_SHA256` can also change `RULINGS_RECORD` or
`RULED_PIN_PREFIX` to point at an agent-written file. The plan admits that this "raises the bar;
it does not prove a human ruled it" (T-63-89). This item records the two concrete bypass shapes.

**Fix:** Optionally, require the line to fall inside a `## RV<n>` section that has an
`**Option selected (verbatim):**` line. Also pin `RULINGS_RECORD` and `RULED_PIN_PREFIX` in the
dispatch check.

### CR63R3-IN-02: the pin test depends on a sibling test for file identity

**File:** `tests/test_ems_v2_run_records_purity.py:1186-1236`, with `:206`

**Issue:** The test hashes `MOD_PATH` but never asserts that `rr.__file__` resolves there. That
assertion lives only in `test_the_builder_import_closure_is_allowlisted`. Running the pin test
alone, for example with `-k pinned`, does not check identity.

**Fix:** Add `assert Path(rr.__file__).resolve() == MOD_PATH.resolve()` as the pin test's first
line.

### CR63R3-IN-03: the module docstring was not updated for RV15 and RV16

**File:** `tests/test_ems_v2_run_records_purity.py:1-25`

**Issue:** The docstring's list of what the file proves ends with "not wired". It does not mention
the AST pin, the interpreter assertion, or the fact that the file now reads a planning record.
This is the change that T-63-98 warns the milestone closer about.

**Fix:** Add a bullet for the RV15 pin and the RV16 record check, naming `RULINGS_RECORD` as a
test input.

## Load-bearing review (confirmed)

- **The route digests.** With `_mod_text` patched, `_builder_ast_sha256` looks it up through
  `sys.modules[__name__]`, so the patch takes effect. All seven plants are built before the patch,
  so they do not compound. A constant-returning helper fails both `all(... != pin)` and
  `len(set(...)) == 7`, so the leg is genuine.
- **The seven planted routes are faithful.**
  - Three reuse the committed `ROUND4_PLANTS` edits.
  - `cr63r2_wr01_import_as_self` and `cr63r2_wr02_posonly_before_self` match 63-REVIEW-R2.md
    lines 115-116, 139 and 180-181.
  - U1 and U2 match RV9 and RV12: the `super()` line is removed, and the unbound
    `RunRecordsRefusal.__init__(json, ['p'])` call is added; U2 also adds a shadowing `def super`.
  - These legs show that the plants change the digest. They do not show that the plants leak;
    other tests carry that.
- **The comment/whitespace acceptance leg is genuine.** It applies four edits that each must match
  exactly once (`_planted` asserts count 1): a comment line, an indented comment and a blank line,
  a trailing comment, and an extra space inside the call parentheses. It then appends a trailing
  comment and asserts `commented != _mod_text()`. The digest stays at the pin. Gap: it includes no
  coding declaration (CR-01).
- **The RV16 leg is genuine.** `unruled` drops only the prefix line. The digest is still present,
  in the RV16 question text, and the count drops from 1 to 0. Both checks pass again after the
  restore.
- **The interpreter assertion is honest.** `BUILDER_AST_PYTHON == (3, 12)` runs first, so
  `ast.dump` cannot silently change format. Python 3.13 changed `ast.dump`'s default output by
  omitting empty and `None` fields. The ruling records 3.12.10, while the test checks only the
  major and minor version, which is adequate for the format.

---

_Reviewed: 2026-11-24T00:00:00Z_
_Reviewer: Claude (gsd-code-reviewer), round 3_
_Depth: standard_
