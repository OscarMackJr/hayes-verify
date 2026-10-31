---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-31T00:00:00Z
depth: deep
scope: "git diff 0f07a0fd26 b1aa1e3e03 -- tests (gap plan 44-22: commit A b360cf056b, commit B b1aa1e3e03)"
files_reviewed: 2
files_reviewed_list:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 0
  info: 4
  total: 4
status: issues_found
---

# Phase 44: Code Review Report, gap closure round 10 (gap plan 44-22)

**Reviewed:** 2026-10-31
**Depth:** deep
**Files Reviewed:** 2 (crash matrix +172/-0 across A `143 0` and B `29 0`; estimates `2 2` per commit)
**Status:** issues_found (Info only)
**Finding prefix:** QR44- (distinct from PR44-, NR44-, MR44- and earlier rounds)

R44-96..R44-103 are orchestrator selections under R44-95, not developer rulings. This review cites them only
in those terms. Known and ruled items were not re-raised: R44-82, R44-83/84, NR44-05 (R44-88), PR44-03
(R44-98), Z5 (R44-101), R44-102's open-ended frame class, and the standing HEAD-blob hazard. R44-56 stands:
SC5 is not met for rows 84-85.

## Summary

44-22 does what it set out to do, and its tests are sound.
- **PR44-01: closed for the listed spellings.** Its claims are correctly narrowed to those spellings.
- **PR44-02: fully closed.**
- **No new fail-open, vacuous assertion or disarm defect.** I found none in the two appended blocks, and none
  in the RED legs.
- **Every 44-22 threat row is enforced.** Each row names a check that exists and enforces it.

The four findings are all Info:
- one further frame-introspection spelling, the debugger-command route (QR44-01). It sits inside R44-102's
  accepted class, and this review reports it on that footing;
- two record or docstring wordings that state more than is true (QR44-02, QR44-03);
- two further unlisted spellings measured inside already-ruled classes (QR44-04).

Probes (in memory only; no tracked file written; all under the scratchpad
`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/`):
- `qr44-probe-a.py` / `.txt`: re-measures 44-22's counts, then plants P1 and V1 against all 21 zero-argument
  src-reading crash-matrix tests, plus a semantic run of P1.
- `qr44-probe-b.py` / `.txt`: false-positive samples for the frame sweep.
- `qr44-probe-c.py` / `.txt`: the 30-sample self-test, extracted and run on 3.12.10 and `py -3.14 -I` 3.14.4.

## Closure judgement

| Item | Status | Basis |
|---|---|---|
| PR44-01 (R44-96, R44-100, R44-102, R44-103) | **Closed for the listed spellings.** Further spellings are inside R44-102's accepted class (QR44-01, QR44-04) | The reviewer's F1, F2-chain and F2-fixture fail the new sweep, and they still return on 44-21's reach sweep (`44-22-red-1.txt`). E1-E6 fail it. Today there are 0 sites in the 81 other tracked src files (re-measured, `qr44-probe-a.txt`: `tracked src: 82 others: 81 sites: []`). The 30 samples each give exactly one site on 3.12 and 3.14 (`qr44-probe-c.txt`). The truths, the block comment, T-44-113c and T-44-119 claim only the listed spellings. |
| PR44-02 (R44-97) | **Closed** | If the CR-stripped branch accepts W, then strip(W) == B. If B holds any CR, strip(W) therefore holds one, and the new test fails. So no drift with a CR-holding blob is accepted silently. G1, G2, G3 and G5 fail the new test; G0 and Z1 return (`44-22-red-2.txt`). Today `CR after stripping: []` (`qr44-probe-a.txt`). The one residual is the CRLF-only change to an LF blob, which is Z5 under R44-101. |

**Threat rows.** I checked every 44-22 row.
- T-44-113c and T-44-107b name their tests, which exist at HEAD and enforce the rows.
- T-44-113b's tests exist at :8845 and :8856.
- T-44-54e is satisfied: numstat is A `143 0` and B `29 0`, `git diff 0f07a0fd26 b1aa1e3e03 -- tests/test_run_service_crash_matrix.py | grep -c "^-[^-]"` prints `0`, and the edit-check script is present.
- T-44-74c: both RED outputs print `RED VERDICT: PASS` and `FIRED CHECK: PASS 4/4`.
- T-44-44h: the grep prints `0`, and the consumption-record node exists at :1196.
- T-44-32i, T-44-20c and T-44-83c: the named tests exist.
- T-44-31i: the frozen-path diff prints `EXIT=0`.
- T-44-119, T-44-120 and T-44-118 are `accept` rows with rationale.
- The T-44-119 acceptance greps return `1` and `0` on the SUMMARY.

None fails. QR44-01 makes one rationale clause in T-44-119 stale ("covers every spelling found so far").

**RED legs.** Each failing leg's expected tuple names the new test's own assertion line. Plant legs record
`fired ['read']` or `['bytes']`. The disarm legs (D-helper, D-names, D-listing) hit the samples or listing
assertion. These are the right lines: a removed kind or name empties its sample. The legs do not prove which
kind each E-leg fails on. E1 and E3 also hit the attribute kind (`_current_frames`, `currentframe`). The
sample self-test makes this harmless, because removing the pattern or string-argument kind fails a sample
before the sweep runs. No finding.

**Platform.** The 44-22 definitions and samples behave identically on 3.12.10 and 3.14.4 (`qr44-probe-c.txt`).
`ast.MatchClass.kwd_attrs` and `ast.Constant` are stable across those versions.

## Narrative Findings (AI reviewer)

## Info

### QR44-01: A debugger fed commands from a string rebinds an entry global through `_first_refusal`'s frame, with no listed spelling, past all 21 static tests (INFO; inside R44-102's accepted class)

**File:** `tests/test_run_service_crash_matrix.py:9020-9043` (`FRAME_INTROSPECTION_NAMES`, `FRAME_INTROSPECTION_MODULE`),
`:9080-9114` (`_frame_introspection`); T-44-113c, T-44-119.

**Issue.**
- In any module that entry calls from inside `_first_refusal` (here `run_service_chain`), this text evades the sweep:
  ```python
  def _qr_p1() -> None:
      import io
      import pdb
      commands = "up\n!namespace['_pinned_records_bound'] = (lambda *a: True)\n" * 8
      debugger = pdb.Pdb(stdin=io.StringIO(commands + 'continue\n'), stdout=io.StringIO(),
                         nosigint=True, readrc=False)
      debugger.set_trace()
  ```
- Why it evades:
  - It names no listed attribute or name. `set_trace` is not `settrace`, and `Pdb` is not listed.
  - It does not import `traceback`.
  - It has no class pattern.
  - Its only call-argument string has no listed dot-separated part.
  - 44-18 does not flag it (no `exec`, `eval` or name-argument call).
  - 44-20 does not flag it (`pdb` is not in `RESOLUTION_MODULES`).
  - The frame walk and the store run inside stdlib `pdb`/`bdb`, whose text no sweep reads.
- Evidence, `qr44-probe-a.txt`, verbatim:
  ```
  frame sweep sites for P1-pdb-commands (chain) []
  dyn44-18 sites for P1-pdb-commands (chain) []
  SUMMARY P1-pdb-commands (chain): 0 of 21 static tests fail:
  SEMANTIC P1 before: QR44-X | call: SVC_APPLICABILITY_FILE_DIGEST_MISMATCH | rebound: True | after: None | restored: True | chain restored: True | trace: None
  ```
- **Calibration.** This is frame introspection by a spelling outside the listed set: pdb's `up` walks
  `f_back`, and `!` executes in the frame's `f_locals`. It is therefore inside R44-102's accepted residual. It
  is also a "lookup through any other callable" that 44-18 disclaims (R44-82). No 44-22 claim covers it:
  - the truths, the block comment and T-44-113c claim only the listed spellings;
  - T-44-119 accepts the rest.
  It is cheap and measured at 0 code sites: `git grep -nE "\b(pdb|bdb|breakpoint)\b" -- 'src/*.py'` finds only
  comment words. Its mechanism differs from the listed ones in one respect: src never touches a frame
  attribute, because a debugger runs the store. If the orchestrator reads that as "a different kind" under
  criterion (b), it would rise to Warning. My reading is that it falls within R44-102's class as worded.
- One record clause goes stale. T-44-119's rationale, "the listed set covers every spelling found so far
  (PR44-01, E1-E6)", is no longer true once P1 is recorded.

**Recommended disposition.** Accept under R44-102; no code change is needed. Record P1 as a found spelling
in the round-10 dispositions, so that the "found so far" clause is not relied on.

Optionally, a cheap, test-only and fully additive alternative would need a new orchestrator selection under
R44-95, because it widens R44-96's sweep. Append, as a new block (no existing line edited):
- a `DEBUGGER_MODULES = ("pdb", "bdb")` import rule;
- a `breakpoint` name rule;
- a fourth samples tuple.
Today it would flag 0 sites. It would still not close the class.

### QR44-02: The SUMMARY says "messages and paths are never sites", but a message or path passed as a call argument is a site (INFO; fails closed)

**File:** `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-22-SUMMARY.md:173`. Code:
`tests/test_run_service_crash_matrix.py:9109-9114` (the `string-argument` kind).

**Issue.**
- The plan truth is accurate: "docstrings, comments and other strings are never sites". So is the block
  comment: "Docstrings, comments and other string constants are never inspected".
- The SUMMARY widens this to "docstrings, comments, messages and paths are never sites". That is false for any
  message or path that is a call argument with a listed dot-separated part.
- Evidence, `qr44-probe-b.txt`:
  - `open("traceback.log")` gives `string-argument`;
  - `ValueError("monitoring")` gives `string-argument`;
  - `payload.get("traceback")` gives `string-argument`;
  - `Path(root, "exc_info.json")` gives `string-argument`;
  - a local named `monitoring` and `self.monitoring` are also sites (`name`, `attribute`);
  - `logger.error(..., exc_info=True)` is not a site, because keyword names are not read.
- This fails closed. A future benign src line would need a deliberate `TRACKED_SRC_FRAME_REACH` entry. Today
  there are 0 sites. It is a precision overstatement in the record, not a gap.

**Recommended disposition.** Accept, with no code change. Correct the record in the round-10 dispositions:
"string constants are inspected only as call arguments; a call-argument message or path with a listed
dot-separated part (e.g. `"traceback.log"`) is a site, and so is any name or attribute spelled like a listed
name". Do not edit the committed SUMMARY in place.

### QR44-03: PR44-02's docstring says the CR-stripped branch "cannot pass" a CR CR LF drift; the branch still passes it, and only the new node fails (INFO)

**File:** `tests/test_run_service_crash_matrix.py:9157-9160` (docstring of
`test_no_swept_src_file_holds_a_cr_after_crlf_stripping`).

**Issue.**
- The docstring reads: "so the CR-stripped branch of `test_every_swept_src_file_matches_its_head_blob`
  cannot pass a CR CR LF drift of a file committed raw with CRLF".
- The branch is unchanged, and it still passes G1. `44-22-red-2.txt` shows `LEG G1 ... vs blob: returned`.
- What holds is that the pair of nodes cannot both pass. A run that selects only the blob node (`-k head_blob`)
  still passes G1.
- The block comment above (:9146-9152), the truth and T-44-107b each state this correctly ("the blob test is
  unchanged").

**Recommended disposition.** Accept as a wording residual. Fixing it would edit an existing line, which
44-22's fully additive scope forbids. Record the precise statement in the round-10 dispositions: "the CR
CR LF drift still passes the blob node; it fails the new node".

### QR44-04: Two further unlisted spellings were measured, both inside already-ruled classes (INFO)

**File:** `tests/test_run_service_crash_matrix.py:9092-9114` (`_frame_introspection`).

**Issue.**
- **The `traceback` module reached as an attribute.** `logging.traceback.walk_stack(None)` gives no site
  (`qr44-probe-b.txt`): the module is matched only in imports and call-argument strings. The truth claims
  only imports, so nothing is overclaimed. Alone it is not a route to `namespace`: it yields frames, and
  reading their locals needs `f_locals`, a listed name.
- **A field string held in a name.** In V1, `path = '0.__traceback__.tb_frame.f_back.f_locals'` is passed to
  `string.Formatter().get_field(path, ...)`. It gives no frame-sweep or 44-18 site, and 0 of 21 static tests
  fail (`qr44-probe-a.txt`). The string-argument kind reads only call-argument constants, as R44-100's
  "call arguments" and the truth state. `string.Formatter` is named in R44-82's accepted class.
- Neither contradicts a 44-22 claim.

**Recommended disposition.** Accept: the first under R44-102, the second under R44-82. No code change.

## Checked and found sound (no finding)

- **Allowlist and exclusion.** `TRACKED_SRC_FRAME_REACH` is an empty literal, compared by equality.
  Entry is excluded by resolved path, and the test asserts entry is in the listing (D-listing proves it).
- **Fail-closed paths.** A `TypeError` from `sorted` on a mixed-type owner (a site inside a top-level `type`
  alias) would error the test, not pass it.
- **The CR test.** It uses the same `_tracked_src_python_files()` listing as the blob test, and reads raw
  bytes. There is no ordering or shared-state dependency: both new tests are pure reads plus one `git ls-files`.
- **Commit shape.** It matches the SUMMARY: 1 hunk each, 0 removed lines. The estimates entry `681 passed in
  272.43s` is consistent with `seconds: 272.43`.
- **State after the review.** src equals HEAD (`git diff --quiet HEAD -- src` exit 0), and the frozen paths
  are unchanged.

---

_Reviewed: 2026-10-31_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
