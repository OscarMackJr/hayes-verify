**RECOMMENDATION ONLY — NO RULING IS RECORDED IN THIS DOCUMENT.** Per `CLAUDE.md` § "Human
checkpoints": *"An agent may prepare a recommendation; it may not rule, and it may not record a
ruling that was not given."* Every recommendation below is this agent's own analysis, offered for
plan `14-02` Task 3's single blocking developer checkpoint. None of it decides anything. Nothing
below should be read as, or mistaken for, a developer's own words.

# Phase 14 — Three Judgement Calls, Prepared for the Developer

**Written:** 2026-09-08, by plan `14-02`, Task 2. Routes exactly the three items
`14-DEBT-TRIAGE.md` marks `still-true-and-actionable — disposition routed to plan 14-02's
checkpoint; not ruled here`: V1-01 (Boundary 5), V1-12 (N4), and V1-15 (the Phase 2 `fsmonitor`
flake). Each section below follows the same six-part shape: what the audit said, what is true in
the tree today, the options with their blast radius, this agent's own recommendation and why, the
strongest argument against that recommendation, and what happens next under each option.

---

## V1-01 — Boundary 5 (the netblock plugin is never installed under the baseline command)

### What the audit said

Quoted, unedited, from `v1.0-MILESTONE-AUDIT.md`'s `tech_debt:` block (lines 62-65):

> "Boundary 5 (PARTIAL): the netblock plugin is never installed under the baseline command.
> pyproject.toml:28 addopts is '--basetemp=.pytest-temp' with no -p, and no conftest.py exists
> anywhere. TEST-01's offline guarantee rests on the four import-closure gates alone. The
> plugin's own docstring (tests/test_aa4_suite_offline.py:12-13) states this. Affects TEST-01"

### What is true in the tree today

Re-measured this session, not quoted from `14-RESEARCH.md`:

```
$ grep -n "addopts" pyproject.toml
28:addopts = "--basetemp=.pytest-temp"

$ find . -iname conftest.py
(no output -- no conftest.py anywhere in the tree)
```

`tests/aa4_suite_netblock.py:25-31` states the opt-in limit in its own docstring, unchanged since
the audit:

> "The opt-in limit. The guarantee this module provides holds only where the named command below
> is actually run. The pytest configuration in `pyproject.toml` is deliberately left unmodified --
> no `addopts` change, no `conftest.py` -- per D5-10 and TEST-04, so a plain
> `./.venv/Scripts/python.exe -m pytest -q` never loads this module as a plugin and never installs
> the block. The named command that does install it, for this and every later Phase 5 plan, is:
>
>     ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock"

**Whether anything else in the tree overstates the guarantee, checked directly rather than
assumed.** `tests/test_aa4_suite_offline.py` carries its own named, currently-passing gate against
exactly this failure mode:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_offline.py -k "offline_claim" --basetemp=.pytest-temp
2 passed, 26 deselected in 0.47s
```

`test_offline_claim_records_both_channels_and_their_limits`
(`tests/test_aa4_suite_offline.py:716-738`) asserts, against the `__doc__` attributes themselves
(never file prose, so a comment cannot satisfy it), that both `aa4_suite_netblock`'s and its own
docstring carry the narrower, honest claim (WR-06/D5-08), and that a **named, retired overclaiming
sentence** — *"the socket block covers the in-process channel and not the subprocess channel"* —
is **absent** from both (WR-G13). That retired sentence is exactly the shape of overstatement this
option (c) would otherwise exist to fix, and it has already been found, named, and gated against
reappearing by an earlier phase's own work. **No overstatement was found anywhere else in the tree
this session** — confirmed by running the gate above, not merely by its existing green status.

### Options

- **(a) `accept`.** Leave `pyproject.toml`'s `addopts` and the whole test-invocation surface
  unchanged. TEST-01's offline guarantee continues to rest on the four import-closure gates alone
  under the baseline command; the netblock plugin's stronger guarantee remains opt-in, exactly as
  its own docstring already states. Blast radius: none — no file changes.
- **(b) Wire `-p tests.aa4_suite_netblock` into `pyproject.toml`'s `addopts`.** Every test
  invocation in this tree, for every future phase, would install the netblock plugin by default.
  Blast radius: repo-wide and permanent — `pyproject.toml` is read by every `pytest` invocation
  anyone runs against this tree from this point on, including invocations this milestone does not
  control.
- **(c) `accept`, but correct any place in the tree that overstates the guarantee.** Checked
  directly this session (§ above): **no overstatement was found.** `tests/aa4_suite_netblock.py`'s
  own docstring already states the opt-in limit by name, and `tests/test_aa4_suite_offline.py`
  already carries a named, passing gate (`test_offline_claim_records_both_channels_and_their_
  limits`, WR-06/WR-G13) that keeps a previously-identified overclaiming sentence from
  reappearing. **This option is dropped** — there is nothing here to correct, and offering a fix
  for a problem this session did not find would itself be an assertion of a defect with no
  evidence behind it.

### The agent's recommendation, and why

**(a), `accept`.** Cite `tests/aa4_suite_netblock.py:25-31` — the module's own docstring already
states the opt-in limit honestly and by name, so the audit's own "Affects TEST-01" caveat is
already disclosed where a reader would look for it, not hidden. Cite Phase 12's own precedent,
`12-11-SUMMARY.md:30` (a Phase 12 plan's key-decision entry): *"pyproject.toml left untouched per
the 2026-09-06 developer ruling; the repo-wide config reach is dispositioned in writing (plan
12-14), not narrowed here"* — this milestone has already, once, deliberately declined to widen
`pyproject.toml`'s reach mid-stream for a structurally similar reason (a shared-surface file whose
repo-wide effect outlives any one phase).

### What the agent could be wrong about

The netblock plugin genuinely never runs under the baseline command, so the guarantee it names is
opt-in only — a reader who reads only `aa4_suite_netblock.py`'s module title, without its own
docstring's opt-in paragraph, would reasonably assume the block is always active. Accepting leaves
the suite's *default* behaviour weaker than that reader's assumption, permanently, unless every
future contributor reads the same docstring this recommendation cites. The docstring's honesty does
not, by itself, change what actually runs by default.

### What happens next under each option

- **(a) `accept`:** no further plan needed. Plan `14-07`'s closing record reclassifies V1-01 to
  `still-true-and-correctly-accepted`, carrying whatever rationale the developer actually gives.
- **(b) wire the plugin in:** needs a follow-up plan. The edit touches `pyproject.toml`, which is
  outside this plan's `files_modified` and outside plan `14-02`'s threat model's mitigated surface
  (T-14-14 below forbids implementing it here); Waves 3-6 remain available if directed.
- **(c) dropped:** not applicable — no correction is needed, so no follow-up plan is needed either.

---

## V1-12 — N4 (`validate_evidence_record` has zero call sites)

### What the audit said

Quoted, unedited, from `v1.0-MILESTONE-AUDIT.md`'s `tech_debt:` block (lines 128-131):

> "N4: validate_evidence_record (aa4_evidence_contract.py:162) has zero call sites anywhere.
> Orphaned by design per its own docstring, but it independently reconstructs
> Draft202012Validator(evidence_schema, registry=registry) — the registry-less trap that module
> exists to close. Untested, it would go silent if an edit dropped registry="

### What is true in the tree today

Re-measured this session:

```
$ grep -rn --include="*.py" "validate_evidence_record" .
./src/hayes_verify/aa4_evidence_contract.py:162:def validate_evidence_record(record: dict) -> None:
```

One hit: the function's own `def`. `src/hayes_verify/aa4_evidence_contract.py:162-169`, read in
full this session:

```python
def validate_evidence_record(record: dict) -> None:
    """Validate `record` against the frozen evidence-record schema, raising on the first error.

    Provided for callers that want the exception form; the pure module never calls it (D-05).
    """
    evidence_schema = _load_schema(EVIDENCE_RECORD_SCHEMA_NAME)
    registry = build_registry()
    Draft202012Validator(evidence_schema, registry=registry).validate(record)
```

The function's own docstring states the orphan status is by design (D-05). Its sibling,
`evidence_record_errors` (`aa4_evidence_contract.py:149-159`), is genuinely called in production
(`aa4_fixture_evidence_provider.py:334`) and by fourteen call sites across the test tree, confirmed
this session:

```
$ grep -rn --include="*.py" "evidence_record_errors" .
./src/hayes_verify/aa4_evidence_contract.py:149:def evidence_record_errors(record: dict) -> list[str]:
./src/hayes_verify/aa4_fixture_evidence_provider.py:334:            errors = evidence_record_errors(record)
(... twelve further test-tree call sites, all confirmed present this session)
```

### Options

- **(a) Pin the orphan's own correctness with a new test.** Construct
  `validate_evidence_record` directly and assert (i) a valid record raises nothing, (ii) an
  invalid record raises `jsonschema.exceptions.ValidationError`, and (iii) the `registry=` kwarg
  is genuinely load-bearing (e.g. constructing with an empty `Registry()` against a record whose
  schema needs the provenance-envelope `$ref` and observing resolution fails). Blast radius: one
  new test function in `tests/test_aa4_evidence_contract.py`; no production code changes.
- **(b) Add a production call site.** Contradicts the function's own docstring verbatim — "the
  pure module never calls it (D-05)" — so this would be a real design change to Phase 3, not a
  test addition. Blast radius: touches `aa4_evidence_contract.py`'s own callers and D-05's stated
  boundary.
- **(c) Delete the function.** Removes the orphan entirely. Blast radius: a public function in a
  shipped module disappears; anything outside this repository's own test tree that might
  reference it (none found this session, but this repository cannot see every consumer of a
  published module) would break.

### The agent's recommendation, and why

**(a).** Cite `aa4_evidence_contract.py:162-169` directly: the audit's stated risk is precisely
"it would go silent if an edit dropped `registry=`", and (a) closes exactly that risk and nothing
more — it does not touch D-05's design boundary, and it does not require reasoning about external
consumers the way (c) does.

### What the agent could be wrong about

(a) leaves the function unreachable in production, so the item's literal complaint — "zero call
sites" — is not closed, only its consequence is. A reader who later re-runs the audit's own
measurement (`grep -rn "validate_evidence_record"`) will still find exactly one hit, the `def`
itself, and will find that N4's literal finding is still true even after (a) ships. Pinning a
function's correctness by test is not the same claim as giving it a caller.

### What happens next under each option

**Option (a) is engineering work and needs a follow-up plan in this phase.** So does **option
(c)** — deleting a function is a code change with its own blast radius, not a documentation-only
action. **Only option (b), declined in favour of nothing, needs no further plan** — a decline to
add a production call site leaves the current code exactly as it is today.

---

## V1-15 — the Phase 2 `fsmonitor` flake

### What the audit said

Quoted, unedited, from `v1.0-MILESTONE-AUDIT.md`'s `tech_debt:` block (lines 159-162):

> "Phase 2 (T-4-19 class, pre-existing): test_injected_fsmonitor_config_cannot_execute_a_program
> skips non-deterministically under load when its core.fsmonitor vector does not reproduce.
> Observed once in four full-suite runs. Makes a critical security gate's enforcement
> load-conditional and any '0 skipped' attestation not reliably reproducible"

### What is true in the tree today

`tests/test_aa4_git_object_provider.py:321-346`
(`test_injected_fsmonitor_config_cannot_execute_a_program`), read in full this session. Its
docstring and its `pytest.skip(...)` arm are unchanged in substance from the audit's own
description:

```python
def test_injected_fsmonitor_config_cannot_execute_a_program(tmp_path, monkeypatch):
    """CR-03. `core.fsmonitor` turns the allowlisted, read-only `status` verb into a process
    launcher, and `GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_n` inject it from the environment alone --
    no repository or file access needed. ...
    """
    ...
    subprocess.run(["git", "status", "--porcelain"], cwd=str(decoy), capture_output=True, check=False)
    if not marker.exists():
        pytest.skip("core.fsmonitor does not execute a program here; gate unprovable")
    marker.unlink()

    assert worktree_matches_head("schemas", decoy) is True
    ...
```

The flake itself was **not** re-triggered this session — per `14-RESEARCH.md` Open Question 2 and
this milestone's own standing full-suite-run discipline, confirming non-determinism costs multiple
full-suite runs under load for low value, and this phase's one budgeted full-suite run is reserved
for plan `14-07`, after every code change lands.

### Options

- **(a) `accept`, with the residual stated.** Leave the test unchanged. The gate is honestly
  load-conditional: it names its own uncertainty (`"gate unprovable"`) rather than passing silently
  when the vector fails to reproduce. Blast radius: none.
- **(b) Spend full-suite runs to re-characterise whether it still reproduces.** Would consume part
  of this phase's single full-suite-run budget (`14-VALIDATION.md` reserves exactly one, for plan
  `14-07`) purely to re-measure a known, already-disclosed flake, for a result that would not by
  itself close anything. Blast radius: budget, not code.
- **(c) Change what CR-03 tests to make it deterministic.** Would require altering what the test
  actually exercises (real filesystem-monitor injection via `core.fsmonitor`), which risks testing
  a weaker, more artificial proxy instead of the real attack vector. Blast radius: the security
  property the test proves changes, not merely its reliability.

### The agent's recommendation, and why

**(a).** Cite `tests/test_aa4_git_object_provider.py:321-346` directly: the skip fires only when
the `core.fsmonitor` attack vector itself fails to reproduce, and it announces
`"gate unprovable"` rather than passing silently — the test is honest about its own
load-conditionality rather than hiding it. Cite `14-RESEARCH.md` Open Question 2 for why (b) is not
worth spending this phase's one full-suite-run budget on. (c) is rejected on its own merits, not
its cost: making the gate deterministic means changing what it tests (real filesystem-monitor
injection), which is a different and weaker property than the one the audit's own T-4-19 classification
names.

### What the agent could be wrong about

Accepting leaves a critical security gate's enforcement load-conditional, and it makes any "0
skipped" attestation over a full-suite run not reliably reproducible — the audit's own words, and
they remain true after an `accept`. A future full-suite run under load could reproduce this skip
again at any time, and nothing about accepting today changes that exposure.

### What happens next under each option

- **(a) `accept`:** no further plan needed. Plan `14-07`'s closing record reclassifies V1-15 to
  `still-true-and-correctly-accepted`, carrying whatever rationale the developer actually gives.
- **(b) spend a full-suite run to re-characterise it:** does not by itself need a new plan — it
  would use plan `14-07`'s already-budgeted single full-suite run rather than requiring a second
  one, but the observation would need to be recorded in that plan's closing record either way.
- **(c) change what CR-03 tests:** needs a follow-up plan. Altering `test_injected_fsmonitor_
  config_cannot_execute_a_program`'s own mechanism is a test-design change with its own review
  surface, not a one-line fix.

---

## What this document does not do

This document records **no ruling**. V1-01, V1-12, and V1-15 remain classified
`still-true-and-actionable — disposition routed to plan 14-02's checkpoint; not ruled here` in
`14-DEBT-TRIAGE.md` until the developer responds at plan `14-02` Task 3's blocking checkpoint. If
no response is given, the correct record is `RULING NOT PERFORMED` for each item the developer did
not address — **never** a silent default to any recommendation stated above, however strongly
argued. A partial response closes only the item or items the developer actually names; the
remainder stays unruled, recorded as such, not inferred.
