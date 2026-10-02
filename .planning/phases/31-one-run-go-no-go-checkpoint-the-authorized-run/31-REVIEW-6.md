---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
reviewed: 2026-10-02T01:15:44Z
depth: deep
scope: commit dc86b7c134 (the round-5 fix of the DI-31-SUITE-01 assertions); confirmation review
files_reviewed: 2
files_reviewed_list:
  - tests/test_aa4_run_record_sink.py
  - tests/test_demo1b_run.py
findings:
  critical: 0
  warning: 1
  info: 5
  total: 6
status: issues_found
---

# Phase 31: Code Review Report 6 -- confirmation of the round-5 fix

**Reviewed:** 2026-10-02T01:15:44Z
**Depth:** deep
**Files Reviewed:** 2 (commit `dc86b7c134` only)
**Status:** issues_found

Finding IDs carry the prefix `P31R6-`. Written outside the repository at the coordinator's
instruction, because a full-suite run was in progress; no pytest was run for this review and no
file in the repository was written.

## Summary

All eight findings the fix claims to close are closed. Every round-5 probe that returned "clean"
for a dirty tree now reports it or raises. The real helpers have no new fail-open shape that I
could find. The diff changes no assertion that existed before `a76ee120c9` beyond the three the
ruling named. The two real-tree pins bind: I recomputed the state digest independently and it
equals the pinned value.

One Warning remains, and it is about the controls, not the helpers. On Windows the link control
makes junctions only, so the symlink half of `_is_link` -- the half round 5's WR-03 was actually
about -- is not pinned by any test on the platform the suite runs on. Three mutants in that area
survive all three controls and the real-tree assertions. The author's "17 disarm mutants, no
survivors" is true of the seventeen tried; it does not hold for the set below.

## Answers to the four questions

### 1. Is each claimed finding closed?

| Finding | Closed | Evidence (out-of-repo probe, Python 3.12.10) |
| --- | --- | --- |
| P31R5-WR-01 | yes | `S2 absent==empty state: False`; an empty root is `[('.', 'directory')]`. An unlistable root and an unlistable `retained_responses` both raise `PermissionError` instead of reading as empty. |
| P31R5-WR-02 | yes | Empty root, empty `demo1a_runs`, and a run directory with no package each report `demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json`. |
| P31R5-WR-03 | yes | Directory symlink at `demo1a_runs`, at the run directory and at the root; dangling junction and dangling symlink at the root and at the run directory; dangling and resolving file symlinks beneath the run; `package.json` itself a symlink to matching bytes: all reported, none followed. |
| P31R5-WR-04 | yes | A stray file or empty directory inside the run directory changes the state and its digest. On the real tree the state digest is `bf72b537aab0b8733ffd8c24765dd49ef3c725a35ed2925048e13af5edde25a7`, equal to `_AUTHORIZED_EVIDENCE_STATE_SHA256`; 29 entries; kinds are only `directory` and file digests; the predicate returns `[]` against `_AUTHORIZED_PACKAGE_SHA256`. |
| P31R5-WR-05 | yes | The four round-5 survivors are killed: file at `demo1a_runs` (m8), size instead of digest (m4), nested files omitted (m22). The fourth, the unpinned symlinked-root arm, is replaced by a different gap; see P31R6-WR-01. |
| P31R5-WR-07 | yes | `predicate(None): False`; the old predicate name has 0 uses left and the new one 9. See P31R6-IN-05 on who decided it. |
| P31R5-IN-01 | yes | The root is `Path(__file__).resolve().parents[1] / "evidence"` and resolves to `C:\temp\standars\hayes-verify\evidence`. See P31R6-IN-03. |
| P31R5-IN-04 | yes | The state holds `(path, kind)` strings; a file's kind is its sha256. No evidence bytes can reach a failure message. |

### 2. New fail-open shapes, weakened checks, pins that do not bind

None found in the helpers as written. Specifically checked: absent root (accepted, as it must be
for a gitignored path); the `evidence_after == () or ...` short-circuit (reachable only for an
absent root); a link or non-directory at each of the three authorized directory positions; case
differences (reported, fail-closed); the record predicate against `None`, `b""`, the on-disk
record (`True`) and its CRLF form (`False`).

Both real-tree pins bind where the package exists. The package digest is the one the developer's
run printed (`31-06-SUMMARY.md:58`), and the file on disk hashes to it. The state digest is an
agent measurement taken about three hours after the run; see P31R6-IN-04 for what corroborates
it.

NTFS alternate data streams remain invisible (`S11 alternate data streams detected: False`). That
is round 5's IN-02, carried and disclosed.

### 3. Does the diff change any assertion that existed before `a76ee120c9`?

No. `git diff a76ee120c9^ dc86b7c134` removes exactly five lines across the two files: the three
ruled assertions (`assert Path("evidence").exists() is False`, `assert real_record_before is None`,
`assert not _REAL_RECORD_PATH.exists()`) and the two comment lines above two of them. Every other
changed line was added by `a76ee120c9`. The pre-existing `assert Path("pyproject.toml").is_file()
is True` is untouched. The author's claim holds.

### 4. Surviving mutants

Twenty-seven mutants of the new sink helpers were applied in memory and each of the three
controls was called directly. Nineteen are killed by a control. Of the eight that pass all three
controls, one is killed by the real-tree pin on this machine (m15), five were measured against
the real tree and are not killed, and two (m5, m26) were not measured against it.

| Mutant | Controls | Real-tree assertions here | Weight |
| --- | --- | --- | --- |
| m1 `_is_link` drops `is_symlink()` | pass | green | real: see WR-01 |
| m12 a dangling-link root reads as absent | pass | green | real: see WR-01 |
| m21 only a link that resolves to a directory counts as a link | pass | green | real: see WR-01 |
| m5 the predicate ignores kind `other` | pass | not measured | low: see IN-01 |
| m20 `other` is classified as `directory` | pass | green | low: see IN-01 |
| m13 the state is not sorted | pass | green | equivalent on this tree: see IN-01 |
| m26 the package digest is compared by its first 8 hex digits | pass | not measured | low: see IN-01 |
| m15 the state digest ignores the path | pass | red (pin mismatch) | killed here only |

Killed by a control: junction arm dropped (m2); `is_dir` tested before the link (m3); size instead
of digest (m4); link beneath the run accepted (m6, m25); a non-directory accepted at the root, at
`demo1a_runs`, at the run directory (m7, m8, m9); package check removed or applied only when
present (m10, m11); digest ignores the kind or is constant (m14, m16); an empty root reads clean
(m17); links descended into (m18); prefix without the separator (m19); nested files omitted (m22);
any `demo1a_runs` child accepted (m23); a file's first byte not hashed (m24); the root entry
omitted (m27).

The record predicate has three shapes (`None`, wrong content, the committed blob) and the control
pins all three; the author's R1 to R3 cover them and I did not find a fourth.

## Narrative Findings (AI reviewer)

## Warnings

### P31R6-WR-01: On Windows the link control exercises junctions only, so the symlink arm is unpinned

**File:** `tests/test_aa4_run_record_sink.py:109-110`, `:129`, `:172-179`, `:336-384`
**Issue:** `_make_directory_link` (`:172-179`) creates a junction on Windows and a symlink
elsewhere, and `test_the_real_evidence_check_reports_a_link_and_never_follows_it` builds every one
of its four cases with it. Each case is also a directory link that resolves. So on the platform
this suite runs on, three behaviours of the fix have no test:

- **The `is_symlink()` half of `_is_link`** (m1). With it removed, a directory symlink beneath the
  run directory is followed: the probe shows `.../more/hidden.json` entering the state and
  `offenders=[]`. A file symlink beneath the run is hashed through and also gives `offenders=[]`.
- **A link that does not resolve to a directory** (m21): a file symlink or a dangling link. With
  `_KIND_LINK` returned only when the link resolves to a directory, a file symlink beneath the run
  gives `offenders=[]`.
- **A dangling link at the root** (m12, `:129`). With the `_is_link` guard removed, a dangling
  symlink at the root reads as `()`, i.e. absent and clean.

Round 5's WR-03 was a symlink finding: resolving junctions were already traversed and reported
before the fix, and the reproduction that returned "clean" was `os.symlink`. The control added to
close WR-03 therefore pins the junction arm, which the fix also needed, but not the arm the finding
reproduced. The control's docstring (`:337-338`) says "a junction or symlink". The fix report's
limits say only that "the non-Windows arm was not run".

The helpers themselves are correct: every symlink shape above is reported by the code as
committed. This is a control that passes with the helper broken, not a broken helper, and nothing
in the real tree is a link, so the real-tree pins do not catch these mutants either.
**Verified:** yes. m1, m12 and m21 each pass all three controls (`['pass', 'pass', 'pass']`) and
leave the real tree's digest and predicate green. Against scratch trees:
`directory symlink beneath the run, m1: offenders=[]` with `more/hidden.json` in the entries;
`file symlink beneath the run, m1: offenders=[]`; `file symlink beneath the run, m21: offenders=[]`;
`dangling symlink at the root, m12: offenders=[] entries=[]`. The unmutated helper reports all
four. This account can create symlinks without elevation.
**Fix:** add a symlink arm to the link control that does not depend on the platform branch, and
say so when it cannot run rather than passing silently:

```python
def _make_symlink_or_skip(target: Path, link: Path, *, directory: bool) -> None:
    try:
        os.symlink(target, link, target_is_directory=directory)
    except OSError as error:
        pytest.skip(f"this account cannot create symlinks: {error}")
```

and, in a separate test so the junction cases above still run where symlinks cannot be made: a
directory symlink beneath the run directory (asserting the target's file is not in the state), a
file symlink beneath the run directory, a dangling link beneath it, and a dangling symlink at the
root asserting `((".", "link"),)`. A dangling junction at the root needs no privilege on Windows
(create the junction, then remove its target) and would pin `:129` even where the skip fires.
These are additions to controls `dc86b7c134` introduced; no ruled or pre-existing assertion
changes.

## Info

### P31R6-IN-01: Four lower-value survivors

**File:** `tests/test_aa4_run_record_sink.py:113-122`, `:140`, `:160-166`, `:167`
**Issue:** (a) Nothing creates an entry of kind `other`, so removing `_KIND_OTHER` from the
predicate (m5) or classifying `other` as `directory` (m20) passes every control. On Windows a
non-link entry that is neither a file nor a directory is hard to produce, which is why this is
Info. (b) Dropping `sorted` at `:140` (m13) passes because the walk's own order happens to be
sorted for the control trees and for the real tree; it is equivalent here, not in general.
(c) Comparing the package digest by an 8-digit prefix (m26) passes because every wrong digest the
controls use differs from the first character.
**Verified:** yes for the control outcomes; m13 and m20 were also measured against the real tree
(pin still matches). m5 and m26 were not measured against the real tree.
**Fix:** optional. For (c), one assertion with `package_sha256[:-1] + "0"`-style near-miss input.
For (b), build one control tree whose creation order differs from sorted order.

### P31R6-IN-02: `Path.is_junction()` needs Python 3.12; the project declares `>=3.11`

**File:** `tests/test_aa4_run_record_sink.py:110`; `pyproject.toml:10`
**Issue:** `is_junction` was added to `pathlib` in 3.12. Under 3.11 `_is_link` raises
`AttributeError` for every path that is not a symlink, including the absent-root check at `:129`,
so all seven sink cases and the three controls would error. It fails closed. The same call already
exists at `tests/test_demo1a_run_entrypoint.py:1051`, so 3.12 is the de facto floor, and my own
round-5 suggestion used it.
**Verified:** by reading; the bound interpreter is 3.12.10 and no 3.11 was available to run.
**Fix:** none needed unless 3.11 is meant to be supported; then use `os.path.isjunction` guarded by
`hasattr`, or raise the declared floor.

### P31R6-IN-03: The watched root is the test file's repository, not the module's

**File:** `tests/test_aa4_run_record_sink.py:94`
**Issue:** `_REAL_EVIDENCE_ROOT` is derived from `__file__`. The tree the sink's shipped default
would write to is `aa4_run_record_sink.EVIDENCE_RUNS_DIR.parent`, derived from the imported
module's file. They are the same directory when the interpreter binding is right. Under the
T-1-28 shadowing they would differ, and the tripwire would watch this repository while the module
under test pointed at the sibling. D4-16 arm one in the same file (`:573-579`) uses the module's
constant, so the file now has two anchors for one tree and nothing asserting they agree.
**Verified:** by reading; the anchored root was printed as `C:\temp\standars\hayes-verify\evidence`.
`hayes_verify` was not imported by the probe.
**Fix:** one added line in the sink test:
`assert _REAL_EVIDENCE_ROOT == aa4_run_record_sink.EVIDENCE_RUNS_DIR.parent`.

### P31R6-IN-04: The state pin rests on an agent measurement; the package constant is bound by a comment

**File:** `tests/test_aa4_run_record_sink.py:98-103`
**Issue:** `_AUTHORIZED_PACKAGE_SHA256` is the developer's printed digest, but no test reads
`31-06-SUMMARY.md` to bind the constant to that line; the record pin, by contrast, has a control
that reads the committed blob. `_AUTHORIZED_EVIDENCE_STATE_SHA256` covers the 24 retained
responses, which the developer's output does not digest and which `package.json` neither names nor
hashes (0 of 24 file names and 0 of 24 digests appear in it). Their pin is what was on disk when
the fixer measured it, after several suite runs during which the earlier tripwire could not see
inside the run directory.
**Verified:** the corroboration, yes. I recomputed the digest with the extracted helper and it
equals the pin. All 25 files have modification times between `2026-10-01T22:22:33Z` and
`22:22:40Z`, against the record's `started_at_utc` of `22:22:30Z`. That is consistent with no
write since the run; it is not proof, since a modification time can be set.
**Fix:** none required. If wanted, a control asserting that the `package_sha256:` line in
`31-06-SUMMARY.md` carries `_AUTHORIZED_PACKAGE_SHA256` would give the package constant the same
kind of binding the record has.

### P31R6-IN-05: WR-07 was closed by the orchestrator, and the comment still omits the CRLF state

**File:** `tests/test_demo1b_run.py:87-99`, `:1677`, `:1706`, `:1717`
**Issue:** Round 5 marked WR-07's fix as the developer's to decide. `31-REVIEW-FIX-5.md` records
it as fixed by the orchestrator and records no ruling. The change is a tightening of assertions
`a76ee120c9` added, and it matches the ruled wording ("exactly ... the committed record"), so I do
not think it exceeds the ruling; it is noted so the developer sees that it was an agent's choice.
Separately, the rewritten comment (`:88-91`) says a tracked record "is exactly these bytes". Under
round 5's WR-06, carried, a fresh clone with `core.autocrlf=true` holds it as CRLF, which the
predicate rejects (`predicate(CRLF form): False`).
**Verified:** the predicate outcomes, yes; the absence of a ruling, by reading the fix report only.
**Fix:** developer acknowledgement of the WR-07 change; amend the comment when WR-06 is addressed.

## What was run

All out of repo, with `./.venv/Scripts/python.exe -B`; helper and control source was extracted
from the test files into memory and exercised on scratch trees under the session scratchpad, which
were removed afterwards. No pytest. No mutation of any file on disk.

| What | Result |
| --- | --- |
| Round-5 scenarios S1 to S13 against the new helpers (junctions, symlinks, dangling links, case, ADS, ACL-denied directories) | as tabled under question 1; ADS still undetected |
| 27 in-memory mutants x 3 controls | 19 killed, 8 pass all controls |
| 6 control survivors against the real tree (read-only) | m15 killed by the pin; m1, m12, m13, m20, m21 not killed |
| Real tree: state digest, predicate, entry count, kinds, modification times (read-only) | digest equals the pin; `[]`; 29; `directory` and file digests; 22:22:33Z to 22:22:40Z |
| Record predicate on `None`, `b""`, the on-disk record, its CRLF form | `False`, `False`, `True`, `False` |
| `git diff a76ee120c9^ dc86b7c134`, removed lines | the three ruled assertions and two comment lines |
| `ruff check --no-cache` on the two files (no `--fix`) | `All checks passed!` |
| Lines over 100 characters; CR bytes in the two files | none; 0 and 0 |
| sha256 of the two test files, start and finish | `b251c584...01970` and `b4aa51ed...d3819`, unchanged |
| `find evidence \| wc -l`; `git status --porcelain \| wc -l` at finish | 29; 265 |

## Not checked

- No pytest of any kind. The author's `22 passed`, `133 passed` and `302 passed` are not
  reproduced, and neither are the seventeen disarm mutants.
- Gates outside the two files were read, not run. Read for this round: the purity gate's
  network-import and key-material arms and the credential sweep's patterns (the new `hashlib`,
  `os` and function-local `_winapi` imports and the two new 64-hex constants match none of them),
  and the suite governance map (it names the sink test by path only). The coverage analyser and
  the suite lint test were not read in full.
- Non-Windows behaviour and any Python other than 3.12.10. The symlink branch of
  `_make_directory_link` was not executed.
- `m5` and `m26` against the real tree; mutants of the real-tree assertions themselves, which
  cannot be disarmed without changing the real tree.
- Hard links, long paths, concurrent writers, and reparse points other than symlinks and
  junctions.
- Whether the full suite in progress is green with this commit.
- The renamed control's old name still appears in `31-RED-OBSERVATIONS.md` and `31-REVIEW-5.md`.
  By search, the only file under `tests/` that names either document is the sink test itself,
  in comments; no phase-31 gate that checks cited test names was looked for beyond that search.

---

_Reviewed: 2026-10-02T01:15:44Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
