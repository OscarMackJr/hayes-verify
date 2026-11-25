# Phase 64 -- WOUT-01 review packet (D64-04, D64-06; R64-01..04, R64-06)

Status: prepared by an agent (the plan 64-05 executor), rendered by `$SCRATCH/64-05-render.py` from the committed edits table and probe record; nothing is retyped. This packet rules on nothing and records no answer. No agent rules: it holds the exact questions the orchestrator asks the developer at plan 64-06, with its own AskUserQuestion, pasted unchanged. Any option labelled "(Recommended)" is the agent's recommendation, with its basis stated under the question; it is not a ruling, and selecting it is the developer's act. A question with no "(Recommended)" option carries no recommendation. The checkpoint is never auto-approvable, and `workflow.auto_advance` does not apply. A file left unanswered stays unchanged and the phase pauses (D64-05). Accepted files are written only after their ruling, one commit per ruling batch (D64-07).

Each section starts with its `Attribution flags:` line (D64-06), then its coupling, the value table, the counts, the full diff with its sha256, and the machine-read `- Header:`, `- Question:`, `- Option` and recommendation lines. Labels come only from the closed sets of 64-01 § Common: W = Accept / Keep old / Stop; P01 = Keep old / Stop; N = Rewrite / Keep red / Stop.

## Facts that hold for every section

- Edits table `.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-EDITS.json` (committed at C64-4 `b31009fc0e`): start_commit `11d7e413cdd885ed86df900cbd28d2a0c5b902cb` (E63, the Phase 63 close). Every diff below is the E63 bytes against the E63 bytes with only that section's edits, applied with REGEN's positional `apply_edits`. REGEN and the off-tree probes ran at `4fa1e2df69c9d12e1e1c45edee687e5ae7cc687e` (64-04; `64-WOUT-PROBE.md` § Clone).
- The clean run, package: `docs/demo3/FIXTURE_RUN_PACKAGE.json` at E63 is 33734 B sha256 `94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3`; the regenerated package (W01) is 28818 B sha256 `500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704`.
- The clean run, terminal record: `docs/run_service/TERMINAL_RECORD_GOLDEN.json` is 9862 B sha256 `991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb` at E63; regenerated (W02) 7374 B sha256 `06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd`.
- The clean run's 21 row outcomes (64-WOUT-PROBE.md § N01, quoted): ('EVALUATED', 'HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') x6; ('EVALUATED', 'PASS', None) x10; ('EVALUATED', 'UNSUPPORTED', 'CTRL_033_UNSUPPORTED_BY_DESIGN_RULED') x1; ('EVALUATED', 'UNSUPPORTED', 'EMS_ISSUED_RECORD_ONLY') x1; ('EVALUATED', 'UNSUPPORTED', 'OWNER_ISSUED_RECORD_ONLY') x2; ('EVALUATED', 'UNSUPPORTED', 'SHAPE_UNKNOWN') x1.
- Of the package's top-level keys, only `controls` differs between the E63 golden and the regenerated package (computed by this packet's renderer).
- `1544dc19` (the 2.0.3 citation) appears in neither regenerated output (computed), so no value is attributed to the 2.0.3 citation directly (D64-06). The causes used are `evaluators run` (the 21 controls reaching their evaluators), `digest chain` (the digests that follow) and `R64-01 re-point`.
- `docs/demo3/FIXTURE_RUN_PACKAGE.json` stays byte-unchanged (R64-01): no edit and no whole-file entry of the table touches `docs/demo3/` (checked by the renderer). The run-service package golden is the new path `docs/ems_v2/ems_v2_run_service_package_golden.json` (W01), and the re-point of `PACKAGE_GOLDEN_PATH` (`tests/test_run_service_entry.py:56`) is ruled with W03.
- `EXPECTED_COUNTS*.json` (64-WOUT-PROBE.md § EXPECTED_COUNTS*.json, quoted): Measured unchanged: no carried node reads them. Research's derivation (64-RESEARCH.md § Per-file map): the only run-service readers, `tests/test_run_service_authorization.py:76` and `tests/test_run_service_request.py:85`, are green and read `EXPECTED_COUNTS_POST_CRITERIA.json` as an input, not as an output of the run; REGEN produces no candidate for any `EXPECTED_*` file. 
- Provenance comments stay untouched. These lines at E63 in the edited files say "pre-registered at planning": `tests/test_run_service_command.py:77`, `tests/test_run_service_command.py:731`, `tests/test_run_service_crash_matrix.py:59`, `tests/test_run_service_crash_matrix.py:1020`, `tests/test_run_service_crash_matrix.py:1564`, `tests/test_run_service_crash_matrix.py:1919`, `tests/test_run_service_crash_matrix.py:2729`, `tests/test_run_service_crash_matrix.py:3860`, `tests/test_run_service_entry.py:909`, `tests/test_run_service_entry.py:914`, `tests/test_run_service_entry_sources.py:71`, `tests/test_run_service_replay.py:7`. Where one sits beside an edited constant, the value beside it is now regenerated, not pre-registered. Any wording change would be its own ruling; no section offers one.
- Off-tree probe summary lines (64-WOUT-PROBE.md § Summary lines, quoted): probe A `11 failed, 188 passed, 2 errors in 191.11s (0:03:11)`; probe B `3 failed, 196 passed, 2 errors in 202.07s (0:03:22)`. Probe results are off-tree and rule nothing; the real-tree runs of 64-07 and the full suite decide outcomes.
- Clone artifacts (off-tree reds that are not outcomes): `tests/test_run_service_retained.py::test_verify_returns_the_set_view` (errored in both probes; 64-RESEARCH.md Pitfall 7); `tests/test_run_service_retained_gaps.py::test_a_retained_response_with_a_forged_method_is_refused` (Pitfall 7; not in the probe node set); and `tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run`, which errored in both probes with the no-EMS-sibling `ApplicabilityPreconditionError` (the Pitfall 7 class, though not on Pitfall 7's list). The orchestrator measured it in the real tree at HEAD `168af35e22`, 2026-11-24: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock "tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run"` -> `PASSED`, `1 passed in 37.43s`, PYTEST_EXIT=0 (an orchestrator measure, not a ruling). The probe red is therefore a clone artifact: an off-tree measure, named as such. `tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` is red in both probes by construction (the clone holds edits but no rulings record).
- Attribution (D64-06): the committed table has 0 `unattributed` edits. Each section's first line lists that section's.

## Call plan

Six AskUserQuestion calls by the orchestrator, in this order, each with the questions of one batch copied byte for byte from the `- Header: `, `- Question: ` and `- Option` lines below (64-01 § Common, 64-06).

- Batch 1: W01 (`W01 golden`), W02 (`W02 terminal`), W03 (`W03 entry`), W04 (`W04 replay`)
- Batch 2: W05 (`W05 resume`), W06 (`W06 gaps`), W07 (`W07 crash`), W08 (`W08 seal`)
- Batch 3: W09 (`W09 command`), W10 (`W10 recovery`), W11 (`W11 r-entry`), W12 (`W12 dup`)
- Batch 4: W13 (`W13 ledger`), W14 (`W14 gaps-two`), P01 (`P01 packet`), N01 (`N01 clean`)
- Batch 5: N02 (`N02 platform`), N03 (`N03 repo`), N04 (`N04 first`), N05 (`N05 min99`)
- Batch 6: N06 (`N06 replay`), N07 (`N07 miscite`)

After each batch the answers are recorded verbatim in `64-WOUT-RULINGS.md` and committed alone; a Stop, an unanswered question or a free-text answer that selects no option pauses the phase (D64-05).

## W01 -- docs/ems_v2/ems_v2_run_service_package_golden.json

Attribution flags: none

Coupling: read only through the W03 re-point of PACKAGE_GOLDEN_PATH; W02 and W04 must match it; the W05 and W06 nodes clear only with it (64-RESEARCH.md § Coupling between files; partial acceptance was not measured off-tree, 64-WOUT-PROBE.md § Coupling not measured here).

R64-01: this new path holds the run service's package golden; `docs/demo3/FIXTURE_RUN_PACKAGE.json` stays byte-unchanged, and the re-point of `PACKAGE_GOLDEN_PATH` that makes the tests read this file is ruled with W03.

| site | constant | old | new | cause |
|---|---|---|---|---|
| `docs/ems_v2/ems_v2_run_service_package_golden.json` (whole file) | -- | absent | 28818 B, sha256 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704 | the clean run's output (whole file) |

Counts (edits table): edits 0; whole-file entries 1; nodes it clears 10; nodes it turns red 1 (`tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed`).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_entry.py::test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record`
- `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte`
- `tests/test_run_service_resume.py::test_a_durable_package_is_verified_by_rebuilding_and_sealed`
- `tests/test_run_service_resume.py::test_a_failure_in_each_existing_run_seal_is_never_recoded_raised[verify_sealed]`
- `tests/test_run_service_resume.py::test_no_recovery_path_writes_a_second_package_or_rewrites_a_record`
- `tests/test_run_service_resume.py::test_verify_over_a_different_corpus_refuses_and_leaves_the_run_open`
- `tests/test_run_service_resume.py::test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open`
- `tests/test_run_service_resume.py::test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open`
- `tests/test_run_service_resume.py::test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open`
- `tests/test_run_service_retained_gaps.py::test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open`

The full new file (28818 B, sha256 `500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704`):

````json
{
  "bindings": {
    "criteria_record": {
      "path": "docs/demo3/CRITERIA_RULING_RECORD.json",
      "ruling_commit": "268fca792c965df699d1f0ba7608faec8b421757",
      "sha256": "91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6"
    },
    "design_record": {
      "path": "docs/demo3/PER_CONTROL_DESIGN_RECORD.json",
      "sha256": "275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60"
    },
    "design_ruling_record": {
      "path": "docs/demo3/DESIGN_RULING_RECORD.json",
      "ruling_commit": "01bd6f1720c168d2c11f70d1167d8592062ff710",
      "sha256": "b18c3250c5ed63e061e198d4914c62478d94b2f667302e2227e99bf5f1ca54e9"
    },
    "ems_pin": "62a8955dc28d9458cd1167fad314926e057c31fc",
    "fixture_corpus_sha256": "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31"
  },
  "controls": [
    {
      "cited_records": [
        {
          "content_sha256": "83e11a3672cbd2111bbb9d032707da8aa01c71a50dfb38ee5be1dcaf6c1813fa",
          "evidence_record_id": "EV-0001"
        }
      ],
      "control_id": "EMS-CTRL-009",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-009",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-009",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0001"
          ],
          "outcome": "PASS",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_009",
            "evaluator_id": "hayes.evaluator.ems_ctrl_009"
          },
          "rationale": {
            "condition_codes": [
              "CRITERION_MATCHED"
            ],
            "summary": "Control EMS-CTRL-009 resolved PASS with condition codes [CRITERION_MATCHED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": null
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "34e6101801defde19437d1faf848e27bf69f4b56c424b4280fe56b1b62ea5ce4",
          "evidence_record_id": "EV-0002"
        }
      ],
      "control_id": "EMS-CTRL-010",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-010",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-010",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0002"
          ],
          "outcome": "PASS",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_010",
            "evaluator_id": "hayes.evaluator.ems_ctrl_010"
          },
          "rationale": {
            "condition_codes": [
              "CRITERION_MATCHED"
            ],
            "summary": "Control EMS-CTRL-010 resolved PASS with condition codes [CRITERION_MATCHED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": null
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "c51d394451cc8f909be84bab93b47c33025042e238f144007a94cadb02c8b762",
          "evidence_record_id": "EV-0003"
        },
        {
          "content_sha256": "439532bcefb1201ac9063e0e42b79260abb460afd5d311c0b5f60777edfd20b7",
          "evidence_record_id": "EV-0004"
        }
      ],
      "control_id": "EMS-CTRL-011",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-011",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-011",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0003",
            "EV-0004"
          ],
          "outcome": "HUMAN_REVIEW_REQUIRED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_011",
            "evaluator_id": "hayes.evaluator.ems_ctrl_011"
          },
          "rationale": {
            "condition_codes": [
              "PRESENCE_OBSERVED_HUMAN_REVIEW"
            ],
            "summary": "Control EMS-CTRL-011 resolved HUMAN_REVIEW_REQUIRED with condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
          "control_id": "EMS-CTRL-011",
          "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-011, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
        }
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "fc3cbff7c0303e1643e8f5350200208d92707760cea01a11e40a5e911783d1b8",
          "evidence_record_id": "EV-0005"
        }
      ],
      "control_id": "EMS-CTRL-012",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-012",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-012",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0005"
          ],
          "outcome": "PASS",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_012",
            "evaluator_id": "hayes.evaluator.ems_ctrl_012"
          },
          "rationale": {
            "condition_codes": [
              "CRITERION_MATCHED"
            ],
            "summary": "Control EMS-CTRL-012 resolved PASS with condition codes [CRITERION_MATCHED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": null
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "d5f6986d4b4f2754249fa6f1870d5f762b29ea9eabd6579eee43d8618664bac2",
          "evidence_record_id": "EV-0006"
        }
      ],
      "control_id": "EMS-CTRL-013",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-013",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-013",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0006"
          ],
          "outcome": "PASS",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_013",
            "evaluator_id": "hayes.evaluator.ems_ctrl_013"
          },
          "rationale": {
            "condition_codes": [
              "CRITERION_MATCHED"
            ],
            "summary": "Control EMS-CTRL-013 resolved PASS with condition codes [CRITERION_MATCHED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": null
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "bea7abfbfd456947b6038a17dd12c72c88159ca44fc105600eed56c98145e63f",
          "evidence_record_id": "EV-0007"
        }
      ],
      "control_id": "EMS-CTRL-014",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-014",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-014",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0007"
          ],
          "outcome": "PASS",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_014",
            "evaluator_id": "hayes.evaluator.ems_ctrl_014"
          },
          "rationale": {
            "condition_codes": [
              "CRITERION_MATCHED"
            ],
            "summary": "Control EMS-CTRL-014 resolved PASS with condition codes [CRITERION_MATCHED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": null
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "984a1bc19d80eed696ed5ddb033f14a7fd04fc4d069452505b6f788c56857f27",
          "evidence_record_id": "EV-0008"
        }
      ],
      "control_id": "EMS-CTRL-015",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-015",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-015",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0008"
          ],
          "outcome": "PASS",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_015",
            "evaluator_id": "hayes.evaluator.ems_ctrl_015"
          },
          "rationale": {
            "condition_codes": [
              "CRITERION_MATCHED"
            ],
            "summary": "Control EMS-CTRL-015 resolved PASS with condition codes [CRITERION_MATCHED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": null
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "4577f378efb3ecc5970c97b764562a6b25d64062cb7d62ca82a224dfc7d38948",
          "evidence_record_id": "EV-0009"
        }
      ],
      "control_id": "EMS-CTRL-017",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-017",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-017",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0009"
          ],
          "outcome": "HUMAN_REVIEW_REQUIRED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_017",
            "evaluator_id": "hayes.evaluator.ems_ctrl_017"
          },
          "rationale": {
            "condition_codes": [
              "PRESENCE_OBSERVED_HUMAN_REVIEW"
            ],
            "summary": "Control EMS-CTRL-017 resolved HUMAN_REVIEW_REQUIRED with condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
          "control_id": "EMS-CTRL-017",
          "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-017, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
        }
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "5512d37f191ba3c50ecfb6f8212bc64d67e993e96036a0007fdf7be1371f198e",
          "evidence_record_id": "EV-0010"
        }
      ],
      "control_id": "EMS-CTRL-018",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-018",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-018",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0010"
          ],
          "outcome": "PASS",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_018",
            "evaluator_id": "hayes.evaluator.ems_ctrl_018"
          },
          "rationale": {
            "condition_codes": [
              "CRITERION_MATCHED"
            ],
            "summary": "Control EMS-CTRL-018 resolved PASS with condition codes [CRITERION_MATCHED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": null
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "f5aa00eab6a7eb55000d015b4a9c1c1d694d9d8f157754cd35ad59df670cd221",
          "evidence_record_id": "EV-0011"
        }
      ],
      "control_id": "EMS-CTRL-019",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-019",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-019",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0011"
          ],
          "outcome": "PASS",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_019",
            "evaluator_id": "hayes.evaluator.ems_ctrl_019"
          },
          "rationale": {
            "condition_codes": [
              "CRITERION_MATCHED"
            ],
            "summary": "Control EMS-CTRL-019 resolved PASS with condition codes [CRITERION_MATCHED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": null
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "f85df023d8805564e862bc6fb878f4f293e48fa76deedbcea8bb3f1142d3a3c6",
          "evidence_record_id": "EV-0012"
        }
      ],
      "control_id": "EMS-CTRL-020",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-020",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-020",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0012"
          ],
          "outcome": "HUMAN_REVIEW_REQUIRED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_020",
            "evaluator_id": "hayes.evaluator.ems_ctrl_020"
          },
          "rationale": {
            "condition_codes": [
              "PRESENCE_OBSERVED_HUMAN_REVIEW"
            ],
            "summary": "Control EMS-CTRL-020 resolved HUMAN_REVIEW_REQUIRED with condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
          "control_id": "EMS-CTRL-020",
          "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-020, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
        }
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "b94a7929c5ac10a9bb26077bcb65366fd5393038b3cf743c11099a16ee7ab0f1",
          "evidence_record_id": "EV-0013"
        }
      ],
      "control_id": "EMS-CTRL-021",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-021",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-021",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0013"
          ],
          "outcome": "HUMAN_REVIEW_REQUIRED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_021",
            "evaluator_id": "hayes.evaluator.ems_ctrl_021"
          },
          "rationale": {
            "condition_codes": [
              "PRESENCE_OBSERVED_HUMAN_REVIEW"
            ],
            "summary": "Control EMS-CTRL-021 resolved HUMAN_REVIEW_REQUIRED with condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
          "control_id": "EMS-CTRL-021",
          "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-021, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
        }
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "0881d48a631cc661eab9d91c52ae0bc7edd47678255e0e776e3033e420b9fe23",
          "evidence_record_id": "EV-0014"
        },
        {
          "content_sha256": "f5aa00eab6a7eb55000d015b4a9c1c1d694d9d8f157754cd35ad59df670cd221",
          "evidence_record_id": "EV-0015"
        }
      ],
      "control_id": "EMS-CTRL-022",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-022",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-022",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0014",
            "EV-0015"
          ],
          "outcome": "PASS",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_022",
            "evaluator_id": "hayes.evaluator.ems_ctrl_022"
          },
          "rationale": {
            "condition_codes": [
              "CRITERION_MATCHED"
            ],
            "summary": "Control EMS-CTRL-022 resolved PASS with condition codes [CRITERION_MATCHED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": null
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "9362419e2348a310d360540e111a92ede9e47a7cf575c1cc6352c9faac089092",
          "evidence_record_id": "EV-0016"
        }
      ],
      "control_id": "EMS-CTRL-030",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-030",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-030",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0016"
          ],
          "outcome": "UNSUPPORTED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_030",
            "evaluator_id": "hayes.evaluator.ems_ctrl_030"
          },
          "rationale": {
            "condition_codes": [
              "OWNER_ISSUED_RECORD_ONLY"
            ],
            "summary": "Control EMS-CTRL-030 resolved UNSUPPORTED with condition codes [OWNER_ISSUED_RECORD_ONLY]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "OWNER_ISSUED_RECORD_ONLY",
          "control_id": "EMS-CTRL-030",
          "detail": "OWNER_ISSUED_RECORD_ONLY: UNSUPPORTED for EMS-CTRL-030, condition codes [OWNER_ISSUED_RECORD_ONLY]"
        }
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "be932a4b27a85b2f282ca6b55827b59b16a22267d7161a79b6fbb7f3b4cbe24e",
          "evidence_record_id": "EV-0017"
        }
      ],
      "control_id": "EMS-CTRL-033",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-033",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-033",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0017"
          ],
          "outcome": "UNSUPPORTED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_033",
            "evaluator_id": "hayes.evaluator.ems_ctrl_033"
          },
          "rationale": {
            "condition_codes": [
              "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"
            ],
            "summary": "Control EMS-CTRL-033 resolved UNSUPPORTED with condition codes [CTRL_033_UNSUPPORTED_BY_DESIGN_RULED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED",
          "control_id": "EMS-CTRL-033",
          "detail": "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED: UNSUPPORTED for EMS-CTRL-033, condition codes [CTRL_033_UNSUPPORTED_BY_DESIGN_RULED]"
        }
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "af22b3dcc1f36185b145a4239e4a0f3025f03e23029e0022f4f0ed6d7586edcb",
          "evidence_record_id": "EV-0018"
        },
        {
          "content_sha256": "0b5d790dcf6290742e598cf07f3cc91dc62ca68090bc630ce35605265520224b",
          "evidence_record_id": "EV-0019"
        }
      ],
      "control_id": "EMS-CTRL-039",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-039",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-039",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0018",
            "EV-0019"
          ],
          "outcome": "PASS",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_039",
            "evaluator_id": "hayes.evaluator.ems_ctrl_039"
          },
          "rationale": {
            "condition_codes": [
              "CRITERION_MATCHED"
            ],
            "summary": "Control EMS-CTRL-039 resolved PASS with condition codes [CRITERION_MATCHED]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": null
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "2528a87cc1a932abf6548334b6f198ab4c9df00e1a81d098a9c6389f198263ad",
          "evidence_record_id": "EV-0020"
        }
      ],
      "control_id": "EMS-CTRL-042",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-042",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-042",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0020"
          ],
          "outcome": "HUMAN_REVIEW_REQUIRED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_042",
            "evaluator_id": "hayes.evaluator.ems_ctrl_042"
          },
          "rationale": {
            "condition_codes": [
              "PRESENCE_OBSERVED_HUMAN_REVIEW"
            ],
            "summary": "Control EMS-CTRL-042 resolved HUMAN_REVIEW_REQUIRED with condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
          "control_id": "EMS-CTRL-042",
          "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-042, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
        }
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "d9d208e4278399ea9b24e90f00a1081b27ac5b21a852a3be5c95568e3612845d",
          "evidence_record_id": "EV-0021"
        }
      ],
      "control_id": "EMS-CTRL-052",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-052",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-052",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0021"
          ],
          "outcome": "UNSUPPORTED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_052",
            "evaluator_id": "hayes.evaluator.ems_ctrl_052"
          },
          "rationale": {
            "condition_codes": [
              "OWNER_ISSUED_RECORD_ONLY"
            ],
            "summary": "Control EMS-CTRL-052 resolved UNSUPPORTED with condition codes [OWNER_ISSUED_RECORD_ONLY]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "OWNER_ISSUED_RECORD_ONLY",
          "control_id": "EMS-CTRL-052",
          "detail": "OWNER_ISSUED_RECORD_ONLY: UNSUPPORTED for EMS-CTRL-052, condition codes [OWNER_ISSUED_RECORD_ONLY]"
        }
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "127c697d185c766d8284a94b0fc56c9722f5bacb65f7aac82bef261896e6497e",
          "evidence_record_id": "EV-0022"
        }
      ],
      "control_id": "EMS-CTRL-062",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-062",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-062",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0022"
          ],
          "outcome": "UNSUPPORTED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_062",
            "evaluator_id": "hayes.evaluator.ems_ctrl_062"
          },
          "rationale": {
            "condition_codes": [
              "SHAPE_UNKNOWN"
            ],
            "summary": "Control EMS-CTRL-062 resolved UNSUPPORTED with condition codes [SHAPE_UNKNOWN]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "SHAPE_UNKNOWN",
          "control_id": "EMS-CTRL-062",
          "detail": "SHAPE_UNKNOWN: UNSUPPORTED for EMS-CTRL-062, condition codes [SHAPE_UNKNOWN]"
        }
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "8de46fd011abf4ba35d74a4cbea3a964d24f0b0c6362c75025e13d97b634e462",
          "evidence_record_id": "EV-0023"
        }
      ],
      "control_id": "EMS-CTRL-075",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-075",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-075",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0023"
          ],
          "outcome": "UNSUPPORTED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_075",
            "evaluator_id": "hayes.evaluator.ems_ctrl_075"
          },
          "rationale": {
            "condition_codes": [
              "EMS_ISSUED_RECORD_ONLY"
            ],
            "summary": "Control EMS-CTRL-075 resolved UNSUPPORTED with condition codes [EMS_ISSUED_RECORD_ONLY]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "EMS_ISSUED_RECORD_ONLY",
          "control_id": "EMS-CTRL-075",
          "detail": "EMS_ISSUED_RECORD_ONLY: UNSUPPORTED for EMS-CTRL-075, condition codes [EMS_ISSUED_RECORD_ONLY]"
        }
      }
    },
    {
      "cited_records": [
        {
          "content_sha256": "aad92a83d7112b53dcbf9bdb836accc918da9ea69ee9b3f1514b19544d6717ec",
          "evidence_record_id": "EV-0024"
        }
      ],
      "control_id": "EMS-CTRL-079",
      "evaluator_output": {
        "applicability_source": "EMS_AUTHORITY",
        "control_id": "EMS-CTRL-079",
        "control_result": {
          "applicability_rule_citations": [],
          "authority_gap_reason": null,
          "control_id": "EMS-CTRL-079",
          "control_version": "1.0.0",
          "evidence_citations": [
            "EV-0024"
          ],
          "outcome": "HUMAN_REVIEW_REQUIRED",
          "provenance": {
            "collector_id": "hayes.collector.ems_ctrl_079",
            "evaluator_id": "hayes.evaluator.ems_ctrl_079"
          },
          "rationale": {
            "condition_codes": [
              "PRESENCE_OBSERVED_HUMAN_REVIEW"
            ],
            "summary": "Control EMS-CTRL-079 resolved HUMAN_REVIEW_REQUIRED with condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]."
          }
        },
        "input_problem": null,
        "mismatch_detail": null,
        "unresolved_condition": {
          "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
          "control_id": "EMS-CTRL-079",
          "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-079, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
        }
      }
    }
  ],
  "fixture_statement": "This document was produced by a fixture run over committed fixtures. It is not a live assessment. It carries no aggregate score and no compliance claim.",
  "record_kind": "DEMO3_FIXTURE_RUN_PACKAGE",
  "schema_version": "1"
}
````

- Header: W01 golden
- Question: WOUT-01 W01, new file docs/ems_v2/ems_v2_run_service_package_golden.json (packet section W01; R64-01): the clean run's package, 28818 B sha256 500a8e73, added as a new file; docs/demo3/FIXTURE_RUN_PACKAGE.json stays byte-unchanged. It clears 10 carried nodes and, with W03, turns N07 red (off-tree probe A). Coupling: read only through the W03 re-point of PACKAGE_GOLDEN_PATH; W02 and W04 must match it; the W05 and W06 nodes clear only with it. Attribution flags: none. Accept (add the file), Keep old (not added, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 adds docs/ems_v2/ems_v2_run_service_package_golden.json with exactly the bytes shown in packet section W01 (28818 B, sha256 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704), in this batch's apply commit. docs/demo3/FIXTURE_RUN_PACKAGE.json stays byte-unchanged (R64-01).
- Option 2 label: Keep old
- Option 2 description: The file is not added; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing. Accept is recommended for W01-W04 together, because of their coupling.

## W02 -- docs/run_service/TERMINAL_RECORD_GOLDEN.json

Attribution flags: none

Coupling: must match W01 and W04: test_the_terminal_golden_is_independently_consistent, green at HEAD, turns red if W02 is accepted without W01, W03 and W04 (64-RESEARCH.md § Coupling between files; partial acceptance was not measured off-tree, 64-WOUT-PROBE.md § Coupling not measured here).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `docs/run_service/TERMINAL_RECORD_GOLDEN.json` (whole file) | -- | 9862 B, sha256 991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb | 7374 B, sha256 06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd | the clean run's output (whole file) |

Counts (edits table): edits 0; whole-file entries 1; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte`

Full unified diff of the change (E63 bytes vs E63 bytes with only W02's edits):

````diff
--- a/docs/run_service/TERMINAL_RECORD_GOLDEN.json
+++ b/docs/run_service/TERMINAL_RECORD_GOLDEN.json
@@ -4,145 +4,109 @@
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-009",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
-        "control_id": "EMS-CTRL-009",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-009, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
-      }
+      "outcome": "PASS",
+      "reason_code": null,
+      "unresolved_condition": null
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-010",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
-        "control_id": "EMS-CTRL-010",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-010, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
-      }
+      "outcome": "PASS",
+      "reason_code": null,
+      "unresolved_condition": null
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-011",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+      "outcome": "HUMAN_REVIEW_REQUIRED",
+      "reason_code": null,
+      "unresolved_condition": {
+        "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
         "control_id": "EMS-CTRL-011",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-011, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-011, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
       }
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-012",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
-        "control_id": "EMS-CTRL-012",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-012, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
-      }
+      "outcome": "PASS",
+      "reason_code": null,
+      "unresolved_condition": null
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-013",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
-        "control_id": "EMS-CTRL-013",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-013, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
-      }
+      "outcome": "PASS",
+      "reason_code": null,
+      "unresolved_condition": null
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-014",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
-        "control_id": "EMS-CTRL-014",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-014, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
-      }
+      "outcome": "PASS",
+      "reason_code": null,
+      "unresolved_condition": null
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-015",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
-        "control_id": "EMS-CTRL-015",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-015, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
-      }
+      "outcome": "PASS",
+      "reason_code": null,
+      "unresolved_condition": null
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-017",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+      "outcome": "HUMAN_REVIEW_REQUIRED",
+      "reason_code": null,
+      "unresolved_condition": {
+        "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
         "control_id": "EMS-CTRL-017",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-017, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-017, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
       }
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-018",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
-        "control_id": "EMS-CTRL-018",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-018, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
-      }
+      "outcome": "PASS",
+      "reason_code": null,
+      "unresolved_condition": null
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-019",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
-        "control_id": "EMS-CTRL-019",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-019, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
-      }
+      "outcome": "PASS",
+      "reason_code": null,
+      "unresolved_condition": null
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-020",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+      "outcome": "HUMAN_REVIEW_REQUIRED",
+      "reason_code": null,
+      "unresolved_condition": {
+        "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
         "control_id": "EMS-CTRL-020",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-020, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-020, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
       }
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-021",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+      "outcome": "HUMAN_REVIEW_REQUIRED",
+      "reason_code": null,
+      "unresolved_condition": {
+        "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
         "control_id": "EMS-CTRL-021",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-021, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-021, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
       }
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-022",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
-        "control_id": "EMS-CTRL-022",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-022, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
-      }
+      "outcome": "PASS",
+      "reason_code": null,
+      "unresolved_condition": null
     },
     {
       "accounting_state": "EVALUATED",
@@ -150,9 +114,9 @@
       "outcome": "UNSUPPORTED",
       "reason_code": null,
       "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+        "condition_code": "OWNER_ISSUED_RECORD_ONLY",
         "control_id": "EMS-CTRL-030",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-030, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "OWNER_ISSUED_RECORD_ONLY: UNSUPPORTED for EMS-CTRL-030, condition codes [OWNER_ISSUED_RECORD_ONLY]"
       }
     },
     {
@@ -161,31 +125,27 @@
       "outcome": "UNSUPPORTED",
       "reason_code": null,
       "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+        "condition_code": "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED",
         "control_id": "EMS-CTRL-033",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-033, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED: UNSUPPORTED for EMS-CTRL-033, condition codes [CTRL_033_UNSUPPORTED_BY_DESIGN_RULED]"
       }
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-039",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
-        "control_id": "EMS-CTRL-039",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-039, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
-      }
+      "outcome": "PASS",
+      "reason_code": null,
+      "unresolved_condition": null
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-042",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+      "outcome": "HUMAN_REVIEW_REQUIRED",
+      "reason_code": null,
+      "unresolved_condition": {
+        "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
         "control_id": "EMS-CTRL-042",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-042, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-042, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
       }
     },
     {
@@ -194,9 +154,9 @@
       "outcome": "UNSUPPORTED",
       "reason_code": null,
       "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+        "condition_code": "OWNER_ISSUED_RECORD_ONLY",
         "control_id": "EMS-CTRL-052",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-052, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "OWNER_ISSUED_RECORD_ONLY: UNSUPPORTED for EMS-CTRL-052, condition codes [OWNER_ISSUED_RECORD_ONLY]"
       }
     },
     {
@@ -205,9 +165,9 @@
       "outcome": "UNSUPPORTED",
       "reason_code": null,
       "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+        "condition_code": "SHAPE_UNKNOWN",
         "control_id": "EMS-CTRL-062",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-062, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "SHAPE_UNKNOWN: UNSUPPORTED for EMS-CTRL-062, condition codes [SHAPE_UNKNOWN]"
       }
     },
     {
@@ -216,20 +176,20 @@
       "outcome": "UNSUPPORTED",
       "reason_code": null,
       "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+        "condition_code": "EMS_ISSUED_RECORD_ONLY",
         "control_id": "EMS-CTRL-075",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-075, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "EMS_ISSUED_RECORD_ONLY: UNSUPPORTED for EMS-CTRL-075, condition codes [EMS_ISSUED_RECORD_ONLY]"
       }
     },
     {
       "accounting_state": "EVALUATED",
       "control_id": "EMS-CTRL-079",
-      "outcome": "UNSUPPORTED",
-      "reason_code": null,
-      "unresolved_condition": {
-        "condition_code": "EVALUATOR_NOT_INVOKED",
+      "outcome": "HUMAN_REVIEW_REQUIRED",
+      "reason_code": null,
+      "unresolved_condition": {
+        "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
         "control_id": "EMS-CTRL-079",
-        "detail": "EVALUATOR_NOT_INVOKED: UNSUPPORTED for EMS-CTRL-079, condition codes [EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]"
+        "detail": "PRESENCE_OBSERVED_HUMAN_REVIEW: HUMAN_REVIEW_REQUIRED for EMS-CTRL-079, condition codes [PRESENCE_OBSERVED_HUMAN_REVIEW]"
       }
     }
   ],
@@ -238,7 +198,7 @@
     "This run's authorization is recorded as consumed only by this run's CONSUMED event; no consumed-authorization ledger exists before Phase 44, so a different request naming the same authorization is not refused as already consumed."
   ],
   "manifest_sha256": "33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57",
-  "package_sha256": "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
+  "package_sha256": "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
   "reason_code": null,
   "record_kind": "RUN_SERVICE_TERMINAL_RECORD",
   "request_digest": "fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09",
````

Diff sha256: 6780287eee4d209359803b94c8480c64407d4b84b83258ffb9bbf334942468ee

- Header: W02 terminal
- Question: WOUT-01 W02, docs/run_service/TERMINAL_RECORD_GOLDEN.json (packet section W02): the whole file, 9862 B 991ca255 -> 7374 B 06fbadbd, the clean run's terminal record. It clears 1 carried node. Coupling: must match W01 and W04: test_the_terminal_golden_is_independently_consistent, green at HEAD, turns red if W02 is accepted without W01, W03 and W04. Attribution flags: none. Accept the regenerated file, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes the whole file shown in packet section W02 (7374 B, sha256 06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd), in this batch's apply commit.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing. Accept is recommended for W01-W04 together, because of their coupling.

## W03 -- tests/test_run_service_entry.py

Attribution flags: none

Coupling: its re-point makes the tests read W01; its terminal constants must match W02 (64-RESEARCH.md § Coupling between files; partial acceptance was not measured off-tree, 64-WOUT-PROBE.md § Coupling not measured here).

R64-01: the re-point of `PACKAGE_GOLDEN_PATH` (`:56`) to the W01 golden is ruled with this file; `docs/demo3/FIXTURE_RUN_PACKAGE.json` stays byte-unchanged.

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_entry.py:56` | `PACKAGE_GOLDEN_PATH` | `PACKAGE_GOLDEN_PATH = REPO_ROOT / "docs" / "demo3" / "FIXTURE_RUN_PACKAGE.json"` | `PACKAGE_GOLDEN_PATH = REPO_ROOT / "docs" / "ems_v2" / "ems_v2_run_service_package_golden.json"` | R64-01 re-point |
| `tests/test_run_service_entry.py:66` | `TERMINAL_SHA256` | `TERMINAL_SHA256: Final[str] = "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"` | `TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"` | digest chain |
| `tests/test_run_service_entry.py:67` | `TERMINAL_LENGTH` | `TERMINAL_LENGTH: Final[int] = 9862` | `TERMINAL_LENGTH: Final[int] = 7374` | evaluators run |
| `tests/test_run_service_entry.py:912` | `A2_PACKAGE_SHA256` | `A2_PACKAGE_SHA256: Final[str] = "17f6aa3bfce6bc6dd5fb420acb3af33d8c27a3ebe37fad6436058372394b2829"` | `A2_PACKAGE_SHA256: Final[str] = "6318554de26887c10ba8b97338d5acbb9eade6776507658c13d371d52526491e"` | digest chain |
| `tests/test_run_service_entry.py:917` | `DISARMED_PACKAGE_SHA256` | `    "09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5"` | `    "afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"` | digest chain |

Counts (edits table): edits 5; whole-file entries 0; nodes it clears 6; nodes it turns red 1 (`tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed`).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_entry.py::test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record`
- `tests/test_run_service_entry.py::test_a_second_seal_is_refused`
- `tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing`
- `tests/test_run_service_entry.py::test_the_document_bindings_check_is_load_bearing`
- `tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing`
- `tests/test_run_service_entry.py::test_the_run_bound_file_check_has_one_load_bearing_leg`

Full unified diff of the change (E63 bytes vs E63 bytes with only W03's edits):

````diff
--- a/tests/test_run_service_entry.py
+++ b/tests/test_run_service_entry.py
@@ -53,7 +53,7 @@
 
 REPO_ROOT = Path(__file__).resolve().parent.parent
 PINNED_PATH = REPO_ROOT / "docs" / "run_service" / "PINNED_APPLICABILITY_RECORDS.json"
-PACKAGE_GOLDEN_PATH = REPO_ROOT / "docs" / "demo3" / "FIXTURE_RUN_PACKAGE.json"
+PACKAGE_GOLDEN_PATH = REPO_ROOT / "docs" / "ems_v2" / "ems_v2_run_service_package_golden.json"
 PINNED_RECORDS: Final[dict] = json.loads(PINNED_PATH.read_bytes().decode("utf-8"))
 HAYES_COMMIT: Final[str] = hashlib.sha1(b"phase 43 stand-in hayes commit").hexdigest()
 BOUND_FILES: Final[tuple[str, ...]] = (
@@ -63,8 +63,8 @@
     "FIXTURE_RUN_PACKAGE.schema.json",
     "FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json",
 )
-TERMINAL_SHA256: Final[str] = "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
-TERMINAL_LENGTH: Final[int] = 9862
+TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+TERMINAL_LENGTH: Final[int] = 7374
 SEALED_EVENT_NAMES: Final[list[str]] = [
     "0001-RECEIVED.json",
     "0002-VALIDATED.json",
@@ -909,12 +909,12 @@
 # Pre-registered at planning (43-13-PLAN.md): the package the review's probe A2 (one
 # criterion removed before demo3 reads the criteria ruling, restored after) seals when the
 # R43-25 bindings check is disarmed.
-A2_PACKAGE_SHA256: Final[str] = "17f6aa3bfce6bc6dd5fb420acb3af33d8c27a3ebe37fad6436058372394b2829"
+A2_PACKAGE_SHA256: Final[str] = "6318554de26887c10ba8b97338d5acbb9eade6776507658c13d371d52526491e"
 
 # Pre-registered at planning (43-09-PLAN.md): the package a criteria ruling with one appended
 # newline seals when the pin check is disarmed (the CR43-02 defect).
 DISARMED_PACKAGE_SHA256: Final[str] = (
-    "09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5"
+    "afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"
 )
 
 
````

Diff sha256: a28ac1c568fb412d7d95784d64164486b3937aa12f93d40fcea27b555c59fdb9

- Header: W03 entry
- Question: WOUT-01 W03, tests/test_run_service_entry.py (packet section W03): 5 edits (digest chain 3, R64-01 re-point 1, evaluators run 1): 4 constants and the R64-01 re-point of PACKAGE_GOLDEN_PATH (:56) to the W01 golden, ruled here with this file, regenerated from the run-service code path. It clears 6 carried nodes and, with W01, turns N07 red (off-tree probe A). Coupling: its re-point makes the tests read W01; its terminal constants must match W02. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 5 edited lines of packet section W03 (diff sha256 a28ac1c568fb412d7d95784d64164486b3937aa12f93d40fcea27b555c59fdb9), from the committed edits table, in this batch's apply commit. No other byte of the file changes. This includes the R64-01 re-point of PACKAGE_GOLDEN_PATH (:56) to docs/ems_v2/ems_v2_run_service_package_golden.json.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing. Accept is recommended for W01-W04 together, because of their coupling.

## W04 -- tests/test_run_service_replay.py

Attribution flags: none

Coupling: its constants must match W01 and W02 (the same replay test as W02) (64-RESEARCH.md § Coupling between files; partial acceptance was not measured off-tree, 64-WOUT-PROBE.md § Coupling not measured here).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_replay.py:61` | `TERMINAL_LENGTH` | `TERMINAL_LENGTH: Final[int] = 9862` | `TERMINAL_LENGTH: Final[int] = 7374` | evaluators run |
| `tests/test_run_service_replay.py:62` | `TERMINAL_SHA256` | `TERMINAL_SHA256: Final[str] = "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"` | `TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"` | digest chain |
| `tests/test_run_service_replay.py:64` | `PACKAGE_SHA256` | `PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"` | `PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"` | digest chain |
| `tests/test_run_service_replay.py:523` | `test_the_sealed_replay_bound_file_check_is_load_bearing` | `        "09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5"` | `        "afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"` | digest chain |

Counts (edits table): edits 4; whole-file entries 0; nodes it clears 2; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte`
- `tests/test_run_service_replay.py::test_the_sealed_replay_bound_file_check_is_load_bearing`

Full unified diff of the change (E63 bytes vs E63 bytes with only W04's edits):

````diff
--- a/tests/test_run_service_replay.py
+++ b/tests/test_run_service_replay.py
@@ -58,10 +58,10 @@
     REPO_ROOT / "docs" / "run_service" / "TERMINAL_RECORD_GOLDEN.json"
 )
 SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "run_service_terminal_record.schema.json"
-TERMINAL_LENGTH: Final[int] = 9862
-TERMINAL_SHA256: Final[str] = "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
+TERMINAL_LENGTH: Final[int] = 7374
+TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
 MANIFEST_SHA256: Final[str] = "33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57"
-PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
+PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
 RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
 CODE_NAMES: Final[tuple[str, ...]] = (
     "REPLAY_RECORDS_UNREADABLE",
@@ -520,7 +520,7 @@
     monkeypatch.undo()
     assert envelope["terminal_state"] == "SEALED", envelope
     assert envelope["package_sha256"] == (
-        "09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5"
+        "afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"
     )
     changed_tree = _replay(store_root, repository_root, envelope["run_id"])
     criteria.write_bytes(pinned)
````

Diff sha256: cde6f3500eb2c2b3142adfd859b75002459fa1f1ecae9c1f62f597e5283009fa

- Header: W04 replay
- Question: WOUT-01 W04, tests/test_run_service_replay.py (packet section W04): 4 constant edits (digest chain 3, evaluators run 1), regenerated from the run-service code path. It clears 2 carried nodes. Coupling: its constants must match W01 and W02 (the same replay test as W02). Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 4 edited lines of packet section W04 (diff sha256 cde6f3500eb2c2b3142adfd859b75002459fa1f1ecae9c1f62f597e5283009fa), from the committed edits table, in this batch's apply commit. No other byte of the file changes.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing. Accept is recommended for W01-W04 together, because of their coupling.

## W05 -- tests/test_run_service_resume.py

Attribution flags: none

Coupling: its 7 nodes clear only with W01 and the W03 re-point (64-RESEARCH.md § Coupling between files; partial acceptance was not measured off-tree, 64-WOUT-PROBE.md § Coupling not measured here).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_resume.py:82` | `TERMINAL_SHA256` | `TERMINAL_SHA256: Final[str] = "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"` | `TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"` | digest chain |
| `tests/test_run_service_resume.py:83` | `PACKAGE_SHA256` | `PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"` | `PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"` | digest chain |

Counts (edits table): edits 2; whole-file entries 0; nodes it clears 7; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_resume.py::test_a_durable_package_is_verified_by_rebuilding_and_sealed`
- `tests/test_run_service_resume.py::test_a_failure_in_each_existing_run_seal_is_never_recoded_raised[verify_sealed]`
- `tests/test_run_service_resume.py::test_no_recovery_path_writes_a_second_package_or_rewrites_a_record`
- `tests/test_run_service_resume.py::test_verify_over_a_different_corpus_refuses_and_leaves_the_run_open`
- `tests/test_run_service_resume.py::test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open`
- `tests/test_run_service_resume.py::test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open`
- `tests/test_run_service_resume.py::test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open`

Full unified diff of the change (E63 bytes vs E63 bytes with only W05's edits):

````diff
--- a/tests/test_run_service_resume.py
+++ b/tests/test_run_service_resume.py
@@ -79,8 +79,8 @@
 RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
 OTHER_RUN_ID: Final[str] = "SVC-" + "0" * 64
 AUTHORIZATION_ID: Final[str] = VALID_REQUEST["run_authorization_id"]
-TERMINAL_SHA256: Final[str] = "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
-PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
+TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
 OTHER_PACKAGE_BYTES: Final[bytes] = chain.record_bytes({"planted": "other canonical bytes"})
 THROUGH: Final[dict[str, tuple[str, ...]]] = {
     "AUTHORIZED": ("RECEIVED", "VALIDATED", "AUTHORIZED"),
````

Diff sha256: 5819f6547d808416f14550e1f24930eca43ae71b75627f2ab990730242e3dad9

- Header: W05 resume
- Question: WOUT-01 W05, tests/test_run_service_resume.py (packet section W05): 2 constant edits (digest chain 2), regenerated from the run-service code path. It clears 7 carried nodes. Coupling: its 7 nodes clear only with W01 and the W03 re-point. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 2 edited lines of packet section W05 (diff sha256 5819f6547d808416f14550e1f24930eca43ae71b75627f2ab990730242e3dad9), from the committed edits table, in this batch's apply commit. No other byte of the file changes.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing.

## W06 -- tests/test_run_service_retained_gaps.py

Attribution flags: none

Coupling: its fixture-only-run node clears only with W01 and the W03 re-point (64-RESEARCH.md § Coupling between files; partial acceptance was not measured off-tree, 64-WOUT-PROBE.md § Coupling not measured here).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_retained_gaps.py:80` | `RETAINED_PACKAGE_SHA256` | `    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"` | `    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"` | digest chain |

Counts (edits table): edits 1; whole-file entries 0; nodes it clears 5; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_retained_gaps.py::test_the_rebuild_target_backstop_is_load_bearing`
- `tests/test_run_service_retained_gaps.py::test_the_rebuild_target_recheck_is_load_bearing`
- `tests/test_run_service_retained_gaps.py::test_the_retained_alias_refusal_is_load_bearing`
- `tests/test_run_service_retained_gaps.py::test_the_stage_two_target_recheck_is_load_bearing`
- `tests/test_run_service_retained_gaps.py::test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open`

Full unified diff of the change (E63 bytes vs E63 bytes with only W06's edits):

````diff
--- a/tests/test_run_service_retained_gaps.py
+++ b/tests/test_run_service_retained_gaps.py
@@ -77,7 +77,7 @@
 
 SET_SHA256: Final[str] = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"
 RETAINED_PACKAGE_SHA256: Final[str] = (
-    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"
+    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"
 )
 REFUSED_BEFORE_A_RUN: Final[str] = "SVC_FIXTURE_MANIFEST_UNREADABLE"
 ASSEMBLY_REFUSED: Final[str] = "SVC_FIXTURE_ASSEMBLY_REFUSED"
````

Diff sha256: a840abe7d6fce3f9d73ecfa6ac96342bed56298a9f8bfb3c70403b9c6bdf2ad1

- Header: W06 gaps
- Question: WOUT-01 W06, tests/test_run_service_retained_gaps.py (packet section W06): 1 constant edit (digest chain 1), regenerated from the run-service code path. It clears 5 carried nodes. Coupling: its fixture-only-run node clears only with W01 and the W03 re-point. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 1 edited line of packet section W06 (diff sha256 a840abe7d6fce3f9d73ecfa6ac96342bed56298a9f8bfb3c70403b9c6bdf2ad1), from the committed edits table, in this batch's apply commit. No other byte of the file changes.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing.

## W07 -- tests/test_run_service_crash_matrix.py

Attribution flags: none

Coupling: none across files named by research; its layer-2 values follow its layer-1 values, so the file is ruled whole (64-RESEARCH.md § Coupling between files).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_crash_matrix.py:456` | `TERMINAL_SHA256` | `TERMINAL_SHA256: Final[str] = "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"` | `TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"` | digest chain |
| `tests/test_run_service_crash_matrix.py:1567` | `VERIFY_TERMINAL_SHA256` | `    "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe"` | `    "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6"` | digest chain |
| `tests/test_run_service_crash_matrix.py:1571` | `VERIFY_RESEALED_SHA256` | `    "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516"` | `    "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173"` | digest chain |
| `tests/test_run_service_crash_matrix.py:1574` | `VERIFY_PACKAGE_SHA256` | `    "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"` | `    "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"` | digest chain |
| `tests/test_run_service_crash_matrix.py:1967` | `SEAL_ENVELOPES` | `        "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb",` | `        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd",` | digest chain |
| `tests/test_run_service_crash_matrix.py:1968` | `SEAL_ENVELOPES` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",` | digest chain |
| `tests/test_run_service_crash_matrix.py:3891` | `EXTRA_SEAL_ENVELOPES` | `        "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe",` | `        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",` | digest chain |
| `tests/test_run_service_crash_matrix.py:3892` | `EXTRA_SEAL_ENVELOPES` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",` | digest chain |
| `tests/test_run_service_crash_matrix.py:3959` | `EXTRA_SEAL_NEXT` | `        "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516",` | `        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",` | digest chain |
| `tests/test_run_service_crash_matrix.py:3960` | `EXTRA_SEAL_NEXT` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",` | digest chain |
| `tests/test_run_service_crash_matrix.py:3986` | `EXTRA_SEAL_NEXT` | `        "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516",` | `        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",` | digest chain |
| `tests/test_run_service_crash_matrix.py:3987` | `EXTRA_SEAL_NEXT` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",` | digest chain |
| `tests/test_run_service_crash_matrix.py:4040` | `EXTRA_SEAL_NEXT` | `        "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516",` | `        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",` | digest chain |
| `tests/test_run_service_crash_matrix.py:4041` | `EXTRA_SEAL_NEXT` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",` | digest chain |
| `tests/test_run_service_crash_matrix.py:4046` | `EXTRA_SEAL_NEXT` | `        "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516",` | `        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",` | digest chain |
| `tests/test_run_service_crash_matrix.py:4047` | `EXTRA_SEAL_NEXT` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",` | digest chain |
| `tests/test_run_service_crash_matrix.py:4052` | `EXTRA_SEAL_NEXT` | `        "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe",` | `        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",` | digest chain |
| `tests/test_run_service_crash_matrix.py:4053` | `EXTRA_SEAL_NEXT` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",` | digest chain |
| `tests/test_run_service_crash_matrix.py:4058` | `EXTRA_SEAL_NEXT` | `        "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe",` | `        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",` | digest chain |
| `tests/test_run_service_crash_matrix.py:4059` | `EXTRA_SEAL_NEXT` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",` | digest chain |
| `tests/test_run_service_crash_matrix.py:4064` | `EXTRA_SEAL_NEXT` | `        "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe",` | `        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",` | digest chain |
| `tests/test_run_service_crash_matrix.py:4065` | `EXTRA_SEAL_NEXT` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",` | digest chain |

Counts (edits table): edits 22; whole-file entries 0; nodes it clears 53; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[20-terminal.json-after]`
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[21-0007-SEALED.json-before]`
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[22-0007-SEALED.json-after]`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_changed]`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_refused]`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[bound_changed]`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[finish]`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[input]`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[package_refused]`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[race]`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[raised]`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[resume_auth]`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[spent]`
- `tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[resume]`
- `tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[100-resume-0007-SEALED.json-after]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[83-verify_failed-terminal.json-before]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[87-resume-RSA-PHASE41-TEST-01.json-before]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[96-resume-package.json-after]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[97-resume-terminal.json-before]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[98-resume-terminal.json-after]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[99-resume-0007-SEALED.json-before]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[100-resume-0007-SEALED.json-after]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[83-verify_failed-terminal.json-before]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[96-resume-package.json-after]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[97-resume-terminal.json-before]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[98-resume-terminal.json-after]`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[99-resume-0007-SEALED.json-before]`
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[61-finish-0007-SEALED.json-before]`
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[62-finish-0007-SEALED.json-after]`
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_blocked]`
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_failed]`
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume]`
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[verify_failed]`
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_changed]`
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_refused]`
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[bound_changed]`
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[package_refused]`
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[raised]`
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish]`
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[input]`
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[race]`
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume_auth]`
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[spent]`
- `tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish`
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[41-verify-terminal.json-before]`
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[42-verify-terminal.json-after]`
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[43-verify-0007-SEALED.json-before]`
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[44-verify-0007-SEALED.json-after]`

Full unified diff of the change (E63 bytes vs E63 bytes with only W07's edits):

````diff
--- a/tests/test_run_service_crash_matrix.py
+++ b/tests/test_run_service_crash_matrix.py
@@ -453,7 +453,7 @@
 
 NEXT_NOW: Final[str] = "2026-10-17T12:00:07Z"
 AUTHORIZATION_ID: Final[str] = "RSA-PHASE41-TEST-01"
-TERMINAL_SHA256: Final[str] = "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
+TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
 REFUSED_REQUEST: Final[int] = 42
 # Row 10 is the first crash after the ledger record is durable (the after side of publish 5,
 # `RSA-PHASE41-TEST-01.json`); rows 10-22 must not acquire in the next invocation.
@@ -1564,14 +1564,14 @@
 # Pre-registered at planning (44-14-PLAN.md): the VERIFY seal's publishes, in order.
 EXPECTED_VERIFY_BOUNDARIES: Final[list[str]] = ["terminal.json", "0007-SEALED.json"]
 VERIFY_TERMINAL_SHA256: Final[str] = (
-    "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe"
+    "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6"
 )
 # Row 41's third invocation seals afresh at `THIRD_NOW`.
 VERIFY_RESEALED_SHA256: Final[str] = (
-    "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516"
+    "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173"
 )
 VERIFY_PACKAGE_SHA256: Final[str] = (
-    "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
+    "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
 )
 # Row: the third invocation's publishes, in order.
 VERIFY_THIRD_PUBLISHES: Final[dict[int, list[str]]] = {
@@ -1964,8 +1964,8 @@
         None,
         0,
         None,
-        "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb",
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
+        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd",
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
     ),
 }
 # path: the next invocation's terminal record sha256 on the `terminal.json` before row, which
@@ -3888,8 +3888,8 @@
         None,
         0,
         None,
-        "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe",
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
+        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
     ),
     "finish_blocked": (
         "BLOCKED",
@@ -3956,8 +3956,8 @@
 EXTRA_SEAL_NEXT: Final[dict[int, tuple]] = {
     83: (
         ["terminal.json", "0007-SEALED.json"],
-        "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516",
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
+        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
     ),
     84: (
@@ -3983,8 +3983,8 @@
             "terminal.json",
             "0007-SEALED.json",
         ],
-        "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516",
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
+        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
     ),
     88: (
@@ -4037,32 +4037,32 @@
     ),
     96: (
         ["terminal.json", "0007-SEALED.json"],
-        "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516",
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
+        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
     ),
     97: (
         ["terminal.json", "0007-SEALED.json"],
-        "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516",
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
+        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
     ),
     98: (
         ["0007-SEALED.json"],
-        "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe",
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
+        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
     ),
     99: (
         ["0007-SEALED.json"],
-        "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe",
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
+        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
     ),
     100: (
         [],
-        "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe",
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
+        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
     ),
     101: (
````

Diff sha256: 46919d78ce9a718646ae6809f493e16bfb2e0468ff3b9e9cbe6015c5ca684087

- Header: W07 crash
- Question: WOUT-01 W07, tests/test_run_service_crash_matrix.py (packet section W07): 22 constant edits (digest chain 22), regenerated from the run-service code path. It clears 53 carried nodes. Coupling: none across files named by research; its layer-2 values follow its layer-1 values, so the file is ruled whole. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 22 edited lines of packet section W07 (diff sha256 46919d78ce9a718646ae6809f493e16bfb2e0468ff3b9e9cbe6015c5ca684087), from the committed edits table, in this batch's apply commit. No other byte of the file changes.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing.

## W08 -- tests/test_run_service_retained_seal.py

Attribution flags: none

Coupling: none named by research (64-RESEARCH.md § Coupling between files).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_retained_seal.py:54` | `RETAINED_PACKAGE_SHA256` | `    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"` | `    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"` | digest chain |
| `tests/test_run_service_retained_seal.py:56` | `BASE_PACKAGE_SHA256` | `BASE_PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"` | `BASE_PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"` | digest chain |
| `tests/test_run_service_retained_seal.py:58` | `FIXTURE_ONLY_TERMINAL_SHA256` | `    "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"` | `    "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"` | digest chain |

Counts (edits table): edits 3; whole-file entries 0; nodes it clears 8; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_retained_seal.py::test_a_fixture_only_binding_refusal_replays_as_stop_differs`
- `tests/test_run_service_retained_seal.py::test_a_fixture_only_seal_is_unchanged`
- `tests/test_run_service_retained_seal.py::test_a_package_whose_retained_binding_differs_is_failed`
- `tests/test_run_service_retained_seal.py::test_a_retained_binding_refusal_leaves_no_package_beside_its_record`
- `tests/test_run_service_retained_seal.py::test_an_inner_document_without_the_outer_record_is_refused`
- `tests/test_run_service_retained_seal.py::test_the_next_invocation_after_an_outer_record_refusal_is_a_failed_duplicate`
- `tests/test_run_service_retained_seal.py::test_the_outer_record_check_is_load_bearing`
- `tests/test_run_service_retained_seal.py::test_the_pre_publish_binding_check_is_load_bearing`

Full unified diff of the change (E63 bytes vs E63 bytes with only W08's edits):

````diff
--- a/tests/test_run_service_retained_seal.py
+++ b/tests/test_run_service_retained_seal.py
@@ -51,11 +51,11 @@
 from hayes_verify import run_service_chain as chain
 
 RETAINED_PACKAGE_SHA256: Final[str] = (
-    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"
+    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"
 )
-BASE_PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
+BASE_PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
 FIXTURE_ONLY_TERMINAL_SHA256: Final[str] = (
-    "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
+    "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
 )
 ASSEMBLY_REFUSED: Final[str] = "SVC_FIXTURE_ASSEMBLY_REFUSED"
 OUTER_ABSENT: Final[str] = "RETAINED_OUTER_RECORD_ABSENT"
````

Diff sha256: 2db081fccf49c90261decf63f2b88e625a9459f9f57091f2c975b9476289a8fc

- Header: W08 seal
- Question: WOUT-01 W08, tests/test_run_service_retained_seal.py (packet section W08): 3 constant edits (digest chain 3), regenerated from the run-service code path. It clears 8 carried nodes. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 3 edited lines of packet section W08 (diff sha256 2db081fccf49c90261decf63f2b88e625a9459f9f57091f2c975b9476289a8fc), from the committed edits table, in this batch's apply commit. No other byte of the file changes.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing.

## W09 -- tests/test_run_service_command.py

Attribution flags: none

Coupling: none named by research (64-RESEARCH.md § Coupling between files).

R64-04: Accept admits exactly these 5 constant lines, in one apply commit; any other change to the file stays a stop. CHECK64 D10 admits these lines only under a recorded WOUT-01 Accept for this file.

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_command.py:527` | `test_every_command_outcome_prints_one_json_envelope` | `                "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"` | `                "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"` | digest chain |
| `tests/test_run_service_command.py:530` | `test_every_command_outcome_prints_one_json_envelope` | `                "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"` | `                "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"` | digest chain |
| `tests/test_run_service_command.py:761` | `DISARMED_PACKAGE_SHA256` | `    "09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5"` | `    "afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"` | digest chain |
| `tests/test_run_service_command.py:1226` | `test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing` | `        "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"` | `        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"` | digest chain |
| `tests/test_run_service_command.py:1229` | `test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"` | digest chain |

Counts (edits table): edits 5; whole-file entries 0; nodes it clears 3; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_command.py::test_every_bound_file_check_has_exactly_one_leg`
- `tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope`
- `tests/test_run_service_command.py::test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing`

Full unified diff of the change (E63 bytes vs E63 bytes with only W09's edits):

````diff
--- a/tests/test_run_service_command.py
+++ b/tests/test_run_service_command.py
@@ -524,10 +524,10 @@
                 assert str(tmp_path) not in value, (case_name, value)
         if case_name == "sealed":
             assert envelope["terminal_record_sha256"] == (
-                "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
+                "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
             )
             assert envelope["package_sha256"] == (
-                "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
+                "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
             )
         if case_name == "journaled":
             assert envelope["journal_entry"] == "000001-SVC_REQUEST_NOT_AN_OBJECT.json"
@@ -758,7 +758,7 @@
 )
 # The package a criteria ruling with one appended newline seals when the check is disarmed.
 DISARMED_PACKAGE_SHA256: Final[str] = (
-    "09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5"
+    "afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"
 )
 
 
@@ -1223,10 +1223,10 @@
     disarmed = _envelope_of(out)
     assert (status, err, disarmed["terminal_state"]) == (0, "", "SEALED"), disarmed
     assert disarmed["terminal_record_sha256"] == (
-        "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
+        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
     )
     assert disarmed["package_sha256"] == (
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
     )
     assert (root / "store" / "runs" / disarmed["run_id"] / "terminal.json").is_file()
     monkeypatch.undo()
````

Diff sha256: c071391c1c2e1cfa1a5b6fc85deaa16e67c1c2248b8a192814181d4cb6c7fb5b

- Header: W09 command
- Question: WOUT-01 W09, tests/test_run_service_command.py (packet section W09): 5 constant edits (digest chain 5), regenerated from the run-service code path. It clears 3 carried nodes. Accept admits exactly these 5 constant lines, in one apply commit; any other change to the file stays a stop (R64-04). Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 5 edited lines of packet section W09 (diff sha256 c071391c1c2e1cfa1a5b6fc85deaa16e67c1c2248b8a192814181d4cb6c7fb5b), from the committed edits table, in this batch's apply commit. No other byte of the file changes. Accept admits exactly these 5 constant lines, in one apply commit; any other change to the file stays a stop (R64-04).
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing.

## W10 -- tests/test_run_service_retained_recovery.py

Attribution flags: none

Coupling: none named by research (64-RESEARCH.md § Coupling between files).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_retained_recovery.py:55` | `RETAINED_PACKAGE_SHA256` | `    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"` | `    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"` | digest chain |

Counts (edits table): edits 1; whole-file entries 0; nodes it clears 3; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_retained_recovery.py::test_a_retained_run_rebuilds_through_the_uncounted_seam`
- `tests/test_run_service_retained_recovery.py::test_drift_names_the_retained_set_digest`
- `tests/test_run_service_retained_recovery.py::test_verify_with_another_retained_set_refuses_and_leaves_the_run_open`

Full unified diff of the change (E63 bytes vs E63 bytes with only W10's edits):

````diff
--- a/tests/test_run_service_retained_recovery.py
+++ b/tests/test_run_service_retained_recovery.py
@@ -52,7 +52,7 @@
 
 SET_SHA256: Final[str] = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"
 RETAINED_PACKAGE_SHA256: Final[str] = (
-    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"
+    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"
 )
 SET_DRIFT: Final[str] = "RETAINED_SET_SHA256"
 RESUME_CHANGED: Final[str] = "SVC_RESUME_INPUT_CHANGED"
````

Diff sha256: fb65c645dd1a43cd903983151dbe59f9be51b2cb22be839e91f6871388c93540

- Header: W10 recovery
- Question: WOUT-01 W10, tests/test_run_service_retained_recovery.py (packet section W10): 1 constant edit (digest chain 1), regenerated from the run-service code path. It clears 3 carried nodes. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 1 edited line of packet section W10 (diff sha256 fb65c645dd1a43cd903983151dbe59f9be51b2cb22be839e91f6871388c93540), from the committed edits table, in this batch's apply commit. No other byte of the file changes.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing.

## W11 -- tests/test_run_service_retained_entry.py

Attribution flags: none

Coupling: none named by research (64-RESEARCH.md § Coupling between files).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_retained_entry.py:59` | `RETAINED_PACKAGE_SHA256` | `    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"` | `    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"` | digest chain |
| `tests/test_run_service_retained_entry.py:61` | `BASE_PACKAGE_SHA256` | `BASE_PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"` | `BASE_PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"` | digest chain |

Counts (edits table): edits 2; whole-file entries 0; nodes it clears 2; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_retained_entry.py::test_a_retained_replay_seals_over_the_materialised_manifest`
- `tests/test_run_service_retained_entry.py::test_the_stage_two_swap_is_load_bearing`

Full unified diff of the change (E63 bytes vs E63 bytes with only W11's edits):

````diff
--- a/tests/test_run_service_retained_entry.py
+++ b/tests/test_run_service_retained_entry.py
@@ -56,9 +56,9 @@
 BASE_CORPUS_SHA256: Final[str] = "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31"
 MATERIALISED_SHA256: Final[str] = "cd3baac804730907ef6acc9455894090d94a837dba2613e5e50eb5a6a1578395"
 RETAINED_PACKAGE_SHA256: Final[str] = (
-    "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"
+    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"
 )
-BASE_PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
+BASE_PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
 REFUSED_BEFORE_A_RUN: Final[str] = "SVC_FIXTURE_MANIFEST_UNREADABLE"
 ASSEMBLY_REFUSED: Final[str] = "SVC_FIXTURE_ASSEMBLY_REFUSED"
 
````

Diff sha256: 288fabb878dfb444bd49e9705a8f19817f17227dadf655ff660f1dc64ab3ac79

- Header: W11 r-entry
- Question: WOUT-01 W11, tests/test_run_service_retained_entry.py (packet section W11): 2 constant edits (digest chain 2), regenerated from the run-service code path. It clears 2 carried nodes. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 2 edited lines of packet section W11 (diff sha256 288fabb878dfb444bd49e9705a8f19817f17227dadf655ff660f1dc64ab3ac79), from the committed edits table, in this batch's apply commit. No other byte of the file changes.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing.

## W12 -- tests/test_run_service_duplicate.py

Attribution flags: none

Coupling: none named by research (64-RESEARCH.md § Coupling between files).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_duplicate.py:179` | `test_a_duplicate_of_a_sealed_run_returns_the_existing_record` | `        "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"` | `        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"` | digest chain |
| `tests/test_run_service_duplicate.py:184` | `test_a_duplicate_of_a_sealed_run_returns_the_existing_record` | `        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"` | `        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"` | digest chain |

Counts (edits table): edits 2; whole-file entries 0; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_duplicate.py::test_a_duplicate_of_a_sealed_run_returns_the_existing_record`

Full unified diff of the change (E63 bytes vs E63 bytes with only W12's edits):

````diff
--- a/tests/test_run_service_duplicate.py
+++ b/tests/test_run_service_duplicate.py
@@ -176,12 +176,12 @@
     assert duplicate["reason_code"] is None
     assert duplicate["terminal_record_sha256"] == hashlib.sha256(terminal_bytes).hexdigest()
     assert duplicate["terminal_record_sha256"] == (
-        "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
+        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
     )
     assert duplicate["package_sha256"] == hashlib.sha256(package_bytes).hexdigest()
     assert duplicate["package_sha256"] == stored["package_sha256"]
     assert duplicate["package_sha256"] == (
-        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
+        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
     )
     assert duplicate["record_kind"] == "RUN_SERVICE_RESULT_ENVELOPE"
 
````

Diff sha256: 82eb5a1e6859f26458a3a044ce7b3b5a119b09b21d6e9101a6ec2b597df7b092

- Header: W12 dup
- Question: WOUT-01 W12, tests/test_run_service_duplicate.py (packet section W12): 2 constant edits (digest chain 2), regenerated from the run-service code path. It clears 1 carried node. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 2 edited lines of packet section W12 (diff sha256 82eb5a1e6859f26458a3a044ce7b3b5a119b09b21d6e9101a6ec2b597df7b092), from the committed edits table, in this batch's apply commit. No other byte of the file changes.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing.

## W13 -- tests/test_run_service_ledger.py

Attribution flags: none

Coupling: none named by research (64-RESEARCH.md § Coupling between files).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_ledger.py:496` | `test_a_run_publishes_its_ledger_record_before_consumed` | `        "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"` | `        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"` | digest chain |

Counts (edits table): edits 1; whole-file entries 0; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed`

Full unified diff of the change (E63 bytes vs E63 bytes with only W13's edits):

````diff
--- a/tests/test_run_service_ledger.py
+++ b/tests/test_run_service_ledger.py
@@ -493,7 +493,7 @@
     manifest = (store_root / "runs" / run_id / "manifest.json").read_bytes()
     assert document["manifest_sha256"] == _sha256(manifest)
     assert envelope["terminal_record_sha256"] == (
-        "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
+        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
     )
 
 
````

Diff sha256: 9c6031c862f5d813c9b187418c622f69a09e0db5eb2df1a3f6f016640d2ec54a

- Header: W13 ledger
- Question: WOUT-01 W13, tests/test_run_service_ledger.py (packet section W13): 1 constant edit (digest chain 1), regenerated from the run-service code path. It clears 1 carried node. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 1 edited line of packet section W13 (diff sha256 9c6031c862f5d813c9b187418c622f69a09e0db5eb2df1a3f6f016640d2ec54a), from the committed edits table, in this batch's apply commit. No other byte of the file changes.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing.

## W14 -- tests/test_run_service_retained_gaps_two.py

Attribution flags: none

Coupling: none named by research (64-RESEARCH.md § Coupling between files).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_retained_gaps_two.py:63` | `RETAINED_VARIANT_PACKAGE` | `    "41e0e0e0280e6ea6d9d035f7843fa3a79d0a1df656f53681b9d8902a85479ed0"` | `    "32924ff632642a1114e65ad99a2be6fa206963d997bddd922e59c2e7d60c6bf7"` | digest chain |

Counts (edits table): edits 1; whole-file entries 0; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_retained_gaps_two.py::test_source_names_retained_is_load_bearing`

Full unified diff of the change (E63 bytes vs E63 bytes with only W14's edits):

````diff
--- a/tests/test_run_service_retained_gaps_two.py
+++ b/tests/test_run_service_retained_gaps_two.py
@@ -60,7 +60,7 @@
 CORPUS_MISMATCH: Final[tuple[str, ...]] = ("REPLAY_CORPUS_MISMATCH",)
 UNREBUILDABLE: Final[tuple[str, ...]] = ("REPLAY_PACKAGE_UNREBUILDABLE",)
 RETAINED_VARIANT_PACKAGE: Final[str] = (
-    "41e0e0e0280e6ea6d9d035f7843fa3a79d0a1df656f53681b9d8902a85479ed0"
+    "32924ff632642a1114e65ad99a2be6fa206963d997bddd922e59c2e7d60c6bf7"
 )
 ZERO_SET_SHA256: Final[str] = "08276b066e2e5bb4562b6abb26efa56f0b2d827928fe6c4a77a7c931eda8481f"
 BLOCKED_SET_SHA256: Final[str] = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"
````

Diff sha256: 4c6b540a77b94ef313187f13c9f5d9e1c3b4e7ff2227fdf3663905f5d3799dac

- Header: W14 gaps-two
- Question: WOUT-01 W14, tests/test_run_service_retained_gaps_two.py (packet section W14): 1 constant edit (digest chain 1), regenerated from the run-service code path. It clears 1 carried node. Coupling: none named by research. Attribution flags: none. Accept the regenerated lines, Keep old (file unchanged, its reds carried), or Stop?
- Option 1 label: Accept (Recommended)
- Option 1 description: 64-07 writes exactly the 1 edited line of packet section W14 (diff sha256 4c6b540a77b94ef313187f13c9f5d9e1c3b4e7ff2227fdf3663905f5d3799dac), from the committed edits table, in this batch's apply commit. No other byte of the file changes.
- Option 2 label: Keep old
- Option 2 description: The file stays byte-unchanged; the nodes it would clear stay red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): every value was regenerated by REGEN from the run-service code path at E63 (D64-02), twice byte-identically (D64-03), and attributed with no unattributed value (64-04); with every W applied the section's nodes pass in off-tree probe A, which rules nothing.

## P01 -- tests/test_v62_closing_packet.py

Attribution flags: none

Coupling: none (64-RESEARCH.md § Coupling between files).

| site | constant | old | new | cause |
|---|---|---|---|---|
| -- | -- | -- | -- | no edits (R64-03) |

Counts (edits table): edits 0; whole-file entries 0; nodes 2 (no option clears them: under Keep old they stay red, carried and named); nodes it turns red 0 (none).

Its nodes (the table's `nodes`; they stay red under Keep old):

- `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep`
- `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`

Before: the closed packet `55-REVIEW-PACKET.md:28-29` at HEAD (never edited, D64-10):

````text
FIG exit_codes = 0,30,31,32,33,34,35,36 | source: src/hayes_verify/run_service_entry.py@25030a9006 | command: ./.venv/Scripts/python.exe -c "import hayes_verify.run_service_entry as e; print(','.join(str(v) for v in sorted(getattr(e, n) for n in dir(e) if n.startswith('EXIT_'))))"
FIG exit_code_count = 8 | source: src/hayes_verify/run_service_entry.py@25030a9006 | command: ./.venv/Scripts/python.exe -c "import hayes_verify.run_service_entry as e; print(len([n for n in dir(e) if n.startswith('EXIT_')]))"
````

After: `tests/v62_closing_packet.py::code_figure_lines` rendered from `168af35e22cd86c750d8b46a3e9e0ac3cb39576b` (the same two figure lines):

````text
FIG exit_codes = 0,30,31,32,33,34,35,36 | source: src/hayes_verify/run_service_entry.py@970ce0fdc8 | command: ./.venv/Scripts/python.exe -c "import hayes_verify.run_service_entry as e; print(','.join(str(v) for v in sorted(getattr(e, n) for n in dir(e) if n.startswith('EXIT_'))))"
FIG exit_code_count = 8 | source: src/hayes_verify/run_service_entry.py@970ce0fdc8 | command: ./.venv/Scripts/python.exe -c "import hayes_verify.run_service_entry as e; print(len([n for n in dir(e) if n.startswith('EXIT_')]))"
````

Accept is not offered (R64-03): there is no constant to change, the closed packet is never edited, and a renderer or test change is not offered.

- Header: P01 packet
- Question: WOUT-01 P01, tests/test_v62_closing_packet.py (packet section P01; R64-03, D64-10): the R63-04 node and P1 compare the closed packet 55-REVIEW-PACKET.md:28-29 (run_service_entry.py@25030a9006) with the render from HEAD (@970ce0fdc8). There is no constant to change and the closed packet is never edited, so Accept is not offered. 0 edits; 2 nodes stay red under Keep old. Coupling: none. Attribution flags: none. Keep old (both nodes carried red, named) or Stop?
- Option 1 label: Keep old (Recommended)
- Option 1 description: Both nodes stay red, carried and named in the record. The closed packet and the renderer stay byte-unchanged (D64-10, R64-03).
- Option 2 label: Stop
- Option 2 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): R64-03 offers Keep old or Stop only; Keep old carries the two nodes red, named, and lets the phase continue.

## N01 -- tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows

Attribution flags: none

Coupling: measured only with every W applied (probe B); same file as W03, disjoint lines (64-WOUT-PROBE.md § Per-node table, probe A / probe B).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_entry.py:577` | `test_a_clean_run_is_sealed_with_21_evaluated_rows` | 4 lines, sha256 b06da89a02fbe23150d800abc7b86ef08f760800e67cb214db063b27945cb0df | 16 lines, sha256 e5a61640620d0bc8052dae7f68aaf067794d6a7e3508aebe8a6a2bbdd158777a | logic (R64-02) |

Counts (edits table): edits 1; whole-file entries 0; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows`

Measured outcome with every W applied, and the rewrite (64-WOUT-PROBE.md § N01, quoted):

> - Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
> - Measured clean run: terminal state SEALED, 21 rows, condition types ['NoneType', 'dict'], checker [].
> - Measured outcome multiset: ('EVALUATED', 'HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') x6; ('EVALUATED', 'PASS', None) x10; ('EVALUATED', 'UNSUPPORTED', 'CTRL_033_UNSUPPORTED_BY_DESIGN_RULED') x1; ('EVALUATED', 'UNSUPPORTED', 'EMS_ISSUED_RECORD_ONLY') x1; ('EVALUATED', 'UNSUPPORTED', 'OWNER_ISSUED_RECORD_ONLY') x2; ('EVALUATED', 'UNSUPPORTED', 'SHAPE_UNKNOWN') x1.
> - Edits: 1, at lines 577 of `tests/test_run_service_entry.py` (E63).
> - Diff sha256: `bdf7a12ad43a02b04bf862ce50b73580f0fc44393782e7200bb5e13460502971` (1350 B).

Full unified diff of the rewrite (E63 bytes vs E63 bytes with only N01's edits):

````diff
--- a/tests/test_run_service_entry.py
+++ b/tests/test_run_service_entry.py
@@ -574,10 +574,22 @@
     assert state["names"] == SEALED_EVENT_NAMES
     rows = state["record"]["control_accounting"]
     assert len(rows) == 21
-    assert {
-        (row["accounting_state"], row["outcome"], row["unresolved_condition"]["condition_code"])
-        for row in rows
-    } == {("EVALUATED", "UNSUPPORTED", "EVALUATOR_NOT_INVOKED")}
+    # R64-02 (N01): with the 2.0.3 records every control reaches its evaluator; the outcome
+    # multiset below was measured from the clean run.
+    counts: dict[tuple, int] = {}
+    for row in rows:
+        condition = row["unresolved_condition"]
+        code = None if condition is None else condition["condition_code"]
+        key = (row["accounting_state"], row["outcome"], code)
+        counts[key] = counts.get(key, 0) + 1
+    assert counts == {
+        ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 6,
+        ("EVALUATED", "PASS", None): 10,
+        ("EVALUATED", "UNSUPPORTED", "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"): 1,
+        ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
+        ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
+        ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
+    }, counts
     assert _checker(state) == ()
 
 
````

Diff sha256: bdf7a12ad43a02b04bf862ce50b73580f0fc44393782e7200bb5e13460502971

- Header: N01 clean
- Question: WOUT-01 N01, tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows (packet section N01; R64-02): with every W applied it fails: the clean run's 21 rows now reach their evaluators (6 outcome kinds, 10 PASS with no condition), not 21 EVALUATOR_NOT_INVOKED rows. The rewrite (1 edit, :577-580) asserts the measured outcome counts; off-tree probe B passes it. Coupling: measured only with every W applied (probe B); same file as W03, disjoint lines. Attribution flags: none. Rewrite (exactly the diff sha256 bdf7a12a in section N01), Keep red (carried, named), or Stop?
- Option 1 label: Rewrite (Recommended)
- Option 1 description: Applies exactly the rewrite in packet section N01, diff sha256 bdf7a12ad43a02b04bf862ce50b73580f0fc44393782e7200bb5e13460502971, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question.
- Option 2 label: Keep red
- Option 2 description: The test stays as written for this node; the node stays red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): the rewrite keeps the test's purpose (a clean run seals with 21 evaluated rows), its expected values were read from the code path in the clone, and off-tree probe B passes it.

## N02 -- tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record]

Attribution flags: none

Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines (64-WOUT-PROBE.md § Per-node table, probe A / probe B).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_entry_sources.py:78` | `PLANT_DIGESTS` | `        "0f2f19f494a2d61aebb13074d598cb5ff5b0e070c4dce5e123d9806af83b0e7e",` | `        "cea706bb6504c2feea7c7d9a87f16ba2d5bb6176e27ab7335887ec1fcff2ca07",` | logic (R64-02) |
| `tests/test_run_service_entry_sources.py:213` | `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` | `    record = _sealed_state(store_root, repository_root, envelope["run_id"])["record"]` | 30 lines, sha256 e9c35f420ab11f9998c2cf4774e1299c9a0c7cae646338a2777451be99d1a833 | logic (R64-02) |

Counts (edits table): edits 2; whole-file entries 0; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record]`

Measured outcome with every W applied, and the rewrite (64-WOUT-PROBE.md § N02, quoted):

> - Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
> - Plant `drop_every_platform_record`: measured terminal state SEALED (exit 0), 21 rows, accounting ['EVALUATED'].
> - Measured outcome multiset: ('EVALUATED', 'HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') x5; ('EVALUATED', 'PASS', None) x9; ('EVALUATED', 'UNSUPPORTED', 'CTRL_033_UNSUPPORTED_BY_DESIGN_RULED') x1; ('EVALUATED', 'UNSUPPORTED', 'EMS_ISSUED_RECORD_ONLY') x1; ('EVALUATED', 'UNSUPPORTED', 'EVIDENCE_MISSING') x2; ('EVALUATED', 'UNSUPPORTED', 'OWNER_ISSUED_RECORD_ONLY') x2; ('EVALUATED', 'UNSUPPORTED', 'SHAPE_UNKNOWN') x1.
> - Rows that differ from the clean run: 2 (EMS-CTRL-022 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-042 ('HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') -> ('UNSUPPORTED', 'EVIDENCE_MISSING')).
> - Measured package sha256 `cea706bb6504c2feea7c7d9a87f16ba2d5bb6176e27ab7335887ec1fcff2ca07` (E63 PLANT_DIGESTS `0f2f19f494a2d61aebb13074d598cb5ff5b0e070c4dce5e123d9806af83b0e7e`); corpus sha256 `13105fed76cbfe944a9a4acdf44058a55ab832f97f0e83096b73e4f656eaff1d` (unchanged at E63: True).
> - Design (agent reading): the four params share one test body, and 64-01 § Common requires disjoint ranges across all questions, so each rewrite is a self-contained branch inserted after a different anchor line of the body (N02 after `record = ...`, N03 after the SEALED assert, N04 after `rows = ...`, N05 after `len(rows) == 21`) plus its own PLANT_DIGESTS line. `CLEAN_DIGESTS` (:91) is left unchanged: the branch reads the committed golden directly for the negative control.
> - Edits: 2, at lines 78, 213 of `tests/test_run_service_entry_sources.py` (E63).
> - Diff sha256: `cc64ec1a8d580dc12c9dcb34fbfea77bfa10b4b744592864a5e18259cf6f21e9` (2693 B).

Full unified diff of the rewrite (E63 bytes vs E63 bytes with only N02's edits):

````diff
--- a/tests/test_run_service_entry_sources.py
+++ b/tests/test_run_service_entry_sources.py
@@ -75,7 +75,7 @@
         "ce099e92f38dce9c11233dd6e8ce39184f09092951768f471161a77f592dcf15",
     ),
     "drop_every_platform_record": (
-        "0f2f19f494a2d61aebb13074d598cb5ff5b0e070c4dce5e123d9806af83b0e7e",
+        "cea706bb6504c2feea7c7d9a87f16ba2d5bb6176e27ab7335887ec1fcff2ca07",
         "13105fed76cbfe944a9a4acdf44058a55ab832f97f0e83096b73e4f656eaff1d",
     ),
     "drop_the_first_record": (
@@ -211,6 +211,35 @@
     assert envelope["terminal_state"] == "SEALED", envelope
     assert entry.exit_code_of(envelope) == 0
     record = _sealed_state(store_root, repository_root, envelope["run_id"])["record"]
+    if plant == "drop_every_platform_record":
+        # R64-02 (N02): under the 2.0.3 records the gate no longer masks this plant;
+        # its rows are evaluated, and the outcomes below were measured from the run.
+        rows = record["control_accounting"]
+        counts: dict[tuple, int] = {}
+        for row in rows:
+            condition = row["unresolved_condition"]
+            code = None if condition is None else condition["condition_code"]
+            key = (row["accounting_state"], row["outcome"], code)
+            counts[key] = counts.get(key, 0) + 1
+        assert counts == {
+            ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 5,
+            ("EVALUATED", "PASS", None): 9,
+            ("EVALUATED", "UNSUPPORTED", "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"): 1,
+            ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
+            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_MISSING"): 2,
+            ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
+            ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
+        }, counts
+        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
+        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
+        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
+        fresh = fixture_run.load_fixture(directory)
+        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
+        # The committed clean package golden is the negative control on both digests.
+        golden = PACKAGE_GOLDEN_PATH.read_bytes()
+        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
+        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
+        return
     assert record["terminal_state"] == "SEALED"
     rows = record["control_accounting"]
     assert len(rows) == 21
````

Diff sha256: cc64ec1a8d580dc12c9dcb34fbfea77bfa10b4b744592864a5e18259cf6f21e9

- Header: N02 platform
- Question: WOUT-01 N02, tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record] (packet section N02; R64-02): with every W applied it fails, because under the 2.0.3 records the gate no longer masks this plant: its rows are evaluated (2 rows differ from the clean run) and the run seals. The rewrite (2 edits, :78, :213) adds a branch asserting the measured outcome counts and the recomputed package digest; the test name still says masked; off-tree probe B passes it. Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines. Attribution flags: none. Rewrite (exactly the diff sha256 cc64ec1a in section N02), Keep red (carried, named), or Stop?
- Option 1 label: Rewrite
- Option 1 description: Applies exactly the rewrite in packet section N02, diff sha256 cc64ec1a8d580dc12c9dcb34fbfea77bfa10b4b744592864a5e18259cf6f21e9, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question.
- Option 2 label: Keep red
- Option 2 description: The test stays as written for this node; the node stays red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): no option is recommended: the test's name says the applicability gate masks a missing source, and the rewrite asserts the unmasked outcome without renaming the test; whether that keeps the test's purpose is the developer's judgement.

## N03 -- tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_repository_record]

Attribution flags: none

Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines (64-WOUT-PROBE.md § Per-node table, probe A / probe B).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_entry_sources.py:74` | `PLANT_DIGESTS` | `        "af33f8263b81acc0e0dc729d05d97607b70587062f5012f4fe511b90fee8a2da",` | `        "ea731681c62147a9d0b1ceea491203ada478057c25f533f4d801aeb0e0226d80",` | logic (R64-02) |
| `tests/test_run_service_entry_sources.py:214` | `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` | `    assert record["terminal_state"] == "SEALED"` | 29 lines, sha256 6efd26116268e6ab4bb60e3380e82e29be295bd30ae44ff16e795069d54fe47b | logic (R64-02) |

Counts (edits table): edits 2; whole-file entries 0; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_repository_record]`

Measured outcome with every W applied, and the rewrite (64-WOUT-PROBE.md § N03, quoted):

> - Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
> - Plant `drop_every_repository_record`: measured terminal state SEALED (exit 0), 21 rows, accounting ['EVALUATED'].
> - Measured outcome multiset: ('EVALUATED', 'HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') x1; ('EVALUATED', 'PASS', None) x1; ('EVALUATED', 'UNSUPPORTED', 'EMS_ISSUED_RECORD_ONLY') x1; ('EVALUATED', 'UNSUPPORTED', 'EVIDENCE_MISSING') x15; ('EVALUATED', 'UNSUPPORTED', 'OWNER_ISSUED_RECORD_ONLY') x2; ('EVALUATED', 'UNSUPPORTED', 'SHAPE_UNKNOWN') x1.
> - Rows that differ from the clean run: 15 (EMS-CTRL-009 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-010 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-011 ('HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-012 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-013 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-014 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), ...).
> - Measured package sha256 `ea731681c62147a9d0b1ceea491203ada478057c25f533f4d801aeb0e0226d80` (E63 PLANT_DIGESTS `af33f8263b81acc0e0dc729d05d97607b70587062f5012f4fe511b90fee8a2da`); corpus sha256 `ce099e92f38dce9c11233dd6e8ce39184f09092951768f471161a77f592dcf15` (unchanged at E63: True).
> - Design (agent reading): the four params share one test body, and 64-01 § Common requires disjoint ranges across all questions, so each rewrite is a self-contained branch inserted after a different anchor line of the body (N02 after `record = ...`, N03 after the SEALED assert, N04 after `rows = ...`, N05 after `len(rows) == 21`) plus its own PLANT_DIGESTS line. `CLEAN_DIGESTS` (:91) is left unchanged: the branch reads the committed golden directly for the negative control.
> - Edits: 2, at lines 74, 214 of `tests/test_run_service_entry_sources.py` (E63).
> - Diff sha256: `ad685f62bbad1646794361b89bf1b8033721a3de7e0bca719ddba791a91fa703` (2620 B).

Full unified diff of the rewrite (E63 bytes vs E63 bytes with only N03's edits):

````diff
--- a/tests/test_run_service_entry_sources.py
+++ b/tests/test_run_service_entry_sources.py
@@ -71,7 +71,7 @@
 # pre-registered at planning (43-08-PLAN.md), and the clean run's pair.
 PLANT_DIGESTS: Final[dict[str, tuple[str, str]]] = {
     "drop_every_repository_record": (
-        "af33f8263b81acc0e0dc729d05d97607b70587062f5012f4fe511b90fee8a2da",
+        "ea731681c62147a9d0b1ceea491203ada478057c25f533f4d801aeb0e0226d80",
         "ce099e92f38dce9c11233dd6e8ce39184f09092951768f471161a77f592dcf15",
     ),
     "drop_every_platform_record": (
@@ -212,6 +212,34 @@
     assert entry.exit_code_of(envelope) == 0
     record = _sealed_state(store_root, repository_root, envelope["run_id"])["record"]
     assert record["terminal_state"] == "SEALED"
+    if plant == "drop_every_repository_record":
+        # R64-02 (N03): under the 2.0.3 records the gate no longer masks this plant;
+        # its rows are evaluated, and the outcomes below were measured from the run.
+        rows = record["control_accounting"]
+        counts: dict[tuple, int] = {}
+        for row in rows:
+            condition = row["unresolved_condition"]
+            code = None if condition is None else condition["condition_code"]
+            key = (row["accounting_state"], row["outcome"], code)
+            counts[key] = counts.get(key, 0) + 1
+        assert counts == {
+            ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 1,
+            ("EVALUATED", "PASS", None): 1,
+            ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
+            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_MISSING"): 15,
+            ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
+            ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
+        }, counts
+        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
+        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
+        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
+        fresh = fixture_run.load_fixture(directory)
+        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
+        # The committed clean package golden is the negative control on both digests.
+        golden = PACKAGE_GOLDEN_PATH.read_bytes()
+        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
+        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
+        return
     rows = record["control_accounting"]
     assert len(rows) == 21
     for row in rows:
````

Diff sha256: ad685f62bbad1646794361b89bf1b8033721a3de7e0bca719ddba791a91fa703

- Header: N03 repo
- Question: WOUT-01 N03, tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_repository_record] (packet section N03; R64-02): with every W applied it fails, because under the 2.0.3 records the gate no longer masks this plant: its rows are evaluated (15 rows differ from the clean run) and the run seals. The rewrite (2 edits, :74, :214) adds a branch asserting the measured outcome counts and the recomputed package digest; the test name still says masked; off-tree probe B passes it. Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines. Attribution flags: none. Rewrite (exactly the diff sha256 ad685f62 in section N03), Keep red (carried, named), or Stop?
- Option 1 label: Rewrite
- Option 1 description: Applies exactly the rewrite in packet section N03, diff sha256 ad685f62bbad1646794361b89bf1b8033721a3de7e0bca719ddba791a91fa703, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question.
- Option 2 label: Keep red
- Option 2 description: The test stays as written for this node; the node stays red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): no option is recommended: the test's name says the applicability gate masks a missing source, and the rewrite asserts the unmasked outcome without renaming the test; whether that keeps the test's purpose is the developer's judgement.

## N04 -- tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_the_first_record]

Attribution flags: none

Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines (64-WOUT-PROBE.md § Per-node table, probe A / probe B).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_entry_sources.py:82` | `PLANT_DIGESTS` | `        "95e5a54ee804226bf609deb630fa50596dd3dcfb3414f49fe1aed7552d9ab8fa",` | `        "aeaa1396e191371e0f1eab01f898d1c5d1edb91e310509e775d28d47a2e03e33",` | logic (R64-02) |
| `tests/test_run_service_entry_sources.py:215` | `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` | `    rows = record["control_accounting"]` | 30 lines, sha256 0e2304bc2bce05a0d09c784118962a70098cc2be374a2a67eb08ff9de6645cb6 | logic (R64-02) |

Counts (edits table): edits 2; whole-file entries 0; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_the_first_record]`

Measured outcome with every W applied, and the rewrite (64-WOUT-PROBE.md § N04, quoted):

> - Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
> - Plant `drop_the_first_record`: measured terminal state SEALED (exit 0), 21 rows, accounting ['EVALUATED'].
> - Measured outcome multiset: ('EVALUATED', 'HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') x6; ('EVALUATED', 'PASS', None) x9; ('EVALUATED', 'UNSUPPORTED', 'CTRL_033_UNSUPPORTED_BY_DESIGN_RULED') x1; ('EVALUATED', 'UNSUPPORTED', 'EMS_ISSUED_RECORD_ONLY') x1; ('EVALUATED', 'UNSUPPORTED', 'EVIDENCE_MISSING') x1; ('EVALUATED', 'UNSUPPORTED', 'OWNER_ISSUED_RECORD_ONLY') x2; ('EVALUATED', 'UNSUPPORTED', 'SHAPE_UNKNOWN') x1.
> - Rows that differ from the clean run: 1 (EMS-CTRL-009 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING')).
> - Measured package sha256 `aeaa1396e191371e0f1eab01f898d1c5d1edb91e310509e775d28d47a2e03e33` (E63 PLANT_DIGESTS `95e5a54ee804226bf609deb630fa50596dd3dcfb3414f49fe1aed7552d9ab8fa`); corpus sha256 `aa1b844eac2562793bd93d62a8da8d6ecd5d0a71350c7530ba31bf73661fc5be` (unchanged at E63: True).
> - Design (agent reading): the four params share one test body, and 64-01 § Common requires disjoint ranges across all questions, so each rewrite is a self-contained branch inserted after a different anchor line of the body (N02 after `record = ...`, N03 after the SEALED assert, N04 after `rows = ...`, N05 after `len(rows) == 21`) plus its own PLANT_DIGESTS line. `CLEAN_DIGESTS` (:91) is left unchanged: the branch reads the committed golden directly for the negative control.
> - Edits: 2, at lines 82, 215 of `tests/test_run_service_entry_sources.py` (E63).
> - Diff sha256: `cc6f7655d8fab34feea2110897a1937a972175e84b88ac7a129d71148d5d73dd` (2659 B).

Full unified diff of the rewrite (E63 bytes vs E63 bytes with only N04's edits):

````diff
--- a/tests/test_run_service_entry_sources.py
+++ b/tests/test_run_service_entry_sources.py
@@ -79,7 +79,7 @@
         "13105fed76cbfe944a9a4acdf44058a55ab832f97f0e83096b73e4f656eaff1d",
     ),
     "drop_the_first_record": (
-        "95e5a54ee804226bf609deb630fa50596dd3dcfb3414f49fe1aed7552d9ab8fa",
+        "aeaa1396e191371e0f1eab01f898d1c5d1edb91e310509e775d28d47a2e03e33",
         "aa1b844eac2562793bd93d62a8da8d6ecd5d0a71350c7530ba31bf73661fc5be",
     ),
     "every_minimum_count_99": (
@@ -213,6 +213,35 @@
     record = _sealed_state(store_root, repository_root, envelope["run_id"])["record"]
     assert record["terminal_state"] == "SEALED"
     rows = record["control_accounting"]
+    if plant == "drop_the_first_record":
+        # R64-02 (N04): under the 2.0.3 records the gate no longer masks this plant;
+        # its rows are evaluated, and the outcomes below were measured from the run.
+        rows = record["control_accounting"]
+        counts: dict[tuple, int] = {}
+        for row in rows:
+            condition = row["unresolved_condition"]
+            code = None if condition is None else condition["condition_code"]
+            key = (row["accounting_state"], row["outcome"], code)
+            counts[key] = counts.get(key, 0) + 1
+        assert counts == {
+            ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 6,
+            ("EVALUATED", "PASS", None): 9,
+            ("EVALUATED", "UNSUPPORTED", "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"): 1,
+            ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
+            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_MISSING"): 1,
+            ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
+            ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
+        }, counts
+        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
+        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
+        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
+        fresh = fixture_run.load_fixture(directory)
+        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
+        # The committed clean package golden is the negative control on both digests.
+        golden = PACKAGE_GOLDEN_PATH.read_bytes()
+        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
+        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
+        return
     assert len(rows) == 21
     for row in rows:
         assert row["accounting_state"] == "EVALUATED", row
````

Diff sha256: cc6f7655d8fab34feea2110897a1937a972175e84b88ac7a129d71148d5d73dd

- Header: N04 first
- Question: WOUT-01 N04, tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_the_first_record] (packet section N04; R64-02): with every W applied it fails, because under the 2.0.3 records the gate no longer masks this plant: its rows are evaluated (1 row differs from the clean run) and the run seals. The rewrite (2 edits, :82, :215) adds a branch asserting the measured outcome counts and the recomputed package digest; the test name still says masked; off-tree probe B passes it. Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines. Attribution flags: none. Rewrite (exactly the diff sha256 cc6f7655 in section N04), Keep red (carried, named), or Stop?
- Option 1 label: Rewrite
- Option 1 description: Applies exactly the rewrite in packet section N04, diff sha256 cc6f7655d8fab34feea2110897a1937a972175e84b88ac7a129d71148d5d73dd, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question.
- Option 2 label: Keep red
- Option 2 description: The test stays as written for this node; the node stays red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): no option is recommended: the test's name says the applicability gate masks a missing source, and the rewrite asserts the unmasked outcome without renaming the test; whether that keeps the test's purpose is the developer's judgement.

## N05 -- tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[every_minimum_count_99]

Attribution flags: none

Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines (64-WOUT-PROBE.md § Per-node table, probe A / probe B).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_entry_sources.py:86` | `PLANT_DIGESTS` | `        "483466ce8e03082f3db4ffde33fa1a6543fdf5bb2c79fa24ef55257e4ad8fe9b",` | `        "f767a3a22019948675c7957bbf07663541f1b652d0d244c0e37fd918d032fbc6",` | logic (R64-02) |
| `tests/test_run_service_entry_sources.py:216` | `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` | `    assert len(rows) == 21` | 24 lines, sha256 6232651af9ae9036aaf53bc9b424260a87a171b12a65a271211f2e4ef1d56a87 | logic (R64-02) |

Counts (edits table): edits 2; whole-file entries 0; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[every_minimum_count_99]`

Measured outcome with every W applied, and the rewrite (64-WOUT-PROBE.md § N05, quoted):

> - Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
> - Plant `every_minimum_count_99`: measured terminal state SEALED (exit 0), 21 rows, accounting ['EVALUATED'].
> - Measured outcome multiset: ('EVALUATED', 'UNSUPPORTED', 'EVIDENCE_INSUFFICIENT') x21.
> - Rows that differ from the clean run: 21 (EMS-CTRL-009 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), EMS-CTRL-010 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), EMS-CTRL-011 ('HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), EMS-CTRL-012 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), EMS-CTRL-013 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), EMS-CTRL-014 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), ...).
> - Measured package sha256 `f767a3a22019948675c7957bbf07663541f1b652d0d244c0e37fd918d032fbc6` (E63 PLANT_DIGESTS `483466ce8e03082f3db4ffde33fa1a6543fdf5bb2c79fa24ef55257e4ad8fe9b`); corpus sha256 `9821d6b224418802c710fa5631310ec503fdfcdbf9108d4a491403a378e95644` (unchanged at E63: True).
> - Design (agent reading): the four params share one test body, and 64-01 § Common requires disjoint ranges across all questions, so each rewrite is a self-contained branch inserted after a different anchor line of the body (N02 after `record = ...`, N03 after the SEALED assert, N04 after `rows = ...`, N05 after `len(rows) == 21`) plus its own PLANT_DIGESTS line. `CLEAN_DIGESTS` (:91) is left unchanged: the branch reads the committed golden directly for the negative control.
> - Edits: 2, at lines 86, 216 of `tests/test_run_service_entry_sources.py` (E63).
> - Diff sha256: `0f24bc10159be8f6f42531082af84491e145243e2ea4ad77c14777aebfd9c0a5` (2169 B).

Full unified diff of the rewrite (E63 bytes vs E63 bytes with only N05's edits):

````diff
--- a/tests/test_run_service_entry_sources.py
+++ b/tests/test_run_service_entry_sources.py
@@ -83,7 +83,7 @@
         "aa1b844eac2562793bd93d62a8da8d6ecd5d0a71350c7530ba31bf73661fc5be",
     ),
     "every_minimum_count_99": (
-        "483466ce8e03082f3db4ffde33fa1a6543fdf5bb2c79fa24ef55257e4ad8fe9b",
+        "f767a3a22019948675c7957bbf07663541f1b652d0d244c0e37fd918d032fbc6",
         "9821d6b224418802c710fa5631310ec503fdfcdbf9108d4a491403a378e95644",
     ),
 }
@@ -214,6 +214,29 @@
     assert record["terminal_state"] == "SEALED"
     rows = record["control_accounting"]
     assert len(rows) == 21
+    if plant == "every_minimum_count_99":
+        # R64-02 (N05): under the 2.0.3 records the gate no longer masks this plant;
+        # its rows are evaluated, and the outcomes below were measured from the run.
+        rows = record["control_accounting"]
+        counts: dict[tuple, int] = {}
+        for row in rows:
+            condition = row["unresolved_condition"]
+            code = None if condition is None else condition["condition_code"]
+            key = (row["accounting_state"], row["outcome"], code)
+            counts[key] = counts.get(key, 0) + 1
+        assert counts == {
+            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_INSUFFICIENT"): 21,
+        }, counts
+        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
+        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
+        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
+        fresh = fixture_run.load_fixture(directory)
+        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
+        # The committed clean package golden is the negative control on both digests.
+        golden = PACKAGE_GOLDEN_PATH.read_bytes()
+        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
+        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
+        return
     for row in rows:
         assert row["accounting_state"] == "EVALUATED", row
         condition = row["unresolved_condition"]
````

Diff sha256: 0f24bc10159be8f6f42531082af84491e145243e2ea4ad77c14777aebfd9c0a5

- Header: N05 min99
- Question: WOUT-01 N05, tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[every_minimum_count_99] (packet section N05; R64-02): with every W applied it fails, because under the 2.0.3 records the gate no longer masks this plant: its rows are evaluated (21 rows differ from the clean run) and the run seals. The rewrite (2 edits, :86, :216) adds a branch asserting the measured outcome counts and the recomputed package digest; the test name still says masked; off-tree probe B passes it. Coupling: its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only with every W applied (probe B); same function as the other three params, disjoint lines. Attribution flags: none. Rewrite (exactly the diff sha256 0f24bc10 in section N05), Keep red (carried, named), or Stop?
- Option 1 label: Rewrite
- Option 1 description: Applies exactly the rewrite in packet section N05, diff sha256 0f24bc10159be8f6f42531082af84491e145243e2ea4ad77c14777aebfd9c0a5, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question.
- Option 2 label: Keep red
- Option 2 description: The test stays as written for this node; the node stays red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): no option is recommended: the test's name says the applicability gate masks a missing source, and the rewrite asserts the unmasked outcome without renaming the test; whether that keeps the test's purpose is the developer's judgement.

## N06 -- tests/test_run_service_replay.py::test_replay_reports_each_planted_difference

Attribution flags: none

Coupling: measured only with every W applied (W01, W02 and W04 feed this file) (64-WOUT-PROBE.md § Per-node table, probe A / probe B).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_replay.py:232` | `test_replay_reports_each_planted_difference` | 3 lines, sha256 feeaee960d16292b6bb0cdd7d73b7afb51f2eb3cc325ca3d82bca1a4ae9d5dd5 | 8 lines, sha256 3ce4d16c29c2ffbfaa6c5d085a455d970ea7a8f688123c46e85caf9c584caf51 | logic (R64-02) |

Counts (edits table): edits 1; whole-file entries 0; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_replay.py::test_replay_reports_each_planted_difference`

Measured outcome with every W applied, and the rewrite (64-WOUT-PROBE.md § N06, quoted):

> - Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
> - Measured stored package: 21 controls; controls[0] unresolved condition `None`; dict conditions at indexes [2, 7, 10, 11, 13, 14, 16, 17, 18, 19, 20]; first dict at index 2 (EMS-CTRL-011), keys ['condition_code', 'control_id', 'detail'].
> - Edits: 1, at lines 232 of `tests/test_run_service_replay.py` (E63).
> - Diff sha256: `e44ff02be9761362387dc715d9f4454ac811e4cef92fa09fe3c2162b4265ad03` (870 B).

Full unified diff of the rewrite (E63 bytes vs E63 bytes with only N06's edits):

````diff
--- a/tests/test_run_service_replay.py
+++ b/tests/test_run_service_replay.py
@@ -229,9 +229,14 @@
 
     def detail_changed(**_arguments: object) -> dict:
         document = copy.deepcopy(real)
-        document["controls"][0]["evaluator_output"]["unresolved_condition"]["detail"] = (
-            "planted detail"
-        )
+        # R64-02 (N06): controls[0] now carries no unresolved condition; plant the detail
+        # into the first control whose condition is a dict (measured: index 2).
+        [condition, *_rest] = [
+            control["evaluator_output"]["unresolved_condition"]
+            for control in document["controls"]
+            if type(control["evaluator_output"]["unresolved_condition"]) is dict
+        ]
+        condition["detail"] = "planted detail"
         return document
 
     def test_only_kind(**_arguments: object) -> dict:
````

Diff sha256: e44ff02be9761362387dc715d9f4454ac811e4cef92fa09fe3c2162b4265ad03

- Header: N06 replay
- Question: WOUT-01 N06, tests/test_run_service_replay.py::test_replay_reports_each_planted_difference (packet section N06; R64-02): with every W applied it fails: its detail_changed plant writes into the unresolved condition of controls[0], which is now None. The rewrite (1 edit, :232-234) plants the same detail into the first control whose condition is a dict (measured: index 2); off-tree probe B passes it. Coupling: measured only with every W applied (W01, W02 and W04 feed this file). Attribution flags: none. Rewrite (exactly the diff sha256 e44ff02b in section N06), Keep red (carried, named), or Stop?
- Option 1 label: Rewrite (Recommended)
- Option 1 description: Applies exactly the rewrite in packet section N06, diff sha256 e44ff02be9761362387dc715d9f4454ac811e4cef92fa09fe3c2162b4265ad03, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question.
- Option 2 label: Keep red
- Option 2 description: The test stays as written for this node; the node stays red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase for investigation: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): the rewrite keeps the test's purpose (the replay reports a planted detail difference), the plant index was read from the stored package in the clone, and off-tree probe B passes it.

## N07 -- tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed

Attribution flags: none

**Finding for the developer (64-04, recorded, not a ruling).** The original plant of this test (the first citation's `ems_commit` set to `"1"*40`, which leaves the records unbound) now seals SEALED on the 2.0.3 verify path, with the package equal to the golden. Whether a miscite sealing is acceptable is the developer's question; no agent has decided it. R48-01's FAILED outcome held at HEAD only because the v1 golden never equals the 2.0.3 rebuild. The proposed rewrite below replaces the plant with `one_control_missing`, which seals FAILED; that plant choice is an agent pick (64-04), not a ruling. 64-04 measured four unbound plants: the original miscite seals SEALED, and the three others (`one_control_missing`, `seam_stamped`, `miscited_not_applicable`) all seal FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`. The rewrite asserts nothing about the miscite plant.

Coupling: turns red only with W01 and W03 accepted; measured only with every W applied (probe B) (64-WOUT-PROBE.md § Per-node table, probe A / probe B).

| site | constant | old | new | cause |
|---|---|---|---|---|
| `tests/test_run_service_resume.py:589` | `test_verify_over_unbound_applicability_records_still_seals_failed` | `    records[min(records)]["applicability_rule_citations"][0]["ems_commit"] = "1" * 40` | 3 lines, sha256 0e4220fadb2d4c1d6d39efe0352866599050db10ec3a32fb3f5a0fbf5e67bb2a | logic (R64-02) |

Counts (edits table): edits 1; whole-file entries 0; nodes it clears 1; nodes it turns red 0 (none).

Nodes it clears (the table's `nodes`):

- `tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed`

Measured outcome with every W applied, and the rewrite (64-WOUT-PROBE.md § N07, quoted):

> - Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
> - Measured candidate plants over `_verify_residue` + `_next` (all records unbound: `_applicability_bound` False for each): `miscited` -> SEALED None rebuilt [1]; `miscited_not_applicable` -> FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION rebuilt [1]; `one_control_missing` -> FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION rebuilt [1]; `seam_stamped` -> FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION rebuilt [1].
> - FINDING for the developer: the original plant (first citation's `ems_commit` -> `'1'*40`, records unbound) now seals SEALED on the verify path, with the package equal to the golden; R48-01's FAILED outcome held at HEAD only because the v1 golden never equals the 2.0.3 rebuild. The proposal changes the plant to `one_control_missing`; whether a miscite sealing is acceptable is not decided here.
> - Edits: 1, at lines 589 of `tests/test_run_service_resume.py` (E63).
> - Diff sha256: `320119a5b6d52b9ef80ed378877d0277c0bcdd96d08fb877cc08f9c4776b1952` (732 B).

Full unified diff of the rewrite (E63 bytes vs E63 bytes with only N07's edits):

````diff
--- a/tests/test_run_service_resume.py
+++ b/tests/test_run_service_resume.py
@@ -586,7 +586,9 @@
     "a bound rebuild differs" and seal FAILED interrupted (library only)."""
     store_root, repository_root, run_id = _verify_residue(tmp_path)
     records = copy.deepcopy(PINNED_RECORDS)
-    records[min(records)]["applicability_rule_citations"][0]["ems_commit"] = "1" * 40
+    # R64-02 (N07): the 2.0.3 rebuild reads no citation, so a miscite alone now seals; the
+    # unbound set drops one control instead, which the rebuild sees.
+    del records[min(records)]
     rebuilt = _count(monkeypatch, "_rebuild_document")
     envelope = _next(store_root, repository_root, applicability_records=records)
     monkeypatch.undo()
````

Diff sha256: 320119a5b6d52b9ef80ed378877d0277c0bcdd96d08fb877cc08f9c4776b1952

- Header: N07 miscite
- Question: WOUT-01 N07, tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed (packet section N07; R64-02, R48-01). Finding, not a ruling: its original miscite plant now seals SEALED on the 2.0.3 verify path, with the package equal to the golden. Whether a miscite sealing is acceptable is yours to rule. Green at HEAD; with W01 and W03 accepted it fails (off-tree probe A). The rewrite (1 edit, :589) swaps the plant to one_control_missing (an agent pick), which seals FAILED; off-tree probe B passes it. Coupling: turns red only with W01 and W03 accepted; measured only with every W applied (probe B). Attribution flags: none. Rewrite (exactly the diff sha256 320119a5 in section N07), Keep red (carried, named), or Stop?
- Option 1 label: Rewrite
- Option 1 description: Applies exactly the rewrite in packet section N07, diff sha256 320119a5b6d52b9ef80ed378877d0277c0bcdd96d08fb877cc08f9c4776b1952, in the apply commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any later change to the rewrite is a new question. It replaces the miscite plant and asserts nothing about the miscite sealing.
- Option 2 label: Keep red
- Option 2 description: The test stays as written (the miscite plant); with W01 and W03 accepted the node is red, carried and named.
- Option 3 label: Stop
- Option 3 description: Pause the phase, for example to investigate the miscite sealing: no later batch is asked and nothing is written (D64-05).
- Recommendation basis (agent, not a ruling): no option is recommended: whether a miscite sealing is acceptable is the developer's question (the finding at the top of this section), and the plant swap is an agent pick.
