# Phase 59 -- EVER-01 verify record

Written by script by the orchestrator (plan 59-03 Task 1). It rules on nothing.

## Disclosures

- The paste came from the developer's own terminal in C:\Users\OMack\ems, not through !, on 2026-11-20 (D59-01).
- It reached this file through the conversation, so it was transcribed through model text. Nothing outside the paste can confirm the bytes (D59-01).
- The clone in the paste is not the clone the tests read: the tests read the sibling clone next to this repository (D59-02).

## Pin

pin: 1544dc19ba235d732c832d1651895550ed5a265d

The paste shows only the abbreviation 1544dc1; the full sha comes from ruling E1 and is tied to the paste by tests/test_ems_v2_pin_copy.py (plan 59-05).

## Figures

paste_bytes: 1264
paste_sha256: 8c4f21a692de629abc1a85b9cd8a9a535e2e96bce407e100f904bd374c6e2bd5
paste_lines: 13

## Results

step_a_validate_at_pin: PASS
step_b_validate_at_87a46d1: PASS
step_c_notice_check: PASS

## The paste (verbatim)

```
(.venv) PS C:\Users\OMack\ems>         python scripts/publish_archive_assessment_applicability_authority_v2.py --validate --at-pin
{"status": "PASS", "mode": "AT_PIN", "deferred": ["PUBLICATION_RECORD_BINDING: the publication record naming this commit is written in the next commit; run plain --validate at the record commit or any later commit to check it"]}
(.venv) PS C:\Users\OMack\ems>         git checkout 87a46d147413bd99e931c71a1ab165eb0903f014
Previous HEAD position was 1544dc1 feat(13-02): publish EMS-AA3 archive applicability authority 2.0.3
HEAD is now at 87a46d1 feat(13-03): record 2.0.3 publication commit
(.venv) PS C:\Users\OMack\ems>         python scripts/publish_archive_assessment_applicability_authority_v2.py --validate
PASS
(.venv) PS C:\Users\OMack\ems>         git checkout feature/ems-aa3-archive-applicability-authority
Previous HEAD position was 87a46d1 feat(13-03): record 2.0.3 publication commit
branch 'feature/ems-aa3-archive-applicability-authority' set up to track 'origin/feature/ems-aa3-archive-applicability-authority'.
Switched to a new branch 'feature/ems-aa3-archive-applicability-authority'
(.venv) PS C:\Users\OMack\ems>         python scripts/build_archive_assessment_demo3_w1_req_001_notice_2_0_3.py --validate
PASS
```
