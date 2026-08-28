# Phase 2: CTRL-039 Live Runtime & Frozen Binding - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-08-28
**Phase:** 02-ctrl-039-live-runtime-frozen-binding
**Areas discussed:** Git-object reconstruction, Git-reading seam, Live environment source shape, Operator identity source

**Scouting finding that framed the whole discussion:** the target SHA
`7d3e12a2f7804041efd2840268f4d3d46f4266f9` exists only in `.planning/` narrative markdown; there is
no local clone of `OscarMackJr/bluto` and no fetch is authorized. RUNTIME-03's "committed Git
objects" therefore could not mean bluto's objects.

---

## Git-object reconstruction

### Which Git objects?

| Option | Description | Selected |
|--------|-------------|----------|
| This repo's committed blob | Tuple in a committed file in hayes-verify, read via git plumbing at HEAD rather than off the working tree; "committed" gives tamper-evidence | ✓ |
| Bluto's own objects via a local clone | Literal reading; requires a clone that does not exist and a fetch nobody authorized | |
| Mechanism only, against a fixture repo | Prove the reconstructor against a synthetic repo; real tuple stays a constant | |

**Notes:** The deciding argument was that "committed" is the load-bearing word — the distinction is
between a value whose history is auditable and one read from a narrative document at runtime, not
between Git and non-Git storage.

### Artifact location and form

| Option | Description | Selected |
|--------|-------------|----------|
| A JSON data file + schema | Data rather than code, so the reconstructor reads rather than imports; `jsonschema` already a declared dependency | ✓ |
| A Python constants module in `src/` | Matches Phase 1's frozen-constant style, but a module the runtime imports is closer to "accepted from a caller" | |
| Reuse an existing committed file | Smallest footprint, but nothing in the tree holds the tuple as structured data | |

### Dirty working tree

| Option | Description | Selected |
|--------|-------------|----------|
| Stop only if the target file is dirty | Governed stop when the binding artifact differs between HEAD and working tree; unrelated dirt ignored | ✓ |
| Ignore the working tree entirely | HEAD is sole truth; nothing to report, but an editor gets no signal their edit is not in force | |
| Stop if the repo is dirty at all | Strictest reading, but would fire permanently given 248 untracked Wave 2D paths | |

**Notes:** The third option was ruled out on the grounds that a gate nobody can pass is not a control.

### Literal-value pinning

| Option | Description | Selected |
|--------|-------------|----------|
| One documented pinning test | Mechanism tests never name the tuple; exactly one pinning test asserts it, documented as the sole permitted narrative-sourced occurrence | ✓ |
| Mechanism only — no literal assertions | Cleanest against duplication, but nothing catches a typo'd SHA in the artifact | |
| Assert literals freely where useful | Most readable, but reintroduces the scattered duplication T-1-19's gate exists to stop | |

**Notes:** Modelled directly on Phase 1's `["OscarMackJr/bluto"]` scope-refusal case — one
deliberate, documented, protected occurrence.

---

## Git-reading seam

### How the runtime reaches Git objects

| Option | Description | Selected |
|--------|-------------|----------|
| Injected Protocol seam | Runtime module stays capability-free (`__future__` + `typing` only); a `GitObjectProvider` Protocol supplies the blob | ✓ |
| Reuse `provenance.py`'s subprocess helpers | Least new code, but makes the runtime transitively impure — and `provenance` is the purity analyser's own two-hop violation fixture | |
| Pure-Python object reader | Maximum purity, but packfile and tree traversal is substantial code and D-01 forbids a library | |

### Real implementation this phase?

| Option | Description | Selected |
|--------|-------------|----------|
| Ship a real local-git implementation | Local git reads are authorized — no network, no App, no live run — and RUNTIME-01 needs something that can actually run | ✓ |
| Contract and fixtures only | Keeps the phase entirely pure, but "operator can produce a frozen binding object" would have no way to execute | |

### Where the impure provider lives

| Option | Description | Selected |
|--------|-------------|----------|
| Own module, declared impure | Single auditable file permitted to import `subprocess`; runtime's purity gate asserts it does not import it | ✓ |
| Add it to `provenance.py` | Least new surface, but grows a module four other things depend on | |
| Same module as the runtime | One file, but forfeits the capability-free property entirely | |

### Git verb constraint

| Option | Description | Selected |
|--------|-------------|----------|
| Read-only verb allowlist | Only `cat-file`, `rev-parse`, `status --porcelain`; `checkout`/`reset`/`clean`/`stash` structurally unreachable, with the enforcing test shipped alongside | ✓ |
| No constraint — rely on review | Less code, but a future edit could add a mutating verb with nothing to catch it | |

**Notes:** Weighted heavily by T-1-11 — the worktree carries unrelated user work a mutating git verb
could destroy.

---

## Live environment source shape

### What the live source is

| Option | Description | Selected |
|--------|-------------|----------|
| Gateway with injected dispatch seam | Validates method and refuses non-GET by name before dispatch; dispatcher injected and none supplied this milestone | ✓ |
| Gateway wrapping `_run_gh` directly | Most faithful to "the collector's GET-only constraint", but puts a real invocable path to the GitHub API in an unauthorized milestone | |
| Inert descriptor plus separate validator | Clean separation, but splits "the source" from the thing that rejects requests | |

### Enforcing "never conflated"

| Option | Description | Selected |
|--------|-------------|----------|
| Distinct types + no shared state, test-enforced | Substitution in either direction fails by name | ✓ |
| Naming discipline and code review | Less machinery, but criterion 2 requires a fixture test regardless | |

### Evidence request shape

| Option | Description | Selected |
|--------|-------------|----------|
| Structured request object | Validation on a field we own, not on parsed CLI flags | ✓ |
| gh-CLI argument list | Closest to the collector's real interface, but a method form the parser misses would pass through | |
| Both — object, with arg-form rejection too | Defence in depth, at the cost of two validation paths | |

### Source of the compared revision

| Option | Description | Selected |
|--------|-------------|----------|
| Any caller-supplied revision, checked at the boundary | One comparison point; no path reaches evidence acquisition with an unchecked revision | ✓ |
| Only the live source's reported revision | Matches "live runtime" framing but leaves direct caller input unchecked | |
| Only a revision re-read from Git objects | Guards artifact drift — arguably RUNTIME-03's territory rather than RUNTIME-04's | |

---

## Operator identity source

### Where operator identity comes from

| Option | Description | Selected |
|--------|-------------|----------|
| Injected provider seam | Consistent with the git seam and Phase 1's credential seam; module stays capability-free | ✓ |
| `git config user.name` / `user.email` | Hard to fake casually, but another subprocess path and not necessarily the EMS operator identity | |
| Environment variable | Simple, but puts `os` into a capability-free module and an unset variable is easy to miss | |

### What counts as collision

| Option | Description | Selected |
|--------|-------------|----------|
| Normalized comparison, fail closed on unresolvable | Case-insensitive, whitespace-trimmed; absent/empty/non-string is a could-not-verify stop ranking above verified-and-failed | ✓ |
| Exact string match only | Unambiguous, but a trailing space would slip a genuine collision past the one control designed to catch it | |
| Normalized plus an alias set | Catches more real collisions, but needs an alias registry nobody specified | |

### Where `jo2082` is recorded

| Option | Description | Selected |
|--------|-------------|----------|
| In the committed binding artifact | Same git provenance and tamper-evidence as the tuple; one artifact, one provenance story | ✓ |
| A frozen `Final` constant in the module | Matches Phase 1's frozen-identity style, but splits identity-of-record across two provenance stories | |

---

## Claude's Discretion

- Reason-code vocabulary and precedence ordering for the new module (following D-16 and D-11)
- Whether the runtime reuses the Phase 1 governed-result envelope directly or extends it
- File and module naming beyond what D2-07 fixes
- Test file organisation and fixture layout
- How the read-only verb allowlist is expressed

## Deferred Ideas

- **Criterion 2's code-inspection checkpoint handling** — raised during the final check and
  explicitly not settled. Who performs it, when it is presented, and what structurally prevents
  auto-approval. `CLAUDE.md` states the governing rules; the planner encodes the gate.
- **An alias set for identity collision** — considered under the collision question and rejected for
  now; would need an alias registry with its own provenance story.
- **A live dispatcher implementation** for the request gateway — out of scope while no run is
  authorized.
