# Phase 24 deferred items

Out-of-scope discoveries surfaced by a later plan's own verification, logged rather than fixed,
per the executor's scope-boundary rule ("only auto-fix issues directly caused by the current
task's changes").

## 1. `24-02-SUMMARY.md` trips its own document sweep (found during plan 24-03 verification)

**Found during:** plan 24-03's overall `<verification>` step 2, the full
`tests/test_demo1a_*.py` glob run (backgrounded, 1372.52s, `2 failed, 1173 passed`).

**What was found.** `tests/test_demo1a_phase24_governance.py::test_no_phase_twenty_four_document_invokes_an_unbound_interpreter`
fails against the tree as committed at `f4f2e41cb3` (plan 24-03's dispatch HEAD, unchanged by this
plan): `24-02-SUMMARY.md` lines 73, 91, 106, 107 and 113 narrate the RED evidence for 24-02 Task 3
using prose that quotes the bare-runner and bare-interpreter shapes the sweep itself detects (for
example, literal `` `python -m` `` and `` `pytest -q ...` `` text inside backtick-quoted spans).
This is exactly the self-scanning hazard `24-02-SUMMARY.md`'s own "Deviations" section (deviation
2) describes fixing in `24-RED-OBSERVATIONS.md` -- the same care was not applied when the SUMMARY
itself was written.

**Why this is not plan 24-03's fix to make.** `tests/test_demo1a_phase24_governance.py` and
`24-02-SUMMARY.md` are both plan 24-02 artifacts, created and committed before plan 24-03 was
dispatched (`f4f2e41cb3`, the "docs(24-02): add plan summary" commit, lands *after* the sweep test
itself, `2a86e203bf`, so the sweep was never re-run against the SUMMARY once it existed). Neither
file is in plan 24-03's `files_modified`. Confirmed in isolation:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase24_governance.py -k unbound_interpreter`
fails with exactly these five offenders and no others -- none from any file plan 24-03 created or
edited.

**Recommended remedy**, for whichever later plan or housekeeping pass picks this up (the same
byte-level, meaning-preserving code-span split 24-02 itself applied to `24-VALIDATION.md:129`):
split each offending inline-code span so the runner/interpreter word and its flag are no longer
syntactically adjacent inside one span, preserving every claim's meaning exactly.

**Disposition:** CLOSED by the orchestrator between waves 2 and 3, 2026-09-20. Plan 24-03 was
right not to fix it -- it is a plan 24-02 artifact outside 24-03's `files_modified` -- but leaving
it open would have carried a RED phase gate through three further waves, and every later SUMMARY
narrating a runner command would have added offenders to it.

Applied: the recommended remedy above, unchanged in kind from the split plan 24-02 itself applied
to `24-VALIDATION.md:129`. Five lines edited in place (73, 91, 106, 107, 113), each splitting the
interpreter word from its module flag, or replacing a verbatim runner-plus-flag quotation with a
prose description. No claim's meaning is altered; no line was added or removed.

Measured after the fix, by the orchestrator and not taken from any agent report:
- `git diff --numstat` on `24-02-SUMMARY.md` reads `5 5` -- line-neutral.
- Raw-byte comparison against the HEAD blob: 157 lines before and after, CR count 0 before and 0
  after, exactly lines 73, 91, 106, 107, 113 differing, zero line-ending flips. (`git diff`,
  `awk`, `sed` and `cmp` all strip CRs and cannot see an ending normalisation; this was compared
  in Python on raw bytes.)
- `tests/test_demo1a_phase24_governance.py`: **8 passed, 0 failed** (was 1 failed, 7 passed).

## 2. `tests/test_demo1a_phase_governance.py`'s module-count pin -- fixed in plan 24-03, not deferred

Recorded for completeness, not as a deferred item: `test_every_shipped_demo1a_module_is_reached_by_the_scanner`'s
hardcoded module count (11) and `expected_modules` set were stale the moment plan 24-03 Task 2
shipped a twelfth `src/hayes_verify/demo1a_*.py` module (`demo1a_target_resolution.py`). This *is*
a defect directly caused by this plan's own changes, so it was fixed in place (count and set
updated to 12, `demo1a_target_resolution.py` added, provenance note extended) rather than
deferred. See 24-03-SUMMARY.md's own Deviations section.

## 3. A throwaway-git test helper can write to THIS repository's refs (found during plan 24-05)
CLOSED 2026-09-21 at 473b178917 -- _git_text now passes an allowlist-rebuilt env=; planted-GIT_DIR test added

**Severity: blocking for any future full-suite run. Logged, not fixed** — developer ruling
2026-09-20, taken through the orchestrator's own AskUserQuestion in the main session: "Log it,
don't fix it now". The fix belongs to a scoped follow-up, not to Phase 24's surface.

**What happened.** During plan 24-05's verification the executor ran two pytest processes
concurrently, both sharing the fixed `--basetemp` declared in `pyproject.toml`. Under that race, a
throwaway-repository test helper's git plumbing executed against **this repository** instead of its
`tmp_path` sandbox. It created a parentless root commit `bb58d969161b1ac0e104cf546cf190fe34355053`
("throwaway-applicability-47 registry blob"), pointed `refs/heads/main` at it, and switched `HEAD`'s
symbolic ref to `refs/heads/main`.

**Blast radius, measured by the orchestrator, not reported by the agent.** Exactly two refs:
`refs/heads/main` (moved from `c10105fd7f86c09882089fe1b98e28a910d6f544`) and `HEAD`. The working
tree and index were never rewritten; every file stayed on disk. `refs/heads/planning/aa4-d8-milestone`
was untouched at `2dfb848bf0` with all Phase 24 work intact. `origin/main` was untouched at
`ee9aa25545` and nothing was pushed.

**Recovery, performed on the developer's explicit ruling of 2026-09-20** ("Restore both refs"),
taken through the orchestrator's own AskUserQuestion in the main session and never relayed through a
subagent. The restore target was corroborated by two independent sources before the ruling was
sought: `refs/heads/main`'s own reflog (`c10105fd7f refs/heads/main@{1}: pull --ff-only origin main:
Fast-forward`) and `.git/packed-refs`. Commands run:

    git update-ref refs/heads/main c10105fd7f86c09882089fe1b98e28a910d6f544
    git symbolic-ref HEAD refs/heads/planning/aa4-d8-milestone

After the restore: branch `planning/aa4-d8-milestone`, HEAD `2dfb848bf0`, main `c10105fd7f`,
`git status --porcelain | wc -l` back to the phase baseline **265**.

**The actual defect, read from source and not inferred.** `_throwaway_git` in
`tests/test_demo1a_readonly_proof.py:100-107` calls

    subprocess.run(["git", "-C", str(resolved), *args], capture_output=True, check=True, ...)

with **no `env=`**, so it inherits the full ambient process environment. `GIT_DIR` in the
environment **overrides** `-C`, so a leaked `GIT_DIR` sends the command at this repository
regardless of the directory argument. The helper's own guard,
`assert resolved.is_relative_to(Path(tmp_path).resolve())`, validates the *path argument* and
therefore cannot catch an environment-borne redirection at all. `_git_text` at the same file's
lines 78-82 has the same shape.

The hardened pattern already exists in this tree and is the model for the fix:
`src/hayes_verify/demo1a_git_reader._git_env()` (line 251) rebuilds the environment from an
allowlist rather than filtering the ambient one, and is passed as `env=_git_env()` at line 288. It
is covered by `test_the_git_environment_is_rebuilt_from_the_allowlist_not_filtered_from_ambient`.

**Recommended remedy for the follow-up:** give every throwaway-repository helper an `env=` rebuilt
from an allowlist, in the `_git_env()` shape, and add a named test that fails when a planted
`GIT_DIR` in the environment redirects a helper's write away from its `tmp_path`. The existing
path-shaped assertion is necessary but provably not sufficient, and should be named as such rather
than relied on.

**Standing rule this reinforces:** never run two pytest processes concurrently in this tree. The
previously recorded consequence was mutual `tmp_path` deletion; this incident shows the same race
can reach the repository's own refs.

## 4. `parse_reflog_line` rejects valid git output (surfaced by item 3's incident)

**Logged, not fixed when found** — it is a defect in `src/hayes_verify/demo1a_readonly_proof.py`, a
Phase 20/21 module outside Phase 24's `files_modified`, so fixing it needed its own tests rather
than a widened plan surface. **CLOSED 2026-09-21** by the scoped gap-closure fix recorded in
§ Disposition below.

**Symptom.** After item 3's incident the full `tests/test_demo1a_*.py` glob reads
**12 failed, 1044 passed, 151 errors** (measured by plan 24-05's executor, backgrounded and alone,
1138.91s) against 24-04's baseline of 1188 passed / 0 failed. Every failure and error raises the
same exception:

    ReadOnlyProofRefusedError: REFLOG_LINE_MALFORMED: no tab separator: '<old> <new> <name> <email> <ts> -0400'

Affected files all call `build_record`/`build_read_only_proof` against this repository's real
`.git/logs/`: `test_demo1a_adoption_manifest.py`, `test_demo1a_capability_figures.py`,
`test_demo1a_demo0_byte_unchanged.py`, `test_demo1a_readonly_proof.py`,
`test_demo1a_reconciliation.py` and its two downstream files. Plan 24-05's own two files are
unaffected and pass 29/29 in isolation.

**THE REFLOG IS NOT CORRUPT. THE PARSER IS WRONG.** Established empirically by the orchestrator in
an isolated scratch repository with `GIT_DIR`/`GIT_WORK_TREE`/`GIT_INDEX_FILE` unset, not inferred:
git itself omits the tab separator entirely when a ref update carries no message. `git update-ref`
without `-m` produces a line ending `... -0400\n` with no tab; the same command with
`-m "<reason>"` produces the tab. Verified on git version 2.54.0.windows.1. Git's own
`log_ref_write_fd` appends the tab only when the message is non-empty.

`parse_reflog_line` (`demo1a_readonly_proof.py:234-236`) does
`head, tab, message = line.partition("\t")` and raises `REFLOG_LINE_MALFORMED` whenever `tab` is
falsy. A legitimately message-less reflog entry — which any `update-ref`, `symbolic-ref` or
`fetch` without `-m` can write, by anyone, at any time — is therefore refused as malformed. This is
latent in the module and has nothing to do with Phase 24; item 3's incident merely produced the
first such entry in this repository's reflog.

**Attribution, measured rather than assumed.** Four tab-less lines exist among 3616 reflog lines:
`.git/logs/HEAD:1737` (timestamp 1789951242, written by the test helper during item 3's corruption)
and `.git/logs/HEAD:1739`, `.git/logs/HEAD:1740`, `.git/logs/refs/heads/main:9` (all timestamp
1789951772, written by the restore commands, which carried no `-m`).

`read_reflog` parses lines in file order and raises on the first malformed one, so the line the
tests actually choke on is `2dfb848bf0 -> c10105fd7f` — **`.git/logs/HEAD:1737`, the original
corruption**. The three restore-written lines sit after it and are never reached. The restore
therefore did **not** widen the blast radius: the suite went red the moment the corruption
happened, and would read the same figures had the restore never run. Plan 24-05's hand-back
attributed the bulk of the 151 errors to the restore commands; that attribution is incorrect and is
corrected here against the measurement.

**Recommended remedy for the follow-up:** treat a tab-less line as a valid entry with an empty
message rather than as malformed, keeping every other refusal in the chain intact, and add a named
test built from a real message-less `update-ref` in a throwaway repository — not from a hand-typed
string — so the fixture cannot drift from what git actually writes.

**Do NOT "repair" the reflog to make these tests pass.** These tests read the reflog as tamper
evidence; editing `.git/logs/` to satisfy them would destroy the record of item 3 and is precisely
the failure mode the module exists to detect. The reflog is correct as it stands. This prohibition
stands after the disposition below: nothing in it touched `.git/logs/`, and nothing later should.

### Disposition — CLOSED 2026-09-21

**Authority.** A scoped, developer-authorised gap-closure fix, ruled 2026-09-21 through the
orchestrator's own AskUserQuestion in the main session ("Fix item 4 first"), not relayed through a
subagent and not a Phase 24 plan. There is no PLAN.md for it; the dispatch prompt was the
specification. Applied at `84fe2c22cb`, two files, `197` insertions and `13` deletions:
`src/hayes_verify/demo1a_readonly_proof.py` and `tests/test_demo1a_readonly_proof.py`.

**What changed in the parser — one refusal narrowed, none removed, none added.**
`parse_reflog_line`'s `if not tab` refusal is withdrawn: `str.partition` already yields `""` for an
absent tab, and an empty message is git's own encoding of "no reason given". The three other
refusals are byte-for-byte unchanged and each is now driven separately by a test — a header short
of `_MINIMUM_HEAD_FIELDS`, an object name that is not 40 hex, and a trailing pair that is not an
epoch and a timezone. No new refusal code was introduced, and the returned key set is still
`{"old", "new", "timestamp", "message"}`, so T-20-30's guarantee that no reflog identity field can
enter the record is untouched. The run-on line the withdrawn refusal used to catch
(`... -0400 no tab here`) is still refused, now by the timestamp check, and a test pins that.

**The named tests that enforce it**, all in `tests/test_demo1a_readonly_proof.py`:

- `test_a_message_less_ref_update_writes_a_tab_less_line` — builds a throwaway repository under
  `tmp_path`, makes a commit with plumbing, runs a ref update carrying no reason, reads the bytes
  git wrote to `.git/logs/refs/heads/quiet`, asserts the line git produced has no tab, and asserts
  the parser accepts it with an empty message and the `HEAD`-side key set. Built from real git
  output rather than a typed string, which is the remedy this item recommended: a hand-assembled
  fixture is what let the parser's fixtures drift from git's behaviour for two phases.
- `test_a_ref_update_with_a_reason_writes_the_tab` — the contrast, same throwaway shape: with a
  reason, git writes exactly one tab and the message round-trips.
- `test_a_malformed_reflog_line_is_refused` — the leg, extended in place (its name is cited in
  `20-03-PLAN.md:249`, so it was not renamed). Six cases, one per surviving refusal plus the
  run-on line.
- `test_the_throwaway_helper_rebuilds_its_environment` — item 3's hazard, which the two tests above
  would otherwise have recreated, since `update-ref` is the verb in item 3's own story.
  `_throwaway_git` now rebuilds its child environment from
  `demo1a_git_reader.ALLOWED_GIT_ENV_NAMES` rather than inheriting the ambient one, and asserts
  before `subprocess.run` that no `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE` or `GIT_COMMON_DIR`
  survives. The test plants all three of the first into the environment — pointing inside
  `tmp_path`, so a regression would land on a decoy and be reported, never on this repository —
  and proves the write still reached the throwaway and the decoy was never created. **This does
  not close item 3:** `_git_text` in the same file still inherits its environment, and item 3's
  recommended remedy asks for every throwaway helper, not one. Item 3 remains open.

**RED evidence, measured rather than asserted.** The line git actually wrote in a throwaway
repository on git version `2.54.0.windows.1` —
`0000...0000 c809a9069a Throwaway Author <throwaway@example.invalid> 1789993430 -0400`, no tab —
is refused as `REFLOG_LINE_MALFORMED: no tab separator` by the parser blob as committed at
`01f362c01a`, loaded from that blob rather than from the working copy, and parsed to
`{"message": ""}` by the fixed one. The new fixture is therefore capable of failing and is not a
restatement of the fix.

**Blast radius, before and after.** Before, at `01f362c01a`: the full `tests/test_demo1a_*.py` glob
read **12 failed, 1101 passed, 151 errors in 1302.89s**, every failure and error raising this same
refusal, and all 163 of them confined to the seven files named above. After, each file run alone in
its own process, one process at a time, reading each run's own summary line rather than a piped
exit code:

| File | After |
| --- | --- |
| `test_demo1a_readonly_proof.py` | 32 passed in 25.11s |
| `test_demo1a_reconciliation.py` | 127 passed in 216.25s |
| `test_demo1a_adoption_manifest.py` | 35 passed in 49.10s |
| `test_demo1a_capability_figures.py` | 24 passed in 32.63s |
| `test_demo1a_demo0_byte_unchanged.py` | 55 passed in 36.03s |
| `test_demo1a_reconciliation_mutation_kills.py` | 20 passed in 325.45s |
| `test_demo1a_reconciliation_markdown.py` | 8 passed in 71.15s |

301 passed, 0 failed, 0 errors across the seven. The 163 failures and errors go to zero.

The whole `tests/test_demo1a_*.py` glob was then run once more, alone and backgrounded, against the
committed fix: **1267 passed in 4041.67s (1:07:21)**, zero failed and zero errors, pytest's own
summary line read from an unpiped run rather than from a piped exit code. The arithmetic closes
exactly: the before figure's `12 + 1101 + 151 = 1264` collected tests plus the three tests this fix
adds is `1267`, so nothing was skipped, deselected or lost from collection to reach the green.

**What the fix did not touch.** `.git/logs/` was never opened for writing, never pruned and never
expired; the repository still carries exactly **4** tab-less lines among **3646** reflog lines, the
same four this item attributes above, with none added. No ref of this repository was mutated: every
`update-ref` ran inside a throwaway repository under `tmp_path`. `refs/heads/main` is still
`c10105fd7f`. `STATE.md`, `ROADMAP.md` and `REQUIREMENTS.md` are byte-unchanged.

## 5. The line-length gate's carve-out drift is partly plan 24-07's own, not only `demo1a_reconciliation.py`'s

**Logged, not fixed** — the repair needs an edit to `tests/test_lint_line_length_regression.py`'s
pinned identity set, which is in no Phase 24 plan's `files_modified`, and the two offending lines
belong to plan 24-07's committed blob rather than to anything plan 24-08 wrote.

**What was found, during plan 24-08 Task 2's verification.**
`tests/test_lint_line_length_regression.py` reads `1 failed, 7 passed in 2.11s` — the phase's
stated carried-debt baseline, unchanged in count. Its failure message, read in full rather than by
its count, names **three** arrived carve-outs, not one:

    ('src/hayes_verify/demo1a_reconciliation.py', '...test_a_path_whose_basis_does_not_depend_on_its_blob_is_never_read`')
    ('tests/test_demo1a_evidence_acquisition.py', '...test_gate_f_one_states_its_narrower_true_claim_and_names_the_other_half`')
    ('tests/test_demo1a_evidence_acquisition.py', '...test_every_acquisition_seam_call_signature_is_zero_argument`')

**Attribution, measured rather than assumed.** Both `tests/test_demo1a_evidence_acquisition.py`
entries are lines 405 and 418 of the blob committed at `6fcee920e1` — plan 24-07's own Task 3
docstrings, each a single unsplittable `path::test_name` token inside an inline code span. The
over-length line set is identical in that committed blob and in the working copy after plan
24-08's three commits: exactly those two lines, at 108 and 117 characters. Plan 24-08 added no
over-length line, and `ruff check` over both of its edited files reports `All checks passed!` —
which is the point recorded in this repository's own experience that a ruff-clean file is not the
lint contract.

**Why 24-07's SUMMARY does not say this.** That SUMMARY records the failure as "the pre-existing
single-token carve-out drift in `src/hayes_verify/demo1a_reconciliation.py`, outside this plan's
surface". That attribution is incomplete: two of the three arrivals are inside that plan's own
surface. The count it reported (`1 failed, 7 passed`) was correct; the cause it named was not the
whole cause. Recorded here in the same spirit as item 4's correction of plan 24-05's attribution.

**Recommended remedy for the follow-up:** add the two `tests/test_demo1a_evidence_acquisition.py`
entries to the pinned single-unsplittable-token identity set in
`tests/test_lint_line_length_regression.py`, with the reason each is unsplittable (a
`path::test_name` citation that `test_the_import_closure_gate_states_its_narrower_true_claim_and_names_the_other_half`
resolves by exact substring, so splitting the span would break the resolving assertion). Do not
instead shorten the citations: the gate that reads them asserts the cited name is a real top-level
`def`, and a truncated citation would fail it.

## 6. `acquired_controls` reads as attempted-and-empty on a refusal

**Logged, not fixed.** Disclosed by the gap-closure executor at `0f50e367a1` as pre-existing
behaviour outside the four findings it was sent to close, and left alone deliberately rather than
folded into an unrelated fix.

On a refused acquisition, `_control_partition` runs over the emptied record tuple, so an in-scope
control still reports `acquisition_attempted: True` with `evidence_record_ids: ()`. A reader who
checks `state` first is not misled -- the refusal and its code are both present. A reader who takes
`acquired_controls` alone could be, since attempted-with-no-records is indistinguishable there from
attempted-and-found-nothing.

**Recommended remedy:** decide, as a contract question, whether `acquired_controls` on a refusal
should be empty, or should carry an explicit refused marker. Then give whichever it is a named test
and a leg. Do not change it silently -- a later phase's evaluators read this partition.

## 7. `_no_fifth_allowlist_problems` cannot fire on two of three import forms (review WR-02)

**Logged, not fixed.** From `24-REVIEW.md` WR-02, reproduced by the reviewer against the resolver's
real source: the arm catches `from hayes_verify.demo0_git_reader import X` but not
`from hayes_verify import demo0_git_reader` nor `import hayes_verify.demo0_git_reader`. The file
plants the first of those two uncaught forms four lines away, where a *different* control catches
it -- so the gap is invisible from a reading of the file.

It has no leg. `24-RED-OBSERVATIONS.md:604` already records that this arm "passed even neutralised";
the review extends that from unexercised to **partly incapable**.

**Recommended remedy:** widen the arm to all three import forms and give it a leg that plants each
form in turn. TARGET-02's byte-unchanged half is unaffected and remains closed by its own named
check.

## 8. ACQUIRE-03's enforcing check depends on an in-repo `--basetemp` (review WR-03)

**Logged, not fixed.** From `24-REVIEW.md` WR-03.
`demo1a_platform_evidence_provider.py:130` derives `source` via `relative_to(REPOSITORY_ROOT)`
although `fixture_dir` is a free parameter whose own docstring advertises `tmp_path` binding. A
fixture directory outside the repository raises `ValueError`, which is swallowed into `read_error`
and surfaces as `EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE`.

The consequence is the part worth recording: `test_the_declared_digest_field_is_never_read` --
**ACQUIRE-03's own enforcing check** -- passes only because `pyproject.toml:28` sets
`--basetemp=.pytest-temp` *inside* the repository. That coupling is undocumented, and it ties a
named requirement check to the same fixed-basetemp setting that item 3's ref corruption turned on.
Removing or relocating that basetemp would change a requirement check's behaviour silently.

**Recommended remedy:** make the `source` derivation independent of `REPOSITORY_ROOT`, or state the
binding as a precondition the provider enforces with a named refusal rather than a swallowed
`ValueError`. Either way, add a test that pins the behaviour for an out-of-repo fixture directory so
the basetemp setting stops being load-bearing for ACQUIRE-03.

## 9. "At the contracted SHA" is proven at the seam and carried nowhere past it

**RULED 2026-09-21: GOVERNED STOP (D24-10).** Developer selection verbatim: **"Governed stop (Recommended)"**, taken through the orchestrator's own AskUserQuestion call in the main session, never relayed through a subagent. A refusal code is added to the acquisition chain, firing when the repository seam's commit does not equal the contract's `commit_sha`, with a driver and a firing leg. The disclosure option was explicitly NOT selected, so the FROZEN Phase 21 package schema and `$defs.evidence_record` are NOT amended -- carrying the commit in the record would be a contract change needing its own ruling. The accepted-caller-obligation option was also not selected: the obligation is enforced by a check, not by a docstring. See `24-CONTEXT.md` D24-10. Original finding, unedited, below.
Found by the validate-phase audit (`24-VALIDATION.md`, ACQUIRE-01(b) / ROADMAP criterion 3, PARTIAL).
Neither the code review nor the security audit named this instance, although both looked at these
files: it is a fresh case of the structural gap `24-SECURITY.md`'s unregistered flag 1 describes --
the composition boundary between 24-06's seam and 24-07's orchestrator has no threat row of its own,
and all three review Criticals lived there too.

**What is true.** `tests/test_demo1a_repository_evidence_provider.py:181`
(`test_the_provider_reads_the_contracted_commit_and_not_the_working_tree`) genuinely proves the seam
reads the commit it was constructed with rather than the working tree, by making a fixture
repository's working tree disagree with its committed content. That test is sound and is not in
question.

**What is missing.** Nothing relates that commit to the commit the **target contract** names.
Verified independently by the orchestrator against the shipped module:

- No member of `ACQUISITION_REFUSAL_CODES` contains `COMMIT` or `SHA` (grep over the declared codes
  returns nothing), so there is no refusal for a seam bound to the wrong commit.
- `_target_resolved` asserts only that `repository_name` and `commit_sha` are non-empty strings. It
  never compares `commit_sha` to anything the repository seam used.
- `$defs.evidence_record` carries exactly six members -- `acquisition_method`, `content_sha256`,
  `evidence_record_id`, `evidence_source_class`, `recorded_at_utc`, `source` -- none of them a
  commit. So a Phase 25 or 26 reader cannot re-derive the binding from the record either.
- The auditor's probe over the shipped module reports the contracted commit appears nowhere in the
  returned result.

**Why it currently holds.** Every caller in the suite wires the same SHA into both seams. That is
precisely the "the design makes it impossible" shape CLAUDE.md rejects: the invariant is maintained
by caller discipline, and no named test fails if a caller stops maintaining it.

**Why this matters now rather than later.** Phase 25's evaluators consume these records. An
evaluator that reads a record cannot today tell which commit the evidence came from, so a conclusion
drawn from evidence acquired at the wrong commit would be indistinguishable from a correct one --
the exact class of success-shaped answer over an unverified input that this project's core value
exists to prevent.

**Three dispositions, none of them an agent's to choose:**
1. A governed stop -- a new refusal code when the repository seam's commit does not equal the
   contract's `commit_sha`, with a driver and a firing leg in the existing chain shape.
2. A disclosure -- carry the commit in the result and in `evidence_record`, as CR-01's `missing_paths`
   was carried, leaving the binding visible but unrefused. Note this touches the frozen Phase 21
   package schema, which is a contract change and needs its own ruling.
3. An accepted caller obligation -- state in the orchestrator's docstring that binding both seams to
   the contract's commit is the caller's duty, and add a named test asserting the docstring says so,
   so at least the obligation is enforced as documentation rather than assumed.

Recorded beside the two other rulings not given in this phase: the partial-acquisition-gap question
(`24-REVIEW.md` § A ruling NOT given) and this one.

**CLOSED IN CODE 2026-09-21 at `bff1c4490b`**, implementing D24-10's governed stop.
`EVIDENCE_REPOSITORY_COMMIT_MISMATCH` is chain position 5 of ten, predicate
`_repository_commit_matches_the_contract`. The repository envelope now reports `commit_sha` on both
its acquired and its classified-read-failure returns; the result dict carries `contracted_commit`
and `repository_commit`, on the same terms as CR-01's `missing_paths` (not emptied on refusal,
because a refusal naming neither commit is a diagnosis no caller can act on).

Measured by the orchestrator against the shipped module: declared codes 9 -> 10; codes naming
COMMIT or SHA `[]` -> `['EVIDENCE_REPOSITORY_COMMIT_MISMATCH']`; a mismatched composition went
`ACQUIRED`/`None`/3 records -> `REFUSED`/`EVIDENCE_REPOSITORY_COMMIT_MISMATCH`/0 records, while a
matched composition still acquires. Import closure still exactly `{__future__, typing}`, all four
seam signatures still `['self']`, and `schemas/` byte-unchanged -- the disclosure option D24-10 did
not select would have required amending the frozen Phase 21 package schema, and it was not touched.

**Why position 5, and what it revealed.** A seam bound to the wrong commit is a *cause* of an empty
or partial acquisition, since one commit's declared paths need not exist in another. Before this
code existed the mismatch presented as a three-path "gap" -- which D24-09 rules is a benign
disclosure. The wrong-commit case was therefore hiding inside a ruled-benign shape, and the three
records it accepted were genuine, schema-valid, `fixture:`-marked records recomputed from real
committed blobs, one of them byte-identical to what a correct acquisition produces. Nothing
downstream could have detected it by inspecting records. D24-09 and D24-10 only cohere because both
were given.
