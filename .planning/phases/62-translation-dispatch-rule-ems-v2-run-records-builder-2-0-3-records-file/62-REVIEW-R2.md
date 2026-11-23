---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
round: 2
scope: gap plan 62-07 (diff b20fb81724..86225dc501)
reviewed: 2026-11-23T00:00:00Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/ems_v2_run_records.py
  - tests/test_ems_v2_run_records.py
  - tests/test_ems_v2_run_records_purity.py
findings:
  critical: 0
  warning: 3
  info: 4
  total: 7
status: issues_found
---

# Phase 62: Code Review Report, Round 2 (gap plan 62-07)

**Reviewed:** 2026-11-23
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

This round reviews the 62-07 diff `b20fb81724..86225dc501` on the builder and its two test files,
read against the full files. Both test files pass with the `.venv` interpreter under
`-p tests.aa4_suite_netblock`: `tests/test_ems_v2_run_records.py` gives 18 passed and
`tests/test_ems_v2_run_records_purity.py` gives 13 passed. The pytest process count was 0 before
the runs. The in-memory probes used scripts outside the repository, under
`C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/5cc7d8dd-fec1-4739-b1c0-06fc57b4fd7d/scratchpad/p62/review2/`:

- `probe.py` plants each candidate into the builder text in memory and runs
  `_filesystem_scope_problems` and `environment_reach` on it.
- `probe2.py` writes each plant to that scratch directory and runs `builder_allowlist_problems`,
  `builder_hygiene_problems` and `rp.sweep_findings` on it.

No repository file was modified.

**Verdicts on the round-1 Warnings:**

| Round-1 | Verdict | Evidence |
|---|---|---|
| CR62-WR-01 | **Closed** | Both legs now run the test's own helper on an in-memory mutant. `_staged_problems(flipped)` returns exactly one `sha256:` problem, and `_citation_problems(other)` returns exactly `["<id>: citations are not the 2.0.3 triple"]`. Each also returns `[]` on the real data. Neither is true by construction: blinding either helper would turn its leg red. Residual issue: the stamp branch of `_citation_problems` has no leg (IN-03). |
| CR62-WR-02 | **Partly closed, not closed for the SC4 claim** | The gate is real. The round-1 probe (`Path("x.json").write_bytes(b"")` + `Path.home().unlink()` in `translate`) is now reported. But four plants pass **every** builder gate (fs-scope, environment, allowlist, hygiene, sweeps): a decorator on `write_staged` that writes at import time; `load_inputs as li` called from `translate`; `Path.home().expanduser()` inside `write_staged`; and `is_file` / `lstat` / `readlink` in `translate`. See WR-01, WR-02 and WR-03 below. |
| CR62-WR-03 | **Closed** | `write_staged` writes the `.tmp` sibling, then calls `Path.replace`. `test_an_interrupted_write_keeps_an_existing_staged_file` is a genuine RED against the old in-place writer: a patched `write_bytes` writes half and then raises, and the target must stay `OLD_STAGED`. The refused-build and success tests check the directory listing, so no `.tmp` is left after a refused or successful build. The disclosed `.tmp` leftover after a failed write is Info (IN-02). |
| CR62-WR-04 | **Closed** | `_builder_name_problems(REPO_ROOT) == []`. The `tmp_path` leg reports exactly the planted importer. It also blinds and restores `BUILDER_TOKEN`; the only rule there is that token, so blinding it is a fair test. Today `src/` holds only `hayes_verify`, so walking `src/hayes_verify` is equivalent to walking `src`. Residual issues are in IN-04. |

**Do any legs blind a whole predicate?** The FS-scope leg forces `_in_writer` to True, and the
builder-name leg replaces `BUILDER_TOKEN`. Each of these disables its whole predicate. That is
acceptable here because each predicate has exactly one rule. Neither leg is vacuous. The FS-scope
leg's weakness is a different one: it plants only one of the 25 `FS_NAMES` (IN-03).

**Is the gate too broad?** Yes, mildly, and it fails closed: a legitimate `str.replace` in
`translate` is rejected (IN-01). **Does it miss things?** Yes: WR-01 to WR-03.

No Critical issue was found. The builder's runtime behaviour is correct. All three Warnings are gaps
in a gate that the SC4 mitigation relies on, which falls under this project's CLAUDE.md rule that a
mitigation must name the check that enforces it.

## Narrative Findings (AI reviewer)

## Warnings

### CR62R2-WR-01: The "inside `write_staged`" region includes decorators and default values, which run at import time

**File:** `tests/test_ems_v2_run_records_purity.py:345-347`
**Issue:** `inside` is built from `ast.walk(top)` over the whole `FunctionDef`. That walk includes
`top.decorator_list`, `top.args.defaults` and `top.args.kw_defaults`. Those expressions run once,
when the module is imported, not when `write_staged` is called. So filesystem I/O placed there is
counted as "inside the writer" even though it runs on every `import hayes_verify.ems_v2_run_records`.

Probe `decorator_on_writer` put
`@(lambda f: (Path('x').write_bytes(b''), f)[1])` above `def write_staged`. Every builder gate passed
it:

- fs-scope `[]`
- `environment_reach` `[]`
- allowlist `[]`
- hygiene `[]`
- sweeps `{}`

Probe `default_arg_on_writer` (`_h: object = Path.home().unlink()`) was caught only by the
100-character line-length rule. Wrapping the signature across lines would make it pass as well.
**Fix:** Count only the statements in the body:

```python
for top in tree.body:
    if isinstance(top, ast.FunctionDef) and top.name == WRITER:
        for statement in top.body:
            inside.update(id(node) for node in ast.walk(statement))
```

Then add the decorator plant to the load-bearing test and assert that it yields one problem.

### CR62R2-WR-02: Import aliases and unlisted pathlib methods escape the filesystem-scope gate

**File:** `tests/test_ems_v2_run_records_purity.py:304-358`
**Issue:** `_filesystem_scope_problems` looks only at `ast.Name.id` and `ast.Attribute.attr`. It
does not look at `ast.alias` names. The reader gate's `environment_reach`
(`tests/test_ems_v2_decision_reader_purity.py:103-106`) does check aliases, so the two gates are
inconsistent.

Probe `alias_load_inputs_in_translate` imported `load_inputs as li` and called `li(Path('.'))` inside
`translate`, which really reads four files. Every builder gate returned empty.

`FS_NAMES` is also a denylist with gaps. Probe `is_file_in_translate`
(`Path('x').is_file(); Path('x').lstat(); Path('x').readlink()`) passed every gate. Other pathlib
methods that are absent include:

- `is_dir`, `is_symlink`, `is_mount`
- `samefile`, `owner`, `group`
- `lchmod`, `walk` (3.12)

These are read-only reads of filesystem state, but SC4 says only `write_staged` touches the
filesystem. The `getattr(Path('x'), 'write_' + 'bytes')` route is covered: the
`dynamic_name_access` sweep reports it. The project memory already records that denylists of this
kind keep leaking (rule (c)).
**Fix:**

1. Treat an `ast.alias` whose `name` or `asname` is in `FS_NAMES` as a hit when it occurs outside
   the writer, or refuse any `asname` on the reader import.
2. Better, invert the check: outside the writer, refuse any `Attribute` whose receiver is a `Path`
   expression, and any call to a name imported from `pathlib`, other than an allowlist of pure
   methods (`with_name`, `name`, `parent`, `__truediv__`).
3. Plant `load_inputs as li` and `is_file` in the load-bearing test.

### CR62R2-WR-03: Environment-reading names are exempt inside `write_staged`, so "no environment anywhere" is still unenforced

**File:** `tests/test_ems_v2_run_records_purity.py:317-318, 321` (`home`, `cwd`, `expanduser` in `FS_NAMES`); `src/hayes_verify/ems_v2_run_records.py:14`
**Issue:** CR62-WR-02 covered two SC4 claims: "only the writer touches the filesystem" and "no
environment anywhere" (62-CONTEXT). The fix puts the environment-reading names `home`, `expanduser`
and `cwd` in the same set as the filesystem names, and that whole set is exempt inside the writer.
`environment_reach` does not list them either.

Probe `home_inside_writer` replaced the target with `Path.home().expanduser() / STAGED_PATH`. That
makes the destination depend on `USERPROFILE`/`HOME`. Every builder gate passed it. The module
docstring's "no environment" therefore still rests on prose for `write_staged`.
**Fix:** Split the names into two sets:

```python
ENV_LOCATION_NAMES = frozenset({"home", "expanduser", "cwd"})
```

Refuse `ENV_LOCATION_NAMES` everywhere, with no writer exemption. Keep the writer exemption only for
the I/O names. Add a plant of `Path.home()` inside `write_staged` to the load-bearing leg and assert
one problem. `resolve` and `absolute` read the cwd only for a relative path. They may stay
writer-exempt, but the docstring should say so.

## Info

### CR62R2-IN-01: `FS_NAMES` matches ordinary names, so a legitimate edit fails spuriously

**File:** `tests/test_ems_v2_run_records_purity.py:304-331`
**Issue:** Matching every `Name` and `Attribute`, regardless of the receiver, catches unrelated
uses. These include `str.replace`, `dict`-like `.open`, a local variable called `stat` or `exists`,
and a helper called `resolve`.

Probe `str_replace_in_translate` changed the copy of a field to `str(entry[field]).replace('|', '/')`.
That is exactly the kind of sanitising CR62-IN-05 suggests, and it was refused
(`filesystem: replace at line 161`). The gate fails closed, but a future developer has to rename or
restructure the code to get past it.
**Fix:** Do what CR62R2-WR-02 step 2 describes: key the check on a `Path` receiver or on a
pathlib-imported name. Otherwise, document in the gate's docstring that `replace`, `open`, `stat`,
`exists` and `resolve` are reserved names in the builder.

### CR62R2-IN-02: A failed write leaves the `.tmp` sibling behind (the disclosed limitation), and the writer follows a pre-existing `.tmp` link

**File:** `src/hayes_verify/ems_v2_run_records.py:194-197`
**Issue:** If `tmp.write_bytes` or `tmp.replace` raises, the following happens:

- `docs/ems_v2/ems_v2_run_records_2_0_3.json.tmp` is left behind, holding partial bytes.
- The path is untracked and not ignored: `.gitignore` has no `*.tmp` entry.
- The staged file itself stays intact, and the next successful `write_staged` truncates and then
  moves the leftover.

**Assessment: Info, not Warning.** The property WR-03 asked for, that the staged file is never
truncated, holds. The writer is a rare, developer-invoked step. The leftover is self-healing, and
no reader of the staged path opens it.

The residual risks are these:

1. The repository has whole-tree walkers that see untracked paths, for example
   `test_aa4_suite_credential_sweep.py` and the `test_demo1a_phase2{4,7}_governance.py` population
   checks. A stray file could turn one of them red, and only in the full suite (compare the memory
   entry "In-repo basetemp leftovers break whole-repo walkers").
2. `write_bytes` follows a pre-existing `.tmp` symlink or junction, so the write would land outside
   `docs/`. That requires local tampering.
3. There is no `fsync` before `replace`, so durability after power loss is not guaranteed.

**Fix:** `try: tmp.write_bytes(data); tmp.replace(target) except BaseException: tmp.unlink(missing_ok=True); raise`.
Assert that no `.tmp` is left in `test_an_interrupted_write_keeps_an_existing_staged_file`. That
test currently asserts only the target bytes.

### CR62R2-IN-03: Each load-bearing leg exercises one member of a multi-member rule set

**File:** `tests/test_ems_v2_run_records_purity.py:370-388`; `tests/test_ems_v2_run_records.py:114-124, 159-166`
**Issue:**

- **FS-scope leg.** It plants only `write_bytes`. Deleting or misspelling any of the other 24
  `FS_NAMES` would leave every test green.
- **Citation leg.** It mutates only the citation. If the stamp branch of `_citation_problems`
  (`applicability_source != EMS_AUTHORITY`) were inverted, so that it never fires, no test would
  notice.
- **Digest leg.** It exercises only the `sha256:` branch of `_staged_problems`. That is acceptable,
  because the sha256 subsumes length.

**Fix:** In the FS-scope leg, parametrize over `sorted(FS_NAMES)` with a one-line plant
`Path('x').<name>` for each name, and assert one hit. In the citation leg, add a stamp mutant and
assert exactly `[f"{id}: stamp 'X'"]`.

### CR62R2-IN-04: The builder-name walk is a literal-token match over `src/hayes_verify` only

**File:** `tests/test_ems_v2_run_records_purity.py:391-404`
**Issue:**

- **Token evasion.** Other src modules are not purity-gated. So a module that calls
  `importlib.import_module("hayes_verify.ems_v2_" + "run_records")` reaches the builder without
  naming the token. This is the same design limit as the reader's not-wired gate, which R62-02
  accepted, so it is recorded here, not raised as a Warning.
- **Walk scope.** The walk covers `src/hayes_verify`, while round 1 suggested `REPO_ROOT / "src"`.
  The two are equal today, but a second package under `src/` would not be scanned.
- **Encoding.** A non-UTF-8 file under src raises `UnicodeDecodeError`. That is a loud failure and
  is acceptable.

**Fix:** Walk `REPO_ROOT / "src"`. Optionally, also flag `import_module`/`__import__` with a
non-literal argument in any src module that names the `ems_v2_` prefix.

---

_Reviewed: 2026-11-23_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
