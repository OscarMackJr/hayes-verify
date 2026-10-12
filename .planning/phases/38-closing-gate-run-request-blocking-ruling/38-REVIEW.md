---
phase: 38-closing-gate-run-request-blocking-ruling
reviewed: 2026-10-12T00:00:00Z
depth: deep (gate path), standard (elsewhere)
files_reviewed: 25
files_reviewed_list:
  - tests/demo3_fixture_run_comparison_builder.py
  - tests/demo3_run_request_imports.py
  - tests/demo3_run_request_endpoints.py
  - tests/demo3_run_request_builder.py
  - tests/demo3_run_request_draft.py
  - tests/demo3_run_request_gate.py
  - tests/demo3_run_request_packet.py
  - tests/demo3_run_request_ruling_builder.py
  - tests/test_demo3_live_reachable_rule.py
  - tests/test_demo3_run_request.py
  - tests/test_demo3_run_request_draft.py
  - tests/test_demo3_run_request_endpoints.py
  - tests/test_demo3_run_request_gate.py
  - tests/test_demo3_run_request_packet.py
  - tests/test_demo3_run_request_ruling_builder.py
  - tests/test_demo3_run_request_hygiene.py
  - docs/demo3/RUN_AUTHORIZATION_REQUEST.json
  - docs/demo3/RUN_AUTHORIZATION_REQUEST.schema.json
  - docs/demo3/RUN_AUTHORIZATION_REQUEST.md
  - docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md
  - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-REVIEW-PACKET.md
  - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md
findings:
  critical: 0
  warning: 8
  info: 7
  total: 15
status: issues_found
---

# Phase 38: Code Review Report (pre-checkpoint)

**Reviewed:** 2026-10-12
**Depth:** deep on the gate path (gate, ruling builder, endpoints, imports), standard elsewhere
**Status:** issues_found

## Summary

No Critical finding. I looked hard for a path by which a ruling could be mis-recorded, forged,
inferred, overwritten, or built without being given, and did not find one. What I confirmed by probe:

- `decode_notes(encode_notes(x)) == x` held for every string tried (empty/NUL/control raise
  `NotesNotRepresentableError` and are never edited), including whitespace-only, CR, CRLF, 100 000
  characters, the grammar's own marker texts, `## OWNER`, `### Developer Ruling`, and a quoted
  `**Option selected (verbatim):**` line; a 200 000-string random fuzz over
  backslash/quote/space/`s`/`n`/`r`/`t`/newline/CR/tab/NBSP found 0 failures and no raw CR or LF in any
  encoded body. Typed text cannot add a heading or a ruling line, because it is stored escaped on one line.
- `apply_answers` fills only named items and refuses a ruled item; `Other` on REQUEST reads `NOT_RULED`.
- A wrong label, an altered question, and an unasked-but-ruled item are each reported by
  `asked_item_problems`/`record_problems`.
- The committed checkpoint record equals `render_checkpoint_skeleton()` byte for byte (NOT_PERFORMED,
  `record_problems == []`), and the committed packet equals `render_review_packet(...)` byte for byte.
- The `observed_reason` change in `demo3_fixture_run_comparison_builder.py` is sound: an
  EMS_AUTHORITY result holding any applicability stop code now reads `value False`, reason `first`.

The Warnings below are real defects with a bounded effect. The two with the most reach are
CR38-W1 (a bound owner statement is not the typed words) and CR38-W2/W3 (two "fails closed"
claims are broader than the code).

Probes were read-only, in-memory, from scripts kept in the session scratchpad outside the repository.
No repository path was written, no pytest run.

## Warnings

### CR38-W1: the bound draft carries the escaped form, not the developer's typed words (CONFIRMED by probe)

**File:** `tests/demo3_run_request_ruling_builder.py:_item_entry` (lines 105-128) and `_slot_row` (line 162)
**Issue:** `_item_entry` takes `notes = g.free_text_notes(...)`, which is the escaped body
(`BACKSLASH_ESCAPED_V1`), and stores it as `free_text_notes_verbatim`. `_slot_row` then passes that
same escaped string to `draft.bind_slots` for TARGET, SHA and OWNER. The bound draft therefore
contains escape sequences where the developer typed ordinary characters.
Probe (OWNER typed ` I approve "this"`, TARGET typed ` he said "approve"\ `): the bound
`text_lines` read `... against \she said \"approve\"\\\s at 42aa..., owner approval evidenced by
"\sI approve \"this\""`; the slot `value` is `\sI approve \"this\"`.
The `free_text_notes_verbatim` field is covered by the declared `notes_encoding`, but the bound
draft is not: it presents `\s`, `\"` and `\\` as if they were the owner's words, in exactly the slot
(`owner approval evidenced by "..."`) that the v4.1 amendment fills with a verbatim statement.
Unaffected: statements with no quote, backslash, tab, or leading/trailing space.
**Fix:** In `_slot_row`, bind `g.decoded_notes(text, item)` (the decoded text), not the escaped
field; carry the decoded string through `_item_entry` as a separate private value, keep
`free_text_notes_verbatim` as the escaped form. Add a test whose typed text contains `"`, `\` and a
leading space and assert the bound `text_lines` contains that text unchanged. Also refuse or flag a
decoded value that is not representable on one draft line.

### CR38-W2: `read_allowlist` does not "fail closed on every node it does not know" (CONFIRMED by probe)

**File:** `tests/demo3_run_request_endpoints.py:_assignments` (lines 52-63) and `read_allowlist` (lines 130-142)
**Issue:** The reader sees only top-level `Assign` with one target and top-level `AnnAssign`. Any other
form that changes `ALLOWED_HTTP_METHODS` or `RULED_URL_PATTERNS` is skipped silently. Probe: appended
to the real transport text, each of these was ACCEPTED and the reader still reported methods `['GET']`
and 4 templates: `ALLOWED_HTTP_METHODS |= frozenset({"POST"})`; `ALLOWED_HTTP_METHODS = _X =
frozenset({"GET","POST"})`; `ALLOWED_HTTP_METHODS, _Y = frozenset({"GET","POST"}), 1`;
`RULED_URL_PATTERNS += (re.compile(...),)`; the same assignment under `if True:`; inside a function
with `global`; and `globals()["ALLOWED_HTTP_METHODS"] = ...`. Only a plain second top-level binding is
refused. The reader can therefore report a narrower allowlist than the transport source has. The planted
set in `test_the_reader_fails_closed_on_an_unknown_node` (11 shapes) contains none of these.
Mitigation that limits the effect today: `test_the_transport_digest_is_bound` pins the transport's
sha256 and the HEAD blob, so a changed transport is noticed by digest; the reader is not the only line.
**Fix:** Walk the whole module with `ast.walk`; refuse (raise `AllowlistUnreadableError`) any
`AugAssign`/`AnnAssign`/`Assign`/`Delete`/`NamedExpr` whose target names or contains one of the
pinned names outside the single top-level binding, any `global` statement naming them, any
`Subscript`/`Attribute` store to them, and any call of `globals`/`vars`/`setattr`. Extend
`UNKNOWN_SOURCES` with each shape above so the test proves the refusal.

### CR38-W3: the import-closure predicate has gaps its tests do not show (CONFIRMED by probe)

**File:** `tests/demo3_run_request_imports.py:import_problems` (lines 72-97), `_resolve` (49-57), `NETWORK_HEADS` (13-26)
**Issue:** Confirmed with a scratch tree outside the repository:
1. Dynamic-call detection runs only for the root module (`if here == module_path`). A sibling reached
   through the closure containing `__import__("socket")` reports `[]`.
2. `NETWORK_HEADS` lacks `urllib3`, `aiohttp`, `xmlrpc`, `poplib`, `imaplib`, `nntplib`, `socketserver`,
   `selectors`, `websockets`, `paramiko`, `pycurl`, `ctypes`. `import urllib3`, `import aiohttp`,
   `import xmlrpc.client` and `os.system("curl x")` in a sibling all report `[]`.
3. Only `X.py` files are followed. A package (`hayes_verify/pk/__init__.py` with `import socket`) reached by
   `from hayes_verify import pk` reports `[]`. `src/hayes_verify` has real subpackages
   (`evaluator_families`, `pilots`) that this predicate never enters.
4. Aliasing defeats name matching: `from importlib import import_module as q; q("socket")` and
   `f = __import__; f("socket")` report `[]` (only a direct `__import__`/`import_module` name or
   attribute call is seen, and only in the root module).
5. A relative import of level 2 or more resolves against `here.parent` only.
What it does catch (also confirmed): an import inside a function, `importlib.import_module` in the
root module, and a direct `urllib`/`socket` import in a closure file. The phase's "no network-capable
import" claim (T-38 rows citing this predicate) is therefore a closure check over a short denylist, not
a proof. Today's tree is clean by reading, so no live defect.
**Fix:** Run `_dynamic_calls` on every visited module; resolve package directories
(`__init__.py` and `pkg/mod.py`); extend `NETWORK_HEADS`/`PROCESS_HEADS` (add `os` calls `system`/`popen`/`exec*`,
`ctypes`, the heads above); flag a bare reference to `__import__`/`import_module` (not only a call).
Add plant legs for items 1 to 4 so the predicate is shown to fire.

### CR38-W4: `checkpoint_state` reads an empty or truncated record as PERFORMED (CONFIRMED by probe)

**File:** `tests/demo3_run_request_gate.py:checkpoint_state` (lines 784-795)
**Issue:** `NOT_PERFORMED` requires every item to have a heading and a sentinel body; anything else is
`PERFORMED`. Probe: `checkpoint_state("")` is `PERFORMED`; a record cut before the last item heading is
`PERFORMED` (with `asked_item_problems` reporting the missing heading). The state names a
developer-ruled checkpoint, yet it is reached with zero rulings present. No path reads this as approval
(the ruling builder raises `CheckpointMalformedError`, `write_skeleton` refuses to overwrite), so the
effect is bounded, but any caller that tests only `checkpoint_state == "PERFORMED"` as "the developer
has ruled" (CLAUDE.md § Human checkpoints: "If a checkpoint has not been performed, the correct record
is that it has not been performed") is satisfied by a damaged file.
**Fix:** Return a third value (`MALFORMED`) when a heading is missing or duplicated or a ruling line
lies outside a body, and `PERFORMED` only when at least one item holds a well-formed ruled body.
Update `build_ruling_record` and the tests that assert the two-value contract.

### CR38-W5: `_check_date` accepts a trailing newline and impossible dates (CONFIRMED by probe)

**File:** `tests/demo3_run_request_gate.py:_check_date` (lines 830-835), `_DATE_RE` (line 450)
**Issue:** `^\d{4}-\d{2}-\d{2}$` matches before a trailing `\n`, and `int("12\n")` parses, so
`asked_on="2026-10-12\n"` is accepted and written into the provenance line, splitting it:
`...in the main session on 2026-10-12\n; not relayed through any subagent.` Probe confirmed; the
resulting text is then reported by `record_problems` as `TARGET: ruling body carries a line outside its
three-line grammar`, so the orchestrator's mandated `record_problems == []` gate (38-10 step 6) would
stop it, but `apply_answers` itself advertises "refuses before changing anything" and does not.
`2026-02-31` is also accepted (`day <= 31` for every month; `record_problems` returned `[]`), so a
provenance date that never existed is recorded as the date the developer was asked.
**Fix:** `re.fullmatch(r"\d{4}-\d{2}-\d{2}", asked_on)` and `datetime.date.fromisoformat(asked_on)`
(which also refuses non-calendar dates). Add `"2026-10-12\n"` and `"2026-02-31"` to the refusal cases
in `test_apply_answers_refuses_what_was_not_given`.

### CR38-W6: several `..._is_load_bearing` legs disarm a whole function, so the "blind" half cannot fail (reading only)

**File:** `tests/test_demo3_run_request_hygiene.py:test_each_file_check_is_load_bearing` (lines 540-558);
`tests/test_demo3_run_request_gate.py:test_the_ruling_overwrite_refusal_is_load_bearing` (880-893),
`test_the_performed_state_reading_is_load_bearing` (896-902); `tests/test_demo3_run_request_ruling_builder.py:test_the_unperformed_refusal_is_load_bearing` (336-343)
**Issue:** These replace the entire predicate (`lambda ...: True`, `checkpoint_state -> "NOT_PERFORMED"/"PERFORMED"`,
`_item_bodies -> all sentinels`) and then assert the check no longer fires. That is true by
construction of the substitution; it shows the dispatch reaches the function, not that the specific
rule inside it (a sub-condition of `_shape_holds_38`, the overwrite guard inside `write_skeleton`,
the heading/misplaced-line terms inside `checkpoint_state`) is what catches the planted fault. The
armed leg (planted fault is reported) is a genuine positive control. By contrast
`test_notes_quote_escape_is_load_bearing`, `test_ruled_item_is_never_overwritten_is_load_bearing`
(`_is_unruled`), `test_free_text_never_maps_onto_an_option_is_load_bearing`,
`test_the_stop_rule_is_load_bearing` and `test_the_packet_text_selection_is_load_bearing` blind the one
named rule and then see it again; those hold.
**Fix:** Blind the narrow unit (for example `_heading_problem` and `_misplaced_ruling_problems` separately
for `checkpoint_state`; the overwrite condition's `asked_item_problems` term for `write_skeleton`),
or rename the whole-function legs to what they prove ("is reached through").

### CR38-W7: the build path does not run `record_problems` (reading only)

**File:** `tests/demo3_run_request_ruling_builder.py:build_ruling_record` (lines 194-198), `write_outputs` (646-664)
**Issue:** The builder checks `checkpoint_state` and `asked_item_problems` only. `record_problems` also
checks that the record holds no CR, that its header equals the skeleton header, and that every
unruled item equals its skeleton block. A committed checkpoint whose header was edited, or whose
unruled item block carries an added non-ruling line, or that has CRLF endings, builds and binds
(`binding_problems` rebuilds with the same function, so it agrees with it). Ruling bodies are fully
covered, so no ruling can be forged this way; the defect is that the header's "never auto-approved"
statements and the unruled blocks are not pinned at the ruling commit.
**Fix:** In `build_ruling_record` (or `write_outputs`) refuse when `g.record_problems(checkpoint_text)` is
non-empty, and add a test with an edited header and a CRLF copy.

### CR38-W8: a typed answer of `none` or `NOT REPRESENTABLE` is recordable but unbuildable (reading only)

**File:** `tests/demo3_run_request_ruling_builder.py:_ambiguous_typed_problems` (131-138) vs
`tests/demo3_run_request_gate.py:apply_answers`/`_notes_line_for` (838-863)
**Issue:** `encode_notes("none")` is legitimate and `apply_answers` writes it quoted; the planted-text
test even round-trips it. After the checkpoint record is committed (immutable under the binding check),
`build_ruling_record` raises `CheckpointMalformedError` for the same answer, so the committed ruling can
no longer be turned into a ruling record, and the only repair is a new ruling. The refusal belongs at
record time, before the answer is committed. (An answer quoted as `"none"` is distinguishable in the
checkpoint file; only the JSON field, which stores the unquoted escaped body, is ambiguous.)
**Fix:** Either refuse these two typed texts in `_notes_line_for` (raise `AnswerRefusedError`, so the
orchestrator re-asks), or give the JSON field an unambiguous encoding (store the quoted form).

## Info

### CR38-I1: a lone surrogate is accepted by `encode_notes` and fails only at write time (CONFIRMED by probe)
**File:** `tests/demo3_run_request_gate.py:encode_notes` (377-397), `write_lf` (798-800)
`encode_notes("x\ud800y")` succeeds, `apply_answers` returns text with `record_problems == []`, and
`text.encode("utf-8")` then raises `UnicodeEncodeError` inside `write_lf` (nothing is written, so no
loss, but the answer is not recorded and no `NotesNotRepresentableError` path is taken).
**Fix:** treat `0xD800..0xDFFF` as never representable so the NOT REPRESENTABLE route is used.

### CR38-I2: parsers return a value on a record that `*_problems` rejects (CONFIRMED by probe)
**File:** `tests/demo3_run_request_gate.py:ruled_value`, `selection_kind` (648-677)
With the OWNER question altered, `ruled_value` still returns `APPROVAL_DECLINED`; with a foreign label
it returns `NOT_RULED`. Safe only because `build_ruling_record` calls `asked_item_problems` first.
**Fix:** document the precondition on both functions, or have them return `NOT_RULED` when the
question does not equal `QUESTIONS[item]`.

### CR38-I3: decoding is not canonical (CONFIRMED by probe)
**File:** `tests/demo3_run_request_gate.py:decode_notes` (400-418), `_notes_problems` (719-738)
`a\sb` (a mid-text `\s`) decodes to `a b` and `record_problems` returns `[]`; only `encode_notes`'s
own output has `\s` at the ends. A hand-edited ruling therefore passes. **Fix:** in `_notes_problems`
require `encode_notes(decode_notes(body)) == body`.

### CR38-I4: item order in the checkpoint record is not checked (CONFIRMED by probe)
**File:** `tests/demo3_run_request_gate.py:record_problems` (1056-1072)
A skeleton with the TARGET and SHA blocks swapped reports no problem. The ruling builder re-orders by
`ITEM_IDS`, so the record is unaffected; the "committed record equals the skeleton" claim is weaker for
a ruled record. **Fix:** compare the sequence of recognised heading indexes with `ITEM_IDS`.

### CR38-I5: the CARRIED_* figures in the pinned questions are typed twice, not derived
**File:** `tests/demo3_run_request_gate.py:_build_questions` (302-341); `tests/test_demo3_run_request_gate.py` (`EXPECTED_QUESTIONS`, lines 142 and 171)
`3600 s`, "All three suite shards", "Eight were carried" and commit `5436f413a3` are literals in the
question and again in the test's expected text; nothing ties them to the packet's source quotes (the
module docstring says question figures are read from the request record; these are not). I confirmed
`5436f413a3` and `a20fab42f4` exist as commits. **Fix:** derive them from the quoted source records, or
state in the docstring that these are pinned literals.

### CR38-I6: `AUTHORIZING_TERMS` is a short denylist
**File:** `tests/demo3_run_request_builder.py:123-135`, `authorizing_text_problems` (656-659)
`"authorizes"`, `"grants"`, `"approves"`, `"cleared to"` are not matched; only `"hereby authoriz"` and the
listed phrases. The current texts are clean by reading (the draft says "Would permit, exactly once" and
its banner and statement say it authorizes no run). **Fix:** add stems (`authoriz`, `approv`, `permit`)
with an allowlist of the exact negative sentences.

### CR38-I7: OWNER free text is bound without regard to its meaning
**File:** `tests/demo3_run_request_ruling_builder.py:_slot_row` (155-163)
Any `OTHER_FREE_TEXT` on OWNER becomes `BOUND_FROM_TYPED_TEXT` in the "owner approval evidenced by" slot,
including a typed refusal such as "I do not approve". `Decline to give approval` is kept distinct
(`UNBOUND`, confirmed by reading `_slot_row` and the schema's `_owner_coupling`), but typed text of the
same meaning is not. This is the design (D38-07: verbatim, never interpreted); noted so the
checkpoint reader knows the bound draft is labelled `NOT_APPLIED` and is not an approval. No fix needed beyond keeping `BOUND_DRAFT_STATEMENT`.

---

_Reviewed: 2026-10-12_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep (gate path), standard (elsewhere)_
