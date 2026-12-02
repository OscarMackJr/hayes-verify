# Phase 69 -- pre-registered label ground truth (C69-R, plan 69-02)

Measured in memory by the 69-02 executor before any source edit of the phase (P69-A1, DOUT-01, DSYN-01
terminal half). 69-03 (source), 69-04/69-05 (harness), 69-06 (rulings) and 69-07 (apply) are judged against
this record. Cited rule: `.planning/v6.6-DISPATCH-RULE.md` (Phase 69 seam, C69-S `46342c79bd`). It rules on
nothing; the developer rules per file at 69-06. Rulings in force here: R69-01, R69-02, and R69-03
(`69-EXECUTE-RULINGS.md`, committed at `cc28d54ac39cc5a51cc724912d962779178ff1c7`).

- P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`; PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`;
  PLAN_BASE = `96da2271a8b8f3f8a37915868dfdef18b866acc1`; C69-W = `1ee398278cb0e00025f1e6ea695a495128b8bb7b`.
- Probe output `69-02-probe.txt` sha256 `0d37dbbec4915b31873c54049db9ad6a53bbfd205d28ce1da30905a4d1709031` (19460 B, CR-free).
- Node probe output `69-02-nodes.txt` sha256 `05d8f31ea4ea6c39bc8b66fac3d9f308a2f504839744c63a980678ef2cf93b37` (8544 B, CR-free).

## Label

- Field name: `synthetic_controls_label`. Agent pick (not a ruling).
- LABEL text (verbatim, the `LABEL` constant of the committed `69-WOUT-SCHEMA.py.txt`). Agent pick (not a ruling):

```text
Controls EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 are synthetic: each is assessed over a synthetic supplied placeholder record, not over material from the target repository, so its outcome is not an assessment of the target.
```

- LABEL sha256 over its UTF-8 bytes: `4dc3907bbcb63a07ed5db2572079e48f41e9ec19e9f8419534b27c4635f1235f` (241 B).
- Token scan (executor re-run over a scratch module holding `LABEL = '<text>'`, helpers of
  `tests/test_run_service_gates.py` as imported by `tests/test_run_service_terminal_gates.py`):
  `discovery_token_hits` -> `[]`; `outcome_token_hits` -> `[]`; contains `live` (case-insensitive) False;
  contains `supported` (case-insensitive) False.

## Schema

- Before: `schemas/run_service_terminal_record.schema.json` 89614 B, sha256 `6dd01bfa1542ba112b0e383447f7c970a9137590b31f3548252cf691a5017222` (unchanged at C69-R).
- After (`--dry` of the committed producer, written outside the repository): 90742 B, sha256 `5ef57bebef1cc9d9f3a193e4e33f0c41f2e8b0b381aa218f2e45b4eea56c29f8`.
- Dry-run output: `DRY 90742 5ef57bebef1cc9d9f3a193e4e33f0c41f2e8b0b381aa218f2e45b4eea56c29f8` then `SCHEMA_OK`.
- In-memory schema-test facts over `$SCRATCH/69-02-schema.after.json` (executor re-run of 69-02 § Pre-registered facts):

```text
AFTER 90742 5ef57bebef1cc9d9f3a193e4e33f0c41f2e8b0b381aa218f2e45b4eea56c29f8
open_object_problems []
unconstrained_string_pointers []
name_shape_problems []
discovery_id_problems []
schema_object_nodes 67
canonical_text_equal True
oneOf_variants_with_field 3
LABEL_SHA256 4dc3907bbcb63a07ed5db2572079e48f41e9ec19e9f8419534b27c4635f1235f 241
discovery_token_hits []
outcome_token_hits []
contains_live False
contains_supported False
SCHEMACHECK_OK
```

## Module edit

The four edits 69-03 makes to `src/hayes_verify/run_service_terminal.py` (the in-memory rehearsal applied the same
four; see the SUMMARY for its mechanism):

1. A module constant `SYNTHETIC_CONTROLS_LABEL: Final[str]` equal to LABEL above.
2. `TERMINAL_FIELDS` gains the member `"synthetic_controls_label"` (13 -> 14 fields).
3. `terminal_record_for` adds the key `"synthetic_controls_label": SYNTHETIC_CONTROLS_LABEL` to the record it builds.
4. `_scalars_ok` additionally requires `record["synthetic_controls_label"] == SYNTHETIC_CONTROLS_LABEL`.

## Moved sites

Harness sites of `tests/test_ems_v2_output_regen.py` whose value differs between a plain and a label-rehearsed
in-memory `regenerate()`; `<line>` is the current-tree line (MAPWARN 0), `base-line` the harness's own line key.

```text
WHOLE_UNMOVED docs/ems_v2/ems_v2_run_service_package_golden.json 28818 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704
TREE_EQUALS_PLAIN docs/ems_v2/ems_v2_run_service_package_golden.json True
WHOLE docs/run_service/TERMINAL_RECORD_GOLDEN.json before 7374 6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755 after 7649 c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259
TREE_EQUALS_PLAIN docs/run_service/TERMINAL_RECORD_GOLDEN.json True
MOVED tests/test_run_service_command.py 527 test_every_command_outcome_prints_one_json_envelope command_sealed
  kind gen1 key terminal_sha256 base-line 527
  old "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
  new "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
MOVED tests/test_run_service_command.py 1226 test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing command_relative
  kind gen1 key terminal_sha256 base-line 1226
  old "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
  new "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
MOVED tests/test_run_service_crash_matrix.py 456 TERMINAL_SHA256 crash_row_20
  kind gen1 key terminal_sha256 base-line 456
  old TERMINAL_SHA256: Final[str] = "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
  new TERMINAL_SHA256: Final[str] = "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
MOVED tests/test_run_service_crash_matrix.py 1567 VERIFY_TERMINAL_SHA256 verify_seal
  kind gen1 key terminal_sha256 base-line 1567
  old "72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96"
  new "e39da8362f309e34ab36d4e5a8f9c913b952ed5b5194df48f23e7760632e8479"
MOVED tests/test_run_service_crash_matrix.py 1571 VERIFY_RESEALED_SHA256 verify_row_41
  kind gen1 key terminal_sha256 base-line 1571
  old "f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6"
  new "aa4af9af4f9de4b2e7362ee0ccc2b57f5412916f8c77141927fc00b14f7ee8ce"
MOVED tests/test_run_service_crash_matrix.py 1935 SEAL_ENVELOPES p67_crash_digest_1
  kind derived key seal:input base-line 1935
  old "da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a",
  new "2588b7771340eb0596e3312d5f29bdd0f2c837744ee2ecbb4d11f6d5f62d6f37",
MOVED tests/test_run_service_crash_matrix.py 1943 SEAL_ENVELOPES p67_crash_digest_2
  kind derived key seal:resume_auth base-line 1943
  old "66960f4fe219f54194831cf60eba220ed1bb37f219c9f6063e949cb2397d2c3f",
  new "0fc5773ed85854e439737c95b4e306439cc9e6c55f118b6f5b2ac19158515018",
MOVED tests/test_run_service_crash_matrix.py 1951 SEAL_ENVELOPES p67_crash_digest_3
  kind derived key seal:spent base-line 1951
  old "51d3a3c2cf70b075ede475f54b06e45a4c8d2f4d6422ae9038a3c18e13a796e8",
  new "04eedb639563ad37c7eee860adc23ec8033b77deea5d5fb27594df5562ade038",
MOVED tests/test_run_service_crash_matrix.py 1959 SEAL_ENVELOPES p67_crash_digest_4
  kind derived key seal:race base-line 1959
  old "9d43d7104b8a1fbff5735bd935f6d2ac0e7e4537cec58745f1607ef24c1dbc31",
  new "81ed3556b1e726232402ad1f2a8caeeaf1b0f1714d61499501a9a3dd19ab0d5c",
MOVED tests/test_run_service_crash_matrix.py 1967 SEAL_ENVELOPES seal_finish
  kind gen1 key terminal_sha256 base-line 1967
  old "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755",
  new "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259",
MOVED tests/test_run_service_crash_matrix.py 1975 SEAL_RESEALED_SHA256 p67_crash_digest_5
  kind derived key seal_next:input base-line 1975
  old "input": "a5b1ccd369a72363e4fd355fd512300b884da406e28a4761c3044b3723d75fab",
  new "input": "a6276a041dd15bc7c9fd862f686762ff4cec8fc1553a478083ec8dd2b45005e9",
MOVED tests/test_run_service_crash_matrix.py 1976 SEAL_RESEALED_SHA256 p67_crash_digest_6
  kind derived key seal_next:resume_auth base-line 1976
  old "resume_auth": "7dd6ca3f6866027c4c97b5b2925db8f5791e5e9969a8a5c7eac096aeb24b7afe",
  new "resume_auth": "a9b988c3c6c605a689c3b1b4bfb2ba5aeb6cb7423f899c10f5c5a9e096cdedcb",
MOVED tests/test_run_service_crash_matrix.py 1977 SEAL_RESEALED_SHA256 p67_crash_digest_7
  kind derived key seal_next:spent base-line 1977
  old "spent": "88d882b45791e3668d0ec983e5eaa9dc4b37d663a34fb5fb7f4f7d037041e324",
  new "spent": "8dff13ea2f50381c236e2032a118c30c31dbcfaf6d900b2e42b6e50d5b1df08c",
MOVED tests/test_run_service_crash_matrix.py 1978 SEAL_RESEALED_SHA256 p67_crash_digest_3
  kind derived key seal_next:race base-line 1978
  old "race": "51d3a3c2cf70b075ede475f54b06e45a4c8d2f4d6422ae9038a3c18e13a796e8",
  new "race": "04eedb639563ad37c7eee860adc23ec8033b77deea5d5fb27594df5562ade038",
MOVED tests/test_run_service_crash_matrix.py 2758 FRESH_FAILED_ENVELOPES p67_crash_digest_8
  kind derived key fresh:assembly_changed base-line 2758
  old "fb809aca26dfb02a96499b5524912c9becc5db7c83bd0ee317c43f22dd34c595",
  new "5c7db6b231ad39f30b14ac1ada1c76a4886cdf5f1060fa7d1ef14a57de2dd381",
MOVED tests/test_run_service_crash_matrix.py 2766 FRESH_FAILED_ENVELOPES p67_crash_digest_9
  kind derived key fresh:assembly_refused base-line 2766
  old "4521ba7eb1b15c5bacd740afa60be89bb5c8f8acc27bcf4c54bcc236b1d6b82c",
  new "5f407891f80a4f7c1f76c6b6b65a62f050b57316ef4a1e333c3423138ae37a52",
MOVED tests/test_run_service_crash_matrix.py 2774 FRESH_FAILED_ENVELOPES p67_crash_digest_8
  kind derived key fresh:bound_changed base-line 2774
  old "fb809aca26dfb02a96499b5524912c9becc5db7c83bd0ee317c43f22dd34c595",
  new "5c7db6b231ad39f30b14ac1ada1c76a4886cdf5f1060fa7d1ef14a57de2dd381",
MOVED tests/test_run_service_crash_matrix.py 2782 FRESH_FAILED_ENVELOPES p67_crash_digest_10
  kind derived key fresh:package_refused base-line 2782
  old "7e34ed5a35f18c7167a5ed81992559cfee3304154840edace410f08d910208bf",
  new "d2fe809ee506c2d04a96b12dc55421e652a9b912a42d5a8efd3c376182025f53",
MOVED tests/test_run_service_crash_matrix.py 2790 FRESH_FAILED_ENVELOPES p67_crash_digest_11
  kind derived key fresh:raised base-line 2790
  old "57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499",
  new "7f3088332a78046e5f54421329de7e53f90fd27fc88809c366d12034add638f8",
MOVED tests/test_run_service_crash_matrix.py 2797 FRESH_FAILED_RESEALED_SHA256 p67_crash_digest_12
  kind derived key fresh_next:assembly_changed base-line 2797
  old "assembly_changed": "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
  new "assembly_changed": "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
MOVED tests/test_run_service_crash_matrix.py 2798 FRESH_FAILED_RESEALED_SHA256 p67_crash_digest_13
  kind derived key fresh_next:assembly_refused base-line 2798
  old "assembly_refused": "4f2509a4a98d5141426c925bc4dda6197741be1def3e5c334e682b2242493662",
  new "assembly_refused": "bab8dae4b3a618d89706d08f97148b277d2f5334cee4ebbe583c4679ca2d4ebd",
MOVED tests/test_run_service_crash_matrix.py 2799 FRESH_FAILED_RESEALED_SHA256 p67_crash_digest_12
  kind derived key fresh_next:bound_changed base-line 2799
  old "bound_changed": "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
  new "bound_changed": "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
MOVED tests/test_run_service_crash_matrix.py 2800 FRESH_FAILED_RESEALED_SHA256 p67_crash_digest_12
  kind derived key fresh_next:package_refused base-line 2800
  old "package_refused": "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
  new "package_refused": "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
MOVED tests/test_run_service_crash_matrix.py 2801 FRESH_FAILED_RESEALED_SHA256 p67_crash_digest_12
  kind derived key fresh_next:raised base-line 2801
  old "raised": "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
  new "raised": "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
MOVED tests/test_run_service_crash_matrix.py 3436 CROSSTALK_TERMINAL_SHA256 p67_crash_digest_3
  kind derived key crosstalk base-line 3436
  old "51d3a3c2cf70b075ede475f54b06e45a4c8d2f4d6422ae9038a3c18e13a796e8"
  new "04eedb639563ad37c7eee860adc23ec8033b77deea5d5fb27594df5562ade038"
MOVED tests/test_run_service_crash_matrix.py 3895 EXTRA_SEAL_ENVELOPES p67_crash_digest_12
  kind derived key extra:verify_failed base-line 3895
  old "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
  new "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
MOVED tests/test_run_service_crash_matrix.py 3903 EXTRA_SEAL_ENVELOPES extra_resume_seal
  kind gen1 key terminal_sha256 base-line 3891
  old "72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96",
  new "e39da8362f309e34ab36d4e5a8f9c913b952ed5b5194df48f23e7760632e8479",
MOVED tests/test_run_service_crash_matrix.py 3911 EXTRA_SEAL_ENVELOPES p67_crash_digest_1
  kind derived key extra:finish_blocked base-line 3911
  old "da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a",
  new "2588b7771340eb0596e3312d5f29bdd0f2c837744ee2ecbb4d11f6d5f62d6f37",
MOVED tests/test_run_service_crash_matrix.py 3919 EXTRA_SEAL_ENVELOPES p67_crash_digest_11
  kind derived key extra:finish_failed base-line 3919
  old "57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499",
  new "7f3088332a78046e5f54421329de7e53f90fd27fc88809c366d12034add638f8",
MOVED tests/test_run_service_crash_matrix.py 3971 EXTRA_SEAL_NEXT extra_next_83
  kind gen1 key terminal_sha256 base-line 3959
  old "f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6",
  new "aa4af9af4f9de4b2e7362ee0ccc2b57f5412916f8c77141927fc00b14f7ee8ce",
MOVED tests/test_run_service_crash_matrix.py 3977 EXTRA_SEAL_NEXT p67_crash_digest_12
  kind derived key extra_next:84 base-line 3977
  old "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
  new "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
MOVED tests/test_run_service_crash_matrix.py 3983 EXTRA_SEAL_NEXT p67_crash_digest_12
  kind derived key extra_next:85 base-line 3983
  old "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
  new "5308faec6481eb4b597fa12b827ff4d0345fbb65724d1b9a89f79bc38ace23aa",
MOVED tests/test_run_service_crash_matrix.py 3998 EXTRA_SEAL_NEXT extra_next_87
  kind gen1 key terminal_sha256 base-line 3986
  old "f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6",
  new "aa4af9af4f9de4b2e7362ee0ccc2b57f5412916f8c77141927fc00b14f7ee8ce",
MOVED tests/test_run_service_crash_matrix.py 4004 EXTRA_SEAL_NEXT p67_crash_digest_14
  kind derived key extra_next:88 base-line 4004
  old "fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53",
  new "dfe9cef0cefa296ccfd1044cb2b6f7ef808a09e579d81f3728b7e942e39716c9",
MOVED tests/test_run_service_crash_matrix.py 4010 EXTRA_SEAL_NEXT p67_crash_digest_14
  kind derived key extra_next:89 base-line 4010
  old "fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53",
  new "dfe9cef0cefa296ccfd1044cb2b6f7ef808a09e579d81f3728b7e942e39716c9",
MOVED tests/test_run_service_crash_matrix.py 4016 EXTRA_SEAL_NEXT p67_crash_digest_14
  kind derived key extra_next:90 base-line 4016
  old "fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53",
  new "dfe9cef0cefa296ccfd1044cb2b6f7ef808a09e579d81f3728b7e942e39716c9",
MOVED tests/test_run_service_crash_matrix.py 4022 EXTRA_SEAL_NEXT p67_crash_digest_14
  kind derived key extra_next:91 base-line 4022
  old "fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53",
  new "dfe9cef0cefa296ccfd1044cb2b6f7ef808a09e579d81f3728b7e942e39716c9",
MOVED tests/test_run_service_crash_matrix.py 4028 EXTRA_SEAL_NEXT p67_crash_digest_15
  kind derived key extra_next:92 base-line 4028
  old "93d8fc4733e41bfa5e47efeb07232242b3bd413a760f0ed8ded935a03f57474a",
  new "cdf913c2dc93d3d6053f1ecd395e7363285c54f3436c368b85572ae3beecdc4d",
MOVED tests/test_run_service_crash_matrix.py 4034 EXTRA_SEAL_NEXT p67_crash_digest_15
  kind derived key extra_next:93 base-line 4034
  old "93d8fc4733e41bfa5e47efeb07232242b3bd413a760f0ed8ded935a03f57474a",
  new "cdf913c2dc93d3d6053f1ecd395e7363285c54f3436c368b85572ae3beecdc4d",
MOVED tests/test_run_service_crash_matrix.py 4040 EXTRA_SEAL_NEXT p67_crash_digest_16
  kind derived key extra_next:94 base-line 4040
  old "7739e668a38802ffebf0138554fa019fc00caaf6ed35b38c787ca4ced1b9a8a1",
  new "008d3e352f958a8d7521b65bdac21ffc8d3ecee75f39e16a7382f44271186f53",
MOVED tests/test_run_service_crash_matrix.py 4046 EXTRA_SEAL_NEXT p67_crash_digest_16
  kind derived key extra_next:95 base-line 4046
  old "7739e668a38802ffebf0138554fa019fc00caaf6ed35b38c787ca4ced1b9a8a1",
  new "008d3e352f958a8d7521b65bdac21ffc8d3ecee75f39e16a7382f44271186f53",
MOVED tests/test_run_service_crash_matrix.py 4052 EXTRA_SEAL_NEXT extra_next_96
  kind gen1 key terminal_sha256 base-line 4040
  old "f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6",
  new "aa4af9af4f9de4b2e7362ee0ccc2b57f5412916f8c77141927fc00b14f7ee8ce",
MOVED tests/test_run_service_crash_matrix.py 4058 EXTRA_SEAL_NEXT extra_next_97
  kind gen1 key terminal_sha256 base-line 4046
  old "f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6",
  new "aa4af9af4f9de4b2e7362ee0ccc2b57f5412916f8c77141927fc00b14f7ee8ce",
MOVED tests/test_run_service_crash_matrix.py 4064 EXTRA_SEAL_NEXT extra_next_98
  kind gen1 key terminal_sha256 base-line 4052
  old "72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96",
  new "e39da8362f309e34ab36d4e5a8f9c913b952ed5b5194df48f23e7760632e8479",
MOVED tests/test_run_service_crash_matrix.py 4070 EXTRA_SEAL_NEXT extra_next_99
  kind gen1 key terminal_sha256 base-line 4058
  old "72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96",
  new "e39da8362f309e34ab36d4e5a8f9c913b952ed5b5194df48f23e7760632e8479",
MOVED tests/test_run_service_crash_matrix.py 4076 EXTRA_SEAL_NEXT extra_next_100
  kind gen1 key terminal_sha256 base-line 4064
  old "72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96",
  new "e39da8362f309e34ab36d4e5a8f9c913b952ed5b5194df48f23e7760632e8479",
MOVED tests/test_run_service_crash_matrix.py 4082 EXTRA_SEAL_NEXT p67_crash_digest_1
  kind derived key extra_next:101 base-line 4082
  old "da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a",
  new "2588b7771340eb0596e3312d5f29bdd0f2c837744ee2ecbb4d11f6d5f62d6f37",
MOVED tests/test_run_service_crash_matrix.py 4088 EXTRA_SEAL_NEXT p67_crash_digest_1
  kind derived key extra_next:102 base-line 4088
  old "da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a",
  new "2588b7771340eb0596e3312d5f29bdd0f2c837744ee2ecbb4d11f6d5f62d6f37",
MOVED tests/test_run_service_crash_matrix.py 4094 EXTRA_SEAL_NEXT p67_crash_digest_11
  kind derived key extra_next:103 base-line 4094
  old "57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499",
  new "7f3088332a78046e5f54421329de7e53f90fd27fc88809c366d12034add638f8",
MOVED tests/test_run_service_crash_matrix.py 4100 EXTRA_SEAL_NEXT p67_crash_digest_11
  kind derived key extra_next:104 base-line 4100
  old "57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499",
  new "7f3088332a78046e5f54421329de7e53f90fd27fc88809c366d12034add638f8",
MOVED tests/test_run_service_duplicate.py 179 test_a_duplicate_of_a_sealed_run_returns_the_existing_record duplicate_sealed
  kind gen1 key terminal_sha256 base-line 179
  old "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
  new "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
MOVED tests/test_run_service_entry.py 66 TERMINAL_SHA256 clean_run
  kind gen1 key terminal_sha256 base-line 66
  old TERMINAL_SHA256: Final[str] = "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
  new TERMINAL_SHA256: Final[str] = "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
MOVED tests/test_run_service_entry.py 67 TERMINAL_LENGTH clean_run
  kind gen1 key terminal_length base-line 67
  old TERMINAL_LENGTH: Final[int] = 7374
  new TERMINAL_LENGTH: Final[int] = 7649
MOVED tests/test_run_service_ledger.py 496 test_a_run_publishes_its_ledger_record_before_consumed clean_run
  kind gen1 key terminal_sha256 base-line 496
  old "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
  new "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
MOVED tests/test_run_service_replay.py 61 TERMINAL_LENGTH clean_run
  kind gen1 key terminal_length base-line 61
  old TERMINAL_LENGTH: Final[int] = 7374
  new TERMINAL_LENGTH: Final[int] = 7649
MOVED tests/test_run_service_replay.py 62 TERMINAL_SHA256 clean_run
  kind gen1 key terminal_sha256 base-line 62
  old TERMINAL_SHA256: Final[str] = "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
  new TERMINAL_SHA256: Final[str] = "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
MOVED tests/test_run_service_resume.py 82 TERMINAL_SHA256 resume_finish
  kind gen1 key terminal_sha256 base-line 82
  old TERMINAL_SHA256: Final[str] = "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
  new TERMINAL_SHA256: Final[str] = "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
MOVED tests/test_run_service_retained_seal.py 58 FIXTURE_ONLY_TERMINAL_SHA256 clean_run
  kind gen1 key terminal_sha256 base-line 58
  old "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
  new "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
MOVED tests/test_run_service_terminal.py 84 SEALED_RECORD_SHA256 p67_sealed_record_1
  kind derived key terminal_sha256 base-line 84
  old "2a8d4371f7f4f4b4a935803eddacb0b2c30396aaf992d826b9b609f7ca4308a0"
  new "fa05c129034e865cdaa5e38a9cbb06baf73c1a8cf9613edfbc94dc873bbc0798"
KEY run_id moved 0 unmoved 9
KEY manifest_sha256 moved 0 unmoved 4
KEY manifest_length moved 0 unmoved 1
KEY consumed_sha256 moved 0 unmoved 1
KEY package_sha256 moved 0 unmoved 26
PACKAGE_GOLDEN_MOVED False
KEY terminal_sha256 moved 21 unmoved 0
KEY terminal_length moved 2 unmoved 0
KEY None moved 0 unmoved 1
UNIT_SEALED_RECORD before 9862 2a8d4371f7f4f4b4a935803eddacb0b2c30396aaf992d826b9b609f7ca4308a0 after 10137 fa05c129034e865cdaa5e38a9cbb06baf73c1a8cf9613edfbc94dc873bbc0798
UNIT_SEALED_LENGTH_PIN_IN_TREE True
UNIT_SEALED_SHA_PIN_IN_TREE True
UNCOVERED_LENGTH tests/test_run_service_terminal.py:86 SEALED_RECORD_LENGTH 9862 -> 10137 (no harness site)
MOVED_FILE docs/run_service/TERMINAL_RECORD_GOLDEN.json sites 0 whole True
MOVED_FILE tests/test_run_service_command.py sites 2 whole False
MOVED_FILE tests/test_run_service_crash_matrix.py sites 48 whole False
MOVED_FILE tests/test_run_service_duplicate.py sites 1 whole False
MOVED_FILE tests/test_run_service_entry.py sites 2 whole False
MOVED_FILE tests/test_run_service_ledger.py sites 1 whole False
MOVED_FILE tests/test_run_service_replay.py sites 2 whole False
MOVED_FILE tests/test_run_service_resume.py sites 1 whole False
MOVED_FILE tests/test_run_service_retained_seal.py sites 1 whole False
MOVED_FILE tests/test_run_service_terminal.py sites 1 whole False
MOVED_FILES 10
UNCOVERED 0
```

Harness sites moved: 59, every one a terminal-record digest or length (the KEY lines count the
generation-1 keys; the derived crash-matrix keys name their scenario).
Package golden, every run id, every manifest sha and length, the consumed-record digest and every package_sha256
site: unmoved (R69-01: the package is unchanged).

Ruled hand edits (R69-03, "Admit as ruled hand edits (Recommended)"; no harness producer regenerates them).
69-07 applies them to `tests/test_run_service_terminal.py` under that file's own per-file 69-06 ruling:

HAND tests/test_run_service_terminal.py:86 SEALED_RECORD_LENGTH `SEALED_RECORD_LENGTH: Final[int] = 9862` -> `SEALED_RECORD_LENGTH: Final[int] = 10137` (R69-03)
HAND tests/test_run_service_terminal.py:427 `    assert len(mutations) == 47` -> `    assert len(mutations) == 48` (R69-03)
HAND tests/test_run_service_terminal.py:428 `    assert len({label for label, _record in mutations}) == 47` -> `    assert len({label for label, _record in mutations}) == 48` (R69-03)

Line 86's new value is the measured length of `chain.record_bytes(_sealed())` under the rehearsal
(9862 B `2a8d4371...08a0` -> 10137 B `fa05c129...0798`); lines 427-428 grow by the one `missing:synthetic_controls_label`
mutation that `sorted(terminal.TERMINAL_FIELDS)` adds. No other HAND site was found (static scan of
`tests/test_run_service_terminal.py`, `tests/test_run_service_terminal_gates.py` and the moved modules for a
literal 13, a literal field-name list or set, or a module public-name pin).

## Moved files

| Path | On the Phase 69 seam's existing line | Harness sites | Whole | HAND (R69-03) |
|------|--------------------------------------|---------------|-------|---------------|
| `docs/run_service/TERMINAL_RECORD_GOLDEN.json` | yes | 0 | True | 0 |
| `tests/test_run_service_command.py` | yes | 2 | False | 0 |
| `tests/test_run_service_crash_matrix.py` | yes | 48 | False | 0 |
| `tests/test_run_service_duplicate.py` | yes | 1 | False | 0 |
| `tests/test_run_service_entry.py` | yes | 2 | False | 0 |
| `tests/test_run_service_ledger.py` | yes | 1 | False | 0 |
| `tests/test_run_service_replay.py` | yes | 2 | False | 0 |
| `tests/test_run_service_resume.py` | yes | 1 | False | 0 |
| `tests/test_run_service_retained_seal.py` | yes | 1 | False | 0 |
| `tests/test_run_service_terminal.py` | yes | 1 | False | 3 lines (86, 427, 428) |

## Unmoved seam files

Seam existing-line paths the probe did not move; 69-07 asserts each unchanged by the apply (69-03, 69-04 and 69-05
edit some of them by their own plans, not by the DOUT-01 apply):

- `tests/suite_shards.json`
- `src/hayes_verify/run_service_terminal.py`
- `schemas/run_service_terminal_record.schema.json`
- `tests/test_ems_v2_output_regen.py`
- `tests/test_run_service_terminal_gates.py`

## Expected reds at 69-03

After 69-03's source and schema edit, before any harness edit or apply. Two methods, both recorded verbatim in
`69-02-nodes.txt`:

- Harness nodes: measured in memory. Every `tests/test_ems_v2_output_regen.py` test whose only parameter is `fresh`
  was called over a plain regeneration (all PASSED) and over a label-rehearsed one. Nodes with other parameters
  were not called.

```text
HARNESS test_every_admitted_output_equals_a_fresh_regeneration plain PASSED labelled FAILED(AssertionError)
HARNESS test_the_admission_chain_is_load_bearing plain PASSED labelled FAILED(AssertionError)
HARNESS test_the_fresh_regeneration_check_is_load_bearing plain PASSED labelled PASSED
HARNESS test_the_site_check_accepts_any_subset_of_applied_edits plain PASSED labelled PASSED
HARNESS test_duplicate_site_lines_are_edited_by_position plain PASSED labelled PASSED
HARNESS test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line plain PASSED labelled PASSED
HARNESS test_the_generator_runs_offline_through_the_run_service plain PASSED labelled PASSED
HARNESS test_the_phase_64_tree_is_frozen_from_its_committed_table plain PASSED labelled PASSED
HARNESS test_apply67_writes_only_admitted_ids plain PASSED labelled ERROR(ApplyRefused: X02: the after-bytes 7649 B sha256 c039470a2ee3cc7d are not the 7374 B sha256 6a9c2aa38e3b8783 its r)
HARNESS test_apply67_plans_a_reask_id_only_under_its_reask_record plain PASSED labelled FAILED(AssertionError)
HARNESS test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration plain PASSED labelled FAILED(AssertionError)
```

- `tests/test_ems_v2_output_regen.py::test_apply67_plans_a_reask_id_only_under_its_reask_record`
- `tests/test_ems_v2_output_regen.py::test_apply67_writes_only_admitted_ids`
- `tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration`
- `tests/test_ems_v2_output_regen.py::test_the_admission_chain_is_load_bearing`
- `tests/test_ems_v2_output_regen.py::test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration`

- Seam module nodes: static AST closure from each moved constant (and the golden path constant) through
  module-level names to `test_*` functions, plus the test functions that are themselves sites, plus the
  R69-03 HAND node. The crash-matrix list is an upper bound: shared helpers can over-approximate.

- `tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope`
- `tests/test_run_service_command.py::test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing`
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged`
- `tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files`
- `tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore`
- `tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing`
- `tests/test_run_service_crash_matrix.py::test_each_seal_plant_leaves_every_sibling_source_unchanged`
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only`
- `tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_over_a_restored_case_tree`
- `tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_with_the_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_no_row_is_exempted_from_the_final_event_check_under_r44_106`
- `tests/test_run_service_crash_matrix.py::test_only_the_criteria_writing_faults_leave_the_case_tree_changed`
- `tests/test_run_service_crash_matrix.py::test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106`
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows`
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked`
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_a_row_is_dropped`
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish`
- `tests/test_run_service_crash_matrix.py::test_the_finish_plant_fires_on_every_finish_seal_state_and_the_sited_ones_do_not`
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_a_row_is_dropped`
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish`
- `tests/test_run_service_crash_matrix.py::test_the_pre_ledger_acquisition_exemption_is_row_87_only`
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_a_row_is_dropped`
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish`
- `tests/test_run_service_crash_matrix.py::test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not`
- `tests/test_run_service_crash_matrix.py::test_the_stray_package_finish_is_load_bearing`
- `tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish`
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows`
- `tests/test_run_service_duplicate.py::test_a_duplicate_of_a_sealed_run_returns_the_existing_record`
- `tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows`
- `tests/test_run_service_entry.py::test_a_second_seal_is_refused`
- `tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing`
- `tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing`
- `tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed`
- `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte`
- `tests/test_run_service_replay.py::test_the_terminal_golden_is_independently_consistent`
- `tests/test_run_service_resume.py::test_a_terminal_record_without_its_final_event_is_finished`
- `tests/test_run_service_retained_seal.py::test_a_fixture_only_seal_is_unchanged`
- `tests/test_run_service_terminal.py::test_the_builder_agrees_with_the_schema`
- `tests/test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21`

Total: 5 harness nodes (measured) and 59 seam module nodes (static).

## Expected greens at 69-07

The same nodes, all PASSED after the admitted apply (the regenerated sites, the regenerated
`docs/run_service/TERMINAL_RECORD_GOLDEN.json`, and the three R69-03 HAND lines):

- `tests/test_ems_v2_output_regen.py::test_apply67_plans_a_reask_id_only_under_its_reask_record`
- `tests/test_ems_v2_output_regen.py::test_apply67_writes_only_admitted_ids`
- `tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration`
- `tests/test_ems_v2_output_regen.py::test_the_admission_chain_is_load_bearing`
- `tests/test_ems_v2_output_regen.py::test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration`
- `tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope`
- `tests/test_run_service_command.py::test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing`
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged`
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged`
- `tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files`
- `tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore`
- `tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing`
- `tests/test_run_service_crash_matrix.py::test_each_seal_plant_leaves_every_sibling_source_unchanged`
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only`
- `tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_over_a_restored_case_tree`
- `tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_with_the_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked`
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked`
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_no_row_is_exempted_from_the_final_event_check_under_r44_106`
- `tests/test_run_service_crash_matrix.py::test_only_the_criteria_writing_faults_leave_the_case_tree_changed`
- `tests/test_run_service_crash_matrix.py::test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106`
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows`
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked`
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked`
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_a_row_is_dropped`
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish`
- `tests/test_run_service_crash_matrix.py::test_the_finish_plant_fires_on_every_finish_seal_state_and_the_sited_ones_do_not`
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_a_row_is_dropped`
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish`
- `tests/test_run_service_crash_matrix.py::test_the_pre_ledger_acquisition_exemption_is_row_87_only`
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_a_row_is_dropped`
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish`
- `tests/test_run_service_crash_matrix.py::test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not`
- `tests/test_run_service_crash_matrix.py::test_the_stray_package_finish_is_load_bearing`
- `tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish`
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows`
- `tests/test_run_service_duplicate.py::test_a_duplicate_of_a_sealed_run_returns_the_existing_record`
- `tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows`
- `tests/test_run_service_entry.py::test_a_second_seal_is_refused`
- `tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing`
- `tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing`
- `tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed`
- `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte`
- `tests/test_run_service_replay.py::test_the_terminal_golden_is_independently_consistent`
- `tests/test_run_service_resume.py::test_a_terminal_record_without_its_final_event_is_finished`
- `tests/test_run_service_retained_seal.py::test_a_fixture_only_seal_is_unchanged`
- `tests/test_run_service_terminal.py::test_the_builder_agrees_with_the_schema`
- `tests/test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21`

