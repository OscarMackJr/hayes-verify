# Lane A — `read_text` triage

Required by `LaneA.md` § 1 ("The sweep — the part WR-02 skipped"): every `read_text` site triaged,
each marked converted or kept-with-reason. Produced by AST walk over `tests/**/*.py`, not by eye.

**Measured at `7a89a5aead`, before this lane's changes:** 125 lines mentioning `read_text`. The
audit's "126 across 33 files" was a grep line count including comments and prose; the AST-verified
figure is **110 actual call sites across 32 files**, plus 15 comment/prose mentions.

## Verdicts

| Verdict | Sites | Meaning |
|---|---|---|
| **CONVERT** | **2** | The surrounding assertion makes a claim about bytes. `read_text` defeats it. |
| KEEP — parse-only | 24 | `json.loads(p.read_text(...))` and friends. Universal-newline translation cannot change the parsed object. |
| KEEP — containment / scanner | 84 | Substring, regex, or pattern-offender scans over prose documents. See § Why scanners keep normalising. |

## The two conversions

| Site | Function | Why it had to convert |
|---|---|---|
| `tests/test_aa4_run_orchestration.py:640` | `test_no_reserved_fixture_prefix_leaked_into_the_golden_record` | Asserts `"\r" not in text`. Text mode strips CR first, so the arm could not fire. **N2** |
| `tests/test_aa4_suite_structural_map.py:106` | `test_structural_map_matches_the_golden_byte_for_byte` | Compares an LF generator build against the committed golden under a name promising a byte comparison. **N1** |

Both are now `read_bytes().decode("utf-8")`, both carry a comment naming the mechanism and the
measured pre-fix state, and both ship a permanent negative control.

**The audit's N1/N2 identification was exactly right.** The sweep found no third `read_text` site
making a byte claim. It did find a second axis the audit did not name — see § The second axis.

## Why scanners keep normalising

Six sites reached manual review on marker heuristics and were kept deliberately, not by default:

| Site | Kept because |
|---|---|
| `test_aa4_run_record_sink.py:219` | Substring containment on a file the sink just wrote to `tmp_path`. No checkout translation is involved and no byte claim is made. The `sha256` marker came from an unrelated neighbouring assertion. |
| `test_d8_closure_records.py:324` | `real_text` is split and substring-compared to build tamper variants. The neighbouring line already uses `read_bytes()` for the JSON — the file is consistent, not confused. |
| `test_d8_closure_records.py:660`, `:670` | `_contains_request_template` and `_grantee_offenders` are **forbidden-pattern scanners**. |
| `test_d8_closure_structural_map.py:109` | `json.loads(... read_text("utf-8-sig"))` — parse-only. |
| `test_d8_closure_structural_map.py:141` | A comment, not a call site: the WR-02 explanation itself. |

The scanner cases carry a real design point, and converting them would be a regression:

> A gate that asserts **bytes** must read bytes. A scanner that hunts a **forbidden pattern** should
> keep universal-newline normalisation, because normalisation makes it *stricter*: a stray `\r`
> before a line ending can break a `$`-anchored or line-oriented match and let a real offender
> through. `read_bytes()` there would make the scanner laxer while looking more rigorous.

"Convert every `read_text`" would have been the wrong sweep. The rule is about the claim, not the call.

## The second axis — found by the sweep, not fixed by it

`read_text` is one half of the shape. The other half is **which artifacts are pinned in
`.gitattributes`**, and that half is why N1 and N2 both needed more than a one-line change:

| Artifact | Blob | Checkout (fresh worktree, `core.autocrlf=true`) | Pinned before |
|---|---|---|---|
| `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` | 0 CRLF / 172 LF | **172 CRLF** | no |
| `tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json` | 0 CRLF / 67 LF | **67 CRLF** | no |
| `schemas/aa4_d8_closure_record.json` | LF | LF | yes — WR-02 |

Both are now pinned `-text`. The audit's claim that "Phase 4's golden is pure LF so nothing is wrong
today" is true **only of the primary working tree**, where the file happens to be LF on disk. It is
not true of a fresh checkout, and the difference is invisible until a gate reads bytes.

**Unresolved and out of Lane A's scope:** the same axis breaks five tests on any clean Windows
checkout of this repository, independently of `read_text`. Recorded in the lane summary with
measurements; it needs its own lane rather than a silent expansion of this one.
