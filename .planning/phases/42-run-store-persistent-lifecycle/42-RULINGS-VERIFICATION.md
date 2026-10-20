# Phase 42 — re-verification ruling (SC3 residual)

Recorded 2026-10-20. The selection below was made by the developer at the orchestrator's own
AskUserQuestion. Source report: `42-VERIFICATION.md` (re-verification, commit 45389ab883,
status gaps_found 3/4). Before asking, the orchestrator reproduced all seven forms independently
over `_CLEAN_STORE` in a scratch directory: each gives `record_mutation_problems == []` (0
problems), while the `os.remove(p)` control gives 3.

## Q1, header "SC3 residual" (verbatim)

**Question:** Phase 42 SC3: the full suite passed (7508/13/1, PROBLEMS 0) and every form your
rulings named is caught. But the re-verification found seven delete/overwrite routes the AST gate
misses, and I reproduced all seven (0 problems each; the os.remove control gives 3). They reach
shutil, rmtree and FileIO through modules the store already imports:
tempfile._shutil.copyfile/.move/.copy2 (direct, from-import, or getattr),
tempfile.TemporaryDirectory._rmtree, and pathlib.io.FileIO / tempfile._io.FileIO opened 'w'. Three
really mutate files in a scratch directory. No ruling or accept row covers them. How should they be
handled?

**Options offered:** "Allowlist, test-only (Recommended)" / "Plant the seven forms only" / "Accept
with a threat row"

**Selection (verbatim):** "Allowlist, test-only (Recommended)"

Meaning of the selected option as offered: Give tempfile and pathlib the same attribute allowlist os
already has (R3 Q1). Any attribute the store takes from them that isn't on the list fails, so the
whole class is closed rather than these seven forms. Each of the seven gets a planted example, and
there are no src changes. Then a focused review of that one plan, and Phase 42 closes on its phase
files. The full suite isn't re-run; I'll ask about that separately if you want it.

## Q2, header "42-08 scope" (verbatim)

Asked after gsd-planner drafted 42-08 and raised O-1 and O-2. Before asking, the orchestrator
reproduced all five O-2 forms over `_CLEAN_STORE` (0 problems each from `record_mutation_problems`)
and confirmed each attribute chain exists at runtime (Python 3.12, the repository venv).

**Question:** Gap plan 42-08 implements your allowlist ruling: tempfile is allowed only mkstemp and
pathlib only Path, the seven forms each get a planted example, and there are no src changes. Two
things your ruling's words don't decide. (O-1) Should a literal namespace or getattr key naming the
module, like globals()['tempfile']._shutil..., also fail? R5 Q1 made the os keys fail. (O-2) The
planner found five more delete/overwrite routes that still pass even with 42-08, and I reproduced
all five (0 problems each): json.codecs.sys.modules['shutil'], re.enum.sys.modules['shutil'],
tempfile.mkstemp.__globals__['_shutil'], Path.__init__.__globals__['io'].FileIO(p,'w'), and `import
os as o` followed by globals()['o'].system(...). Each review round has found new forms of this kind,
which an AST gate can't fully close against code written to evade it. How should 42-08 handle O-1
and O-2?

**Options offered:** "Plan + rule f; accept O-2 (Recommended)" / "Close O-2 too, test-only" / "Plan
+ rule f only" / "Plan without rule f; accept O-2"

**Selection (verbatim):** "Plan + rule f; accept O-2 (Recommended)"

Meaning of the selected option as offered: Run 42-08 as planned with rule f, so O-1's module keys
fail. Extend the T-42-52 accept to the five O-2 forms and their kind: reaching a module through
sys.modules, __globals__ or another dunder chain, and an aliased key. These need code deliberately
written to evade the gate, and review is the guard for that, as T-42-52 already reasons. The accept
row cites this ruling, and SC3(d) is then decided by ruling.
