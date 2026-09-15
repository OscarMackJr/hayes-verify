# Pitfalls Research

**Domain:** Fixture-proven external-repository assessment transaction (DEMO-1A: target contract →
supported-control profile → EMS classification/applicability → read-only acquisition with
provenance → deterministic collectors/evaluators → fail-closed handling → assessment package →
single orchestration entry point → certification package for the human review gate), added to the
existing `hayes-verify` EMS evaluation engine.
**Researched:** 2026-09-15
**Confidence:** HIGH for repository-specific findings (read directly from `src/hayes_verify/`,
`tests/`, `AUTHORITY.md`, `CLAUDE.md`, `.planning/RETROSPECTIVE.md`, `.planning/v3.0-MILESTONE-AUDIT.md`);
MEDIUM for the general external-assessment-tooling patterns that are not yet instantiated in this
codebase (no prior milestone built a full assessment transaction — v1.0-v3.0 built launcher/runtime/
evidence/orchestration primitives and a reconciliation ledger, not a certifying transaction).

This file assumes the reader has `CLAUDE.md`, `.planning/PROJECT.md`, `.planning/RETROSPECTIVE.md`
and `.planning/v3.0-MILESTONE-AUDIT.md`. Findings below cite the existing enforcement precedent
this codebase already uses for each class of problem, and name the new check DEMO-1A needs where no
precedent exists yet.

## Critical Pitfalls

### Pitfall 1: Fixture evidence read as, or written as, live evidence

**What goes wrong:**
A collector, provenance record, or assessment package written during DEMO-1A fixture development
is structurally indistinguishable from what DEMO-1B will write for a real run. A later reviewer (or
DEMO-1B's own code, reused per the charter) cannot tell, from the package alone, whether the
evidence came from `tests/fixtures/` or from a live GitHub call — and CLAUDE.md § Scope makes that
distinction the entire authority boundary for this milestone.

**Why it happens:**
The existing `aa4_real_evidence.py` / `aa4_fixture_evidence_provider.py` pair already solved half of
this for AA4 evidence records with a `fixture:`-prefixed `source` field
(`aa4_fixture_evidence_provider.py:57`, enforced both at `aa4_real_evidence.py:688` and by
`tests/test_aa4_real_evidence_purity.py::test_...` asserting every non-fixture-prefixed source is
rejected). DEMO-1A is a *new* transaction with its own collectors, its own provenance shape
(`provenance.py:18-27`, which already stamps `collected_at_utc` from the real clock — appropriate
for a real run, misleading if reused verbatim under a fixture harness that back-dates or replays a
recorded timestamp), and its own package format. Nothing guarantees the new code reuses the old
prefix discipline rather than reinventing an unmarked one, and "we'll add the marker in DEMO-1B" is
exactly the kind of scope-widening CLAUDE.md's threat-model rule exists to catch.

**How to avoid:**
Reserve one literal, project-wide prefix (e.g. `fixture:` — the one `aa4_fixture_evidence_provider`
already established, reused rather than reinvented) for every provenance `repository_path_or_url`
and every platform-evidence `source` field DEMO-1A's collectors write, and make the assessment
package schema reject a non-`fixture:`-prefixed record wherever the run mode is `fixture`. Add a
named test in the same shape as `test_aa4_real_evidence_purity.py`:
`test_demo1_assessment_package_provenance_is_fixture_only` sweeping every provenance record in a
built package and asserting every `source`/`repository_path_or_url` starts with the reserved
prefix, with a negative control asserting a hand-crafted package containing one unprefixed record
is rejected by the schema (`additionalProperties`/`pattern` constraint) or by the packager function.

**Warning signs:**
A provenance builder that accepts a raw path/URL parameter with no prefix step; a schema field for
`source` typed as free-form `string` with no `pattern`; a package-writer function whose signature
does not distinguish "which evidence provider produced this record."

**Phase to address:**
The read-only acquisition / provenance phase (the phase building the collector and provenance
surface) — the prefix discipline must exist before any collector is written, not retrofitted after.

---

### Pitfall 2: Provenance that is a label, not a proof

**What goes wrong:**
A provenance record can be forged or substituted after the fact — a hand-edited JSON file that
claims `collector: "github_repository_collector"`, `repository_commit_sha: "<real target SHA>"`,
and `command_or_method: "GitHub API GET /repos/.../contents"` without ever having made that call.
Nothing in the current `provenance.py` shape binds a provenance record to the evidence bytes it
claims to describe, or to the run that claims to have produced it.

**Why it happens:**
`build_provenance()` (`provenance.py:18-27`) is a pure constructor — it takes whatever `collector`,
`version`, and `repository` string it is handed and stamps a wall-clock timestamp. It has no
mechanism to prove the evidence bytes elsewhere in the record actually came from that
`repository_commit_sha`, because in this project's existing usage the SHA is *read from the
repository itself* (`git_commit_sha`) rather than asserted independently. A DEMO-1A collector
reading fixture repositories the same way is fine; the risk is a *platform*-evidence provenance
record (a recorded HTTP response) where there is no git object to re-derive the SHA from — the SHA
has to be asserted, and an assertion is not evidence.

**How to avoid:**
For repository evidence: keep deriving the SHA the existing way (`git_commit_sha` against the
fixture repository on disk), never accept it as a caller-supplied string. For recorded platform
evidence: require every recorded-response fixture to carry a content hash of the raw response body,
and require the evaluator/report layer to recompute that hash from the file the fixture claims to
be and compare — the same "recompute the digest, don't trust the declared one" pattern
`19-REVIEW.md`'s digest work already uses for `sha256`/`size_bytes` (v3.0 Integration table:
"7/7 `sha256`/`size_bytes` recomputed from committed bytes, all equal"). Name the check:
`test_demo1_platform_evidence_hash_is_recomputed_not_trusted` — construct a fixture whose declared
hash does not match its bytes and assert the loader refuses it, not merely that it accepts a
matching one (a positive-only check like the v2.0 "15/15 on garbage values" gate that still let
three fail-open paths through would not catch this).

**Warning signs:**
A provenance or evidence-record loader that reads a `sha256`/`content_hash` field and never
recomputes it; a schema that types the hash as an optional string; any code path where a recorded
platform response's authenticity rests on the fixture author having typed the right value.

**Phase to address:**
The read-only acquisition / provenance phase, with the recompute-and-compare check written in the
same plan that introduces the recorded-response fixture format (not deferred to the package phase).

---

### Pitfall 3: Nondeterministic replay — ordering, timestamps, hashing, and Windows line endings

**What goes wrong:**
The charter requires "deterministic replay" as a named acceptance property. Four independent
sources of nondeterminism can defeat it on this machine specifically: (a) dict/set iteration or
filesystem-listing order across collectors and evaluators producing a different-but-semantically-
equal package on two runs; (b) `provenance.py`'s `datetime.now(UTC)` stamp changing every run,
which is correct behavior for a real run but must be excluded from any byte-identity replay check;
(c) any hash computed over a Python object's `repr()`/`str()` rather than over canonicalized JSON
bytes, which is order-sensitive; (d) `core.autocrlf` — this is a Windows checkout
(`C:\temp\standars\hayes-verify`), and Git can silently rewrite fixture-repository line endings on
checkout/clone, so a fixture repository's blob SHAs and any evidence that includes file contents can
differ from what a Linux CI runner or the reviewer's own clone would produce.

**Why it happens:**
The project's own retrospective already names two of these as recurring, expensive-to-diagnose
classes: "Edit normalizes LF lines in mixed-ending planning files" and "the read accounting is no
longer a proportional tolerance" (credential sweep hardening against non-UTF-8/newline-bearing
paths) — this codebase has been bitten by line-ending and ordering surprises on Windows before, in
tooling, not yet in a certified transaction. `RETROSPECTIVE.md`'s v3.0 section separately records
"the report prints `hayes_verify_commit` older than HEAD... that field is build-time and on the
volatile allowlist" — i.e., this project already has the concept of a declared "volatile field
allowlist" excluded from identity/replay comparisons; DEMO-1A needs its own, and forgetting to
declare `collected_at_utc` (and any run-ID/timestamp field the orchestration entry point adds) as
volatile will make every replay compare unequal and either mask a real problem (if the comparator is
then loosened wholesale) or produce a false "not deterministic" finding.

**How to avoid:**
1. Canonicalize every written JSON artifact with sorted keys and a fixed separator
   (`json.dumps(..., sort_keys=True)`), the same discipline `contracts.py`'s freeze file already
   implies exists in principle for schemas.
2. Sort every list the package writer emits (evidence records, per-control results) by a stable key
   (control ID, then evidence ID) before serialization — never rely on collector iteration order.
3. Declare a named, explicit volatile-field allowlist (run ID, `collected_at_utc`,
   `hayes_verify_commit`-equivalent build stamp) and have the replay/determinism test strip exactly
   those fields before comparing two runs — never compare raw bytes including timestamps, and never
   loosen the comparator ad hoc to make a failure disappear (the project's own v3.0 lesson: "the
   credential sweep's allowlist deliberately *not* widened to quiet it").
4. Pin fixture repositories' checkout behavior — either commit a `.gitattributes` for the fixture
   tree forcing `-text`/LF, or read fixture file bytes with `read_bytes()` never `read_text()`
   (already a standing project pattern: "prefer `read_bytes().decode()` over `read_text()` in any
   assertion about bytes").
Name the check: `test_demo1_two_runs_over_unchanged_fixtures_are_byte_identical_modulo_volatile_fields`,
built the same way `demo0`'s own "repeated runs over unchanged inputs semantically equivalent"
requirement (v3.0 CTRL/OUT area) was — run the orchestration entry point twice, diff the JSON with
the declared volatile keys removed, assert zero diff.

**Warning signs:**
Any `set()` or unsorted `dict` used to build a list that ends up in a written artifact; a
determinism test that passes only because it was run twice in the same process (no fresh checkout);
a `.gitattributes` absent from the new fixture-repository tree; a replay comparator whose "ignore"
list was added reactively after a CI run failed rather than declared up front.

**Phase to address:**
The deterministic collector/evaluator phase for canonicalization and sorting; the assessment-package
contracts phase for declaring the volatile-field allowlist in the schema/docs; the orchestration
entry point phase for the two-run replay test itself.

---

### Pitfall 4: Target identity substitution — branch vs. SHA, forks, and renames

**What goes wrong:**
The charter's target contract binds "repository identity to an exact commit SHA." A target can
still be substituted underneath a nominally-pinned contract: a fixture "repository" built as a
branch checkout that moves if the fixture is regenerated; a fork presented under the upstream's
name/URL; a repository renamed or transferred between when the contract was written and when a
(future, DEMO-1B) live run reads it, so the same URL now resolves to different content; or a fixture
repository whose working tree is dirty relative to the pinned SHA (uncommitted local changes),
exactly the class of problem this project already tracks for the EMS sibling repository ("that
repository's working tree carries 116 dirty paths").

**Why it happens:**
It is far easier, when hand-building a fixture repository for a test, to point at "the repo at
`main`" than to pin and verify an exact SHA — and nothing forces the pin to be checked at read time
rather than only at fixture-authoring time. This project already has the right primitive
(`git_commit_sha`, `provenance.py:8-15`, `git rev-parse HEAD`) but it reads *whatever HEAD currently
is*, not "prove HEAD equals the contract's declared SHA" — a fixture repository that has moved since
the contract was written would silently pass.

**How to avoid:**
The target contract loader must call `git rev-parse HEAD` (or equivalently verify via
`git cat-file -e <sha>^{commit}` plus branch-independence) against the fixture repository at read
time and hard-fail if it does not equal the contract's declared SHA — never trust the contract's own
declaration as sufficient. Also assert the working tree is clean (`git status --porcelain` empty)
before treating fixture evidence as representative of that SHA, mirroring the project's own
"the EMS repository is read only; nothing in it is modified" and dirty-path-counting discipline
(`AUTH-01`, `dirty_path_count_raw`). Name the check:
`test_demo1_target_contract_refuses_a_fixture_repository_whose_head_does_not_match_the_pinned_sha`,
with a fixture repository deliberately advanced one commit past the contract's SHA as the negative
control. For the fork/rename risk, require the contract to carry both a normalized identity (owner/
name) and the SHA, and refuse silently accepting a URL redirect or an owner-string mismatch as
"the same target" — this is explicitly out of scope for DEMO-1A to *resolve* (no live GitHub calls),
but the contract schema and its fixture-mode loader should still be built so DEMO-1B cannot
accidentally treat "the SHA resolves somewhere" as sufficient identity proof.

**Warning signs:**
A target-contract loader that reads `repository_path_or_url` and never independently re-derives the
SHA; a fixture repository directory that is a live clone of a real upstream (risk of the "wrong
repository" class of bug CLAUDE.md's Interpreter binding entry already warns about, applied to
target repositories instead of Python interpreters — a sibling worktree silently shadowing the
intended target); no test asserting a stale/moved fixture repository is refused.

**Phase to address:**
The contracts phase (target contract schema must have a place for the pinned SHA and an explicit
"resolved-at-read-time" identity check), verified in the read-only acquisition phase where the
fixture repository is actually opened.

---

### Pitfall 5: Applicability quietly coerced to "not applicable," or unsupported controls inferred as supported

**What goes wrong:**
Two related failure shapes: (a) a control genuinely applicable to the target gets marked `NA` because
the classifier's default-on-missing-data behavior is "not applicable" rather than "unresolved" —
turning a data gap into a false negative; (b) a control with no EMS-side authority for evidence or
evaluator binding gets a `SUPPORTED`/`PASS`-shaped result because the evaluator silently falls back
to a permissive default rather than refusing. Both are exactly the "never raises ≠ fails closed"
defect class this project's own retrospective calls its headline lesson across two milestones.

**Why it happens:**
The developer's own start ruling for Question 3 anticipates this precisely: "EMS-side gaps become
written requests to EMS governance, never set by Hayes... Controls whose authority does not arrive
resolve UNSUPPORTED or HUMAN_REVIEW." The risk is not that anyone intends to set applicability —
it is that an evaluator or classifier written under time pressure treats "I don't have an
applicability answer" as equivalent to "not applicable" (both look like "nothing to report") unless
the code path is explicitly three-valued (`APPLICABLE` / `NOT_APPLICABLE` / `UNRESOLVED`) and every
call site is forced to handle all three. DEMO-0's own measured baseline is the concrete evidence this
is a real risk here: "Condition 2's reason codes include `APPLICABILITY_REQUIRES_TARGET_CLASSIFICATION`"
— i.e., today, without a target, applicability *cannot* be resolved at all; DEMO-1A's classifier is
the first code in this repository that will ever attempt it for a real (if fixture) target, so there
is no prior implementation to copy correctly or incorrectly from.

**How to avoid:**
Make the applicability/support result type a closed three-(or more)-valued enum with
`additionalProperties: false`, no default value, and a schema `required` on the field — the same
discipline `evaluator_registry`/DEMO-0's nine-state `machine_support_state` vocabulary already
established for control support (`UNSUPPORTED`/`AUTHORITY_GAP`/`HUMAN_REVIEW_REQUIRED`/...). Write
the classifier so that every code path either returns one of the enum's explicit UNRESOLVED-shaped
members or raises — there must be no code path that falls through to `NOT_APPLICABLE` or
`SUPPORTED` by omission. Name the checks: `test_demo1_applicability_classifier_never_defaults_to_not_applicable`
(drive every branch with missing/malformed EMS authority input and assert none returns
`NOT_APPLICABLE`) and `test_demo1_a_control_with_no_evaluator_binding_resolves_unsupported_not_pass`
(the "test the absence and emptiness of every field the decision reads," per the project's own
v2.0 key lesson, applied to the applicability/support decision specifically — not just the "wrong
value" shape).

**Warning signs:**
An `if applicability is None: applicability = "NOT_APPLICABLE"` line anywhere; a `.get(key, "SUPPORTED")`
default; a schema field for applicability/support typed as an open string rather than a closed enum;
a test suite that only exercises the "EMS says applicable" and "EMS says not applicable" cases and
never the "EMS says nothing" case.

**Phase to address:**
The EMS classification & applicability resolution phase, and the supported-control profile
derivation phase — both need the three-valued discipline from their first plan, not bolted on after
a two-valued version ships.

---

### Pitfall 6: An empty or all-unresolved profile reported as a successful run

**What goes wrong:**
DEMO-0's measured baseline is 0 of 80 controls demo-eligible. If DEMO-1A's bounded supported-control
profile (Question 3's "bounded set, EMS asks") legitimately resolves to a small or even empty set of
controls with data actually available in fixtures, the orchestration entry point could report
`STATUS: COMPLETE` or `run_succeeded: true` for a package that certifies nothing — exactly the
"green because there was nothing to fail" shape this project's retrospective names repeatedly ("A
check that cannot fail is indistinguishable from a check that passes").

**Why it happens:**
"The run completed without error" and "the run produced a meaningful assessment" are different
properties, and it is natural for an orchestration layer's top-level status field to conflate them —
especially because DEMO-0's own terminal record already treats `BLOCKED` as a legitimate, honestly-
reported outcome, which is the *right* instinct but easy to implement wrong: a `BLOCKED`-shaped
record is fine; a `COMPLETE`/`SUCCESS`-shaped record over zero resolved controls is not.

**How to avoid:**
Model this the same way DEMO-0 modeled `DEMO_0_STATUS`: a terminal status vocabulary where "0
controls resolved" is its own explicit state (e.g. `EMPTY_PROFILE` or
`ZERO_CONTROLS_RESOLVED`), never folded into a generic `COMPLETE`. Require the assessment package
schema to carry a resolved-control count and make the orchestration entry point's own success
predicate refuse to report a success-shaped top-level status when that count is zero — the
"the matrix reports; the gate decides" split this project already uses (v2.0's `RECOMMENDATION_PREPARED`
pattern, DEMO-0's `next_gate_record.gate_state` staying `REACHED_NOT_PERFORMED` by schema design)
generalizes directly: the package *reports* per-control results; a separate, fail-closed decider
computes the terminal status and is the only thing allowed to say `COMPLETE`. Name the check:
`test_demo1_a_package_with_zero_resolved_controls_cannot_report_a_success_status` — build a package
with an empty per-control-results list and assert the status decider returns the
zero-controls-resolved state, not `COMPLETE`, as a negative control alongside a populated-profile
positive control.

**Warning signs:**
A top-level `status` or `success` boolean computed as `not errors` rather than from the actual
resolved-control count; a certification-package template that has a "controls assessed: N" line but
no assertion anywhere that N > 0 is required for a non-degenerate success status; UAT scenarios that
only exercise a populated profile.

**Phase to address:**
The assessment package / orchestration entry point phase, with the fail-closed status decider
written and negative-controlled before the certification package phase consumes its output.

---

### Pitfall 7: DEMO-0 artifacts, or candidate EMS material, mistaken for published EMS authority

**What goes wrong:**
DEMO-1A's supported-control profile is explicitly "derived from DEMO-0" per the charter. That
makes it tempting to read `generated/demo/demo_0_control_support_matrix.json` (a Hayes-produced
*reconciliation* artifact) as if it were EMS authority itself, or to read the untracked
`wave2d_evaluator_registry_v1_8.json` / its `_draft` variant (already measured `CANDIDATE`, never
`PUBLISHED`, on this branch) as authoritative evaluator binding. `AUTHORITY.md` is explicit that
Hayes "may not... override EMS control definitions" or "accept results on behalf of EMS" — treating
a Hayes-generated ledger as EMS authority is a live instance of exactly that boundary violation,
just one hop removed (via DEMO-0's own output rather than directly).

**Why it happens:**
DEMO-0's matrix *looks* authoritative — it is a carefully reconciled, 80-row, cited, schema-
constrained artifact — and it is the only convenient single file that already has "which controls,
which evaluator" in one place. But it is Hayes's *reconciliation of* EMS authority at a point in
time, not EMS authority itself; its own AUTH-02..04 discipline exists specifically to keep
`PUBLISHED`/`CANDIDATE`/`ACTIVATED` distinguished, and that discipline has to be re-applied, not
assumed inherited, by any new code that reads the matrix rather than the underlying EMS catalog.

**How to avoid:**
The profile-derivation code must re-resolve authority from the same pinned EMS commit AUTH-02's
classifier uses (or its DEMO-1A-era pinned successor), not read `demo_0_control_support_matrix.json`
as if its `machine_support_state` values were themselves EMS authority — the matrix may be read as a
*prior computation to cross-check against*, never as the sole source of truth for a fresh profile
decision. Extend AUTH-02's own classifier (`authority_admitted: false` for every candidate-surface
member — REUSE-03's measured guarantee) to cover any new source DEMO-1A reads, rather than writing a
second, unaudited classifier. Name the check:
`test_demo1_profile_derivation_never_classifies_a_demo0_artifact_as_published_ems_authority` and
`test_demo1_the_untracked_evaluator_registry_v1_8_stays_candidate_not_published` (a direct
extension of the existing AUTH-02 classifier tests, applied to whatever new registry file DEMO-1A's
profile phase reads).

**Warning signs:**
Code that imports or reads `demo_0_*.json` and treats a `machine_support_state` value as a ground-
truth applicability/support answer rather than as an input to re-derive against EMS directly; any
new authority classifier that does not reuse or extend AUTH-02's existing `PUBLISHED`/`CANDIDATE`/
`ACTIVATED` vocabulary; a profile-derivation function with no cited EMS source path in its output.

**Phase to address:**
The supported-control profile derivation phase, first — this is the phase whose entire job is
"read DEMO-0, propose a bounded profile," so the published/candidate discipline has to be explicit
in its first plan.

---

### Pitfall 8: Secret or token material in recorded platform responses

**What goes wrong:**
A "recorded platform response" fixture (the mechanism DEMO-1B will eventually replace with a real
GitHub API call) is, structurally, a snapshot of whatever HTTP request/response pair someone
captured — and GitHub API responses routinely echo back authorization-adjacent material: an
`installation_id`, a `App ID`, rate-limit headers naming the authenticated app, and — if captured
carelessly from a real debugging session — an actual bearer token in a request header that got
included in the recording by accident. This repository's credential sweep already treats this class
of leak as CRITICAL severity (D5-11/D5-12's five-GitHub-token-prefix, PEM-header sweep).

**Why it happens:**
Recording fixtures from real tooling (a browser devtools export, an `httpie -v` transcript, a
`requests` session dump) captures request headers by default, and it is easy to redact the response
body's business content while missing a header line, or to miss a token embedded in a URL
(`?access_token=...`) rather than a header. The existing sweep is tuned for *committed source and
prose*; a large recorded-response JSON blob is exactly the kind of new, large, machine-generated
file where a human reviewer is least likely to read every byte before committing.

**How to avoid:**
Never capture recorded-response fixtures from a live authenticated session; author them by hand
from the public GitHub REST API documentation's example payloads, or synthesize them
programmatically with placeholder values — this keeps the fixture format decision (schema shape)
separate from ever touching real credentials at all. Before committing any new fixture directory,
run the existing repository-wide credential sweep
(`tests/test_aa4_suite_credential_sweep.py`'s `test_no_real_credential_or_key_material_in_the_repository`)
against the new paths specifically rather than assuming a later full-suite run will catch it —
that test already covers `git ls-files` union untracked, so newly-added fixtures are in scope by
construction the moment they are added, but the discipline is to *run it before* committing, given
the project's own recorded lesson that this sweep has needed CRITICAL-severity widening five times
(D5-11, D5-12, CR-03, WR-G08, WR-07/WR-G09) because each new artifact shape found a gap.

**Warning signs:**
A recorded-response fixture with an `Authorization` header key present at all (even redacted —
prefer omitting the key entirely); a fixture whose content was produced by copy-pasting from a real
terminal session; any fixture file larger than a hand-authored one would plausibly be, suggesting a
raw capture rather than a synthesized example.

**Phase to address:**
The read-only acquisition / provenance phase, where the recorded-response fixture format is first
defined — the "author, don't capture" rule belongs in that phase's own PATTERNS/CONTEXT doc so every
later plan adding a fixture inherits it.

---

### Pitfall 9: Path traversal or junction escape in assessment-package writes

**What goes wrong:**
The assessment package writer resolves output paths from data that is, ultimately, target-derived
(a repository name, a control ID, an evidence filename) and writes files under a package directory.
If any path segment is taken from untrusted/target-derived input without confinement, a
maliciously- or accidentally-crafted value (`../../etc`, a backslash on Windows, a junction into a
case-variant sibling directory) can write or read outside the intended package tree. This exact
defect class was found, fixed, and then found *again in a narrower form* in this repository's own
Phase 19 report-citation code: `CR-01`/`GC-WR-01` — a junction to a case-variant twin of
`generated/demo` escaping a `Path.parents`-based confinement check because that check compares
case-insensitively on Windows.

**Why it happens:**
Case-insensitive path comparison is Windows' default behavior, and `Path.parents` membership
inherits it silently — a confinement check that looks correct (and passes every ordinary test) is
still bypassable by an attacker (or a careless fixture author) who creates a junction whose name
differs from the protected directory only in letter case. This machine is Windows
(`C:\temp\standars\hayes-verify`), so this is not a theoretical cross-platform concern for DEMO-1A —
it is the same OS the prior instance was found on, in the same repository, eight commits ago in
project history.

**How to avoid:**
Do not re-derive a new confinement check for the package writer from scratch. Reuse or directly
extend `demo0_report.py`'s post-`GC-WR-01`-fix pattern once it exists (backslash refusal before any
filesystem call, plus resolved-path-inside-resolved-parent confinement) — and, because `GC-WR-01`
itself is *still open* as disclosed debt in this repository (case-variant junction escape not yet
closed anywhere), DEMO-1A's package writer must not assume that pattern is already safe; it must add
the fix `19-REVIEW-GAPCLOSURE.md` describes but Phase 19 did not ship (a case-sensitive real-path
comparison, e.g. via `os.path.realpath` combined with a byte-for-byte prefix check rather than
`Path.parents` membership, or a Windows `GetFinalPathNameByHandle`-based canonicalization). Name the
check: `test_demo1_package_writer_refuses_a_junction_to_a_case_variant_sibling_directory` — the same
scenario `19-REVIEW-GAPCLOSURE.md`'s vector table already describes (`generated/demo/lnk` → a
junction pointing at `generated/DEMO`), applied to DEMO-1A's own package output directory, run as a
genuine negative control (construct the junction, attempt the write/read, assert refusal) rather
than asserted by comment.

**Warning signs:**
A path-confinement check using `resolved_path in candidate.parents` or `str.startswith()` on a
resolved path without first normalizing case on Windows; any package-writer code path that builds an
output path by string concatenation rather than `Path` joins followed by `.resolve()` and an
explicit confinement assertion; no test that creates an actual junction/symlink to prove the
confinement.

**Phase to address:**
The assessment package phase (package writer) and the certification package phase (if it separately
resolves citations into the package) — both should be scoped in the roadmap to require the fix
`GC-WR-01` left open, not merely the level of protection `CR-01` already shipped.

---

### Pitfall 10: New fixtures silently trip (or silently evade) existing repository-wide gates

**What goes wrong:**
This repository runs several repository-wide sweeps that scope by `git ls-files` union untracked
(the credential sweep) or by a fixed file surface (the interpreter-binding detector's exemptions,
the line-length gate's per-file allowlist). A large batch of new DEMO-1A fixtures — recorded
platform responses, synthetic repository trees, contract examples — can (a) trip the credential
sweep on a false positive (a synthetic access-token-shaped string used as a realistic example value
without being an actual secret, still matching the `ghp_`+36-char pattern), (b) get miscounted by
the line-length gate if a fixture file is JSON with long single-token lines (the project's own
established carve-out for "exact single-token" E501 exceptions), or (c) get silently *excluded* from
a sweep's surface the way `generated/` and `evidence/` already are in `.gitignore` — meaning a
secret or path-traversal defect inside `generated/demo1a_*` output would never be swept at all if
new package output lands under an already-ignored directory.

**Why it happens:**
The credential sweep's pattern-matching is necessarily heuristic (payload-length floors, PEM
fence matching) — it has needed five rounds of widening already (D5-11 through WR-G09) precisely
because each new artifact *shape* found a gap the previous shape didn't need to cover. Fixture
repositories and recorded responses are a genuinely new shape this sweep has never been exercised
against. Separately, `.gitignore` already excludes `generated/` and `evidence/` wholesale — which is
correct for keeping large generated output out of the tree, but means any assessment-package output
DEMO-1A writes there is invisible to `git ls-files` and therefore invisible to the credential sweep
unless the package is *also* committed as a fixture-mode golden under a tracked path.

**Why it happens (evasion is worse than the false positive):**
A false positive (the sweep flagging a synthetic-but-secret-shaped example) is a nuisance, fixed by
constructing the example to deliberately fail the length/prefix heuristic (e.g. a fake token shorter
than the 36-character payload floor, or a placeholder like `<REDACTED>`). A false negative — a real
secret landing in an ignored, unswept directory — is silent and worse; per the memory note "generated/
artifacts cannot classify CANDIDATE," this project already knows `generated/` is opaque to at least
one existing classifier.

**How to avoid:**
Do not author fixture "secret-shaped" example values that happen to satisfy the sweep's own
patterns; use clearly-fake placeholders below the payload-length floor or with an obviously invalid
character set. Separately, decide explicitly (and record the decision) whether DEMO-1A's fixture-run
assessment packages are committed as tracked golden fixtures under `tests/fixtures/` (swept) or
written only to the gitignored `generated/`/`evidence/` trees (not swept) — if the latter, the
credential sweep and the path-confinement test from Pitfall 9 must be run explicitly against a
sample generated package as part of the phase's own verification, not assumed covered by the
standing full-suite run. Name the check:
`test_demo1_a_generated_sample_package_passes_the_credential_sweep_when_run_explicitly` (documents
the deliberate scoping decision as an executable check rather than leaving it implicit) plus a
reused/extended `test_no_real_credential_or_key_material_in_the_repository` run with the new fixture
paths named in its pinned exclusion/surface list, never silently absorbed by a wildcard.

**Warning signs:**
A fixture value matching `ghp_`/`gho_`/`ghu_`/`ghs_`/`ghr_` followed by 36+ characters anywhere in a
new file; a new output directory added to `.gitignore` without a corresponding decision about how
(or whether) its contents get swept; a phase's VERIFICATION.md citing "the credential sweep passed"
without stating whether the new fixture paths were inside or outside its scanned surface.

**Phase to address:**
Every phase that adds a fixture directory — but the *decision* (tracked golden vs. gitignored
generated output, and how each is swept) belongs in the contracts phase, so every later phase
inherits one answer instead of five ad hoc ones.

---

### Pitfall 11: A DEMO-1A contract or guarantee that DEMO-1B cannot honor without relaxing it

**What goes wrong:**
DEMO-1A's contracts, collectors, and package format are built and proven entirely against fixtures.
If any of them encode an assumption that is only true of fixtures — a fixed, small, enumerable set
of evidence files; a synchronous, always-succeeding read; a provenance shape with no room for
"platform returned 403/404/rate-limited"; a determinism guarantee that implicitly relies on the
fixture repository never changing between two reads — then DEMO-1B (v4.1) will be structurally
forced to either violate the contract or water it down, at exactly the point (a live, one-shot,
irreversible run) where weakening a guarantee is most costly. The charter is explicit that DEMO-1B
"must be able to reuse 1A's machinery" — a design that cannot survive contact with a live GitHub API
without a rewrite has failed that requirement even though it will look complete inside v4.0.

**Why it happens:**
Fixtures are, by construction, complete, static, and always present — it is easy to write a collector
whose only error path is "file not found in `tests/fixtures/`" and never model "the platform
returned an error, a partial result, a rate limit, or a conflicting/insufficient answer," even
though the charter names exactly those states ("fail-closed handling of missing, unsupported,
conflicting, or insufficient evidence") as in-scope for DEMO-1A itself. If DEMO-1A's fail-closed
handling is only ever exercised against a missing-fixture-file error, the code proving it will not
generalize to a live 403/429/five-minute-timeout, and the gap will only be discovered when DEMO-1B
is underway — at which point "add a live error path" is a change to code that has already been
certified once.

**How to avoid:**
Model the platform-evidence collector's failure modes as an explicit, closed vocabulary from the
start — `MISSING` / `UNSUPPORTED` / `CONFLICTING` / `INSUFFICIENT` / `PLATFORM_ERROR` /
`RATE_LIMITED` — and prove DEMO-1A's fail-closed handling against *fixtures that simulate every one
of those states*, not only "file absent." A recorded-response fixture can (and should) represent a
simulated 403, a simulated rate-limit header, and a truncated/partial JSON body, exactly as fixtures
already simulate "blocked" outcomes elsewhere in this project (`aa4_run_orchestration`'s sealed
`EXECUTION_BLOCKED` record is the precedent: a state machine proven complete against every state it
declares, not just the happy path). Separately, keep the collector interface itself
transport-agnostic — a `Callable[[], EvidenceEnvelope]` seam (the same zero-argument-Protocol-seam
discipline `aa4_real_evidence.py` already uses to keep `aa4_run_orchestration.py` pure) so that
swapping the fixture-backed implementation for a live GitHub-API-backed one in DEMO-1B changes only
the seam's concrete implementation, never its callers or its contract. Name the check:
`test_demo1_collector_fail_closed_states_are_exercised_by_simulated_platform_errors_not_only_missing_files`,
requiring at least one fixture per named failure state, and
`test_demo1_orchestration_entry_point_depends_only_on_the_collector_protocol_not_a_concrete_fixture_provider`
(an import-closure / call-graph check in the shape of `test_real_evidence_import_closure_is_allowlisted`,
asserting the orchestration module never imports the fixture-evidence-provider module directly).

**Warning signs:**
A collector function whose only exception path is `FileNotFoundError`; a fail-closed state
vocabulary with fewer members than the charter's own named list ("missing, unsupported, conflicting,
or insufficient"); an orchestration module that imports the fixture provider module by name rather
than receiving it through an injected seam; no fixture anywhere simulating a platform error response.

**Phase to address:**
The deterministic collector/evaluator phase, where the failure-state vocabulary and the
transport-agnostic seam are architectural decisions that must be made before DEMO-1B exists to
validate them against — retrofitting a seam after DEMO-1A's collectors are written directly against
fixture paths is exactly the kind of rework CLAUDE.md's Scope section is trying to make unnecessary.

---

## Technical Debt Patterns

| Shortcut | Immediate Benefit | Long-term Cost | When Acceptable |
|----------|-------------------|----------------|-----------------|
| Hand-crafting one "happy path" fixture repository and evidence set, deferring failure-state fixtures | Faster first green run | Fail-closed handling (Pitfall 11) proven against nothing but the absent-file case; DEMO-1B discovers the gap live | Never for the collector/evaluator phase; acceptable only as the very first spike before the phase's real plans, if explicitly labeled a spike |
| Reading `demo_0_control_support_matrix.json` directly instead of re-resolving EMS authority | Reuses an already-built, well-tested artifact | Silently promotes a Hayes reconciliation to EMS authority (Pitfall 7) | Only as a cross-check input alongside independent re-resolution, never as the sole source |
| Skipping the fixture-source prefix on provenance during early prototyping ("add it later") | Faster first collector | Every record written before the prefix exists is indistinguishable from live evidence (Pitfall 1); retrofitting means re-auditing every prior fixture | Never — add the prefix in the same commit as the first collector, not after |
| Comparing two orchestration runs' raw JSON bytes instead of building a volatile-field-aware comparator | Simple determinism test to write | False "not deterministic" failures on timestamp fields, inviting the comparator to be loosened wholesale rather than precisely (Pitfall 3) | Never; the volatile-field allowlist is cheap to build once and should be built first |
| Treating `generated/`'s `.gitignore` exclusion as "not my problem, it's ignored" | No extra sweep work | A real secret or path-traversal defect in generated package output goes permanently unswept (Pitfall 10) | Never for anything the certification package phase will hand to a human reviewer |

## Integration Gotchas

| Integration | Common Mistake | Correct Approach |
|-------------|----------------|-------------------|
| EMS sibling repository (`../ems`) | Reading the working tree instead of pinned committed objects, or treating an untracked/candidate file as published (the exact mistake the v3.0 Amendment 2 section documents happening once already, with `wave2d_evaluator_registry_v1_8.json`) | Pin an exact EMS commit for DEMO-1A the same way v3.0 pinned `62a8955dc2`; re-run AUTH-02's classifier against it rather than assuming last milestone's classification still applies |
| GitHub REST/platform API shape (`pilots/github_collectors.py`, `pilots/github_evaluators.py`) | Modeling only the 200-OK response shape from the existing pilots code, since it was written before fail-closed platform-error handling was a named requirement | Extend or wrap the pilots collectors so every call site distinguishes 2xx / 4xx / 5xx / rate-limited rather than only parsing a success body |
| `jsonschema` contract validation (`contracts.py`) | Adding new DEMO-1A contract schemas without `additionalProperties: false`, the discipline every other schema in this repo already uses | Copy the existing schema style exactly — `additionalProperties: false` at every level, closed enums for status fields, `required` for every field a decision reads |
| `git` subprocess calls (`provenance.py`) | Assuming `git -C <repo> rev-parse HEAD` always succeeds; a malformed or non-git fixture "repository" directory raises `CalledProcessError` uncaught | Wrap every `git_commit_sha` call site in the target-contract loader with an explicit, fail-closed handler that reports a governed `MALFORMED_TARGET` state, not an unhandled exception |

## Performance Traps

| Trap | Symptoms | Prevention | When It Breaks |
|------|----------|------------|----------------|
| A single monolithic determinism/replay test that runs the full orchestration entry point twice over every fixture in the suite | Full-suite runtime grows past the project's already-measured 8.5–30 minute variance, risking the executor-watchdog kill this project's retrospective already names ("Executor watchdog kills foreground long pytest") | Scope the two-run replay test to one representative fixture set per phase's own verification, not the entire fixture corpus; background any run over ~1 minute per this project's own established practice | Once the fixture corpus grows past a handful of target repositories, or once evidence records include large recorded-response bodies |
| The credential sweep re-scanning every fixture byte-for-byte on every new DEMO-1A fixture addition | Sweep runtime grows linearly with fixture corpus size, on a sweep already widened five times for correctness, not speed | Keep the sweep's `_PINNED_UNREADABLE_PATHS`-style exact-accounting discipline rather than a proportional tolerance (the project's own WR-07 lesson against loosening to "good enough") even as the corpus grows | Not yet measured for this milestone's fixture volume; watch if a phase's own verification run starts approaching the full-suite budget on the sweep alone |

## Security Mistakes

| Mistake | Risk | Prevention |
|---------|------|------------|
| Recording a real, authenticated platform response as a fixture (Pitfall 8) | Live GitHub App token or installation-scoped material committed to a fixture-tracked path | Author fixtures by hand from public API documentation; never capture from a live debugging session |
| Reusing `Path.parents`-based confinement for the package writer without closing the case-insensitivity gap `GC-WR-01` already found (Pitfall 9) | Junction/symlink escape writes or cites outside the intended package directory on this Windows machine | Case-sensitive real-path comparison, not `Path.parents` membership; genuine junction-construction negative control |
| Treating a DEMO-0 reconciliation artifact as EMS authority (Pitfall 7) | Violates `AUTHORITY.md`'s "may not override EMS control definitions" boundary one hop removed | Re-resolve authority from the pinned EMS commit directly; use DEMO-0's matrix only as a cross-check |
| Applicability/support classifier defaulting on missing data (Pitfall 5) | A genuinely-applicable or genuinely-unsupported control silently reports the wrong state, undermining the entire certification package's trustworthiness | Closed three(+)-valued enum, no default, every branch explicit |
| Treating `generated/`'s gitignore exclusion as sweep coverage (Pitfall 10) | Real secret or traversal defect in generated package output goes permanently unswept | Explicitly decide and test the sweep's coverage of generated output, per phase |

## UX Pitfalls

| Pitfall | User Impact | Better Approach |
|---------|-------------|-------------------|
| Orchestration entry point's JSON output uses the same top-level shape for "ran to completion with results" and "ran to completion with an empty/unresolved profile" (Pitfall 6) | The human reviewer at the certification gate cannot tell a real assessment from a vacuous one without reading every row | A distinct, unmistakable terminal status value for the zero/near-zero-resolved-controls case, surfaced at the top of both the JSON and the certification package's human-readable summary |
| Certification package omits *why* a control resolved `UNSUPPORTED`/`HUMAN_REVIEW` (just the terminal state, no evidence trail) | Reviewer cannot evaluate whether an `UNSUPPORTED` result is a real EMS-authority gap or a Hayes bug | Carry the same "evaluator rationale, provenance, unresolved and human-review conditions" the charter already names, for every control, not only the ones that resolved cleanly |
| Fixture-only DEMO-1A run and a (future) DEMO-1B live run produce visually identical package output with no obvious "this was a fixture run" marker at the top level | Risk of a fixture-run package being mistaken for a certified live result if handled outside the code (e.g. pasted into a document) | A prominent, schema-required top-level `run_mode: FIXTURE \| LIVE` field, not just the buried per-record `fixture:` prefix from Pitfall 1 |

## "Looks Done But Isn't" Checklist

- [ ] **Target contract:** Often missing a read-time re-verification that the fixture repository's
      actual HEAD equals the contract's declared SHA — verify with a test that advances the fixture
      repository one commit and asserts refusal (Pitfall 4).
- [ ] **Supported-control profile:** Often missing the "authority did not arrive" path entirely
      (only "authority says yes" and "authority says no" are tested) — verify by driving the
      classifier with EMS input that has no applicability/support answer at all and asserting
      `UNSUPPORTED`/`HUMAN_REVIEW`, never a default (Pitfall 5, 7).
- [ ] **Provenance records:** Often missing the fixture-source prefix on *platform* evidence
      specifically, even when repository evidence correctly carries it — verify by sweeping every
      provenance record in a built package, not just the repository-collector ones (Pitfall 1).
- [ ] **Fail-closed evidence handling:** Often proven only against "file not found," never against a
      simulated platform error/rate-limit/partial response — verify one fixture exists per named
      failure state in the charter's own vocabulary (Pitfall 11).
- [ ] **Deterministic replay:** Often "proven" by running the same process twice without a fresh
      checkout, so filesystem-order and Windows CRLF drift never get exercised — verify with a
      genuinely separate checkout/run and byte comparison after stripping the declared volatile
      fields (Pitfall 3).
- [ ] **Assessment package writer:** Often confinement-checked only against `../`-style traversal,
      never against a junction/symlink to a case-variant sibling — verify with an actual constructed
      junction, the same vector `GC-WR-01` found (Pitfall 9).
- [ ] **Certification package:** Often complete-looking with a `status: COMPLETE` field that was
      never checked against a resolved-control count — verify a zero-resolved-controls package
      cannot report that status (Pitfall 6).

## Recovery Strategies

| Pitfall | Recovery Cost | Recovery Steps |
|---------|----------------|-----------------|
| Fixture evidence found unmarked in a committed package (Pitfall 1) | MEDIUM | Add the reserved-prefix schema constraint, sweep every already-committed package, regenerate any that fail; because DEMO-1A never authorizes live persistence, no real evidence is at risk — only re-authoring is needed |
| DEMO-0 artifact found treated as EMS authority somewhere in the profile derivation (Pitfall 7) | HIGH | Re-derive the profile from the pinned EMS commit directly; diff against the previously-shipped profile; any control whose resolution changes must be re-reviewed at the certification gate before it can be considered settled |
| A `GC-WR-01`-class path escape found in the package writer after fixtures already committed (Pitfall 9) | MEDIUM | Fix the confinement check (case-sensitive real-path comparison), add the junction-construction negative control, re-run the full package-writer test suite against every existing committed fixture package to confirm none relied on the escaped behavior |
| Nondeterministic replay discovered late (two runs disagree beyond declared volatile fields) (Pitfall 3) | LOW–MEDIUM | Diff the two runs' JSON to localize the unsorted collection or uncanonicalized hash; fix at the source (sort before serialize), never by widening the volatile-field allowlist to hide the disagreement |
| A collector's fail-closed handling found proven only against missing-file errors, with DEMO-1B already underway (Pitfall 11) | HIGH | The cost the pitfall exists to prevent — retrofitting a transport-agnostic seam and a full failure-state vocabulary onto code DEMO-1B is actively depending on; budget this as a full sub-phase, not a patch |

## Pitfall-to-Phase Mapping

| Pitfall | Prevention Phase | Verification |
|---------|-------------------|----------------|
| 1. Fixture evidence mistaken for live | Read-only acquisition / provenance phase | `test_demo1_assessment_package_provenance_is_fixture_only` |
| 2. Provenance without a verifiable root | Read-only acquisition / provenance phase | `test_demo1_platform_evidence_hash_is_recomputed_not_trusted` |
| 3. Nondeterministic replay | Deterministic collector/evaluator phase + assessment package phase | `test_demo1_two_runs_over_unchanged_fixtures_are_byte_identical_modulo_volatile_fields` |
| 4. Target identity substitution | Contracts phase (schema) + read-only acquisition phase (loader) | `test_demo1_target_contract_refuses_a_fixture_repository_whose_head_does_not_match_the_pinned_sha` |
| 5. Applicability/support inferred | EMS classification & applicability phase + profile derivation phase | `test_demo1_applicability_classifier_never_defaults_to_not_applicable` |
| 6. Empty profile reported as success | Assessment package / orchestration entry point phase | `test_demo1_a_package_with_zero_resolved_controls_cannot_report_a_success_status` |
| 7. DEMO-0/candidate artifact mistaken for EMS authority | Supported-control profile derivation phase | `test_demo1_profile_derivation_never_classifies_a_demo0_artifact_as_published_ems_authority` |
| 8. Secrets in recorded platform responses | Read-only acquisition / provenance phase | `test_no_real_credential_or_key_material_in_the_repository` run explicitly against new fixture paths |
| 9. Path traversal / junction escape | Assessment package phase + certification package phase | `test_demo1_package_writer_refuses_a_junction_to_a_case_variant_sibling_directory` |
| 10. New fixtures trip or evade existing gates | Contracts phase (decide sweep scope) + every phase adding fixtures | `test_demo1_a_generated_sample_package_passes_the_credential_sweep_when_run_explicitly` |
| 11. DEMO-1A guarantee DEMO-1B must relax | Deterministic collector/evaluator phase | `test_demo1_collector_fail_closed_states_are_exercised_by_simulated_platform_errors_not_only_missing_files`, `test_demo1_orchestration_entry_point_depends_only_on_the_collector_protocol_not_a_concrete_fixture_provider` |

## Sources

- `C:\temp\standars\hayes-verify\.planning\PROJECT.md` — DEMO-1A charter, target features, developer
  start rulings, constraints, measured DEMO-0 baseline, prior-milestone Key Decisions table.
- `C:\temp\standars\hayes-verify\.planning\v4.0-MILESTONE-START-RULINGS.md` — verbatim developer
  charter and six `AskUserQuestion` rulings defining DEMO-1A's authority boundary and the
  DEMO-1A/DEMO-1B split.
- `C:\temp\standars\hayes-verify\.planning\RETROSPECTIVE.md` — cross-milestone lessons: "never
  raises ≠ fails closed," "a mitigation must name what enforces it," staling digests, CRLF/`read_text`
  traps, threat-ID collisions, executor/environment hazards.
- `C:\temp\standars\hayes-verify\CLAUDE.md` — threat-model enforcement rule, environment invariants
  (interpreter binding, protected worktree), scope, human-checkpoint discipline, anti-patterns.
- `C:\temp\standars\hayes-verify\.planning\v3.0-MILESTONE-AUDIT.md` — carried tech debt (GC-WR-01
  case-variant junction escape, GC-WR-02 symlink cycle, GC-WR-03 nested nulls / silent MATCH),
  security-audit and Nyquist residuals, the "digest over shared files is fragile" lesson.
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-REVIEW-GAPCLOSURE.md`,
  `19-SECURITY.md`, `19-VALIDATION.md`, `19-CHECKPOINT-GAPCLOSURE-REVIEW.md` — GC-WR-01/02/03's
  exact mechanism, vector table, and disclosed-debt disposition, read directly.
- `AUTHORITY.md` — the Hayes/EMS authority boundary DEMO-1A's profile derivation and applicability
  resolution must not cross.
- `src/hayes_verify/provenance.py`, `contracts.py`, `aa4_fixture_evidence_provider.py`,
  `aa4_real_evidence.py` — read directly for the existing provenance shape, the `fixture:` reserved-
  prefix precedent, the zero-argument-seam purity discipline, and the schema-validation style this
  milestone's new modules should extend rather than reinvent.
- `tests/test_aa4_suite_credential_sweep.py` — read directly for the credential sweep's five rounds
  of widening (D5-11/D5-12, CR-03, WR-G08, WR-07/WR-G09) and its exact-accounting discipline.
- `.gitignore` — read directly; confirms `generated/` and `evidence/` are excluded from
  `git ls-files`, the scoping gap Pitfall 10 depends on.

---
*Pitfalls research for: DEMO-1A external repository assessment MVP (build & certification on
fixtures) — hayes-verify*
*Researched: 2026-09-15*
