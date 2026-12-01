# Phase 68 plan-time rulings

These are developer selections made through the orchestrator's own AskUserQuestion on 2026-12-01, after
68-RESEARCH.md reported STOP S1. Each is recorded verbatim. Agent text never rules.

The orchestrator disclosed its error: D68-01 was asked (68-CONTEXT.md) without naming three facts.
- `tests/test_run_service_retained_gates.py::test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport` pins the transport's importers to `FIVE_IMPORTERS`.
- REQUIREMENTS.md:114 lists "Reusing or editing `demo1b_github_transport`" as out of scope under Q5.
- Start ruling Q5's option "Reuse DEMO-1B transport" was offered and not selected.

D68-07 was also asked on a premise that research measured to be false.

## R68-01 -- Transport (re-ask of D68-01; supersedes D68-01)

**Question (verbatim):** "Re-ask of D68-01, which I asked without naming the conflict. The LIVE-04 test test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport pins the modules that import demo1b_github_transport to exactly five demo1b modules, and REQUIREMENTS.md:114 (Q5) puts reusing it out of scope. How should the fetch command get its transport?"

**Options offered, in order:** `New narrowed transport (Recommended)`; `Add a sixth importer`; `Re-ask Q5 as a whole`.

**Selected (verbatim):** "New narrowed transport (Recommended)" -- "The fetch module carries its own GET-only transport, allowing only RiskMVP @ 42aa362c on the four API paths, with no import of demo1b. A named test proves it allows nothing the DEMO-1B allowlist refuses. LIVE-04, Q5 and SC3 stay true; D68-01 is superseded."

**Effect:**
- D68-01 is superseded.
- D68-02 still applies to the new transport: it may only narrow what is allowed, never widen it.
- D68-03 is unchanged.
- `demo1b_github_transport.py`, `FIVE_IMPORTERS` and every LIVE-04 test stay unchanged.

## R68-02 -- "Recorded, not live" label (re-ask of D68-07; supersedes D68-07)

**Question (verbatim):** "Re-ask of D68-07, whose premise was wrong. The sealed package and terminal record do NOT carry retained_set_sha256 or a retained source. They bind it indirectly (the record's manifest_sha256 covers the manifest that carries it), and the package's only plain words are the fixed 'fixture run over committed fixtures ... It is not a live assessment.' How should 'recorded, not live' be shown?"

**Options offered, in order:** `Assert the existing chain (Recommended)`; `Add explicit wording`.

**Selected (verbatim):** "Assert the existing chain (Recommended)" -- "A named test asserts the indirect binding chain (set sha -> manifest -> terminal record, and the package's corpus digest) plus the existing 'not a live assessment' sentence. No src change, and no golden moves."

## R68-03 -- Flags (amends D68-12)

**Question (verbatim):** "The fetch needs the base fixture manifest to build the index and materialised manifest, and src may not spell a tests/ path. D68-12 showed only --out. Which flags should the command take?"

**Options offered, in order:** `--out and --fixture-dir (Recommended)`; `--out only, fixture found itself`.

**Selected (verbatim):** "--out and --fixture-dir (Recommended)" -- "Both are absolute paths. --fixture-dir names the base fixture directory, and it is refused if it is missing or isn't the expected corpus."

## R68-04 -- Workflow blob selection

**Question (verbatim):** "The retained set has three workflow slots (S033, S039, S042), all served by one workflow blob. What if the real RiskMVP tree has zero or several .github/workflows/*.y(a)ml files?"

**Options offered, in order:** `Exactly one, else refuse (Recommended)`; `You decide`.

**Selected (verbatim):** "Exactly one, else refuse (Recommended)" -- "Zero or several workflow blobs is a named refusal before any blob GET, so nothing is guessed."

## R68-05 -- Phase 68 seam and tripwire (D65-07)

**Question (verbatim):** "Phase 68 needs its seam section ruled before its first plan (D65-07). The draft below passed a CHECK66 rehearsal (PROBLEMS 0, SELF-TEST 58/58). It names the new module, so ruling it also fixes the name riskmvp_fetch.py, which avoids every swept prefix and discovery token. Adding a src module also turns tests/test_demo1a_profile_boundaries.py:1185 (len(outside) == 61) red, unless it is bumped to 62 with the name added in the same commit. Adopt both?"

**Options offered, in order:** `Adopt seam + bump (Recommended)`; `Adopt seam, other name`.

**Selected (verbatim):** "Adopt seam + bump (Recommended)" -- "Append the seam section verbatim and bump the tripwire count from 61 to 62, adding riskmvp_fetch.py, in the module's own commit."

**Ruled text (the preview shown with the selected option):**

```
## Seam -- Phase 68
- existing: `tests/suite_shards.json`,
  `tests/test_demo1a_profile_boundaries.py`
- new: `src/hayes_verify/riskmvp_fetch.py`,
  `tests/test_riskmvp_fetch.py`

Tripwire (same commit as the module):
  len(outside) == 61  ->  62
  + riskmvp_fetch.py in new_since_phase_23
```

The seam section is appended to `.planning/v6.6-DISPATCH-RULE.md` in the three-line CHECK66 form (heading, `- existing:`, `- new:` on one line each). It is preceded by an `## Amendment -- Phase 68 seam` paragraph citing R68-05, following the Phase 66/67 precedent.

The orchestrator rehearsed it in a scratch copy of `.planning`, with GIT_DIR pointing at the repo. CHECK66 printed `PLANS 36`, `PROBLEMS 0` and `SELF-TEST 58/58`, the same as the repo baseline.
