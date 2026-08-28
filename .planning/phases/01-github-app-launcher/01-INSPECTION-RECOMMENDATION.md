---
phase: 01-github-app-launcher
document: inspection recommendation
status: RECOMMENDATION ONLY — NOT A RULING
prepared: 2026-08-28
prepared_by: Claude (/gsd:secure-phase follow-up)
gate: 01-06-PLAN.md Task 2 (checkpoint:human-verify, blocking, non-auto-approvable)
---

# Phase 1 — Eight-Point Inspection: Recommendation

## What this document is, and what it is not

This is **preparation for** the blocking human checkpoint in `01-06-PLAN.md` Task 2. It is not the
checkpoint, and it does not close it.

That gate was previously defeated when an executing agent auto-approved it and invented the ruling
it recorded (retracted in `055f37e936`, propagated in `1277e85e61`). This document exists so the
real inspection is a review rather than a cold read. It must not be cited as the human half of
ROADMAP success criterion 4, and it must not be quoted as an approval. **T-1-07 stays OPEN until a
developer reads the launcher and rules.**

Where I say "recommend confirm", that is my reading of the evidence, offered to be checked and
overridden — not a verdict.

## How I checked

I read `src/hayes_verify/aa4_github_app_launcher.py` end to end (496 lines) and verified each
mechanical claim rather than eyeballing it. Everything below that says "verified" was executed
read-only under `./.venv/Scripts/python.exe`; nothing ran against a live installation, no
secure-edit helper was invoked, no network request was issued.

Points 1–7 are **code properties** — a machine can largely settle them, and I have. Point 8 is a
**governance judgement** and cannot be settled this way; that section argues both sides and gives a
recommendation you should expect to interrogate.

---

## Points 1–7 — code properties

### 1. Imports — recommend CONFIRM

The entire import block is lines 21–23:

```python
from __future__ import annotations

from typing import Final, Protocol
```

Nothing else. Verified absent: `socket`, `urllib`, `http`, `httpx`, `requests`, `subprocess`,
`logging`, `os`, `io`, `json`, `pathlib`, `datetime`, `importlib`, `hayes_verify.provenance`.

This is also enforced, not merely true: `test_launcher_import_closure_is_allowlisted` runs the
AST analyser against this module, and post-CR-04 the analyser fails closed on imports that do not
resolve on the interpreter — so an `import requests` would be caught even though `requests` is not
installed in this venv. I re-confirmed CR-04's fix independently: `find_spec('requests') is None`
here, and `violator_uninstalled_package.py` is correctly rejected.

### 2. No network call site — recommend CONFIRM

Verified: no `https://`, no `http:`, no `api.github.com`, no `/access_tokens`, no URL literal of
any kind, no `_run_gh()`-style helper. The module docstring (lines 9–12) names the absence as
deliberate and points at `pilots/github_collectors.py` as the contrasting module that *does* shell
out — so a future reader cannot mistake it for an omission. That was inspection point 2's actual
requirement and it is met.

### 3. No token issuance — recommend CONFIRM, with a related finding below

Verified: no JWT construction, no signing, no bearer assembly, no `private_key`, no variable
holding key bytes or a secret path. The `CredentialProvider` Protocol (lines 167–179) documents
that the provider returns a verdict only, and `_check_credential` (309–322) reads exactly
`available` and `failure_code` — no `.update()`, no `dict(**...)`, nothing copied wholesale.

The secret genuinely never enters the process. This is credential *avoidance*, not credential
*protection*, and it is the strongest property in the module.

→ But see **Finding A** below, which concerns how a *malformed* credential verdict is labelled.
It does not weaken this point.

### 4. No fallback — recommend CONFIRM

Verified by execution, not just reading. Every credential-side failure returns a `BLOCKED` record
with a named reason. There is no branch that continues on credential failure, and there is no
client, token exchange, or HTTP capability in the module to fall back *to* — the capability does
not exist rather than being guarded. `test_dpapi_failure_blocks` additionally walks the record
recursively and asserts no `client`/`token`/`jwt`/`private_key`/`credential_path` key at any depth.

### 5. No raise on a governance condition — recommend CONFIRM

Verified: the module contains **zero** `raise` statements. The only occurrences of the word are in
comments and docstrings explaining the invariant. Both provider seams wrap the call in
`try/except Exception` (lines 350–370) and convert to a named code, capturing only
`type(exc).__name__` — never `str(exc)`, `repr(exc)`, `exc.args`, or a traceback.

Note this was *not* true at review time. CR-01 and CR-03 fixed real raise paths on hostile
provider and provenance input. The invariant holds now because it was repaired, and the repairs
carry regression tests. Worth knowing when you weigh how much the earlier review caught.

### 6. No mutable module state — recommend CONFIRM, with one nuance

Verified: every module-level name carries a `Final` annotation; there is no `_DEFAULT_BRANCH_CACHE`
equivalent, and no function mutates module scope.

**The nuance, so you are not surprised by it:** `Final` is a type-checker annotation, not runtime
immutability. Most constants here are genuinely immutable containers — `frozenset`, `tuple`, `str`.
The one exception is `_LEVEL_RANK` (line 182), a plain `dict`. It is module-private, never mutated,
and never exposed, so this is not a defect and point 6 as worded is satisfied. But "all module
state is immutable" is true by convention here, not by construction, for that one name. If you want
it airtight it would be a `frozenset` of pairs or a tuple lookup — a cosmetic change, not a
correctness one, and I would not hold the gate for it.

### 7. No Phase-2 material — recommend CONFIRM, now enforced

Verified: `OscarMackJr/bluto`, `CONTROLLED_NON_PRODUCTION`, and the target SHA prefix appear
nowhere in the launcher.

This point was, until today, held only by coincidence. Plan 01-03 claimed a "grep gate" enforced
it; no such gate existed. It now does — `test_no_phase_two_target_material_in_launcher`
(`tests/test_aa4_launcher_purity.py:562`), added under quick task `260828-cvw`, closing T-1-19. I
verified it is load-bearing rather than decorative: injecting the slug into a launcher *comment*
trips it, which is the case that matters, since a narrative-sourced duplicate in a comment is
exactly what RUNTIME-03 forbids.

The gate reads the launcher module only. It deliberately does not sweep the tests, because the slug
legitimately lives at `tests/test_aa4_github_app_launcher.py:264` as the phase's only executable
proof that `repositories` carries registry identities rather than GitHub slugs — and it also
appears ~15 times in two unrelated pre-existing test files. A tests-wide sweep would have failed
for the wrong reason and pressured removal of a proof plan 01-04 forbids removing.

---

## Point 8 — D-10's widened permission refusal

**This is the ruling only you can give.** Phase 6's implementation review has nothing to cite until
you do, and it is a governance judgement rather than a code property.

### What the code actually does

`_classify_permissions` (line 185) refuses four deviation classes, each with its own reason code,
message, and detail list:

| Class | Condition | Code |
|---|---|---|
| shortfall | a required permission is absent | `LAUNCH_PERMISSION_SHORTFALL` |
| over-grant | a permission is granted that is not in the required set | `LAUNCH_PERMISSION_OVER_GRANT` |
| level escalation | a required permission is granted above its required level | `LAUNCH_PERMISSION_LEVEL_ESCALATED` |
| unrecognized | a granted level is not in `{read, write, admin}` | `LAUNCH_PERMISSION_UNRECOGNIZED` |

LAUNCH-03 literally requires refusing **shortfall** only. The other three are the widening in
question.

### The case for ratifying

**The classes are not equally "extra".** I think it is a mistake to rule on all three as one block:

- **Unrecognized is not a widening at all.** An unrecognized level cannot be ranked, so the
  launcher *cannot determine* whether the requirement is met. That is a could-not-verify condition,
  and refusing it is plain fail-closed discipline — squarely inside LAUNCH-03's intent, not outside
  it. Ratifying this one should be uncontroversial.
- **Level escalation is nearly as strong.** `contents:write` where `contents:read` is required
  means the least-privilege claim the assessment rests on is false. Recording `READY_STATIC` would
  attest to a posture that was not verified. This is a different fact than shortfall but the same
  class of falsehood.
- **Over-grant is the genuine widening** — the only one of the three that is a real extension of
  LAUNCH-03 rather than an implication of it.

**The refusals are distinctly named, which is the opposite of drift.** Scope drift would look like
silently folding extra conditions into `LAUNCH_PERMISSION_SHORTFALL` so a reviewer could not tell
which fired. Instead each class has its own code and its own detail array, and
`test_permission_deviation_classes` proves they are not collapsed. Whatever you decide, the code is
*auditable* about what it is doing.

**The asymmetry of costs favours strictness.** This module is static and non-authorizing. A false
`BLOCKED` costs a human looking at the installation. A false `READY_STATIC` means an assessment
proceeds under a wider permission set than its own record claims — which is close to the failure
this milestone exists to prevent.

### The case against — and it is not weak

**Traceability.** A D8 gate traces requirements to code. If LAUNCH-03 says "shortfall" and the
module refuses four classes, the requirement text no longer describes the module. That is a real
documentation defect even when the behaviour is desirable, and Phase 6 is precisely where it will
surface.

**Operational brittleness — the sharpest objection.** GitHub App installations routinely carry
permissions granted for unrelated purposes. If installation `157004879` has *any* permission beyond
the five required, over-grant fires and the launcher blocks — even though every required permission
is present and correct. Nobody in this phase has inspected that installation's actual granted set,
so this is untested against reality. It is fail-closed, so nothing unsafe happens; but the
assessment stops, and the remedy would be to narrow the installation, not to loosen the launcher.
You should rule knowing that is the trade.

### Recommendation

**Ratify all four classes, and amend LAUNCH-03's text to match.**

My reasoning: for a *controlled non-production assessment*, an exactly-scoped installation is the
point rather than an inconvenience. If over-grant fires against the real installation, the correct
response is to narrow the installation — and having the launcher say so loudly, with a distinct
code, is more useful than having it quietly accept a wider grant. The operational brittleness is
real but it is brittleness in the safe direction, in a module that authorizes nothing.

The part I would actually fix is the **traceability gap, not the behaviour**: amend LAUNCH-03 in
`REQUIREMENTS.md` to state that the launcher refuses shortfall *and* over-grant, level escalation,
and unrecognized levels, with this ruling cited. That converts an undocumented widening into a
recorded decision, which is the cheap fix and the one Phase 6 actually needs.

**If you disagree**, the cleanest narrowing is to demote over-grant alone from a blocking code to a
recorded observation in `detail` — keeping shortfall, escalation, and unrecognized blocking. That
preserves every fail-closed property while removing the one class with operational teeth. I would
not recommend demoting escalation or unrecognized under any reading.

---

## Two findings surfaced by this inspection

Neither is in the eight points. Both are for your awareness before you rule; neither is, in my
judgement, a reason to withhold approval.

### Finding A — a malformed credential verdict is labelled as a definite provisioning failure — **FIXED 2026-08-28**

> **Resolved before Phase 6, at the reviewer's direction.** `_check_credential` now gates on
> `isinstance(available, bool)` and emits `LAUNCH_CREDENTIAL_VERDICT_MALFORMED` for any dict whose
> `available` is not a genuine bool. `available is False` remains a verified provisioning failure,
> and an unusable `failure_code` does not demote it. Three regression tests added (7 malformed
> shapes, the precedence inversion, and a non-over-reach test across 5 `failure_code` shapes).
> Suite 137 → 146. `isinstance` rather than truthiness is load-bearing: `1` would otherwise have
> been accepted as available and `0` recorded as a verified failure.
>
> **This changes the source under inspection.** Points 1–7 were verified against the pre-fix
> module; I re-verified each against the amended source and all seven still hold — the fix adds no
> import, no capability, no raise, and no module-level state, and touches one function body. Your
> inspection should read the current file.
>
> The description below is retained as the record of what was wrong.



`LAUNCH_CREDENTIAL_VERDICT_MALFORMED` exists (added by CR-02) but is reachable **only** when the
provider returns a non-dict (line 369). A provider that returns a *dict* with an unparseable
`available` value falls through to `_check_credential`, where anything that is not literally `True`
is treated as a definite provisioning failure.

Verified by execution:

| Credential provider returns | Recorded state | Recorded primary reason |
|---|---|---|
| `{}` | BLOCKED | `LAUNCH_CREDENTIAL_PROVISIONING_FAILED` |
| `{"available": "yes"}` | BLOCKED | `LAUNCH_CREDENTIAL_PROVISIONING_FAILED` |
| `{"available": None}` | BLOCKED | `LAUNCH_CREDENTIAL_PROVISIONING_FAILED` |
| `{"available": False, "failure_code": "0x8009000B"}` | BLOCKED | `LAUNCH_CREDENTIAL_PROVISIONING_FAILED` |

All four are indistinguishable in the record, and the message reads "credential_provider reported
the credential is not available" — which is false for the first three. The provider reported
something unparseable; it did not report unavailability.

Why it matters beyond cosmetics: `PRIMARY_REASON_PRECEDENCE` ranks
`LAUNCH_CREDENTIAL_VERDICT_MALFORMED` third, among the could-not-verify codes that D-11 says must
outrank every verified-and-failed code. `LAUNCH_CREDENTIAL_PROVISIONING_FAILED` ranks **last**. So
the misattribution also silently demotes the condition — in a compound failure, a malformed
credential verdict would be outranked by a mere permission shortfall, inverting D-11's ordering.

This is the same family as CR-02, which fixed the non-dict half of exactly this seam. It is
fail-closed throughout, so nothing unsafe occurs, and it does not touch points 3 or 4. I would log
it as a Phase 1 follow-up rather than block on it — but you may reasonably want it fixed before
Phase 6 cites T-1-06.

### Finding B — `_LEVEL_RANK` is the one mutable module container

Covered under point 6 above. Cosmetic; noted for completeness.

---

## What I recommend you do

1. **Read the launcher yourself.** 496 lines, and the shape is genuinely simple: constants, a
   reason vocabulary, two Protocols, four check functions, one assembly function. My having read it
   does not discharge the gate.
2. **Rule on points 1–7.** I recommend confirming all seven; the mechanical claims are verified and
   points 2 and 7 are now enforced by tests rather than held by convention.
3. **Rule on point 8 explicitly** — it is the one Phase 6 will cite. My recommendation is ratify
   all four classes and amend LAUNCH-03's text; the narrowing option is demoting over-grant alone.
4. **Decide on Finding A** — fix now, or log as a Phase 1 follow-up.
5. Have the ruling recorded verbatim in `01-06-SUMMARY.md`, per Task 2's acceptance criteria.

Once that is recorded, T-1-07 closes, `threats_open` reaches 0, and criterion 4 is genuinely
satisfied — code inspection *and* fixture test, which is what the criterion asks for.

Until then Phase 1 remains BLOCKED, and that is the correct state.
