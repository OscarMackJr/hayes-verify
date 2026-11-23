---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
round: 3
scope: gap plan 62-08 (diff 915eb3979f..a7148bd5d6, tests/test_ems_v2_run_records_purity.py)
reviewed: 2026-11-23T00:00:00Z
depth: standard
files_reviewed: 2
files_reviewed_list:
  - tests/test_ems_v2_run_records_purity.py
  - src/hayes_verify/ems_v2_run_records.py
findings:
  critical: 0
  warning: 3
  info: 1
  total: 4
status: issues_found
---

# Phase 62: Code Review Report, Round 3 (gap plan 62-08)

**Reviewed:** 2026-11-23
**Depth:** standard
**Files Reviewed:** 2 (the purity test diff, read against the full file; the builder, read only)
**Status:** issues_found

## Summary

This round reviews the 62-08 diff `915eb3979f..a7148bd5d6` to `tests/test_ems_v2_run_records_purity.py`.
It replaces the `FS_NAMES` denylist with an `OUTSIDE_ALLOWED` / `WRITER_ALLOWED` allowlist. The
file passes with the `.venv` interpreter under `-p tests.aa4_suite_netblock`: 19 passed in 0.57 s.
The pytest process count was 0 before the run.

All probes ran in memory or wrote only under
`C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/5cc7d8dd-fec1-4739-b1c0-06fc57b4fd7d/scratchpad/p62/review3/`:

- `probe.py` plants each candidate into the real builder text. It writes the result to that
  directory and runs every builder gate on it: `_scope_problems`, `rp.environment_reach`,
  `builder_allowlist_problems`, `builder_hygiene_problems` and `rp.sweep_findings`. The clean
  builder returns empty from all five.
- `runtime.py` checks the reach of the match-class plants at runtime on Python 3.12.10. It compares
  object identities only, so nothing is written, read or started.
- `blind.py` blinds each rule of `_scope_problems` with `pytest.MonkeyPatch.context()` and records
  which parametrized leg turns red.

No repository file was modified apart from this report.

**What the allowlist gets right.** It closes the escapes round 2 reported:

- The writer region now covers only the body statements.
- Import aliases are resolved.
- Every pathlib method missing from the list is refused because it is unknown, not because it is
  listed as forbidden.

Each rule has a leg that fails when that rule alone is blinded (`blind.py`):

| Blinded rule | Legs that turn red |
|---|---|
| body-only region | the decorator and default legs |
| alias resolution | the alias leg |
| membership (`_allowed`) | all five legs |
| writer exemption, applied everywhere | the decorator, default and alias legs |

I also tried the following routes. None of them escapes, because each still needs an `ast.Name` or
`ast.Attribute` that the gate sees:

- subscripts on `globals()`, `vars()` or `__builtins__`
- `getattr` with a computed string
- `__import__` or `importlib`
- walrus targets and comprehension targets
- lambda defaults and class bodies
- `del` and augmented assignment
- f-string fields
- string-built imports
- `Path.__init__.__globals__` written as attributes

A star import (`from pathlib import *`) passes every gate. It is not a finding: no name it binds is
on the allowlist with I/O reach. Alias resolution is not scope-aware and does not split dotted
names, but both of those fail closed.

**What it misses.** The gate inspects only `ast.Name.id` and `ast.Attribute.attr`. Python 3.10+
class patterns perform `getattr` from bare strings in `MatchClass.kwd_attrs`, and the gate never
sees those strings. With only allowlisted names (`Path`, `object`, `value`, `get`), a `match`
statement in `translate` reaches all of the following:

- `Path.home`
- `Path('x').write_bytes`
- `os.environ`, through `Path.__init__.__globals__['os']`
- `os.system`

That plant passes **every** builder gate: scope, environment names, the import allowlist, hygiene
and the crash-matrix sweeps (WR-01). Separately, the writer can hand a writer-only capability to
code outside it through `global` or an attribute store (WR-02). The disjointness test, cited as the
enforcing check for T-62-81, does not cover the write and rename names (WR-03).

No Critical issue was found. The builder's runtime behaviour is correct and it contains none of
these constructs. As in rounds 1 and 2, every finding is a gap in a gate that the SC4 mitigation
(T-62-80 and T-62-81) names as its enforcing check. Under CLAUDE.md, the claim "only `write_staged`
touches the filesystem; no environment" is therefore still not fully enforced.

**Verdicts on the round-2 Warnings:**

| Round-2 | Verdict | Evidence |
|---|---|---|
| CR62R2-WR-01 (decorators and defaults counted as inside) | **Closed** | `_writer_body_ids` (`:348-357`) walks only `top.body`. The decorator plant returns `scope: f` and `scope: write_bytes`, and the default plant returns `scope: write_bytes`. If the region is widened back to the whole `FunctionDef`, both legs turn red and the other legs stay green. The residual decoy-def gap is Info (IN-01). |
| CR62R2-WR-02 (aliases and unlisted pathlib methods) | **Closed as reported; the underlying claim is not closed** | Aliases resolve (`:337-345`, `:379`), so `li(...)` reports `scope: load_inputs`. `is_file`, `lstat` and `readlink`, and every other pathlib method not on the list, are refused. However, any attribute name, `is_file` included, is still reachable from `translate` through a class pattern, and that plant passes every gate (WR-01). Writer capabilities can also be exported (WR-02). The SC4 "only the writer" property this Warning stood for is therefore still not enforced. |
| CR62R2-WR-03 (environment names exempt inside the writer) | **Closed for names; not closed against class patterns** | `home`, `expanduser` and `cwd` are in no allowlist. The disjointness test keeps them out, and `Path.home().expanduser()` in the writer is refused. But the probe `match_home_in_writer` (`case object(home=value): target = value() / STAGED_PATH`) passes every builder gate, so the destination can still depend on `USERPROFILE`/`HOME` (WR-01). |

## Narrative Findings (AI reviewer)

## Warnings

### CR62R3-WR-01: Class-pattern keyword attributes reach any attribute, including `os.environ` and `os.system`, through every builder gate

**File:** `tests/test_ems_v2_run_records_purity.py:366-384` (`_scope_problems`), with
`tests/test_ems_v2_decision_reader_purity.py:95-113` (`environment_reach`)
**Issue:** `_scope_problems` collects names only from `ast.Attribute.attr` and `ast.Name.id`. A
`match` class pattern `case C(attr=p)` calls `getattr(subject, "attr")`. That `"attr"` is a plain
string in `ast.MatchClass.kwd_attrs`. It is not an `ast.Attribute` or an `ast.Constant`, so neither
the scope gate nor `environment_reach` sees it. The capture name `p` is bound by `ast.MatchAs`,
which the gate does not inspect. Only later uses of `p` appear as `ast.Name`, so choosing an
allowlisted name such as `value` (or `found`, `result` or `record`) passes.

Each plant below was inserted into `translate` (or into the `write_staged` body) of the real builder
text. Each returned `{'scope': [], 'env': [], 'allowlist': [], 'hygiene': [], 'sweeps': {}}`:

```python
match Path:                                   # match_home_in_translate
    case object(home=value):
        value()
match Path('x'):                              # match_write_in_translate
    case object(write_bytes=value):
        value(b'')
match Path:                                   # match_os_environ_in_translate
    case object(__init__=object(__globals__={'os': object(environ=value)})):
        value.get('HOME')
match Path:                                   # match_os_system_in_translate
    case object(__init__=object(__globals__={'os': object(system=value)})):
        value('echo x')
match Path:                                   # match_home_in_writer (inside write_staged)
    case object(home=value):
        target = value() / STAGED_PATH
```

On the `.venv` interpreter, `runtime.py` confirmed each binding by identity:

- `value == Path.home`
- `value is os.environ`
- `value is os.system`
- `write_bytes` is callable

The match-pattern route therefore reaches filesystem reads and writes outside the writer, the
environment and process execution. It passes the scope allowlist and also defeats the claim
"names: no environment, process or network name appears in the module at all". The import
allowlist does not help, because `os` is never imported; it is reached through `pathlib`'s globals.

This is the same "name not modelled" class as round 2's alias escape, by a different syntax. The
docstring's "every Attribute and Name" is accurate. The threat it is cited against (T-62-80, "via a
name the gate does not list") is not fully covered.
**Fix:** The builder contains no `match` statement, so the simplest fail-closed rule is to refuse
the construct. Add the kwd_attrs check as well, as a second layer:

```python
for node in ast.walk(tree):
    if isinstance(node, (ast.Match, ast.MatchClass, ast.MatchMapping)):
        problems.append(f"scope: match pattern at line {node.lineno}")
    if isinstance(node, ast.MatchClass):
        for attr in node.kwd_attrs:
            if not _allowed(attr, id(node) in inside):
                problems.append(f"scope: {attr} at line {node.lineno}")
```

Add a `match_home_in_translate` plant to `ROUND2_PLANTS` (or a round-3 tuple) and check it
the same way as the round-2 plants: RED against the current gate, then refused. Consider adding
the same match refusal to `environment_reach` in the reader gate, because the reader has the same
blind spot.

### CR62R3-WR-02: The writer body can export a writer-only capability (through `global` or an attribute store) to code outside it

**File:** `tests/test_ems_v2_run_records_purity.py:348-384`
**Issue:** The region rule is lexical. A name is allowed if it is written inside the writer body,
but nothing stops the writer from binding a writer-only object to a name or attribute that is
allowlisted outside. Two plants passed every builder gate:

- `smuggle_attr_store` adds `RunRecordsRefusal.found = load_inputs` to the writer body and
  `RunRecordsRefusal.found(Path('.'))` to `translate`. `RunRecordsRefusal` and `found` are both in
  `OUTSIDE_ALLOWED`.
- `smuggle_global` adds `global found` / `found = tmp.write_bytes` to the writer body and
  `found(b'')` to `translate`. `ast.Global.names` are strings, so the gate never inspects them.

Once `write_staged` has run in a process, any later `translate` call reads files or writes bytes.
The trigger depends on call order, which makes this weaker than WR-01. It is still a path by which
code outside `write_staged` touches the filesystem with no gate noticing.
**Fix:** Refuse `ast.Global` and `ast.Nonlocal` anywhere in the builder. Refuse any `ast.Attribute`
in `Store` or `Del` context except the single `self.problems` target in `RunRecordsRefusal.__init__`.
In the writer body, allow `Store` targets only for the writer's own locals (`data`, `target`,
`tmp`). Plant both smuggles and assert one problem each.

### CR62R3-WR-03: The disjointness test (T-62-81) does not cover the write, rename and loader names, so widening `OUTSIDE_ALLOWED` with them stays green

**File:** `tests/test_ems_v2_run_records_purity.py:327-333, 396-398`
**Issue:** `FORBIDDEN_SCOPE_NAMES` holds the 25 names from the plan. It leaves out the names that
matter most for "only the writer touches the filesystem": `write_bytes`, `write_text`, `rename`,
`replace`, `load_inputs`, `with_name`, `absolute` and `samefile`. The old `FS_NAMES` listed
`write_bytes`, `write_text`, `rename`, `replace`, `absolute` and `load_inputs`, so this set is
narrower than the denylist it replaced.

`probe.py` added each of these names to `OUTSIDE_ALLOWED`, and the disjointness assertion still
held for every one. So the T-62-81 threat ("the allowlist is widened to admit a forbidden name") is
enforced for environment and stat-type names, but not for the I/O names the writer exemption exists
to contain. Adding `"write_bytes"` to `OUTSIDE_ALLOWED` would turn only
`test_each_round2_plant_is_refused[default_on_writer]` and `[decorator_on_writer]` red. Nothing
would name that as an allowlist-widening failure.
**Fix:** Pin the writer-only difference and its separation from the outside set:

```python
WRITER_ONLY: Final[frozenset[str]] = frozenset(
    {"build_records_bytes", "data", "load_inputs", "replace", "repo_root", "target", "tmp",
     "with_name", "write_bytes"}
)

def test_no_scope_allowlist_admits_a_forbidden_name() -> None:
    assert OUTSIDE_ALLOWED & FORBIDDEN_SCOPE_NAMES == frozenset()
    assert WRITER_ALLOWED & FORBIDDEN_SCOPE_NAMES == frozenset()
    assert WRITER_ALLOWED - OUTSIDE_ALLOWED == WRITER_ONLY
    assert OUTSIDE_ALLOWED & (WRITER_ONLY | {"write_text", "rename", "absolute", "samefile"}) \
        == frozenset()
```

## Info

### CR62R3-IN-01: Every top-level `def write_staged` extends the writer region; "exactly one" is asserted only for the real builder

**File:** `tests/test_ems_v2_run_records_purity.py:353-356, 387-393`
**Issue:** `_writer_body_ids` unions the bodies of all top-level `FunctionDef`s named
`write_staged`. `test_the_builder_stays_within_its_scope_allowlist` checks that there is exactly
one, but it does so on the real text only, outside `_scope_problems`.

Probe `decoy_second_writer` inserted a dead `def write_staged(): Path('x').write_bytes(b'')` before
the real one, and it passed every gate. The decoy's body runs only if something references it
before it is shadowed, and the writer's name is not in `OUTSIDE_ALLOWED`. No live path was found,
so this is Info.
**Fix:** Move the count into `_scope_problems`. If there is not exactly one top-level
`write_staged`, report `scope: write_staged defined N times`. Also report a `write_staged` that
is nested or `async`.

---

_Reviewed: 2026-11-23_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
