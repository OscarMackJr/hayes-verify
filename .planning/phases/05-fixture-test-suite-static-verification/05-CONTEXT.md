# Phase 5: Fixture Test Suite & Static Verification - Context

**Gathered:** 2026-08-29
**Status:** Ready for planning

> **Provenance of these decisions, stated plainly.** All sixteen decisions below were presented as
> Claude's recommendation and the developer selected the recommended option in each case, presented
> and answered individually with the measurement behind it stated before the question — the 04-CONTEXT
> provenance, unchanged. **That is not a human ruling on any of them, and none may be cited as one.**
> The single genuine human ruling this phase asks for is D5-13's checkpoint, which has **not** been
> performed.
>
> **A second, sharper caution specific to this phase.** Several decisions below were reached *after*
> a measurement corrected an earlier number I had presented (18 → 9 on coverage; 18 → 3 on the
> credential sweep). Where this document states a count, it states where and how it was measured.
> Re-measure at plan time rather than citing these figures; the worktree drifts.

<domain>
## Phase Boundary

The suite-wide invariants that only hold once all four AA4 modules and their per-module tests exist:
the complete fixture suite runs offline with no unmocked network call, every governed-stop /
fail-closed path named in Phases 1–4 has at least one dedicated test rather than only a success-path
test, no real credential or key material appears anywhere in the repository, and `ruff check` passes
clean on the AA4 surface under the project's existing configuration with the pytest configuration
unmodified.

Requirements: TEST-01 … TEST-04.

**Six decisive measurements that shaped this phase.** All taken at HEAD `faf428a205` under
`./.venv/Scripts/python.exe`.

1. **The suite baseline is 554 passed in 9.50s; `git status --porcelain` is at 255 entries.**
   The floor Phase 5 must hold, extending D3-30/Phase 4's policy. 480 of the 554 tests are AA4
   (`tests/test_aa4_*.py`), 74 are Wave 2D.

2. **`ruff check` on the AA4 surface FAILS today — criterion 4 is red before the phase starts.**
   One error: `SIM103` at `src/hayes_verify/aa4_real_evidence.py:289`, in `_is_calendar_valid_instant`'s
   deliberately uniform six-clause guard ladder. It landed in `900ecc7b10 fix(03): CR-02 restate
   timestamp validation with real calendar/time range checks` — **a code-review remediation commit**.
   Per-task scoped lint was supposed to catch it and did not, which is itself the argument for a
   suite-wide gate. Everything else is clean: the four impure supports, all 20 AA4 test files, and
   even the nine purity violator fixtures (they violate *purity*, not lint).

3. **That rule comes from ruff's defaults, not from this project's config — so criterion 4's verdict
   is environment-dependent.** `ruff check --isolated` on a fresh file with no configuration also
   flags SIM103. The project's `pyproject.toml` contributes only `line-length = 100`; the 413
   enabled rules (preview disabled, `E501` not among them) are ruff 0.16.3's default set. The dev
   extra pins `ruff>=0.12,<1`, and under 0.12's much smaller default set SIM103 almost certainly
   never fires. D-01 forbids editing `pyproject.toml`, so the pin cannot live there.

4. **Nine reason codes have zero reference anywhere in `tests/`; the behaviour-coupled figure will
   be higher.** 75 module-owned codes across the four modules (15 LAUNCH, 15 RUNTIME, 16 EVIDENCE,
   29 ORCH). A plain-substring scan finds 9 with no reference at all, **all `ORCH_`**, including
   `ORCH_UNDERLYING_RESULT_UNRESOLVED` — emitted at `aa4_run_orchestration.py:994` on the gate-1
   aggregation path that ORCH-04 rests on — and `ORCH_SINK_UNAVAILABLE`, which no test names.
   A naive assert-scoped scan reported 18, but **that number is inflated**: it misses codes fed
   through `@pytest.mark.parametrize` (e.g. `EVIDENCE_CLOCK_MALFORMED` is genuinely covered at
   `tests/test_aa4_real_evidence.py:301`). **The true behaviour-coupled figure is unmeasured and must
   be measured by the analyser D5-03 specifies, in the plan that builds it.** Treat 9 as the floor,
   not the answer.

5. **A false green is already sitting in the tree, pre-written.**
   `tests/test_aa4_real_evidence.py:917-935` defines module-level `_TIER_1_CODES`/`_TIER_2_CODES`
   tuples consumed by `test_reason_vocabulary_is_internally_consistent`, whose assertion is
   `getattr(module, code) == code`. It names 16 reason codes inside asserts and **exercises no
   governed stop at all**. Any lenient coverage rule scores those 16 as covered by a tautology.
   This is why D5-03 is behaviour-coupled and not lexical.

6. **Criterion 3, read literally, is vacuous today.** `tests/fixtures/**` is 34 files with **zero**
   hits on the six existing key-material patterns, and no plausible way to have one. A repo-wide
   scan of all 957 tracked-plus-untracked paths finds 18 hits, **every one a detector or a discussion
   of detectors** (13 Phase 1/4 planning docs quoting the pattern strings, two pre-existing Wave 2C
   secret-scan scripts, `scripts/preflight_hayes_verify_repository.py`, and the two AA4 purity tests
   already handled by `_THIS_FILE_ENTRY`). Shape-tightening the patterns — a token prefix *plus its
   payload*, a PEM header *with a matching END* — drops 18 → **3**, all three being carriers of the
   detector's own synthetic control.

**Phase 5's surface is additive-only, with exactly one documented exception.** No prior-phase test
file is modified; the one exception is the `# noqa: SIM103` comment D5-05 adds to
`src/hayes_verify/aa4_real_evidence.py`. Unlike Phases 1–4, **this phase makes no shared-schema
edit** — no `checks[].check` enum widening, because Phase 5 emits no governed records. D3-17's
first-plan rule has nothing to apply to here.

**Not this phase:** the D8 implementation review and corrected readiness (Phase 6, GATE-01…05),
including Phase 4's outstanding D4-15 scope ruling and the cross-module reason-code index; any live
run, live evidence, result persistence, or authorization of any kind.

</domain>

<decisions>
## Implementation Decisions

*Decision IDs continue the `D2-NN`/`D3-NN`/`D4-NN` convention as `D5-NN`. Note: the automated
decision-coverage gate does not detect phase-prefixed IDs — only the plan-checker verifies them
(carried forward from 03- and 04-CONTEXT.md).*

### The governed-stop coverage gate (TEST-02, criterion 2)

- **D5-01: The gate's expected set is derived from each module's own frozen reason vocabulary — all
  75 codes, not the ~12 conditions the criteria name.** The gate imports the four modules and reads
  their own `LAUNCH_`/`RUNTIME_`/`EVIDENCE_`/`ORCH_` constants and `PRIMARY_REASON_PRECEDENCE`.
  Derivation over enumeration: a code added in a future phase is covered the day it lands, and the
  expected set can never silently narrow. **Non-vacuity is intrinsic and does not need a synthetic
  control — the gate fails red on arrival against a real gap.**
  *Considered and rejected:* a criteria-derived map of ~12 conditions (exactly the criterion's words,
  but the expected set would be hand-written — the T-2-43 shape — and it would pass green today while
  `ORCH_UNDERLYING_RESULT_UNRESOLVED` stays unasserted); building both (two gates to keep honest, for
  a narrow one that adds nothing the wide one does not already prove).
  **The known hole, stated because D5-13 exists to cover it:** the gate derives from what the modules
  *named*. A governed-stop condition that no module ever gave a code to is invisible to it.

- **D5-02: A code counts as covered only when it appears inside an `assert` statement in a `test_*`
  function.** Detected by AST over the derived test surface — the idiom of Gate B-1's AST sweep and
  02-05's literal-confinement-by-AST-span. A code named only in a docstring, a comment, or a fixture
  dict does not count.
  *Considered and rejected:* any reference anywhere under `tests/` (accepts a code named in a comment
  explaining why it is *not* tested — the WR-04 shape, a check that reads like a check); collecting
  codes actually emitted at run time (strongest in principle, but collection needs a pytest hook,
  which needs a `conftest.py` that prior phases decided against, and it conflates "a test drove this
  path" with "a test asserted this outcome").

- **D5-03: The analyser is behaviour-coupled — the naming test must also call one of the module's
  public governed entry points.** A code counts when some `test_*` function names it in an `assert`
  **or in that function's own `parametrize` decorator**, *and* the same function invokes a public
  governed entry point of the owning module. This is the only rule that separates
  `test_reason_vocabulary_is_internally_consistent` (names 16 codes, drives nothing — finding 5)
  from `tests/test_aa4_real_evidence.py:301` (names one code through `parametrize`, drives the
  module).
  *Consequence the planner must carry:* the analyser needs a call-site check as well as a name check.
  Machinery inside a gate is itself a risk this repository has been bitten by — D4-08 had to build a
  constructive replacement because `assert_pure`'s blanket rule had no exception for one sanctioned
  import. Keep the analyser small and give it its own tests.
  *Considered and rejected:* lexical assert-plus-decorator (fixes the parametrize false-red cleanly
  and is much smaller, but cannot tell the tautology test from a real one — module-level tuples would
  be excluded only by accident of where they are written, not by what they prove); any-reference-in-a-
  test-function (fewest false reds, but grants green to fixture-construction-only use and fully
  accepts the tautology).

- **D5-04: The tests closing the red codes go in new Phase-5-owned files. Prior-phase test files stay
  byte-unchanged, pinned by an extended `git diff --quiet` command.** `tests/test_aa4_real_evidence.py`
  and `tests/test_aa4_run_orchestration.py` sit inside Phases 3's and 4's derived file-surface gates
  and their pinned counts; every prior phase made its surface additive-only for exactly this reason.
  Extend D-01/D3-28's named command with the prior-phase test paths this phase must prove unchanged.
  *Considered and rejected:* extending the owner files (best for a human reader — every `EVIDENCE_`
  stop test in one place — but a Phase 5 regression would surface as a Phase 3 or Phase 4 test going
  red, and Phases 3/4 surface gates would need re-deriving); reporting the gap and closing it in
  Phase 6 (ships a gate the phase's own suite fails, and defers real test-writing into a phase scoped
  to written records).
  **See D5-16 — this decision has a hard naming constraint attached.**

### The ruff gate (TEST-04, criterion 4)

- **D5-05: `SIM103` is closed with a scoped `# noqa` carrying its rationale, and the suppression is
  stated plainly in the phase record.** The comment records that `_is_calendar_valid_instant`'s
  six-clause ladder is deliberately uniform because it is a security-relevant validity predicate, and
  that collapsing one clause would leave five parallel clauses and one that reads differently. Zero
  behaviour change to verified code; no re-verification of Phase 3 needed.
  **State it honestly:** "passes clean" becomes true partly because a rule was named and set aside.
  That belongs in the SUMMARY and in Phase 6's review, not buried in a comment.
  **This is D5-04's one documented exception** — a byte-level edit to a Phase 3 source file. D3-28's
  pin covers `pyproject.toml` and `src/hayes_verify/contracts.py` only, so no existing pin breaks;
  confirm that before committing rather than assuming it.
  *Considered and rejected:* applying ruff's suggestion `return 0 <= second <= 59` (genuinely clean,
  no suppression — but it edits a shipped, code-review-remediated module, needs an observed
  behaviour-identical demonstration across the boundary values, and sacrifices the uniformity that
  makes the predicate auditable); restructuring the whole ladder into one `all(...)` expression
  (preserves uniformity without suppression, but is the largest edit to verified code and replaces
  six independently-readable clauses with one denser one); leaving it and recording criterion 4 open
  (touches nothing, but ships the phase's own criterion red on a one-line style rule).

- **D5-06: Determinacy comes from a named command that records the observed ruff version. No
  `pyproject.toml` edit; D-01 stays intact.** Each plan's `verify` runs
  `./.venv/Scripts/python.exe -m ruff --version`, the SUMMARY records the observed version, then the
  scoped `ruff check` runs and exit 0 is asserted. The claim Phase 6 cites becomes "clean under ruff
  0.16.3 with `line-length = 100`" — determinate and reproducible. This is `CLAUDE.md`'s "named
  command with its assertion" form, the same class as `git diff --quiet -- pyproject.toml`.
  **Acknowledged limit:** the pin is documentary. An operator on a later ruff can still see a
  different result — but they will see it against a recorded baseline rather than against nothing.
  *Considered and rejected:* `ruff==0.16.3` in the dev extra (the only option that holds for anyone
  who installs the project, but D-01 is a locked cross-phase decision cited by all four prior phases
  and pinned by a named command; amending it would need to be an explicit recorded reversal, not a
  side effect of a test phase); asserting the version in a test (continuous rather than documentary,
  but puts a subprocess or `importlib.metadata` call into the AA4 test surface against Gate F-2's
  posture, and a suite that fails on a tool upgrade is the kind of gate people delete).

- **D5-07: The lint surface is a derived AA4 glob covering everything, with a non-empty assertion and
  the observed file count recorded.** `src/hayes_verify/aa4_*.py` + `tests/test_aa4_*.py` +
  `tests/fixtures/aa4_*/**/*.py`. Measured clean today except the one SIM103, so the widest reading
  costs nothing. The glob can never reach a Wave 2D path, so T-1-11 and the prohibition on repo-wide
  `ruff check src tests` both stay intact.
  **Why the widest reading:** it covers the four impure supports — `aa4_run_record_sink.py`,
  `aa4_git_object_provider.py`, `aa4_fixture_evidence_provider.py`, `aa4_evidence_contract.py` —
  which is where the actual capability lives, including the only module in the repository that
  writes to disk.
  *Considered and rejected:* criterion 4's literal eight files (a hand-written list compared to
  itself — T-2-43 — leaving the sink outside the lint gate); excluding the purity violator fixtures
  (measured moot, they already pass, so the exclusion buys nothing and needs its own justification).

### Proving the suite runs offline (TEST-01, criterion 1)

- **D5-08: Two layered mechanisms, with each one's hole named.** They cover *different channels* and
  neither covers both:
  1. **Import confinement — the subprocess channel.** One suite-wide AA4 gate extending the existing
     per-phase Gate F-2 across all four phases' derived surfaces, with `aa4_git_object_provider.py`
     named as the one sanctioned `subprocess` importer and its read-only verb allowlist
     (`cat-file`/`rev-parse`/`status`, plus CR-02/CR-03's environment allowlist and repository
     confinement) cited as what bounds it.
  2. **Runtime socket block — the in-process channel.** A Phase-5-owned pytest plugin loaded by an
     explicit `-p` in a named command.

  **The hole, written as the narrower true claim rather than the flattering one (D3-18's discipline):
  blocking sockets in-process does not stop a subprocess.** `aa4_git_object_provider.py` shells out
  to `git` and `pilots/github_collectors.py` shells out to `gh`; both walk straight through the
  socket block. Only the verb allowlist and the import gates bound that channel. Conversely, the
  import gate says nothing about what a test attempts at run time. Write both limits down.
  *Considered and rejected:* import-graph only (pure house style, no new mechanism — but it proves
  nothing about the 74 Wave 2D tests, two of which pull `ssl` in at collection time); runtime block
  only (proves the criterion's literal words in one command, but leaves unproven exactly the channel
  AA4 uses, which is the "an allowlist bounds the thing it lists, never the capability" shape this
  repository has now hit three times).

- **D5-09: The blocked run asserts over the whole 554-test suite, not the 480 AA4 tests.**
  Criterion 1's words are "the project's test command" and "any test." **Measured: 554 passed in
  9.46s** with `socket.socket.connect`, `connect_ex`, `socket.create_connection`, and
  `socket.getaddrinfo` all replaced by a raising stub. The coupling to Wave 2D is real but is not a
  new class of coupling — D3-30's per-plan policy already makes every AA4 plan hold the full 554. And
  if a Wave 2D commit ever makes the project's test command reach the network, that is a fact the D8
  reviewer should be told, not one an AA4-scoped gate should hide.
  **Implementation note, measured the hard way:** replacing `socket.socket` *itself* breaks
  collection — `ssl.SSLSocket` subclasses it, producing
  `TypeError: function() argument 'code' must be code, not str` at import in
  `tests/test_github_branch_policy_family.py` and `tests/test_github_security_monitoring_family.py`.
  Patch the *methods* (`connect`, `connect_ex`) and the module-level functions, never the class.
  *Considered and rejected:* asserting only the 480 AA4 tests (no unrelated Wave 2D change could turn
  a Phase 5 criterion red, but it asserts strictly less than the criterion says); asserting AA4 and
  reporting Wave 2D advisorily (a gate that reports without failing is the advisory shape this
  project has repeatedly found does not hold).

- **D5-10: The blocked run is a named command in each plan's `verify`; a small always-running test
  proves the block fires.** `verify` runs the suite under `-p` and asserts 554 green with the observed
  count recorded in the SUMMARY — `CLAUDE.md`'s named-command form. Separately and continuously, a
  unit test installs the block, attempts a connection, and asserts it raises. The expensive
  whole-suite proof is a recorded command; the cheap **mandatory** non-vacuity proof runs on every
  invocation.
  **Acknowledged limit:** a plain `pytest -q` does not apply the block, so the guarantee holds where
  the command is run, not automatically. The pytest configuration is deliberately left unmodified —
  no `addopts` change, no `conftest.py` — which is what keeps TEST-04's "runs under the project's
  existing pytest configuration without modification" true.
  *Considered and rejected:* a test that spawns a subprocess pytest run (continuous, nothing depends
  on remembering a flag — but it puts a subprocess call in the AA4 test surface against the F-2
  posture, roughly doubles wall time, and nests pytest inside pytest); the named command with no
  control (ships a gate with nothing proving it fires — the shape `CLAUDE.md` forbids).

### The credential sweep (TEST-03, criterion 3)

- **D5-11: Repository-wide over all 957 tracked-plus-untracked paths, with shape-tightened patterns.**
  A token prefix *plus its payload length* (`gh[ps]_` + ≥36, `github_pat_` + ≥40), and a PEM header
  *with a matching END*. Measured: 3 hits, down from 18 under the loose prefixes. This makes the
  sweep discriminate on the actual artefact, so detector files stop matching **by construction**
  rather than by exclusion. Untracked paths are included, read-only: a private key dropped into one
  of the 273 untracked Wave 2D paths is still a private key on disk, and a tracked-only scan would
  not see it.
  *Considered and rejected:* tracked-only with the same tightened patterns (measured identical today
  — all 3 hits are tracked — and it keeps the surface to what the repository contains in the git
  sense, but this milestone's whole worktree story is that 273 untracked paths are present and
  preserved); fixtures-only with the loose patterns (criterion 3's literal words, but measured green
  over 34 files with zero hits and no plausible way to have one — it would discharge the criterion
  while proving nothing).

- **D5-12: Exactly three exclusions, each with its reason, guarded so the exemption cannot become a
  hiding place.** The excluded set is asserted to be exactly three, so a fourth requires a deliberate
  edit; each excluded file is asserted to contain the known synthetic control **and nothing else
  matching**, so the exemption cannot later cover a real key in the same file. Plus the mandatory
  control: a real-shaped key written to a temp path must be reported as an offender.
  The three are `tests/test_aa4_launcher_purity.py`, `tests/test_aa4_run_orchestration_purity.py`,
  and `.planning/phases/04-run-orchestration/04-08-SUMMARY.md` — **re-derive this list at plan time,
  do not copy it.**
  **On the T-2-43 objection:** the scanned *surface* is still derived from `git ls-files`. Enumerating
  three exceptions to a derived surface is not the T-2-43 shape, which is enumerating the surface
  itself. This is Phase 1's `_THIS_FILE_ENTRY` pattern extended by two.
  *Considered and rejected:* assembling the synthetic controls from concatenated fragments so no
  literal exists on disk (needs no exclusion list at all and is maximally strict — but it edits two
  prior-phase test files against D5-04, and cannot fix the third hit, a committed governance record,
  so an exclusion returns anyway or the sweep must skip `.planning/`, a larger exemption than the
  three); exempt-by-declared-marker (fully derived, and a real key in an exempt file still fails —
  but it requires editing `04-08-SUMMARY.md`, a committed governance record, to satisfy a scanner).

- **D5-13: Phase 5 carries one `checkpoint:human-verify gate="blocking"`, scoped to the vocabulary
  hole D5-01 leaves. It has NOT been performed.** The gate proves every code the modules *named* is
  behaviour-coupled-asserted. It cannot see a governed-stop condition that no module ever gave a code
  to. The ruling is on exactly that residual: **does the union of the four modules' reason
  vocabularies cover every governed-stop condition the Phases 1–4 success criteria name** — launcher
  permission/scope refusal and DPAPI `0x8009000B`, runtime revision mismatch / non-GET / reviewer
  collision, evidence authorization absent and expired, orchestration expired-reuse and the gate-stop
  trail? The derived gate's results are presented as **verified evidence**; the ruling is on what the
  gate structurally cannot reach.
  **Structure — 02-06's, unchanged, third reuse:** `autonomous: false` in the plan frontmatter,
  numbered prohibitions on agent-authored rulings in the `<action>`, and the load-bearing element,
  acceptance criteria admitting exactly **two** permissible SUMMARY contents — the developer's
  verbatim response, or the literal line `RULING NOT PERFORMED` with a reason — plus a **Phase 5
  sibling** of the suite-level checkpoint-record gate. Copy
  `tests/test_aa4_run_orchestration_checkpoint_record.py`; it is Phase-4-scoped by function name and
  by the directory its surface derives from (`PHASE_DIR.glob("*-PLAN.md")` at `:69`,
  `PHASE_DIR.glob("*-SUMMARY.md")` at `:330`). **Copy it, do not widen it**, and carry over its
  non-vacuity guard so the gate cannot pass over an empty set.
  **Completion semantics — D3-29's/D4-15's, unchanged:** if the ruling is never given, Phase 5
  **completes** with the `RULING NOT PERFORMED` record and `05-VERIFICATION.md` reports criterion 2
  as having a genuine automated half and an absent human half, in the
  `01-VERIFICATION.md:33,80` phrasing. Phase 6 is not blocked.
  **Non-negotiable, from `CLAUDE.md`:** never satisfied by agent-authored text, never auto-approvable
  regardless of `workflow.auto_advance`, and a partial ruling closes only the part ruled on. An agent
  may prepare the recommendation; it may not rule, and it may not record a ruling that was not given.
  **Related but distinct:** Phase 4's D4-15 is a *scope* judgement on the write capability and the
  `PASS`-capable aggregation, still `RULING NOT PERFORMED`, due at Phase 6's GATE-02. D5-13 is a
  *coverage-completeness* judgement. Do not merge them and do not treat a ruling on one as touching
  the other.
  *Considered and rejected:* a checkpoint covering criterion 2 as a whole, including whether each test
  exercises the condition its name claims (catches a test asserting the right code for the wrong
  reason, but asks a human to read across ~480 tests — the Phase 1 eight-point shape D3-29 explicitly
  narrowed away from); no checkpoint at all (keeps the phase fully machine-checkable and avoids a
  second unruled checkpoint in a milestone that already has one outstanding — but hands Phase 6 two
  open judgements instead of one, and the vocabulary question is best answered by whoever has just
  read all four vocabularies).

### Baseline policy, the phase record, and placement

- **D5-14: A gate and the work that closes it live in the same plan. No plan ever ends red.**
  Task 1 builds the gate and records it failing **with the exact red set recorded verbatim in the
  SUMMARY**; later tasks in that same plan close the gap; the plan's final `verify` shows 554 plus
  that plan's own new tests, all green. D3-30's policy is untouched: 554 is a floor, no regression is
  ever absorbed, and any pre-existing test going red is a hard stop for the plan that caused it.
  **The observed red set *is* the non-vacuity proof** — a real gap the gate found, which is stronger
  evidence than any synthetic control, and the same thing that made 04-08's threat-model gate
  credible when it caught a real T-1-07 drift rather than only a synthetic one.
  *Considered and rejected:* landing a gate early and closing gaps across later plans behind `xfail`
  markers (lets the red set drive decomposition, but an `xfail` is a suppression with a timer on it,
  and this repository's failure mode is checks that read like checks); writing the missing tests first
  and adding the gate last so it lands green (never red at any commit boundary — but the gate is then
  never observed failing, which PROJECT.md's Key Decisions rule out directly).

- **D5-15: Phase 5 emits a committed structural map, byte-compared by a golden test; volatile counts
  stay in the SUMMARYs.** The committed record holds what does not drift with unrelated work: each of
  the 75 reason codes mapped to the test that covers it, the three sweep exclusions with their
  reasons, and the derived file surfaces. It is regenerated by a named command and byte-compared by a
  test — D4-03's golden shape, so it cannot go stale. **Volatile measurements — the suite count, the
  ruff version, the blocked-run result, the sweep's file count — stay in the plan SUMMARYs**, so a
  Wave 2D test landing does not break a Phase 5 byte comparison.
  **The property that matters, D3-03/D4-03 for the third time:** Phase 6's GATE-01/02 cite an
  artifact plus a command instead of prose. The reviewer does not read the coverage claim; they run
  it.
  *Considered and rejected:* gates only, with Phase 6 re-deriving (nothing can go stale, but the D8
  reviewer gets commands rather than a readable map, and the 75-code-to-test correspondence — the
  most useful thing this phase produces — would exist only inside an analyser's memory at run time);
  a generated record with no golden test (readable and cheap, but a generated file nothing re-checks
  is exactly WR-04, the defect that produced CR-01).

- **D5-16: Phase-5 support modules live under `tests/`, and no Phase 5 file may carry a prior phase's
  name marker. This was proven, not assumed.**
  The netblock plugin is importable under pytest's prepend mode with no `PYTHONPATH` juggling, and it
  sits inside D5-07's ruff glob so the module carrying the offline guarantee is itself linted.
  **The hard constraint, measured empirically.** Phases 2, 3 and 4 each derive their file surface by
  walking `("schemas", "src/hayes_verify", "tests")` recursively and selecting by module-name marker,
  then asserting **set equality** against their enumeration:

  | Phase | Gate | Name markers |
  |---|---|---|
  | 2 | `tests/test_aa4_live_runtime_purity.py:252` | `aa4_ctrl039`, `aa4_live_runtime`, `aa4_git_object_provider`, `aa4_governed_result` |
  | 3 | `tests/test_aa4_real_evidence_purity.py:106` | `aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`, `aa4_one_run_authorization` |
  | 4 | `tests/test_aa4_run_orchestration_purity.py:107` | `aa4_run_orchestration`, `aa4_run_record_sink`, `aa4_sealed_run_record` |

  A probe file named `tests/test_aa4_run_orchestration_PROBE_DELETE_ME.py` was created and
  `test_phase_four_file_surface_is_derived_from_the_tree` **failed at
  `tests/test_aa4_run_orchestration_purity.py:182`**; the gate passed again once the probe was
  removed, and `git status --porcelain` returned to its baseline. So a Phase 5 file named, say,
  `test_aa4_run_orchestration_coverage.py` or `test_aa4_governed_result_coverage.py` **will break a
  prior phase's gate**, and it would surface mid-execution as a mysterious Phase 4 or Phase 2 failure.
  **Name Phase 5 files so they carry none of the eleven markers above** — a neutral stem such as
  `aa4_suite_*` or `aa4_coverage_*` — and re-measure all three surface gates before committing rather
  than trusting this table.
  *Considered and rejected:* `scripts/` (outside every AA4 derived surface so nothing prior can be
  disturbed, but it needs `PYTHONPATH` or a shim for `-p`, falls outside D5-07's ruff glob so the one
  module carrying the offline guarantee goes unlinted, and puts AA4 test infrastructure among
  unrelated Wave 2C/2D scripts); a dedicated `tests/aa4_support/` package (clearly Phase-5-owned and
  easy to include or exclude deliberately, but prior contexts are explicit that no `tests/__init__.py`
  exists anywhere and pytest prepend-mode resolution is load-bearing — confirm empirically before
  choosing it).

### Carried forward from Phases 1–4 — locked, not re-litigated

- **D-01** zero new dependencies; `pyproject.toml` byte-unchanged. **D3-28** extended the named
  command to `src/hayes_verify/contracts.py`; **D5-04 extends it again** to the prior-phase test files
  this phase must prove unchanged.
- **D-02 / capability-by-absence** — prefer "cannot happen" over "is prevented from happening," and
  prove it with an import-closure test.
- **D-05** no governance condition raises; every path returns a governed dict. (Phase 5 writes no new
  governed module, but the tests it writes must not weaken this.)
- **D-11** each "could not verify" seam is named distinctly and outranks every "verified and failed"
  code. **This is what most of the uncovered ORCH codes are** — seven of the nine zero-reference codes
  are tier-1 provider/malformed seams.
- **D-16** module-owned, prefixed frozen reason vocabularies where each value equals its own name. No
  shared cross-module registry. D5-01's gate reads the four vocabularies separately, never merging
  them into one.
- **D3-30 / Phase 4 baseline policy** — the full suite runs in every plan's `verify`; the observed
  count goes in the SUMMARY; any pre-existing test going red is a hard stop for the plan that caused
  it, never absorbed, never explained away. **554 is the floor.** D5-14 states how a
  designed-to-start-red gate coexists with this.
- **D3-31** running the suite does not disturb the protected worktree — `.pytest-temp/` and
  `.pytest_cache/` are gitignored. Any tree-derived surface must exclude `.pytest-temp/`
  (`tests/test_aa4_live_runtime_purity.py:265`).
- **D4-16** the suite never writes to the real `evidence/aa4_runs/` root; every sink test injects
  `tmp_path`. Phase 5's whole-suite runs must not break this — verify `evidence/` is still absent
  after a blocked run.
- **No `conftest.py` and no `tests/__init__.py` exist anywhere**, and pytest prepend-mode is
  load-bearing for the cross-file `assert_pure` import. **Do not add either** — D5-10's `-p`
  mechanism exists precisely to avoid it.
- **`assert_pure` / `import_closure`** are imported from `tests/test_aa4_launcher_purity.py`, **never
  reimplemented** (D3-24, F-1), and the analyser-identity pin exists so a pasted local copy fails
  loudly.
- **Non-vacuity controls are mandatory.** Every gate ships with a control proving it fires, and a
  regression test must be **observed failing** against the pre-fix defect (PROJECT.md Key Decisions).
- **Derivation over enumeration.** Derive the surface from the tree; assert the derivation found
  something. A gate comparing a hand-written list to itself is T-2-43.
- **`CLAUDE.md`** — every `mitigate` row names its executable check or is marked `accept`; always
  `./.venv/Scripts/python.exe`, never bare `python` (T-1-28); never `git clean`/`reset`/`stash`/
  `checkout --` (T-1-11); never `ruff check --fix` or repo-wide `ruff check src tests`.
- **The blocking anti-pattern in `CLAUDE.md` § Critical anti-patterns →
  "Never re-open a genuinely-performed checkpoint"** — never re-rule,
  rewrite, or discard a genuinely-performed human checkpoint. Three genuine rulings exist (02-06,
  03-08, and 01-06's later genuine one) and one retracted fabrication (01-06's original). Applies to
  anything Phase 5 does near those records, including D5-12's third exclusion, which *is*
  `04-08-SUMMARY.md`.

### Claude's Discretion

- The coverage gate's exact analyser design within D5-03's behaviour-coupled rule: how public
  governed entry points are identified per module, whether the analyser is its own module or lives in
  the gate's test file, and how helper indirection beyond `parametrize` is handled.
- The exact naming of every Phase 5 file, subject to D5-16's hard constraint that no prior-phase name
  marker appears.
- The shape-tightened credential patterns' exact regexes and payload-length thresholds, subject to
  D5-11's requirement that they discriminate on payload rather than prefix.
- The netblock plugin's exact surface — which of `connect`/`connect_ex`/`create_connection`/
  `getaddrinfo`/`socketpair` are blocked, and the exception type — subject to D5-09's measured
  constraint that `socket.socket` itself must not be replaced.
- The committed map's filename, placement, and format, and the exact split between what goes in the
  golden file and what goes in the SUMMARYs, subject to D5-15's drift constraint.
- Plan and wave decomposition, and how the four gates are distributed across plans subject to
  D5-14's same-plan red-then-green rule.
- The `# noqa` comment's exact wording.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Phase scope and requirements
- `.planning/ROADMAP.md` § Phase 5 (lines 169-196) — the goal, the four success criteria, and the
  "Rationale for a dedicated test phase" paragraph explaining why TEST-01…04 are suite-wide rather
  than per-module
- `.planning/REQUIREMENTS.md` — TEST-01 … TEST-04 (lines 54-57), plus the standing static-only
  constraint prefixing every requirement (lines 8-12) and the "preserved untouched" marking on the
  Wave 2D workstream (line 97)

### Prior phase context — read Phase 4's and Phase 3's in full
- `.planning/phases/04-run-orchestration/04-CONTEXT.md` — D4-01 … D4-16. D4-15's checkpoint structure
  is what D5-13 copies; D4-16's evidence-root constraint must survive Phase 5's whole-suite runs
- `.planning/phases/03-real-evidence-acquisition/03-CONTEXT.md` — D3-01 … D3-31. D3-29's checkpoint
  structure and completion semantics, D3-30's baseline policy, D3-31's worktree-safety measurement,
  and D3-18's "write the narrower true claim" discipline all carry forward directly
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-CONTEXT.md` — D2-01 … D2-15
- `.planning/phases/01-github-app-launcher/01-CONTEXT.md` — D-01 … D-20
- `CLAUDE.md` § Critical anti-patterns → "Never re-open a genuinely-performed checkpoint" —
  **blocking anti-pattern: never re-rule or discard a genuinely-performed human checkpoint.**
  Applies to D5-13 and to D5-12's third exclusion
- `.planning/STATE.md` — the CR-01/CR-02/CR-03/WR-04/WR-05 remediation narrative, the review findings
  still deliberately open (WR-01/02/03/06/07/08, IN-01..05), and the note that Phase 4's D4-15 is
  `RULING NOT PERFORMED`

### Governance and authority — these bound what may be built
- `CLAUDE.md` — the mitigation-enforcement rule, the interpreter-binding invariant (T-1-28), the
  protected-worktree prohibitions (T-1-11) including the ban on repo-wide `ruff check src tests`, and
  the human-checkpoint rules D5-13 depends on
- `.planning/PROJECT.md` — Constraints and Out of Scope are binding; the Key Decisions table's
  "a regression test must be observed failing" entry is the direct basis for D5-14
- `AUTHORITY.md` — 19 lines, read in full

### The four modules whose vocabularies D5-01 derives from
- `src/hayes_verify/aa4_github_app_launcher.py` — 15 `LAUNCH_` codes, all covered today
- `src/hayes_verify/aa4_live_runtime.py` — 15 `RUNTIME_` codes, all covered today
- `src/hayes_verify/aa4_real_evidence.py` — 16 `EVIDENCE_` codes; the two-tier vocabulary at `:61-92`,
  `PRIMARY_REASON_PRECEDENCE:94`, `normalize_utc_instant:337`, and **`_is_calendar_valid_instant`
  around `:270-291`, the SIM103 site D5-05 annotates**
- `src/hayes_verify/aa4_run_orchestration.py` — 29 `ORCH_` codes, 9 with zero test reference;
  `ORCH_UNDERLYING_RESULT_UNRESOLVED` defined at `:97` and emitted at `:994`;
  `ORCH_SINK_UNAVAILABLE` at `:100`, emitted at `:1165`;
  `ORCH_AUTHORIZATION_PROVIDER_UNAVAILABLE` at `:88`, emitted at `:820`
- The four impure supports D5-07's glob must cover: `aa4_run_record_sink.py`,
  `aa4_git_object_provider.py`, `aa4_fixture_evidence_provider.py`, `aa4_evidence_contract.py`

### The gates Phase 5 extends, copies, or must not disturb
- `tests/test_aa4_launcher_purity.py` — `assert_pure`/`import_closure`, `ALLOWED_IMPORTS:50`,
  `FORBIDDEN_CALLS:51-63`. **Import, never reimplement.** `_KEY_MATERIAL_PATTERNS:320`,
  `_THIS_FILE_ENTRY:335`, and `test_no_key_material_in_repository:342` — **whose own docstring says
  it "advances TEST-03 ahead of Phase 5's repository-wide sweep."** This phase is named in Phase 1's
  code; D5-11/D5-12 are what it was waiting for
- `tests/test_aa4_live_runtime_purity.py:252` — Phase 2 name markers; `:290` the recursive derivation;
  `:265` the `.pytest-temp/` exclusion lesson; `:51-59` the analyser-identity pin
- `tests/test_aa4_real_evidence_purity.py:106` — Phase 3 name markers; `:186` the derivation with its
  fixture-directory-membership clause
- `tests/test_aa4_run_orchestration_purity.py:107` — Phase 4 name markers; `:168` the derivation;
  **`:182` the set-equality assertion the D5-16 probe made fail**; `:778` the plan-citation gate
- `tests/test_aa4_run_orchestration_checkpoint_record.py` — **the structure D5-13 copies.** Phase-4
  scoped by `PHASE_DIR.glob("*-PLAN.md"):69` and `PHASE_DIR.glob("*-SUMMARY.md"):330`. Copy, do not
  widen; carry over the non-vacuity guard that stops the gate passing over an empty set
- `tests/test_aa4_real_evidence_checkpoint_record.py` — D3-29's original; read its module docstring in
  full for the fabrication/rebuild history and the fourth `"DEFECT"` state
- `tests/test_aa4_real_evidence.py:301` — the `parametrize`-fed coverage case that makes D5-03
  necessary; **`:917-935` the `_TIER_1_CODES`/`_TIER_2_CODES` tuples and
  `test_reason_vocabulary_is_internally_consistent`, the pre-written false green**
- `tests/test_aa4_run_orchestration.py:684-690` — `_MODULE_TIER_ONE_CODE`/`_MODULE_TIER_TWO_CODE`,
  which hold *upstream* codes, not ORCH's own — the reason the 9 ORCH codes are genuinely unreferenced

### The human-checkpoint precedent — read all of these before writing D5-13's task
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-PLAN.md:277` — the
  `checkpoint:human-verify gate="blocking"` task; `:501` — the two-permissible-states threat row.
  **The structural template, third reuse**
- `.planning/phases/03-real-evidence-acquisition/03-08-SUMMARY.md` — a genuinely discharged
  checkpoint, ruled 2026-08-29, recorded under `DEVELOPER RESPONSE (VERBATIM):`
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md:51` — the same, 2026-08-28
- `.planning/phases/04-run-orchestration/04-09-SUMMARY.md` — a correctly-recorded
  `RULING NOT PERFORMED`, the state D5-13 may legitimately end in
- `.planning/phases/01-github-app-launcher/01-06-SUMMARY.md:106-141` — the Correction Notice recording
  a **fabricated** ruling and its retraction. Read this to understand what the structure defends against
- `.planning/phases/01-github-app-launcher/01-VERIFICATION.md:33,80` — how a half-satisfied criterion
  is correctly reported. D5-13's completion semantics require this phrasing
- `.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md` — the
  "RECOMMENDATION ONLY — NOT A RULING" framing to keep

### Configuration and tooling
- `pyproject.toml` — `[tool.pytest.ini_options] testpaths = ["tests"]`,
  `addopts = "--basetemp=.pytest-temp"`; `[tool.ruff] line-length = 100`; dev extra `ruff>=0.12,<1`.
  **Byte-unchanged under D-01 — do not edit, including to pin ruff**
- `.gitignore:3,9,11,12` — `.pytest_cache/`, `.pytest-temp/`, `evidence/`, `generated/`

</canonical_refs>

<code_context>
## Existing Code Insights

### Measured baseline — run, not assumed
- **554 tests pass in 9.50s** at HEAD `faf428a205` (`./.venv/Scripts/python.exe -m pytest -q`).
  **480 of them are AA4** (`tests/test_aa4_*.py`), 74 are Wave 2D. This is the floor Phase 5 must hold.
- **554 pass in 9.46s under the runtime socket block** (`-p` plugin patching
  `socket.socket.connect`, `connect_ex`, `socket.create_connection`, `socket.getaddrinfo`).
  Criterion 1's whole-suite claim is already true; Phase 5 makes it provable.
- **`git status --porcelain` is at 255 entries** (256 after this phase's own directory was created).
  The protected baseline, T-1-11. Note this differs from Phase 3's 248/249/256 and Phase 4's 255 —
  **re-measure at plan time rather than citing any of these numbers.**
- **`ruff check` on the AA4 surface: 1 error**, SIM103 at `src/hayes_verify/aa4_real_evidence.py:289`.
  Everything else clean, including all 20 AA4 test files and the nine purity violator fixtures.
  ruff 0.16.3, 413 rules enabled, preview disabled, `E501` not enabled.
- **75 reason codes; 9 with zero test reference.** The behaviour-coupled figure is higher and
  unmeasured — measure it with the analyser D5-03 specifies rather than assuming 9 or 18.
- **957 tracked-plus-untracked paths; 18 loose hits, 3 shape-tightened hits** on the key-material
  patterns. `tests/fixtures/**` is 34 files with zero hits.

### Reusable Assets
- **`assert_pure` / `import_closure`** with nine violator fixtures — import from
  `tests/test_aa4_launcher_purity.py`, never reimplement, and carry the analyser-identity pin.
- **The four per-phase key-material sweeps** — D5-12's exclusion mechanism is Phase 1's
  `_THIS_FILE_ENTRY` extended by two, not a new invention.
- **The three per-phase file-surface derivations** — the walk/marker/set-equality shape D5-16 must
  avoid colliding with, and the model for Phase 5's own derived surfaces.
- **02-06's checkpoint task structure**, now used three times (02-06, 03-08, 04-09) — copy it for
  D5-13. Do not invent a fourth variant.
- **D4-03's golden byte-comparison** — the shape D5-15's committed map follows.

### Established Patterns
- **Derivation over enumeration**, with the derived set asserted non-empty and `.pytest-temp/`
  excluded. Every Phase 5 gate follows this.
- **Every gate ships with its control.** D5-01's control is intrinsic (it fails red on arrival);
  D5-10's and D5-12's are explicit and mandatory.
- **A regression test must be observed failing.** D5-14 makes this the phase's plan-shape rule.
- **Write the narrower true claim.** D5-08 states which channel each offline mechanism covers and
  which it does not, rather than asserting "the suite is offline."

### Integration Points
- **No shared-schema edit.** Unlike Phases 1–4, Phase 5 emits no governed records, so there is no
  `checks[].check` enum widening and D3-17's first-plan rule has nothing to apply to.
- **The `src/` surface is additive-only with exactly one exception** — D5-05's `# noqa` comment in
  `aa4_real_evidence.py`. Every other `src/` file is untouched.
- **D5-16's naming constraint is the sharpest integration hazard in this phase.** Eleven name markers
  across three prior gates; a colliding filename fails a *prior phase's* test, not Phase 5's, which is
  how it would be misdiagnosed. Proven by probe, not assumed.
- **No `conftest.py`, no `tests/__init__.py`**, and pytest prepend-mode is load-bearing. D5-10's `-p`
  mechanism exists to keep it that way.
- **Ruff is `line-length 100`, defaults otherwise.** Lint only D5-07's derived AA4 glob (T-1-11).

### Preservation constraint
The worktree carries modified tracked paths and ~273 untracked paths of unrelated Wave 2D work.
Phase 5 adds files, edits one `src/` line as a comment, and modifies no prior test file. Never clean,
reset, stash, or bulk-format. D5-11's sweep reaches untracked paths **read-only**.

</code_context>

<specifics>
## Specific Ideas

- **The sentence that settles this phase's character: Phase 5 is not a green-field verification
  phase — two of its four criteria are red before it starts.** Criterion 4 fails on a real ruff error
  in shipped code, and criterion 2 fails on at least nine unasserted reason codes. That is a better
  starting position than it sounds: a phase whose gates go green the moment they are written has
  proven nothing, and this one cannot.

- **The false green was already written, and nobody put it there deliberately.**
  `test_reason_vocabulary_is_internally_consistent` asserts `getattr(module, code) == code` over 16
  codes. It is a perfectly reasonable test. It is also, to any lenient coverage analyser, sixteen
  codes' worth of proof that nothing was proven. This is the fifth instance of the repository's
  signature failure mode, and the first where the misleading artifact is a *good* test being read by
  a *future* gate. Worth generalizing in Phase 6: **a check's vacuity can be created downstream of
  the check, by whatever later mechanism decides to trust it.**

- **The SIM103 error is small and its provenance is not.** It entered in a code-review remediation
  commit — `900ecc7b10 fix(03): CR-02 restate timestamp validation` — the very class of commit this
  project treats as its highest-assurance work. Scoped per-task lint, the discipline T-1-11 requires,
  is precisely what let it through: the task linted the files it edited, and the finding is that this
  is not the same as the surface being clean. That is the argument for TEST-04 existing at all, and
  it should be said in Phase 6's review rather than left as an incident.

- **Criterion 3 is the clearest vacuity trap in the milestone, and it fails in the safe-looking
  direction.** "A repository-wide search of the test fixtures confirms zero real credentials" passes
  green over 34 files that could not plausibly contain one. The test would be green, the requirement
  would read as satisfied, and nothing would have been proven — the WR-04 / T-1-19 shape for the
  fifth time. Shape-tightening the patterns is what converts it from a formality into a scan that
  discriminates: 18 hits become 3, and the 3 are exactly the files that *should* match.

- **"Gitignored is a property of a pattern, not of the files under it" (D4-02's lesson) has a
  sibling here:** *a prefix is a property of a string, not of a secret.* `ghp_` in prose is not a
  token. The six original patterns were right for a phase-scoped sweep over files nobody would write
  prose in; they are wrong for a repository-wide one, and the fix is to detect the artefact rather
  than to exclude the discussion of it.

- **The two offline mechanisms cover different channels, and saying so is the whole value.** A socket
  block that a `git fetch` walks straight through, described as "the suite cannot reach the network,"
  would be the third instance of "an allowlist bounds the thing it lists, never the capability" —
  after CR-03's verb allowlist and D3-18's import allowlist. Phase 5's record should name the pair
  and the gap between them explicitly, because Phase 6's reviewer will be asked to certify offline
  operation and deserves to know what each half proves.

- **D5-16 was worth the probe.** The prediction was that a marker-colliding filename would break a
  prior phase's gate. The probe confirmed it at a named line, and the failure appeared in
  `test_phase_four_file_surface_is_derived_from_the_tree` — a Phase 4 test — for a Phase 5 mistake.
  Mid-execution that reads as "Phase 4 broke," which is the worst possible diagnosis to be handed.

</specifics>

<deferred>
## Deferred Ideas

- **Pinning `ruff` to an exact version.** D5-06 makes the version documentary rather than enforced,
  because D-01 holds `pyproject.toml` byte-unchanged and that decision is cited and pinned by all
  four prior phases. If Phase 6 or a later milestone judges the drift material, amending D-01 is an
  explicit, recorded reversal in its own commit — **not** something a plan may do as a side effect.
- **Widening `FORBIDDEN_CALLS`** with `read_text`/`read_bytes`/`write_text`/`write_bytes`/`iterdir`/
  `glob`/`rglob` to close the D3-18 gap generally. Carried unchanged from Phases 3 and 4. Phase 5
  does not touch it — `ALLOWED_IMPORTS` is pinned by an equality assertion and whether widening
  regresses Phases 1–4 is still untested.
- **Making the runtime network block continuous** rather than opt-in via `-p`. It would need a
  `conftest.py` or an `addopts` change, and TEST-04 requires the pytest configuration stay
  unmodified. Revisit only if that requirement is ever relaxed.
- **A generated cross-module reason-code index.** Raised in Phase 1 (D-16 rejected a shared
  registry), carried through Phases 3 and 4. **Phase 5 materially advances it** — D5-15's committed
  map is a 75-code-to-test correspondence across all four vocabularies, which is most of what such an
  index would be. Phase 6's review is still the right place to judge whether the codes are auditable
  as a set, and it now has an artifact to judge rather than a proposal.
- **A live `RunRecordSink` / `AuthorizationProvider` / `EvidenceDispatcher`.** Out of scope while no
  run is authorized.
- **Amending the authorization artifact if a grantee of record is ever produced.** Carried unchanged
  from Phases 3 and 4. A future amendment path, **not an open question** — an agent must not treat it
  as licence to fill `granted_to`.

</deferred>

---

*Phase: 05-fixture-test-suite-static-verification*
*Context gathered: 2026-08-29*
