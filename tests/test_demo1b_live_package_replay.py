"""ACCEPT-01's offline replay mechanism over a synthetic run (32-01; D32-01, D32-03, D32-19).

What this file proves: given the injected inputs, replaying a run from its own retained responses
alone reproduces `package.json` and every retained `RESP-nnnn.json` and `.body` byte for byte, with
every retained artifact consumed exactly once. What it cannot prove: that those injected inputs
(the two clock readings and the HEAD commit) could be reproduced independently -- they are read
from the source package, so this is determinism given the injections, not independent
reproduction of them (D32-19). Each injection is shown load-bearing and is named in the report.

The replay writes only to an OS temporary directory that is gone when the driver returns; the
source tree is compared before and after. No test in this plan reads the sealed package.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_package_replay.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

import demo1b_sealed_package as sealed

GOVERNED_DRIVER_FUNCTIONS: Final[frozenset[str]] = frozenset(
    {
        "replay_run_directory",
        "two_reading_clock",
        "differing_pointers",
        "identity_holds",
        "report_content_problems",
    }
)


# ---------------------------------------------------------------------------------------------
# Planted sources. Every one is assembled from fragments with `+` where a pinned needle would
# otherwise appear contiguously (P32-H14, rule L2c).
# ---------------------------------------------------------------------------------------------

_SEALED_NAME_TEXT: Final[str] = "SEALED_RUN" + "_DIRECTORY"
_RUNS_SEGMENT_TEXT: Final[str] = "demo1a" + "_runs"

_SANCTIONED_GUARD: Final[str] = (
    "    if sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + "):\n"
    "        pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)\n"
)


def _joined(*lines: str) -> str:
    return "\n".join(lines) + "\n"


_CLEAN_SKIP_SOURCE: Final[str] = (
    "import demo1b_sealed_package as sealed\n"
    "import pytest\n"
    "\n"
    "def test_x():\n" + _SANCTIONED_GUARD + "    assert True\n"
)

_DECORATED_TAIL: Final[tuple[str, ...]] = ("def test_x():", "    pass")

_PLANTED_SKIP_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("unguarded skip", _joined("import pytest", "def test_x():", "    pytest.skip('r')")),
    (
        "skip inside a for loop",
        _joined(
            "import pytest",
            "def test_x():",
            "    for _ in range(1):",
            "        if sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + "):",
            "            pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)",
        ),
    ),
    (
        "skip guarded by another predicate",
        _joined(
            "import pytest",
            "def test_x():",
            "    if sealed.other(sealed." + _SEALED_NAME_TEXT + "):",
            "        pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)",
        ),
    ),
    (
        "guarded skip not the first statement",
        "import pytest\ndef test_x():\n    value = 1\n" + _SANCTIONED_GUARD,
    ),
    (
        "skip with another reason",
        _joined(
            "import pytest",
            "def test_x():",
            "    if sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + "):",
            "        pytest.skip('some other reason')",
        ),
    ),
    ("pytest.mark.skip", _joined("import pytest", "@pytest.mark.skip", *_DECORATED_TAIL)),
    (
        "skipif",
        _joined("import pytest", "@pytest.mark.skipif(True, reason='r')", *_DECORATED_TAIL),
    ),
    ("importorskip", _joined("import pytest", "def test_x():", "    pytest.importorskip('m')")),
    ("xfail", _joined("import pytest", "@pytest.mark.xfail", *_DECORATED_TAIL)),
    ("module-level pytestmark", _joined("pytestmark = []", "def test_x():", "    pass")),
)

_SAFE_LEAK_SOURCE: Final[str] = _joined(
    "def f(key):",
    "    raise ValueError('constant message ' + key)",
)

_PLANTED_L1_L2_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("L1 assert", _joined("def f(x):", "    assert x == 1")),
    ("L1 pytest.fail", _joined("import pytest", "def f(x):", "    pytest.fail('x')")),
    ("L1 print", _joined("def f(x):", "    print(x)")),
    (
        "L1 raise interpolating an unlisted name",
        _joined("def f(secret):", "    raise ValueError(f'bad {secret}')"),
    ),
    (
        "L1 raise interpolating a call",
        _joined("def f(key):", "    raise ValueError(f'bad {len(key)}')"),
    ),
    (
        "L2a method receiver",
        _joined(
            "import demo1b_sealed_package as sealed",
            "def f():",
            "    return sealed." + _SEALED_NAME_TEXT + ".read_bytes()",
        ),
    ),
    (
        "L2a argument of a non-reader",
        _joined(
            "import demo1b_sealed_package as sealed",
            "def f():",
            "    return open(sealed." + _SEALED_NAME_TEXT + ")",
        ),
    ),
    (
        "L2b import by name with as",
        "from demo1b_sealed_package import " + _SEALED_NAME_TEXT + " as d\n",
    ),
    (
        "L2b assignment alias",
        _joined(
            "import demo1b_sealed_package as sealed",
            "alias = sealed." + _SEALED_NAME_TEXT,
        ),
    ),
    (
        "L2b getattr with a constant",
        _joined("def f(sealed):", "    return getattr(sealed, '" + _SEALED_NAME_TEXT + "')"),
    ),
    (
        "L2b getattr with a + built name",
        _joined("def f(sealed):", "    return getattr(sealed, 'SEALED_RUN' + '_DIRECTORY')"),
    ),
    (
        "L2c rebuilt path segment",
        _joined("def f():", "    return 'evidence/" + _RUNS_SEGMENT_TEXT + "/x'"),
    ),
)

_CLEAN_L1_L2_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("constant message and a safe name", _SAFE_LEAK_SOURCE),
    (
        "passed to a sealed reader",
        _joined(
            "import demo1b_sealed_package as sealed",
            "def f():",
            "    return sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + ")",
        ),
    ),
    (
        "compared",
        _joined(
            "import demo1b_sealed_package as sealed",
            "def f(p):",
            "    return p == sealed." + _SEALED_NAME_TEXT,
        ),
    ),
)

_WRAPPED_PARSE_SOURCE: Final[str] = _joined(
    "import json",
    "def f(p):",
    "    try:",
    "        body = json.loads(p.decode('utf-8'))",
    "        value = body['k']",
    "    except Exception:",
    "        raise ValueError('constant') from None",
    "    return value",
)

_OTHER_HANDLER_LINES: Final[tuple[str, ...]] = (
    "import json",
    "def f(p):",
    "    try:",
    "        body = json.loads(p)",
    "        value = body['k']",
    "    except Exception:",
    "        raise ValueError('constant') from None",
)

_PLANTED_L3_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("loads outside any try", _joined("import json", "def f(p):", "    return json.loads(p)")),
    ("decode outside any try", _joined("def f(b):", "    return b.decode('utf-8')")),
    (
        "subscript of a parsed body outside the wrapper",
        _joined(
            "import json",
            "def f(p):",
            "    try:",
            "        body = json.loads(p)",
            "    except Exception:",
            "        raise ValueError('constant') from None",
            "    return body['k']",
        ),
    ),
    (
        "bare re-raise in a handler",
        _joined(
            *_OTHER_HANDLER_LINES,
            "    try:",
            "        other()",
            "    except ValueError:",
            "        raise",
            "    return value",
        ),
    ),
    (
        "raise of the caught name",
        _joined(
            *_OTHER_HANDLER_LINES,
            "    try:",
            "        other()",
            "    except ValueError as exc:",
            "        raise exc",
            "    return value",
        ),
    ),
    (
        "raise from the caught exception",
        _joined(
            *_OTHER_HANDLER_LINES,
            "    try:",
            "        other()",
            "    except ValueError as exc:",
            "        raise RuntimeError('constant') from exc",
            "    return value",
        ),
    ),
    (
        "wrapper handler interpolating the caught exception",
        _joined(
            "import json",
            "def f(p):",
            "    try:",
            "        body = json.loads(p)",
            "    except Exception as exc:",
            "        raise ValueError(f'bad {exc}') from None",
            "    return 1",
        ),
    ),
    (
        "wrapper handler chaining from the caught exception",
        _joined(
            "import json",
            "def f(p):",
            "    try:",
            "        body = json.loads(p)",
            "    except Exception as exc:",
            "        raise ValueError('constant') from exc",
            "    return 1",
        ),
    ),
)


# ---------------------------------------------------------------------------------------------
# 1. The absence predicate and the one sanctioned skip form (D32-01)
# ---------------------------------------------------------------------------------------------


class _DanglingLinkStub:
    """A path-shaped stub for a dangling link: never a real link or junction (P32-H16)."""

    def exists(self) -> bool:
        return False

    def is_symlink(self) -> bool:
        return True


def test_package_is_absent_is_true_only_for_a_missing_path(tmp_path: Path) -> None:
    missing = tmp_path / "missing-run"
    assert sealed.package_is_absent(missing) is True

    empty_directory = tmp_path / "empty-run"
    empty_directory.mkdir()
    assert sealed.package_is_absent(empty_directory) is False

    only_package = tmp_path / "package-only-run"
    only_package.mkdir()
    (only_package / "package.json").write_bytes(b"{}\n")
    assert sealed.package_is_absent(only_package) is False

    plain_file = tmp_path / "plain-file"
    plain_file.write_bytes(b"x")
    assert sealed.package_is_absent(plain_file) is False

    assert sealed.package_is_absent(_DanglingLinkStub()) is False  # type: ignore[arg-type]
    assert "This is a skip, not a pass." in sealed.PACKAGE_ABSENT_SKIP_REASON


def test_the_skip_site_check_fires_on_planted_sources() -> None:
    assert sealed.skip_site_problems(_CLEAN_SKIP_SOURCE) == []
    for label, planted in _PLANTED_SKIP_SOURCES:
        assert sealed.skip_site_problems(planted) != [], label
    assert sealed.skip_site_problems("def broken(:\n") != []


# ---------------------------------------------------------------------------------------------
# 2. The leak-scope check (P32-H4; rules L1 to L3)
# ---------------------------------------------------------------------------------------------


def test_the_leak_scope_check_fires_on_planted_sources() -> None:
    for label, planted in _PLANTED_L1_L2_SOURCES:
        problems = sealed.leak_scope_problems(planted, governed_functions=None)
        assert problems != [], label
    for label, clean in _CLEAN_L1_L2_SOURCES:
        assert sealed.leak_scope_problems(clean, governed_functions=None) == [], label
    rebuilt = dict(_PLANTED_L1_L2_SOURCES)["L2c rebuilt path segment"]
    assert sealed.leak_scope_problems(rebuilt, governed_functions=None, is_sealed_helper=True) == []
    ungoverned = _joined("def g(x):", "    assert x", "def f(key):", "    return key")
    assert sealed.leak_scope_problems(ungoverned, governed_functions=frozenset({"f"})) == []
    assert sealed.leak_scope_problems(ungoverned, governed_functions=frozenset({"g"})) != []
    assert sealed.leak_scope_problems("def broken(:\n", governed_functions=None) != []


def test_the_leak_scope_parse_rule_fires_on_planted_sources() -> None:
    assert sealed.leak_scope_problems(_WRAPPED_PARSE_SOURCE, governed_functions=None) == []
    for label, planted in _PLANTED_L3_SOURCES:
        assert sealed.leak_scope_problems(planted, governed_functions=None) != [], label
