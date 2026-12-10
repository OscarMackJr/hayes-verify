# Phase 81 execution rulings

Asked by the orchestrator through AskUserQuestion on 2026-12-09, during /gsd-execute-phase 81, after
an executor STOP. The selection below is the developer's, verbatim. The agent prepared the question
and options, but did not rule on them. Each ruling closes only what its question named.

## R81-E1: GI-02 pattern check vs the existing lowercase trailing-code leg

- **Trigger:** 81-01 executor STOP, "an existing read-model test fails", together with the § Forbidden
  rule against editing any existing test line other than the `schema=tightened` call. Nothing was
  committed; HEAD stayed at BASE `22f7c56b04dc0ddc0cd3de172a254014834f8cfd`, porcelain 266.
- **Question:** Plan 81-01 stopped and nothing was committed. D81-01 says GI-02 refuses a condition
  code that doesn't match `[A-Z][A-Z0-9_]{2,63}`, with READ_RECORDS_UNREADABLE, before any lookup.
  But the existing test test_an_unknown_token_stops_the_read_model
  (tests/test_demo5_read_model.py:553-559) appends "lowercase_trailing_code" and expects
  semantics.UnknownToken from the R043 trailing lookup. With GI-02 in place it would get
  ReadModelRefused instead and fail, and the plan forbids editing that line. How should 81-01
  proceed?
- **Options, in order:**
  1. Amend that leg (Recommended)
  2. Narrow GI-02
  3. Pattern check after lookup
  4. Stop the phase
- **Selection:** "Amend that leg (Recommended)"
- **Effect:** in `tests/test_demo5_read_model.py::test_an_unknown_token_stops_the_read_model`, only
  the lowercase trailing-code leg (:553-559) is amended. It now expects `ReadModelRefused` with code
  READ_RECORDS_UNREADABLE instead of `semantics.UnknownToken`. D81-01 stands as written, including
  the pattern check before any lookup. Through the read model, R043's own pattern refusal is no
  longer reachable for such codes; this is accepted by this ruling. The 81-01 § Forbidden rule on
  existing test lines is relaxed for that leg only. Every other STOP and Forbidden rule of 81-01
  is unchanged.
