# Phase 21 -- Contracts Decision Record (CONTRACT-04)

**What this is.** Seven decision items behind the three DEMO-1A contracts (`21-01`..`21-04`): the
EMS commit pin, the fixture source marker, the volatile-field allowlist, the golden and ignored
package locations with their sweep coverage, the frozen Wave 2D `contracts/` bundle reference,
origin/main reuse for the contracts, and the canonical JSON form. This record **proposes and
chooses nothing**. Every recommendation below is the agent's own judgment, prepared for the
developer's review -- never a developer ruling, never an approval, never a default.

The three contracts (`schemas/demo1a_target_contract.schema.json`,
`schemas/demo1a_supported_control_profile.schema.json`,
`schemas/demo1a_assessment_package.schema.json`) were drafted against the recommendations named
below (D21-13). If the developer's ruling at the `21-08` blocking checkpoint picks a different
alternative for any item, D21-11 governs: an in-phase gap-closure plan revises only the affected
parts, and a new checkpoint asks about exactly those parts. Approved parts stay approved and are
not re-asked.

**Rulings live only in `21-CHECKPOINT-CONTRACTS-REVIEW.md`.** Every item's `### Ruling` section
below is a pointer to that file, never a recorded decision. This record contains no developer
ruling, no approval and no default -- an unruled item is the correct, honest state of every row
here until the checkpoint is performed.

## D1 — EMS commit pin

**Decision ids:** D21-14

### Alternatives

- **A1:** pin the re-measured `../ems` HEAD commit (committed objects only)
- **A2:** request a tagged release from EMS governance and pin nothing until it exists

**Excluded, not offered:** EMS working-tree state and candidate records. Neither supplies the
exact, reproducible commit identity a pin requires, and start ruling Q12 requires the pin to be
re-measured and developer-confirmed, never taken from an uncommitted state.

### Measured facts

- `../ems` HEAD, re-measured at execution time: `62a8955dc28d9458cd1167fad314926e057c31fc` [measured: `git -C ../ems rev-parse HEAD`, 2026-09-17]
- `../ems` branch: `feature/ems-aa3-archive-applicability-authority` [measured: `git -C ../ems rev-parse --abbrev-ref HEAD`, 2026-09-17]
- `../ems` carries no exact tag at this HEAD; the command exits non-zero with a "no tag exactly matches" message [measured: `git -C ../ems describe --tags --exact-match HEAD`, 2026-09-17]
- `../ems` commit date at this HEAD: `2026-08-17T11:25:14-04:00` [measured: `git -C ../ems log -1 --format=%cI HEAD`, 2026-09-17]
- `../ems` dirty-path count at execution time: 116, from a read-only, lock-free status read that writes nothing to `../ems` [measured: `git --no-optional-locks -C ../ems status --porcelain`, 2026-09-17]
- Every figure above is unchanged from the context-only figures recorded at discussion time -- same HEAD, same branch, no exact tag either time, same 116 dirty paths -- so nothing in `../ems` moved between discussion time and this execution [measured: comparison against 21-07-PLAN.md's own "Context-only figures" paragraph and 21-CONTEXT.md's D21-14, 2026-09-17]
- Only committed objects at the pinned commit would ever be read by any DEMO-1A code consuming this pin; no DEMO-1A module reads `../ems`'s working tree or its untracked candidate `new_repository_onboarding_*_authority.json` files [cited: .planning/research/SUMMARY.md:77]

### Agent recommendation

**Recommended alternative:** A1 — pin `../ems` HEAD `62a8955dc28d9458cd1167fad314926e057c31fc`

This is the agent's own recommendation, not a developer ruling. A1 is proposed because a Git
commit is immutable and already exists at the measured, re-confirmed HEAD above; A2 has no commit
to pin today, so choosing it would leave DEMO-1A's authority source undetermined rather than
merely deferred. The developer decides at the `21-08` checkpoint.

### Ruling

Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § D1. Not recorded here.

## D7 — Canonical JSON form

**Decision ids:** D21-05, D21-05a

### Alternatives

- **A1:** `aa4_run_record_sink.serialize_record`'s form -- `indent=2`, `sort_keys=True`, default `ensure_ascii`, one trailing LF
- **A2:** `demo1a_reconciliation.write_record`'s form -- `indent=2`, `sort_keys=False`, `ensure_ascii=False`, one trailing LF

### Measured facts

- `aa4_run_record_sink.serialize_record` is `json.dumps(record, indent=2, sort_keys=True) + "\n"` [cited: src/hayes_verify/aa4_run_record_sink.py:101-109]
- `demo1a_reconciliation.write_record` writes `json.dump(record, handle, indent=2, sort_keys=False, ensure_ascii=False)` plus one trailing `"\n"` [cited: src/hayes_verify/demo1a_reconciliation.py:1791-1793]
- Over `{"b": 1, "a": "é", "c": [2, 1]}`, the two forms produce different bytes: A1's bytes sha256 is `cb154cd545467b7856f012dcbbe2e78441ff66ce23f3a521e4d6a3173830f350`, A2's bytes sha256 is `d7752182b9ff370b05e921a1e856b33625a1a79997b26b6786395a63d4ae7347` [measured: bound-interpreter one-liner calling serialize_record and the write_record form over the same dict, 2026-09-17]
- Rebuilding the same document with reversed key insertion order (`{"c": [2, 1], "a": "é", "b": 1}`) reproduces A1's bytes exactly but changes A2's bytes -- A1 is insertion-order independent, A2 is not [measured: bound-interpreter one-liner rebuilding the document with reversed key order and comparing both forms' bytes, 2026-09-17]
- origin/main's `contract_hashing.py` (`SHA256_CANONICAL_TEXT_V1`) strips a UTF-8 BOM and canonicalises `\r\n`/`\r` to `\n`, but performs no JSON key-ordering step of any kind -- it settles neither side of this choice [measured: `git cat-file -p ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/contract_hashing.py`, 2026-09-17]
- `demo1a_contracts.canonical_json_bytes` already delegates to `aa4_run_record_sink.serialize_record` (A1's form), drafted against this item's recommendation per D21-05a [cited: src/hayes_verify/demo1a_contracts.py]
- `schemas/demo1a_assessment_package.schema.json` already pins `canonical_json_form` to the const `JSON_SORT_KEYS_INDENT_2_LF` in every package [cited: schemas/demo1a_assessment_package.schema.json:125]

### Agent recommendation

**Recommended alternative:** A1 — `aa4_run_record_sink.serialize_record`'s `sort_keys=True` form

This is the agent's own recommendation, not a developer ruling. A1 is this repository's
established determinism idiom and the only one of the two measured forms that is insertion-order
independent (measured above): reversing the input's key order changes A2's bytes but reproduces
A1's exactly, which is what "canonical" needs to mean for a digest computed over it. `21-01` and
`21-03` were already drafted against A1 per D21-05a; A2 is named as the sole other
in-repository serializer, not because it is competitive on the facts measured here. The developer
decides at the `21-08` checkpoint; if the ruling picks A2 instead, D21-11 governs the revision.

### Ruling

Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § D7. Not recorded here.
