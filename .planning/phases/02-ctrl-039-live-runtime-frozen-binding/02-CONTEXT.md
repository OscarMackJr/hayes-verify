# Phase 2: CTRL-039 Live Runtime & Frozen Binding - Context

**Gathered:** 2026-08-28
**Status:** Ready for planning

<domain>
## Phase Boundary

A frozen, immutable binding object for the AA4 target tuple — reconstructed from committed Git
objects rather than read from a narrative document — plus a live environment source for CTRL-039
that stays separately identified from that binding. Governed stops on revision mismatch, non-GET
evidence requests, and reviewer/operator identity collision.

Requirements: RUNTIME-01 … RUNTIME-06.

**Decisive scouting finding that shaped this phase.** The target SHA
`7d3e12a2f7804041efd2840268f4d3d46f4266f9` currently exists **only** in `.planning/` narrative
markdown. There is no local clone of `OscarMackJr/bluto`, and no fetch is authorized — the one-run
authorization `AA4-BLUTO-ONE-RUN-002` expired unused. RUNTIME-03's "committed Git objects" therefore
cannot mean bluto's objects; it resolves to *this* repository's committed objects. Every decision
below follows from that.

</domain>

<decisions>
## Implementation Decisions

### Git-object reconstruction (RUNTIME-01, RUNTIME-03)

- **D2-01:** The target tuple is reconstructed from **this repository's committed blob**, read
  through git plumbing at `HEAD` (e.g. `git cat-file blob HEAD:<path>`) rather than off the working
  tree. "Committed" is doing the load-bearing work: an uncommitted edit cannot change what the
  binding reports, so the value is tamper-evident and auditable through git history.
- **D2-02:** The tuple lives in a **committed JSON data file with a schema** (alongside the existing
  `schemas/` directory). `jsonschema` is already a declared dependency, so validation adds no
  package — D-01's zero-new-dependencies rule holds. Keeping it as *data* rather than a Python
  module matters: the reconstructor genuinely reads it instead of importing it, which is the
  difference RUNTIME-03 is drawing.
- **D2-03:** A dirty working tree is **only** a governed stop when the binding artifact *itself*
  differs between `HEAD` and the working tree. Unrelated repository dirt is ignored. This is not
  laxity — this worktree permanently carries 7 modified tracked paths and 248 untracked paths of
  unrelated Wave 2D work (threat T-1-11), so a whole-repo cleanliness gate would be one nobody
  could ever pass, and an unpassable gate is not a control.
- **D2-04:** **Exactly one documented pinning test** may name the literal tuple. Mechanism tests
  prove round-trip (whatever is committed is what gets reported) and fail-closed behaviour without
  mentioning the values. The single pinning test asserts the committed artifact equals the tuple of
  record and is documented as the phase's only permitted narrative-sourced occurrence — mirroring
  Phase 1's precedent, where the bluto slug appears exactly once, in a test, deliberately, and its
  removal is forbidden.

### The git-reading seam (RUNTIME-03)

- **D2-05:** The runtime module reaches Git objects through an **injected `GitObjectProvider`
  Protocol**, staying capability-free exactly as Phase 1's launcher does — importing only
  `__future__` and `typing`. Tests inject fixtures; the purity analyser keeps working unchanged.
- **D2-06:** Phase 2 **ships a real local-git implementation** behind that seam, not just a contract.
  Reading *local* Git objects is not a network call, not GitHub App use, and not a live run against
  bluto — so it is within the milestone's authorization, and RUNTIME-01's "operator can produce a
  frozen binding object" needs something that can actually run.
- **D2-07:** That implementation lives in its **own module, declared impure** (e.g.
  `src/hayes_verify/aa4_git_object_provider.py`) — the single module in this phase permitted to
  import `subprocess`. The runtime module's purity gate asserts it does **not** import it. The
  impure surface stays one auditable file a reviewer can read in full.
- **D2-08:** The git provider is constrained to a **read-only verb allowlist** — `cat-file`,
  `rev-parse`, `status --porcelain` — refusing anything else by name, so `checkout`, `reset`,
  `clean`, and `stash` are structurally unreachable. This matters specifically because of T-1-11:
  the worktree carries unrelated user work that a mutating git verb could destroy. Per `CLAUDE.md`,
  this ships with the test that enforces it.

### Live environment source (RUNTIME-02, RUNTIME-05)

- **D2-09:** The live environment source is a **request gateway with an injected dispatch seam**. It
  validates method and refuses non-GET by name *before* anything is dispatched; the dispatcher
  itself is injected and none is supplied this milestone. Validation is real and fully testable
  while the network capability is absent by construction — the same "the capability does not exist
  rather than being guarded" shape Phase 1 used for its credential path.
- **D2-10:** An evidence request is a **structured request object the phase defines** (method plus
  path), not a `gh`-CLI argument list. Validation is on a field we own rather than on parsed CLI
  flags, so it cannot be defeated by an argument form nobody anticipated. How a request is
  eventually rendered for a dispatcher is that dispatcher's business.
- **D2-11:** "Never conflated" (RUNTIME-02) is enforced structurally, not by naming discipline:
  **distinct frozen types with no shared mutable state**, plus a test asserting neither can be
  substituted for the other — passing a binding where a live source is expected fails by name, and
  vice versa. Criterion 2 requires a fixture test regardless, so convention alone was never
  sufficient.

### Revision mismatch (RUNTIME-04)

- **D2-12:** **Any caller-supplied revision** is compared against the frozen binding at a single
  boundary, emitting a named mismatch stop. One comparison point means no path can reach evidence
  acquisition carrying an unchecked revision.

### Operator and reviewer identity (RUNTIME-06)

- **D2-13:** Operator identity arrives through an **injected `OperatorIdentityProvider` Protocol**,
  consistent with the git seam and with Phase 1's credential seam. The runtime module reads a named
  key and stays capability-free — no `os.environ`, no `subprocess`, nothing to stub globally in
  tests. Supplying the identity is itself an explicit, auditable act.
- **D2-14:** Collision is **case-insensitive, whitespace-trimmed** comparison, so `"JO2082 "`
  collides with `"jo2082"`. An absent, empty, or non-string operator identity is a
  **could-not-verify stop under its own reason code**, never a pass — and per D-11 it ranks above
  every verified-and-failed code.
- **D2-15:** The reviewer identity `jo2082` is recorded **in the committed binding artifact**
  alongside the target tuple, so the reviewer of record carries the same git provenance and
  tamper-evidence as the rest of the frozen binding, and the same single pinning test covers it.
  One artifact, one provenance story.

### Carried forward from Phase 1 — locked, not re-litigated

- **Provider-seam pattern:** untrusted capability arrives as a zero-argument `Protocol` returning a
  dict; the module reads named keys only and copies nothing else.
- **D-05:** no governance condition raises. Every path returns a governed dict.
- **D-11:** each "could not verify" seam is named distinctly and outranks every "verified and
  failed" code in the precedence tuple.
- **D-15:** the shared AA4 envelope, `schemas/aa4_governed_result.schema.json`, with
  `additionalProperties: false` at the root.
- **D-16:** module-owned, prefixed, frozen reason vocabulary where each value equals its name.
- **D-01:** zero new dependencies. `pyproject.toml` stays byte-unchanged.
- **D-10 (ratified 2026-08-28):** exact-contract strictness is intentional — refusing more than the
  literal requirement is ratified behaviour, and the requirement text gets amended rather than the
  behaviour narrowed.
- **`CLAUDE.md` rule:** every `mitigate` row in the threat model must name the executable check that
  enforces it, or be marked `accept`. Phase 2 is the first phase written under this rule.

### Claude's Discretion

- Reason-code vocabulary and precedence ordering for the new module (following D-16 and D-11).
- Whether the runtime reuses the Phase 1 governed-result envelope directly or extends it — D-15
  says the envelope is shared across all four AA4 modules, so reuse is the default expectation.
- File and module naming beyond what D2-07 fixes.
- Test file organisation and fixture layout.
- How the read-only verb allowlist is expressed (constant tuple, frozenset, etc.).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Phase scope and requirements
- `.planning/ROADMAP.md` § Phase 2 — goal, the five success criteria, dependency statement
- `.planning/REQUIREMENTS.md` — RUNTIME-01 … RUNTIME-06 (lines 27–32); note LAUNCH-03 was amended
  2026-08-28 under the D-10 ruling and is the worked example of amending a requirement to match
  ratified behaviour

### Project-wide rules
- `CLAUDE.md` — **the mitigation-enforcement rule** (a `mitigate` row must name the executable check
  or be marked `accept`), the interpreter-binding invariant, and the protected-worktree
  prohibitions. Phase 2's threat model is the first written under this file.

### Phase 1 precedent — the patterns this phase reuses
- `src/hayes_verify/aa4_github_app_launcher.py` — the capability-free module shape: frozen `Final`
  constants, zero-argument `Protocol` seams, four always-evaluated checks, never raises, returns a
  governed dict
- `schemas/aa4_governed_result.schema.json` — the shared AA4 envelope (D-15)
- `tests/test_aa4_launcher_purity.py` — `assert_pure` / `import_closure`, the T-1-19 launcher-literal
  gate, and the T-1-22 AST capsys-signature gate. **Read before writing any new gate** — it is the
  reference for what a load-bearing, non-vacuous gate looks like in this repo
- `.planning/phases/01-github-app-launcher/01-CONTEXT.md` — D-01 … D-20, the decisions carried
  forward above
- `.planning/phases/01-github-app-launcher/01-SECURITY.md` — the 31-threat register, and the
  Open Threat Remediation section explaining how three threats shipped as prose with no enforcing
  check. Phase 2's threat model exists partly to not repeat that
- `.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md` — the eight-point
  inspection format, useful as a model for criterion 2's code-inspection checkpoint

### Existing code this phase builds against
- `src/hayes_verify/provenance.py` — `git_commit_sha()` runs `git -C <repo> rev-parse HEAD` via
  subprocess. The established git-reading pattern, and the module Phase 1's purity analyser uses as
  its transitive-violation fixture. **Not** to be extended by this phase (see D2-07)
- `src/hayes_verify/pilots/github_collectors.py` — `_run_gh()` shells `gh api`; this is "the
  collector" whose GET-only constraint RUNTIME-05 refers to. Note `_DEFAULT_BRANCH_CACHE` at line 12
  is the mutable module state Phase 1 deliberately avoided

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- **`provenance.git_commit_sha(repository)`** — proves the `git -C <repo> <verb>` subprocess shape
  works in this repo. D2-07 puts Phase 2's provider in its own module rather than extending this
  one, but the invocation pattern is the reference.
- **`schemas/aa4_governed_result.schema.json`** — the envelope is explicitly shared across all four
  AA4 modules (D-15). Phase 2 emits into it rather than defining a new record shape.
- **`assert_pure` / `import_closure`** in `tests/test_aa4_launcher_purity.py` — already proved
  against nine fixtures including a two-hop first-party violation and an uninstalled-package
  violation. Applying it to Phase 2's runtime module is a few lines, not new machinery.
- **Phase 1's `Protocol` seam shape** — zero-argument callable returning a dict, contract documented
  in the Protocol docstring, module reads exactly the named keys.

### Established Patterns
- **Capability-by-absence.** Phase 1's launcher cannot reach the network because nothing in its
  import closure can, and a test proves the closure. D2-05/D2-07/D2-09 apply the same shape to git
  access and request dispatch.
- **Reason vocabulary as frozen module constants** where each value equals its own name (D-16), with
  an explicit precedence tuple ranking could-not-verify above verified-and-failed (D-11).
- **Additive reason detail** — a code emitted by more than one check keeps every contributing
  check's evidence keyed by check name, never last-write-wins (CR-02(b)).
- **Non-vacuity controls are mandatory.** Every gate in Phase 1 ships with a synthetic positive
  control, and the two written for T-1-19/T-1-22 also ship negative controls proving the mechanism
  is the right one. Phase 2's gates are expected to do the same.

### Integration Points
- The committed binding artifact (D2-02) is a **new** repository artifact — plan where it lives and
  whether it needs a `schemas/` entry of its own.
- The T-1-19 gate in `tests/test_aa4_launcher_purity.py` forbids `oscarmackjr`, `bluto`,
  `controlled_non_production`, and `7d3e12a2` in the **launcher module only**, case-insensitively,
  comments included. Phase 2 owns those strings legitimately — placing them in the new committed
  artifact does not trip that gate, but plans must not relocate them into the launcher.
- Phase 2 declares no dependency on Phase 1 in ROADMAP.md and shares no code with it. The
  relationship is pattern reuse, not linkage.

</code_context>

<specifics>
## Specific Ideas

- The phrase that settled the whole reconstruction question: **"committed" is doing the work.** The
  distinction RUNTIME-03 draws is not between Git and non-Git storage — it is between a value whose
  history is auditable and one read from a narrative document at runtime.
- Phase 1's `["OscarMackJr/bluto"]` scope-refusal case is the explicit model for D2-04's single
  pinning test: one deliberate, documented, protected occurrence rather than a scattering of
  narrative-sourced literals.
- The read-only verb allowlist (D2-08) is worth treating as a first-class control rather than
  hygiene. It is the one place in this phase where a bug could destroy the unrelated Wave 2D work
  the repository is carrying.

</specifics>

<deferred>
## Deferred Ideas

- **Criterion 2's code-inspection checkpoint handling** — who performs it, when it is presented, and
  what structurally prevents auto-approval. Raised and explicitly not settled in this discussion.
  It is a process decision for the planner to encode as a `checkpoint:human-verify` gate, and
  `CLAUDE.md` already states the governing rules (never satisfied by agent-authored text, never
  auto-approvable, a partial ruling closes only what it covers). Worth revisiting before Phase 2's
  final plan is executed.
- **An alias set for identity collision** (e.g. `jo2082` ↔ a mapped email). Considered under D2-14
  and rejected for now: it would need an alias registry nobody has specified, with its own
  provenance story. Revisit if a real collision is ever missed.
- **A live dispatcher implementation** for the request gateway. Out of scope while no run is
  authorized; the injected seam is the seam it would eventually plug into.

</deferred>

---

*Phase: 02-ctrl-039-live-runtime-frozen-binding*
*Context gathered: 2026-08-28*
