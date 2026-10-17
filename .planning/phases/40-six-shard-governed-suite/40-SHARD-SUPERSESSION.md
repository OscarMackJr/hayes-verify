# Phase 40 -- Supersession of the TD33 rows and the CARRIED_RESHARD answer

This record is agent-authored. It was written by the executor of plan 40-08 under item S1 of the
signed record `.planning/phases/40-six-shard-governed-suite/40-CHECKPOINT-SHARD-EDITS.md`. It rules on nothing and records no ruling: every quotation below is a line
copied whole from a committed record, and every other sentence is the executor's description.

R40 is commit c9efeddc2761a241fb669a3c3b95a364d1ff3bcb
Block G5 at R40 reads: Approve

R40 above is read from the repository as the commit that last touched the signed record
(`git log -1 --format=%H -- .planning/phases/40-six-shard-governed-suite/40-CHECKPOINT-SHARD-EDITS.md`).

Neither source is edited, re-opened or re-ruled. `39-DISPOSITION.md` (blob
`1e8a21ccf2a8e2a7615c26a132be8c36b727bbe2`) and the GATE-02 record
`.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md`
(blob `1a62803a69036396552b6aaf19e7f8d9ca25e650`, at commit `d667f67bdae58ed821e0758f7c6423d7d730e7a7`) stay
byte-identical. The supersession applies going forward only.

## What holds going forward

The six-shard measurement record is `.planning/suite-runtime/SUITE-MEASURE-PHASE-40.json`,
built by `scripts/suite_shard_tools.py measure-record` from the output files of pass 1 at frozen
commit `0ea7d9c5b20864fd8ddee73b753c400d2562c287`, and judged by
`tests/test_suite_shard_six_measurement.py`. The manifest `tests/suite_shards.json` reads
`measured: true` with the six measured counts and seconds, and
`tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling`
now judges those six measured figures. Re-sharding was instructed by the developer and ruled in
`.planning/RESHARD-RULINGS-2026-10-13.md` (blob `b2dfe002b5dbfc1a0999f8e0cf0c96dc67325f58`), sections RS1 to RS4.

## Row TD33-01 of 39-DISPOSITION.md

> | TD33-01 | G1 (worse): the manifest's recorded counts and seconds are stale | closed | check | Measured by the Phase 39 close run at d0667e2278268d5721d66490372c3da5a63e0a42 on 2026-10-13 and recorded in `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json` (plan 39-12), built by code from the run's three output files. Enforced by `tests/test_demo3_debt_suite_measurement.py::test_the_measurement_record_holds_the_close_run_figures`. The manifest's recorded figures stay the Phase 33 snapshot (D39-12). |

Superseded going forward. The manifest's recorded counts and seconds are no longer the Phase 33
figures: they are the six figures of the Phase 40 measured pass, and the ceiling test above judges
them. The Phase 39 record and its test stay as history.

## Row TD33-02 of 39-DISPOSITION.md

> | TD33-02 | G1: the under-3600 s ceiling test reads recorded seconds only | closed | check | Measured by the Phase 39 close run at d0667e2278268d5721d66490372c3da5a63e0a42 on 2026-10-13 and recorded in `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json` (plan 39-12), built by code from the run's three output files. Enforced by `tests/test_demo3_debt_suite_measurement.py::test_every_measured_shard_is_inside_the_two_hour_limit` and `tests/test_demo3_debt_suite_measurement.py::test_shards_over_the_resharding_threshold_are_reported_not_failed`. The existing test `tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling` is not edited and still judges the Phase 33 recorded figures only (D39-14). All three shards measured at d0667e2278268d5721d66490372c3da5a63e0a42 are over the 3600 s re-sharding threshold (5959.28 s, 5070.82 s, 5269.63 s) and under the 7200 s limit; the record reports this and no test fails on it. Re-sharding stays a developer decision (row TD33-03). |

Superseded going forward. The ceiling test still reads recorded seconds, and those are now the
measured seconds of the six shards; each shard's seconds in the Phase 40 record equals its own
summary line's figure, asserted by
`tests/test_suite_shard_six_measurement.py::test_every_shard_of_the_measured_pass_is_under_the_ceiling`.

## Row TD33-03 of 39-DISPOSITION.md

> | TD33-03 | The re-sharding decision | ruled | citation:C01 | The cited line records the option selected at GATE-02 for CARRIED_RESHARD. Re-sharding is Deferred (Phase 39 CONTEXT, out of scope). |

Superseded going forward. The citation C01 of `39-DISPOSITION.md` names the selection line of
the GATE-02 record's CARRIED_RESHARD section; that line is cited here by path, heading and blob
id, and is not quoted. Re-sharding is no longer deferred: it was instructed by the developer and
ruled RS1 to RS4, and Phase 40 carried it out.

## The CARRIED_RESHARD answer at d667f67bdae58ed821e0758f7c6423d7d730e7a7

> ## CARRIED_RESHARD — The 3600 s re-sharding threshold

> **Question as asked:** CARRIED_RESHARD (D38-14): Does the open item on the 3600 s re-sharding threshold stand as it is? All three suite shards were over the threshold at the Phase 37 close, and re-sharding has been an open developer decision since Phase 34. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_RESHARD quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

At GATE-02 the label selected for this item was "Let stand"; the selection line is in the section
above, in blob `1a62803a69036396552b6aaf19e7f8d9ca25e650`, and is not quoted here. The later instruction recorded in
`.planning/RESHARD-RULINGS-2026-10-13.md` reads:

> **Instruction (verbatim):** "Do the Re-sharding: every shard measured over 60 minutes."

The selections recorded there are, in plain words: RS2 "Six shards (Recommended)", RS3 "Close-run
timings (Recommended)" and RS4 "New milestone, fresh session (Recommended)". Those selection lines
are cited by path and section, and are not quoted. Superseded going forward: the 3600 s threshold
is met by six shards, each measured under 3600 s.

## Notes

- D40-07: `tests/test_suite_shard_partition.py::test_the_manifest_has_the_pinned_shape_and_three_shards`
  keeps its name and checks six shards.
- These documents still describe three shards, and stand as history: `SUITE-DURATIONS-RECORD.md`,
  `SUITE-SHARD-RUN-RECORD.md`, the Phase 33 records, and `PROJECT.md`.
