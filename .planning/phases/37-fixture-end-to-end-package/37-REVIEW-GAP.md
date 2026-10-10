---
phase: 37-fixture-end-to-end-package
review_kind: gap-closure re-review (plan 37-10)
reviewed: 2026-10-10T12:31:17Z
depth: deep
diff_base: e2090f6d78
diff_head: 89aed450cf
finding_id_prefix: CR37G-
files_reviewed: 4
files_reviewed_list:
  - src/hayes_verify/demo3_fixture_run.py
  - src/hayes_verify/fixture_package_launcher.py
  - tests/test_demo3_fixture_run_seal.py
  - tests/test_demo3_fixture_run_launcher.py
findings:
  critical: 0
  warning: 2
  info: 4
  total: 6
status: issues_found
---

# Phase 37: Gap-Closure Code Review (plan 37-10, CR37-C1 and CR37-C2)

**Reviewed:** 2026-10-10T12:31:17Z
**Depth:** deep
**Scope:** `git diff e2090f6d78 89aed450cf -- src tests` (four files, 891 insertions, 0 removed lines,
confirmed by `--numstat`), plus the certified writer, git reader and resolver as read-only context.
**Status:** issues_found (0 Critical, 2 Warning, 4 Info)

This file does not replace `37-REVIEW.md`. Finding ids here are prefixed `CR37G-`.

## Summary

No fail-open was found in either new check, and no new Critical was found inside the fix. Both
original Criticals are closed for the launcher in my judgement, with the residue the plan already
discloses and nothing beyond it.

Two Warnings. One is a regression in the safe direction that the plan does not disclose: the
network rule refuses every output location on any platform whose paths have no drive, so the entry
is now Windows-only while the repository's CI workflow runs the suite on `ubuntu-latest`. The other
is a test-adequacy gap: one of the two zero-index refusal sites has no test that fails when it is
removed, although the threat row T-37-93 names a test as its enforcing check.

No pytest was run. Two read-only probes were run with `./.venv/Scripts/python.exe` from scripts
outside the repository; each built its fake root or scratch git repositories under the session
scratch directory, removed every link it created and deleted its work directory (both printed
`cleaned True`). Neither called `run_fixture` or the 21-control resolution. The porcelain count
was 266 before this file was written.

## Warnings

### CR37G-W1: the network rule refuses every output location on a platform without drive letters

**File:** `src/hayes_verify/demo3_fixture_run.py:619-624` (called at `:643`)
**Severity:** Warning (a false refusal, never an acceptance; not disclosed)
**Reproduced:** the rule, yes, by simulation; the platform itself, no (reasoned from reading).

**Issue:** `_resolved_location_is_not_local` returns `False` only when the resolved path's `drive`
is one ASCII letter and a colon. On POSIX every `Path.drive` is the empty string, so the function
returns `True` for every path and `_output_outside_protected_trees` returns `False` for every
output. Before plan 37-10 the entry had no platform dependence in this predicate. After it,
`output_refusal` and `run_fixture` refuse every location with `OUTPUT_UNDER_PROTECTED_TREE` on Linux
and macOS.

Probe (the writer's resolution rebound in memory to return a POSIX absolute path):

```
--- POSIX shape of the network rule (a drive-less resolved form)
rule for a POSIX absolute path: True
```

**Failure scenario:** `.github/workflows/ci.yml:10,18` and `.github/workflows/validate.yml:14,35`
run `pytest -q` on `ubuntu-latest`. Every Phase 37 test that seals a document (goldens, replay,
end to end, the seal tests' own controls that expect `completed+changed`) would fail there on its
first `run_fixture` call. I did not determine how much of the Phase 37 suite was already red on
Linux before this plan (the junction helpers import `_winapi`, and the launcher tests need the
sibling checkout), so the size of the regression is not measured; what is certain is that the
shipped function went from portable to Windows-only. T-37-108 accepts three false refusals and
this is not among them; the plan's "a form with no drive at all" was written about a stripped
volume-GUID string.

**Fix:** either decide it and write it down (add the platform to T-37-108 and to § Carried for the
developer, and state in the module docstring that the entry requires Windows), or make the rule
platform-aware, for example:

```python
def _resolved_location_is_not_local(output_directory: Path) -> bool:
    resolved = writer._normalised(Path(output_directory))
    if not isinstance(resolved, PureWindowsPath):
        return False  # no share namespace in the path text; identity and text decide
    drive = resolved.drive
    return not (len(drive) == 2 and drive[1] == ":" and drive[0].isascii() and drive[0].isalpha())
```

The second form needs its own leg and a ruling, because a POSIX network mount then relies on
identity alone. Recording the Windows-only requirement is the smaller change.

### CR37G-W2: the zero-index refusal at a walked location is enforced by no test

**File:** `src/hayes_verify/demo3_fixture_run.py:612`; test at
`tests/test_demo3_fixture_run_seal.py:1248-1255`
**Severity:** Warning (test adequacy; the production line is correct today)
**Reproduced:** yes.

**Issue:** step (4) of the plan ("return `True` when any identity read in (1) or (2) has `st_ino`
equal to 0") is implemented at two sites: `:605` for the protected directories and
`:612` (`or found[1] == 0`) for the walked locations. The committed stub `zero_identity` returns
`(next(counter), 0)` for every path, the protected directories included, so the function returns at
`:605` and never reaches `:612`. Removing `or found[1] == 0` leaves
`test_an_identity_that_cannot_be_read_is_refused` green. The test's own comment says "only step (4)
can refuse", which is true, but only the first of its two sites is exercised. T-37-93 cites this
test as the enforcing check for "an identity that cannot be read is treated as not protected".

Probe (the mutant is built in a copy of the module namespace; the module is untouched):

```
--- zero-inode at a walked location only (line 612) versus the committed test stub
mutant under the committed stub (every identity has index 0): True
mutant, zero index only at walked locations: False
committed code, zero index only at walked locations: True
```

The case is real, not synthetic: on this machine `os.stat` of a path that cannot be opened falls
back to directory-entry data and reports no identity (`stat C:\pagefile.sys dev 0 ino 0`).

**Fix:** add one reading to that test, additive: a stub that returns the real identity for
`<root>/evidence` and `<root>/generated` and `(next(counter), 0)` for everything else, asserting
`refused:OUTPUT_UNDER_PROTECTED_TREE` and no file written, with its own disarm (the same stub
returning a distinct non-zero index reads `completed+changed`).

## Info

### CR37G-I1: a second git-blob-id function, without `usedforsecurity=False`

**File:** `src/hayes_verify/fixture_package_launcher.py:70-72`, called at `:102`
**Issue:** `demo1a_adoption_manifest.git_blob_id` (`demo1a_adoption_manifest.py:238`) already
computes the same value with `hashlib.sha1(..., usedforsecurity=False)`. The launcher's copy omits
the flag. On an interpreter whose OpenSSL refuses SHA-1 for security use, `hashlib.sha1` raises
`ValueError`; the call at `:102` is outside the `try` of `_authority_bytes_bound`, and the check is
outside the `try` of `resolve_real_applicability`, so it leaves `main` as a traceback. Nothing is
written on that path (it is before `entry.run_fixture`). Reasoned from reading; the python.org
Windows build used here does not restrict SHA-1. Probe: the function agrees with
`git hash-object --no-filters --stdin` on six inputs (empty, LF, CRLF, 768 binary bytes, a UTF-8
BOM, a single NUL), so the header is exactly `blob <decimal length>\0`.
**Fix:** pass `usedforsecurity=False`, and consider one shared function. The reader's docstring
sentence "No shipped module computes a blob id from local bytes" (`demo1a_git_reader.py:34`) was
already scoped by D20-18; the launcher hashes object-store bytes, not working-tree bytes, and adds
no verb, so I read it as inside that ruling. Worth one line in the carried items so the developer
sees a second shipped site.

### CR37G-I2: the shape guards of `_citations_bound` hold but no test exercises them

**File:** `src/hayes_verify/fixture_package_launcher.py:75-91`
**Issue:** the docstring promises "Never raises" and the plan promises "exactly one citation". The
committed tests reach this function only with resolver-built records (blob differs, or all good).
A mutant that drops `len(citations) != 1`, the `isinstance` guards or the empty-mapping guard
survives the suite. Probe over 25 malformed shapes: every one reads `False` and none raises
(`None`, empty dict, a list of records, record `None`, citations missing / `None` / empty / tuple /
dict / str, a citation that is a string or `None`, a duplicate citation, an extra key, a missing
key, blob id in upper case, with a trailing space, with a trailing newline, as bytes, as int, as
`None`, another pin, another path, one bad record among good ones). One good record and 21 good
records read `True`; the count of 21 is enforced later by the entry's `document_kind_of`, which
reads exactly the bound control ids, and the launcher builds its mapping from the same binding
table.
**Fix:** one parametrised test over a handful of those shapes.

### CR37G-I3: the forged repositories all answer for the pin through a replace ref

**File:** `tests/test_demo3_fixture_run_launcher.py:799-838`
**Issue:** repositories A, B, C and D use `refs/replace/<pin>`. That is not the only way a
repository can answer for an object id it does not hold. Probe: a zlib-valid loose object file
stored under the bound blob id with other content is returned by the certified reader unverified,
with no replace ref anywhere:

```
reader over a mislabelled loose object returned b'{"forged": true}\n' (git did not refuse)
mislabelled loose object under the bound id  False  (0.03 s)
```

The content check refuses it, so this is not a hole: both launcher checks are independent of the
mechanism. It is recorded because the tests would not notice a future change that special-cased
replace refs (for example, a later fix at the reader that sets `core.useReplaceRefs=false` and then
drops the launcher's re-hash as redundant).
**Fix:** one more repository in the fixture (a mislabelled loose object under the bound id, tree
naming the bound id), expected halves `(True, False)`.

### CR37G-I4: an ancestor that cannot be opened is refused with the protected-tree code

**File:** `src/hayes_verify/demo3_fixture_run.py:577-584`, `:612`
**Issue:** two edges of `_identity_of`, both in the safe direction. (a) When a walked ancestor
cannot be opened for attributes, CPython falls back to directory-entry data with index 0 (measured
on `C:\pagefile.sys`), so a legitimate output below a directory with a restrictive ACL is refused
with `OUTPUT_UNDER_PROTECTED_TREE`. This is the same class as T-37-108's "a filesystem that
supplies no file identity", with a different cause; T-37-108's wording does not cover it.
(b) `FileNotFoundError` is treated as "nothing exists there" and the location is skipped. CPython
maps several Windows errors to it besides the two not-found codes (reasoned from reading, not
measured). I could not construct a case where a skipped location is the protected directory while
the output exists and is writable: every ancestor's spelling is shorter than the output's own, and
the output must itself be a readable directory for the next check to pass.
**Fix:** none needed for (b). For (a), widen T-37-108's sentence.

## The seven questions

1. **Fail-open on any input.** None found. `_citations_bound`: see CR37G-I2. `_authority_bytes_bound`
   (probe): a directory that is not a repository, an absent path, `None`, an int, a root containing
   a NUL character, an empty repository, a replaced bound blob and a mislabelled loose object all
   read `False`; the real checkout and a scratch repository holding the genuine bytes read `True`.
   Exceptions that are not caught and leave as a traceback, all before any write:
   `subprocess.TimeoutExpired` (carried, CR37-W4) and the `ValueError` of CR37G-I1.
   `_identity_reaches_protected`: `OSError` and `ValueError` refuse; an index of 0 refuses at both
   sites (the second untested, CR37G-W2); a protected directory that is itself a link is followed
   by `stat`, which is the intent; a root that is not a path is refused by the existing
   `_is_path_like` guard before the new lines. Any other exception type propagates out of
   `_first_output_refusal`, which runs before any fixture is read, so it cannot become an
   acceptance or a write.
2. **Order and placement.** Both new entry checks sit inside the existing `try` and each returns
   `False` on its own; an exception in the first cannot fall through to `return True`. In the
   launcher `not A or not B` short-circuits to the refusal (probe: with empty citations the content
   check was called 0 times and `EMS_AUTHORITY_NOT_BOUND` was raised). Nothing is written before
   the launcher checks: `output_refusal` only reads, and the reader passes `--no-optional-locks`.
   `main` reaches `entry.run_fixture` only through `resolve_real_applicability` returning. The
   `globals()[...]` lookups resolve to the module's own definitions unless something rebinds them
   in process; no src line does, so no production path is disarmed by the indirection.
3. **The re-hash.** Header exact (CR37G-I1 probe). The reader returns `subprocess` stdout bytes
   with no decoding; probe with `core.autocrlf=true` and a CRLF payload containing 0x1A: `bytes
   identical True rehash equal True`. The comparison is `==` between two 40-character lower-case
   hex strings. The constant is tied to the committed record by
   `test_the_bound_authority_blob_is_the_committed_basis` (`:1006`), which also ties the pin and the
   path and asserts the launcher source holds exactly one 40-hex constant; the committed record
   holds the same value at `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json:3`. One caveat, carried
   and correctly so: the re-hash is over a 22nd read, not over the bytes the 21 resolver calls
   consumed.
4. **Residual routes.** None beyond the accepted one. I traced what reaches a record:
   `_read_admitted_authority` builds the citation from the constant pin, the constant path and the
   tree's blob id, and the document from that blob's bytes; `resolve_control_applicability` takes
   the control id from the binding table and `target_classification=None`. No field derives from
   the commit object, its parents, its message or any other tree entry. `EMS_CONTROL_CATALOG_PATH`
   is declared in the resolver and read by nothing on this path. The profile, the vocabulary and
   `ems_pin` in the sealed document come from this repository's committed records, not from the
   EMS root. A symlink-mode entry at the authority path gives an empty citation list and is
   refused. The accepted case therefore generalises harmlessly: any mechanism that makes the pin
   answer (replace ref, mislabelled loose commit or tree, alternates) either yields the bound blob
   id over genuine bytes, which is the golden, or is refused.
5. **Regressions.** Measured, all `None` (accepted): a plain local directory, a lower-case drive
   letter, an all-upper-case spelling, the `\\?\C:` form, a non-ASCII name, a 461-character path in
   plain and extended form, a path through a junction to an ordinary directory, the 8.3 short form,
   and the volume-GUID spelling of an ordinary directory. Cost: 2.8 ms per `output_refusal` call
   on a local path; 0.04 s for the content check on the real checkout. No forbidden call name or
   import was added (the launcher sweep matches attribute names exactly; `read_blob_bytes` is not
   one of the six). No existing line changed. Not measured, reasoned only: a `subst` drive, a
   OneDrive-redirected folder. The one regression found is CR37G-W1.
6. **Test adequacy.** The citation and content legs each disarm the check that refuses (C is
   `(False, True)`, B is `(True, False)`), so neither hides the other. The identity, resolved-form
   and network legs are disjoint by construction even when the share is unreachable: blind-text
   local plants cannot be refused by the network rule, and the nonexistent-share plant runs against
   a root with no protected directory. Every plant is under a fake root in `tmp_path`; with a
   predicate broken the writes land there. The drive-less reading cannot write under the working
   directory either: its stub returns a distinct path on every call, so the certified writer's own
   confinement refuses. Links are registered after creation (`:119`, `:987`) and removed by the
   autouse fixture. Neither `monkeypatch` nor `inspect` is rebound, and `pytest.skip` does not
   appear. Gaps: CR37G-W2, CR37G-I2, CR37G-I3.
7. **Closure.** See below.

## Are CR37-C1 and CR37-C2 closed?

**CR37-C1: closed for the launcher and for the entry as called with a local root.** Measured
against a fake root, every one of these spellings of an existing protected directory is refused
with `OUTPUT_UNDER_PROTECTED_TREE`: plain; `\\localhost\C$`; `\\?\Volume{guid}\`;
`\\?\GLOBALROOT\Device\HarddiskVolume3\`; `\\.\GLOBALROOT\...`; `\\.\HarddiskVolume3\`; the 8.3
short form; a trailing dot; a trailing space; `::$INDEX_ALLOCATION` on the directory and on
`evidence` itself; `:$I30:$INDEX_ALLOCATION`; a junction to a directory below it; a symlink whose
target is the volume-GUID spelling; a symlink whose target is the share spelling. Only the two
share forms needed the new code (the text comparison alone read "outside" for both); the rest were
already caught by text. Identity through the loopback share equals the local identity on this
machine. What remains is what the plan lists: the check-to-write gap (CR37-W1), a volume mounted
inside a protected tree under its own drive letter, and the unmeasured `subst` and mapped-drive
forms. Add CR37G-W1 to that list.

**CR37-C2: closed for the launcher.** The two checks together bind the only two things that reach
a record. What remains is what the plan lists: the certified reader still honours replace refs for
its other callers, the verification read is a later read than the resolver's, and the accepted
replaced-pin-over-genuine-blob case. I found the handling of each of those correct and found no
further route.

On the accepted items I was asked to judge: the misnamed refusal code is a real operator cost (an
operator who points `--out-dir` at a network home directory is told it is under a protected tree),
but it is correctly disclosed and nothing depends on the name. No accepted item is handled wrongly.

---

_Reviewed: 2026-10-10T12:31:17Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
