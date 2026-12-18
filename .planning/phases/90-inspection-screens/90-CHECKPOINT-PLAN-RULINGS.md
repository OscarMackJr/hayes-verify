# Phase 90 — planning rulings (R90-P1, R90-P2)

**Sitting:** 2026-12-17, during `/gsd-plan-phase 90`, after research (90-RESEARCH.md open questions 1 and 2).
**Ruled by:** the developer, who chose an option in the plan-phase question dialog. These are developer
rulings, not agent picks. Each one covers only what its question named.

## R90-P1 — `unicodedata` for D90-03

**Question as asked:** "R90-P1: D90-03 (refuse approver names containing Cc/Cf characters) needs the `unicodedata` module, a new import top, and R89-P1 says a new top is a STOP. How should it be done?"

**Options offered:**
- unicodedata in core (Recommended): put the check in the core (demo6_console_records). The adapter's extra tops stay exactly {html, http, urllib}. The core and downstream closure pins gain `unicodedata`, named in the plan.
- unicodedata in adapter: add `unicodedata` as a fourth adapter extra top, amending R89-P1's pin to four names.
- str.isprintable, no import: no new top. It refuses more than Cc/Cf (also Zs except space, Zl/Zp, Co, Cn), so it differs from D90-03's text.

**Selection (verbatim):** "unicodedata in core (Recommended)"

**Effect:**
- The Cc/Cf approver check lives in the core, in `demo6_console_records` or another core module the plan names, and imports `unicodedata`.
- `ADAPTER_EXTRA_TOPS` stays exactly `{"html","http","urllib"}`, so R89-P1 is unchanged.
- Each core or downstream closure/tops pin that gains `unicodedata` is named in the plan, and is updated in the same plan, with that pin's figure stated.

## R90-P2 — `read_consumption` for D90-06

**Question as asked:** "R90-P2: D90-06 has a review find its run through `store.read_consumption`, but the RCBND-03 forbidden-reach sweep refuses any `consumption` identifier in the console. Which route?"

**Options offered:**
- Narrow the needle (Recommended): exempt exactly the `read_consumption` call, with a named call-site test that pins it as the one read-only use. This follows D90-06 as written.
- Amend D90-06: get the run id from `run_id_for(build_request(review))` plus `read_run`, and decide "started" with `read_consumed_ids`. No sweep change, but it also links a run BLOCKED before consumption.

**Selection (verbatim):** "Narrow the needle (Recommended)"

**Effect:**
- D90-06 stands as written.
- The RCBND-03 forbidden-reach sweep in `tests/test_demo6_console_boundary.py` is narrowed to exempt exactly the read-only `store.read_consumption` call site. A named test pins that it is the only `consumption` reach in the console. Every other `consumption` needle hit, including `publish_v67_consumption_record` and `consumption=`, stays refused.
- The narrowing keeps an in-memory load-bearing leg. `consumption=` is never passed (RCBND-03) and is unchanged.

## Not ruled here

Research open question 3 (the run-link placement, the CR89G-IN-05 link-back target, the STORE_* explanations, "Origin wins" over Sec-Fetch-Site, and a `main` test with a patched server constructor) was not asked. It remains an agent pick under v8.0 Q8, and each pick must be disclosed as a pick.
