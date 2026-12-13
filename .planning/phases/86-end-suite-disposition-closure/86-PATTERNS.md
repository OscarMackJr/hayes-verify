# Phase 86: End Suite & Disposition Closure - Pattern Map (ROUND 1 ONLY, D86-11)

**Mapped:** 2026-12-13
**Files analyzed:** 6 new repository files (plus scratch harnesses)
**Analogs found:** 6 / 6

All analogs are read-only. Line numbers are as read in this session at HEAD. Run every command as `./.venv/Scripts/python.exe -B <file>`. Each `.py.txt` ends in `.txt` so the lint gate skips it.

## File Classification

| New file | Role | Data flow | Closest analog | Match |
|----------|------|-----------|----------------|-------|
| `.planning/phases/86-end-suite-disposition-closure/86-SITTING-PACKET.md` | record (packet) | batch / request-response (13 entries, 4 `AskUserQuestion` calls) | `84-SITTING-PACKET.md` (entry grammar) plus `83-SITTING-PACKET.md` (Fix option and RED-first text) | exact |
| `.../86-SITTING-CHECK.py.txt` (SIT86) | checker (read-only, self-test, rehearsal) | transform / event-driven (parses packet and record) | `84-SITTING-CHECK.py.txt` (725 lines) plus `--tally` from `83-SITTING-CHECK.py.txt:300-323` | exact |
| `.../86-SITTING-RULINGS.md` (the sitting record) | record | request-response (verbatim selections) | `84-SITTING-RULINGS.md` (section shape, R84-NN) | exact. The orchestrator writes it, not an executor. |
| `.../86-PREREG-CHECK.py.txt` (CHECK83 successor) | checker (classifier, record check, freeze, rerun, effective) | batch / transform | `83-PREREG-CHECK.py.txt` (1155 lines, byte-copy of `git show 7a31b0fd21:`) | exact (copy and change) |
| `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` (ENDCHK successor) | checker (table parse, node-record PASSED lookup) | batch / transform | `.planning/v7.1-END-DISPOSITION-CHECK.py.txt` (728 lines) | exact (copy and change) |
| `C:/temp/v72-p86/*-red.py` plus `-start.txt`, `-prereg.py` (scratch harness) | test harness (scratch, outside the repo) | transform (OLD blob vs NEW file, per plant) | the 83-11 `$SP/83-11-red.py` pattern (`83-11-PLAN.md` Task 1, lines 187-240; `SP=/c/temp/v71-p83`) | role-match. The harness source is not in the repo, so reproduce it from the plan text. |

## Output line grammar to reproduce (read from the analogs)

| Checker | Mode | Lines |
|---------|------|-------|
| SIT84 / SIT83 | `--check-record` | `PROBLEM <sub> <text>` (and for `S.unruled` also the bare text line), `ITEMS n ROWS n ASKS n ACCEPT n DECLINE n ROUTE85 n ROUTE86 n SECTIONS n UNRULED n`, last `PROBLEMS n`. rc 0 only for 0. |
| SIT83 | `--tally` | `FIXITEM P83-NN <id> RULING R83-NN TEST <t>`, `ACCEPTITEM P83-NN <id> RULING R83-NN`, last `TALLY FIX <f> ACCEPT <a>`. It prints `REFUSED the record check is not clean: PROBLEMS n` and exits 1 when the record check is not clean. |
| all | `--self-test` | `ok <case name>` or `FAIL <name>: got [...] want [...]`; `FAIL no case fires <sub-id>` for any sub-id never wanted; last `SELF-TEST n/n`. rc 0 only when no failures. |
| CHECK83 | `--check-record` | `PROBLEM <P83.sub> ...`, last `PROBLEMS n` (83-PREREG-CHECK:444-445) |
| CHECK83 | `--classify` | `FINDING <text> [<node id>]`, `COUNTS PRE n PRE_TIMEOUT n PASS_OK n ...`, last `FINDINGS n` (:629-632) |
| CHECK83 | `--freeze` | `DIFF_EXIT`, `C83P`, `ANC`, `BLOB_EQUAL`, `FREEZE_OK` (:640-659) |
| CHECK83 | `--check-rerun` / `--check-effective` | `PROBLEM <sub> <text>`, `PROBLEMS n`; effective prints `EFFECTIVE_OK` when clean (:746-803) |
| ENDCHK | `--check <table.md>` | `ROWS n`, `EXTRA n`, `PROBLEM <END.sub> <id> <msg>`, last `PROBLEMS n` (:410-418). Successor must print `ROWS 62`, `EXTRA 6`, `PROBLEMS 0`. |
| ENDCHK | `--rehearse` | `REHEARSE G PROBLEMS 0`, `REHEARSE F PROBLEMS 1 END.test_not_passed`, `REHEARSE S PROBLEMS 1 END.selection_not_verbatim`, then `REHEARSE_OK` (:677-704) |
| harness | scratch | one `PLANT <name> OLD <sub-ids or -> NEW <sub-ids> WANT <sub-id>` per plant; `RED-SIDE a/n`, `GREEN-SIDE a/n`, `HARNESS NOT-GREEN` (exit 1) before the fix and `HARNESS GREEN` (exit 0) after |

## Pattern Assignments

### `86-SITTING-PACKET.md` (record, 13 entries P86-01..13)

**Analog:** `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-PACKET.md`

**Header and prose** (lines 1-20). Line 1 is the exact marker, which SIT must pin. Then the title, a paragraph (entry count, at most 4 questions per call, multiSelect false, "(Recommended) is never a ruling", a partial ruling closes only the entries it names), `Re-measure basis: HEAD <sha>` and an `Evidence commands` paragraph. Add an `## Errata` section (84 packet lines 22-28) if any CONTEXT or RESEARCH figure disagrees with the measurement.
```
**Agent-written. Recommendations only; this packet rules on nothing.**
```

**Entry grammar** (lines 32-40). The parser (`parse_packet`, SIT84:80-113) accepts only these line prefixes, one entry per `### P84-NN -- <id>` heading:
```
### P86-01 -- CR85-IN-03
- HEADER: CR85-IN-03
- GROUP: <group>
- EVIDENCE: <one line measured at HEAD, file:line>
- QUESTION: Phase 86 sitting, P86-01 CR85-IN-03: <EVIDENCE text verbatim>. <Q_TAIL>
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD and no cited file is edited; ...
- OPTION 2: Fix in Phase 86 || <what a Fix is>, RED first by AssertionError via `<proposed test name>` (proposed) ...
- ROUTE 2: 86 || `<proposed test name>`
- RECOMMENDED: 1 -- <short reason>
```
- The QUESTION must be `Phase 86 sitting, P86-NN <id>: <EVIDENCE>` plus the tail. The check flags drift from EVIDENCE as `S.packet_shape` (SIT84 self-test plant at :515-519).
- Option 2 label must be `Fix in Phase 86` and the ROUTE phase must be `86`. SIT84's `DECLINES`/`route_problem` (:116-132) require the label, ROUTE phase and the single backticked name to agree. Adapt to the label, so `DECLINES = {"Fix in Phase 86": "86"}`, `PHASES = ("86",)`.
- Mark `(Recommended)` on exactly one option per entry.
- Entries for the 13th ask (R84-16 CHECK83-PIN placement): use `GROUP: EXTRA` and `EXTRA_ID = "CHECK83-PIN"`. SIT84:50 and the `S.extra` rule are the model. Its two options are "list it in § D (EXTRA 7)" and "leave it out (EXTRA 6)". Quote the R84-16 ruling rather than reopening it (RESEARCH :254-258).
- **Banned words in any text copied into the record:** `agent`, `inferred`, `assumed`, `presumed`, `unruled`, `auto-approv`, `on behalf` (SIT84:45). Note the marker line itself contains "Agent-written" and sits above the `after` list the scan runs over, so the scan covers only the lines after it (`parse_packet` returns `after`).
- Collision-check each proposed Fix test name with `git grep -c "def <name>(" -- tests` and expect 0 hits (RESEARCH :265; pattern from 83-01 Task 1, `NAME <name> HITS <n>`).
- Per-entry "What a Fix costs" facts to cite: the shard-1 count 377 and unsharded 10072 in `tests/suite_shards.json`, the CLGOV-01 and D5GOV-01 sets, the byte-pin test, and the STOP on an assertion edit (RESEARCH :247-252).
- Also see `83-SITTING-PACKET.md` for the Fix-option wording (D83-03 pattern, RED-first statement on the Fix option). It was not read line by line here. Read its first 60 lines when writing option 2 text.

---

### `86-SITTING-CHECK.py.txt` (SIT86) (checker, read-only)

**Analog:** `84-SITTING-CHECK.py.txt` for the whole skeleton. Take `--tally` from `83-SITTING-CHECK.py.txt:300-323`.

**Header and constants** (SIT84:1-59). Copy the header comment (read-only, written before the first question, "rules on nothing", usage block, exit codes 0/1/2 with `REFUSED interpreter`), then:
```python
from __future__ import annotations
import contextlib, io, json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]          # correct at this depth
PACKET = PH86 + "/86-SITTING-PACKET.md"
MARKER = "**Agent-written. Recommendations only; this packet rules on nothing.**"
RELAY = "**Relay path:** orchestrator AskUserQuestion, main session, no subagent"
SEL_PREFIX = "**Selection (verbatim):** "
QUESTION_PREFIX = "**Question as asked:** "
BANNED = ("agent", "inferred", "assumed", "presumed", "unruled", "auto-approv", "on behalf")
ITEM_IDS = (...13 ids...)   # CR85-IN-03..08, CR85G-IN-01..06, CHECK83-PIN
SUBIDS = ("S.packet_ids", "S.packet_shape", "S.packet_marker", "S.unruled", "S.section_id",
          "S.selection_count", "S.not_offered", "S.agent_marker", "S.relay", "S.counts",
          "S.options_drift", "S.route", "S.extra", "S.bytes", "S.question")
```
Rename `tag_of` to `P86-NN <id>` and the record heading to `R86-NN`. Keep all 15 sub-ids.

**Functions to copy by name** (signatures):
- `interpreter_refusal(exe) -> str | None` (:62) and the guard at the top of `main` (:700-704); keep it in every mode, with a `--rev` guard case (self-test :671-676)
- `banned_in`, `parse_packet`, `route_problem`, `packet_problems`, `check_packet`, `questions` (:196, renders the 4 `CALL` payloads, 4+4+4+1)
- `parse_sitting`, `record_problems(raw, packet_text)`, `record_lines`, `routes_lines`
- `check_record(sitting, packet, rev=None)` (:392-411). `--rev` reads committed blobs via `git cat-file blob <rev>:<rel>`, refuses a `-` prefixed rev, and prints `REFUSED blob <rel> at <rev>` with rc 2.
- `tally(raw, packet_text)` and `tally_lines` from SIT83:300-323, adding `--tally` to `main`. Output: `FIXITEM P86-NN <id> RULING R86-NN TEST <name>`, `ACCEPTITEM ...`, last `TALLY FIX <f> ACCEPT <a>`. It must refuse if the record check is not clean.

**Rehearsal over answered forms (D86-01)**, SIT84:421-476. In-memory builders, never the on-disk record (the record does not exist at commit time):
```python
def build_form(packet_text, choose, followups=None, only=None) -> str: ...
FORMS = {"A": (lambda n: 1, None, None), "B": (lambda n: 2, None, None),
         "C": (lambda n: 1 if n % 2 else 2, None, None),
         "D": (lambda n: 1, {12: "free text"}, None),   # free text plus follow-up section R86-NNa
         "P": (lambda n: 1, None, {1, 2, 3, 4})}        # partial
# Tuple order: ITEMS, ROWS, ASKS, ACCEPT, DECLINE, ROUTE85, ROUTE86, SECTIONS, UNRULED, PROBLEMS
FORM_TRUTH = {"A": (16, 15, 1, 16, 0, 0, 0, 16, 0, 0), ...}
```
Recompute `FORM_TRUTH` for 13 entries: 12 rows, 1 ask. Add the unruled form, the all-Accept, all-Fix, mixed, partial and free-text-plus-follow-up forms (RESEARCH :267). Planted cases always start from an in-memory form.

**Self-test case registry shape** (SIT84:479-691):
```python
cases = []
def case(name, got: list[str], want: list[str]): cases.append((name, sorted(got), sorted(want)))
def judge(rec, packet=ptext): return sorted({s for s, _ in record_problems(raw, packet)[0]})
case("committed packet clean", pjudge(ptext), [])
case("S.packet_ids: an entry dropped", pjudge(ptext[:i] + ptext[next_i:]), ["S.packet_ids"])
...
for nm, g, w in cases: print(f"ok {nm}") if g == w else (fails += 1; print(f"FAIL {nm}: got {g} want {w}"))
fired = {s for _, _, w in cases for s in w}
for sid in SUBIDS:
    if sid not in fired: fails += 1; print(f"FAIL no case fires {sid}")
print(f"SELF-TEST {n - fails}/{n}")
```
Plants are text edits of the packet or form, each wanting exactly one sub-id.

**main** (SIT84:695-725): flags `--check-packet <p>`, `--questions <p>`, `--check-record <s> --packet <p> [--rev <c>]`, `--routes <s> --packet <p>`, `--self-test`, plus `--tally`. Any other argv prints `USAGE`, rc 2. `sys.stdout.reconfigure(encoding="utf-8")` at `__main__`.

**Commit rule:** C86-K holds exactly the packet and SIT86 (`git show --name-status --format= <C86-K>` lists two lines), before any question is asked.

---

### `86-SITTING-RULINGS.md` (record, written by the orchestrator only)

**Analog:** `84-SITTING-RULINGS.md` lines 8-30. Per entry, the following section, whose parts must match what `record_problems` and `build_form` emit:
```
## R86-01 -- CR85-IN-03 (header "CR85-IN-03")
**Packet row:** P86-01
**Question as asked:** <the QUESTION text unchanged>
**Options offered, in order:**
- `Accept (Recommended)` -- "<description>"
- `Fix in Phase 86` -- "<description>"
**Selection (verbatim):** "Accept (Recommended)"
**Free-text notes (verbatim):** none
**Relay path:** orchestrator AskUserQuestion, main session, no subagent
```
A free-text answer gets a base section whose selection quotes the text, then an `R86-NNa -- (follow-up)` section (SIT84 `build_form` :448-450; 84-05 legs R84-E1: base first, suffixes in order, non-last answers quoted, unbanned, not an offered label). Commit it alone, then run `--check-record --rev <commit>` and `--tally` over the committed copy.

---

### `86-PREREG-CHECK.py.txt` (CHECK83 successor)

**Analog:** `83-PREREG-CHECK.py.txt`. Start from the bytes of `git show 7a31b0fd21:.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt`, never edit CHECK83. `ROOT = Path(__file__).resolve().parents[3]` is correct at the same depth.

**Structure to keep** (names and lines in CHECK83):
- Constants :41-107, including `SUBIDS` (20 `P83.*` ids at :99-106), `TALLY_KEYS` (:107), `TIMEOUT_E_RE`, `ASSERT_E_RE`, `HEAD_ANY_RE` (:98, the WR-01 defect), `RELAY`, `SEL`, `NODE_PFX`, `SCOPE_ONLY`/`SCOPE_ALL`, `RERUN_KEYS`, `REF79_SECONDS`
- Helpers: `sha_bytes`, `sha_file`, `interpreter_refusal`, `load72`, `git`, `gout`, `parse_run_rulings` (:143), `final79` (:176), `section_text`, `rederive` (:226), `fix_items` (:341), `check_record(path, at)` (:363), `section_of(text, node)` (:450), `classify83(rec, texts, c72, actual, cls72_sha, ...)` (:465), `run_classify(prereg, pass_dir, compare79, run_rulings)` (:608), `run_freeze(frozen)` (:637), `rerun_problems(reg, facts, rul)` (:664), `check_rerun`, `effective_problems(counted, outputs, eff, ...)` (:752), `check_effective(windows, pass_root, eff_dir)` (:779)
- Self-test helpers `mk_shard(rows, sections, summary)` (:815) and `ruling_md(rid, node, selection, relay=RELAY, ...)` (:836)
- `pairs(argv, allowed, need)` (:1111-1117) and `main` (:1120-1151), unchanged shape

**Self-test architecture, the decisive change (RESEARCH :288-295).** CHECK83's `self_test()` starts with `rec = json.loads((ROOT / RECORD_FILES[0]).read_text(...))` (:850), so the round-2 record cannot exist. Replace it with an in-memory `synthetic_rec()` using the same key set as the real record (`expected_red`, `expected_red_timeout_only`, `expected_pass`, `expected_absent`, `watch`, `known_skips`, `sources`, `run_order`). CHECK83's `base_rows()`/`build(rows, secs, cut, badsum, extra)` (:868-897) show how the shard texts are built from it. Inject seams for every git fact (`show`, `diff_quiet`, `log_adds`, `rev_list`, `blob_sha`) so CR-03, CR-04 and WR-04 plants run in memory, with ENDCHK's `env["resolves"]`/`env["touches"]`/`env["gov"]` as the precedent. Keep the CHECK83 end-of-test rule (:1094-1098), `FAIL no case fires <sub-id>`, with the new sub-ids appended to `SUBIDS`, and the interpreter guard in every mode.

**Finding to fix and named plant** (anchors; RESEARCH :277-286 holds the full table):

| Finding | Anchor to grep | Plants (case names) |
|---------|----------------|---------------------|
| CR83-CR-03 | `def run_classify(`; `ruled = {r["node"]: r for r in rulings if r.get("node")}` | `classify: rulings from an unpinned path`, `classify: uncommitted rulings`, `classify: node ruled twice` (`P83.ruling_malformed`) |
| CR83-CR-04 | `def rerun_problems(`; `fk, f1 = adds[0], reg["frozen1"]` | `rerun: empty ruling_ids`, `rerun: empty fix_commits`, `rerun: self-declared frozen1` |
| CR83-WR-01 | `HEAD_ANY_RE = re.compile(r"^_+ .+ _+$")` | use `^_+ (?=.*[^_ ]).* _+$`, not the review's own regex (misses 12 of 83 headers, measured). Plants `section: chained TimeoutExpired then AssertionError is not PRE_TIMEOUT`, `section: two-underscore header is found`, `section: same function name in two files` |
| CR83-WR-03 | `if base79 is not None:` in `classify83`; `pairs(argv[1:], {..."--compare79"...}, {"--prereg", "--pass-dir"})` | make `--compare79` required; plant `classify: no baseline is a usage error` |
| CR83-WR-04 | `def check_effective(`; `COUNTED pass-(\d+) (shard-\d) (\S+)` | `effective: duplicate COUNTED`, `effective: path in name`, `effective: uncommitted registration` |
| CR83-IN-05 | `line("PRE", n, o, e["id"])` | each `expected_red` carries a registered reason (exception class plus first `E` line); plant `classify: registered red failing for a new reason`, with a changed class and a changed message |
| Pass-2 form | absent from CHECK83 | new `--check-record` branch for Part R. It must allow only the paths named in RESEARCH :314, judge pins at FROZEN_R blobs, allow pass-2 `expected_red` entries, and generalise `--freeze <FROZEN> --pass 2` |
| pins at the frozen commit | `actual = {s["path"]: sha_file(...)}` | `source pins are judged at the frozen commit`. Not owed, since R84-16 was accepted; do not describe it as a fix. |

**Node record form.** CHECK83 reads `# run: pass-K shard-N` header lines (`final79`, :176). The successor must count all passes and let the latest pass per node win (D86-07).

**CHECK83 stays byte-identical:** verify with `git diff --quiet 7a31b0fd21 -- .planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt`; `echo $?` prints 0.

---

### `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` (ENDCHK successor)

**Analog:** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt`. Start from the bytes of `git show 7a31b0fd21:.planning/v7.1-END-DISPOSITION-CHECK.py.txt`. `ROOT = Path(__file__).resolve().parents[1]`. The 83-11 hardening of CR83-CR-01, CR-02, WR-02 and WR-05 is already in it, so it is not owed.

**Structure to keep** (ENDCHK lines):
- Constants :32-69: `HEAD_A`/`HEAD_B` (line 59-60, replace with § A/B/C/D headings per D86-08), `COLS = "| Id | Type | Commit(s) | Test(s) | Ruling | Selection (verbatim) |"`, `TYPES = ("FIXED", "ACCEPTED", "CLOSED")`, `SUBIDS` (18 `END.*` ids at :64-69)
- `git_resolves`, `commit_touches`, `def_count`, `gov_changed`, `banned_in`, `read_text`, `sha_bytes`, `load_class72`, `load_sitcheck(raw=None)`, `parse_nodes` (:151), `parse_rulings(text, kind)` (:163), `load_env()` (:202), `cells_of`, `lst`, `parse_table`, `render`, `passed_nodes(test, nodes)`, `check_table(text, env)` returning `(n_a, n_b, probs)` (:288), `check_section`, `row_problems(key, r, env, tally, add)` (:332), `run_check(path)` (:410), `build_clean(env)`, `self_test`, `rehearse`, `main`

**Output** (:410-418), unchanged. For v7.2 it must print:
```python
print(f"ROWS {n_a}")      # 62
print(f"EXTRA {n_b}")     # 6
for sub, rid, msg in probs: print(f"PROBLEM {sub} {rid} {msg}")
print(f"PROBLEMS {len(probs)}")
```
The check must judge § A (32), § B (18) and § C (12) sets separately, each with its own sub-id, with the expected ids as literal tuples written with source comments (D86-09; list in RESEARCH :345-349). `EXTRA_IDS` is 6, or 7 if the placement ask lists CHECK83-PIN. Sequence 86-04 after 86-02 and add the case `EXTRA_IDS agree with the committed sitting record` (RESEARCH :355). It never reads REQUIREMENTS.md at check time.

**Self-test shape** (ENDCHK :493-531). A clean control plus `plant(name, sub, mut=None, emut=None, text=None)`, which deep-copies `secs0`/`env0` and asserts `subids(render(secs), env) == [sub]`:
```python
case("clean control", subids(render(secs0), env0), [])
plant("a_ids missing", "END.a_ids", lambda s, e: s["A"].pop(0))
plant("a_ids extra", "END.a_ids", lambda s, e: s["A"].append(dict(s["A"][0], id="ZZ-EXTRA")))
plant("duplicate", "END.duplicate", lambda s, e: s["A"].append(dict(s["A"][0])))
```
Add the same missing, extra and duplicate triple for § B and § C (new sub-ids `END.b_ids`, `END.c_ids`, `END.d_ids` or similar; any new sub-id must be added to `SUBIDS` so the "no case fires" rule applies). End with the interpreter refusal case over `--self-test`, `--rehearse`, `--check x` (:660-672) and `SELF-TEST n/n`.

**Findings to add and named plants** (RESEARCH :333-339):

| Finding | Anchor | Plant |
|---------|--------|-------|
| CR83-IN-04 | `out[sid] = {"sel": sel, "relays": relays` in `parse_rulings`; `env["rul"].update(parse_rulings(...))` | `duplicate ruling heading` (in-file and cross-file, wanting `END.duplicate`) |
| CR83G-WR-01 | `if tsec and tsec["sel"]:` in `row_problems` | `T selection emptied with ruling cell '-'` (wanting `END.accept_no_ruling`; also a selection containing both `FIXED` and `ACCEPTED`) |
| CR83G-WR-02 | `def load_class72(`; `runpy.run_path(str(ROOT / CLASS72)` | one `_load_pinned(path, pin, name, raw=None)` that runs `exec(compile(raw, ...))` on the hashed bytes, used for every pinned loader |
| CR83G-WR-03 | self-test cases `sitcheck pin refuses planted bytes`, `sitcheck pin runs real bytes` | `pinned loader executes the hashed bytes` (inject the pin; assert the marker global) |
| CR83G-IN-01 | `ev = sorted(r["commits"]) == ... and not r["tests"] and r["ruling"] == "-"` | two isolated plants (CLOSED with a test cell; CLOSED with a ruling cell), each wanting `END.closed_evidence` alone |

**Extras the successor needs that ENDCHK lacks** (RESEARCH :325-327, 359-361):
- `parse_nodes` (:151) skips `#` lines and keeps the last duplicate silently. Read the `# run: pass-K shard-N` headers, keep `(pass, outcome)` per node, and print which pass decided each FIXED row's node (D86-07).
- A `CHECK <repo path>::<plant label>` form for the Test(s) cell, for the 18 § B and 11 § A findings that are enforced only by `--self-test` plants. The check verifies the file blob at the cited commit equals HEAD, runs `<file> --self-test` through the venv interpreter, and requires an `ok <plant label>` line and a final `SELF-TEST n/n`. Add one plant per failure of those three conditions. If the planner declines this form, flag that CDEND-03 cannot be met; do not narrow it silently.
- An optional ledger path for `--check-record` (id to evidence), with a missing and an extra entry plant (the ledger itself is built in round 2).

**ENDCHK stays byte-identical:** `git diff --quiet 7a31b0fd21 -- .planning/v7.1-END-DISPOSITION-CHECK.py.txt` exits 0.

---

### Scratch RED harnesses under `C:/temp/v72-p86/`

**Analog:** `83-11-PLAN.md` Task 1 (lines 187-240), harness `$SP/83-11-red.py` with `SP=/c/temp/v71-p83`. Never inside the repo, never a `.py` under `.planning/`. Write with the Write tool, never a heredoc.

**Pattern to copy:**
- `start.txt` records `PLAN_BASE`, N0 (`git status --porcelain | wc -l`), the plan's sha256 and `sha256sum` of every frozen file, and does the process check `ps -W | grep -i venv | grep -ic "pytho[n]"` (must print 0). Mismatch against the plan's fixed values is a STOP.
- A `prereg.py` reproduces every ground-truth figure by code. Any difference from the plan is a STOP.
- `red.py` loads OLD and NEW as two in-memory modules. It compiles the bytes with filename and `__file__` set to the real path (so `ROOT` resolves), execs into a fresh dict with a non-main `__name__`, and asserts the OLD sha256. OLD is the bytes of `git show 7a31b0fd21:<path>`. NEW is the working-tree file.
- Per plant, print `PLANT <name> OLD <sorted sub-ids joined by space, or -> NEW <same> WANT <want>`. Each plant is applied by exact text replacement on a copy, never on disk. A crash prints `PLANT <name> ERROR <type>` and counts as not green.
- Final lines: `RED-SIDE <a>/<n>` (plants OLD printed `-`), `GREEN-SIDE <a>/<n>` (NEW equals WANT) and `HARNESS NOT-GREEN` (exit 1) before the fix or `HARNESS GREEN` (exit 0) after. Acceptance before the fix is `RED-SIDE n/n`, `GREEN-SIDE 1/n` (only the clean control), and a count of 0 for `ERROR|Traceback`.
- Verify with `cat $S/<x>.exit; grep -E '^(PLANT|RED-SIDE|GREEN-SIDE|HARNESS)' $S/<x>.txt; grep -c -E 'ERROR|Traceback' $S/<x>.txt`. Run in the background and capture the exit code to a file (a piped exit code is tail's).
- Also grep the self-test red output for `ImportError|SyntaxError|NameError|Traceback` and require 0 (executors substitute ImportError for RED).
- Never disarm a rule on disk (the classifier denies it); RED is in-memory only.

**Gotchas from the analog:** in 83-11, the harness plants were mapped one-to-one to threat rows (T-83-110..116 each named its harness plant), which satisfies the CLAUDE.md threat-model rule. Do the same in the 86 plans: every `mitigate` row names the self-test case or the harness plant, and the task that creates it.

## Shared Patterns

### Interpreter guard (T-1-28), all modes
**Source:** SIT84:62-67, 700-704; ENDCHK `interpreter_refusal` and :660-672
```python
def interpreter_refusal(exe: str) -> str | None:
    venv = (ROOT / ".venv").resolve()
    p = Path(exe).resolve()
    if p == venv or venv in p.parents:
        return None
    return "REFUSED interpreter " + str(p)
```
Apply to SIT86, the CHECK83 successor and the ENDCHK successor. Each exits 2 and prints a line starting `REFUSED interpreter`, and each self-test has a case that calls `main(argv, exe="C:/Windows/System32/notepad.exe")` per mode.

### Sub-id coverage rule
**Source:** SIT84:684-688, CHECK83:1094-1098. Every sub-id in `SUBIDS` must be fired by at least one self-test case, otherwise `FAIL no case fires <id>`. Add each new sub-id to `SUBIDS`.

### Pinned loading of sibling checkers
**Source:** ENDCHK `SITCHECK_SHA256` (:58) and `CLASS72_SHA256` (:37). The successors pin the bytes of anything they execute (`load_sitcheck`, `load_class72`, `load72`). Route them through one `_load_pinned` (CR83G-WR-02). The ENDCHK successor loads the SIT86 tally and `BANNED` the way ENDCHK loads SIT83, so SIT86 must be committed first and its sha256 pinned.

### Banned-word scan and verbatim selection
**Source:** `BANNED` tuple (SIT84:45); ENDCHK `banned_in`. Applies to the packet text that is copied into the record, the recorded selections, and (for T sections) the question and option lines.

### Commit discipline (protected worktree, T-1-11)
Explicit-path commits only (`gsd-sdk commit` stages only its target docs; do not pass an empty `--files`). Never `git clean`, `reset`, `stash` or `checkout --`. Lint only edited files. The `.py.txt` extension keeps the files out of the lint gate. Never put a `.py` under `.planning/`. After every executor, compare the full `git status --porcelain | wc -l` with N0.

## No Analog Found

| File | Role | Data flow | Reason |
|------|------|-----------|--------|
| Pass-2 (Part R) registration form inside `86-PREREG-CHECK.py.txt` | checker branch | batch | CHECK83 had no Part R form (R83-E04; `--check-effective` printed `PROBLEMS 6`). Use RESEARCH § "Pass-2 (Part R) form" (:310-321) and `83-07-PLAN.md` Part R. |
| `CHECK <path>::<plant label>` Test(s) cell form in the ENDCHK successor | checker branch | transform | ENDCHK accepts only pytest tests (`END.test_missing`, `END.test_not_passed`). RESEARCH :361 gives the grammar. |
| `83-11-red.py` itself | scratch harness | transform | Not committed (scratch under `C:/temp/v71-p83`; may no longer exist). Reproduce from the 83-11 plan text. |

## Metadata

**Analog search scope:** `.planning/phases/83-*`, `84-*`, `86-*`, `.planning/v7.1-END-DISPOSITION-CHECK.py.txt`
**Files read or searched:** 86-CONTEXT.md (full), 86-RESEARCH.md (lines 205-363), SIT84 (lines 1-135, 392-551, 660-725), SIT83 (:300-323), CHECK83 (:99-107, 848-897, 1090-1155 and a grep of all defs/prints), ENDCHK (:405-420, 493-531, 660-728 and a grep of defs/constants), 84-SITTING-PACKET.md (1-70), 84-SITTING-RULINGS.md (8-30), 83-11-PLAN.md (187-240 and a grep)
**Not read:** 83-SITTING-PACKET.md body, the middle of SIT84 (:135-392, :551-660), and the middle of CHECK83 and ENDCHK. The planner should read the middle sections of the files it copies from before editing.
**Pattern extraction date:** 2026-12-13
