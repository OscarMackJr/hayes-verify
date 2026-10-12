"""Phase 38 endpoint lists for the run request, derived and never typed.

List A is read from the text of the certified transport by `ast`; the transport is never imported.
The reader fails closed on any node it does not know and never falls back to a typed list.
"""

from __future__ import annotations

import ast
import hashlib
from pathlib import Path
from typing import Final

REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
TRANSPORT_RELATIVE_PATH: Final[str] = "src/hayes_verify/demo1b_github_transport.py"

PLACEHOLDERS: Final[dict[str, str]] = {
    "_API_BASE": "<api_base>",
    "_OWNER_REPO": "<owner>/<repo>",
    "_SHA_PATTERN": "<40-hex sha>",
}
HELPER_DEFINITIONS: Final[dict[str, str]] = {
    "_API_BASE": "re.escape(API_BASE_URL)",
    "_OWNER_REPO": "f'{re.escape(REPOSITORY_OWNER)}/{re.escape(REPOSITORY_NAME)}'",
    "_SHA_PATTERN": "'[0-9a-f]{40}'",
}
PATH_NAMES: Final[dict[str, str]] = {
    "": "repository",
    "/commits/<40-hex sha>": "commit",
    "/git/trees/<40-hex sha>\\?recursive=1": "recursive_tree",
    "/git/blobs/<40-hex sha>": "blob",
}
LIST_A_PINNED_STATEMENT: Final[str] = (
    "List A is valid for {owner}/{name} only: the owner and the name are inside every ruled "
    "pattern. A target naming another repository is not served by List A and needs transport "
    "work that v5.0 does not do."
)
TEMPLATE_ROOT: Final[str] = "<api_base>/repos/<owner>/<repo>"

_STRING_NAMES: Final[dict[str, str]] = {
    "host": "API_HOST",
    "base_url": "API_BASE_URL",
    "repository_owner": "REPOSITORY_OWNER",
    "repository_name": "REPOSITORY_NAME",
}


class AllowlistUnreadableError(ValueError):
    """The transport source holds a shape the reader does not know."""


def _assignments(tree: ast.Module) -> dict[str, list[ast.expr]]:
    found: dict[str, list[ast.expr]] = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target, value = node.targets[0], node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            target, value = node.target, node.value
        else:
            continue
        if isinstance(target, ast.Name):
            found.setdefault(target.id, []).append(value)
    return found


def _single(assigns: dict[str, list[ast.expr]], name: str) -> ast.expr:
    values = assigns.get(name, [])
    if len(values) != 1:
        raise AllowlistUnreadableError(f"{name}: expected one binding, found {len(values)}")
    return values[0]


def _string(assigns: dict[str, list[ast.expr]], name: str) -> str:
    node = _single(assigns, name)
    if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
        raise AllowlistUnreadableError(f"{name}: not a string constant")
    return node.value


def _methods(node: ast.expr) -> list[str]:
    ok = (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "frozenset"
        and len(node.args) == 1
        and not node.keywords
        and isinstance(node.args[0], ast.Set)
    )
    if not ok:
        raise AllowlistUnreadableError("ALLOWED_HTTP_METHODS: not frozenset of a set literal")
    methods: list[str] = []
    for element in node.args[0].elts:  # type: ignore[attr-defined]
        if not (isinstance(element, ast.Constant) and isinstance(element.value, str)):
            raise AllowlistUnreadableError("ALLOWED_HTTP_METHODS: a method is not a string")
        methods.append(element.value)
    return sorted(methods)


def _template(node: ast.expr, position: int) -> str:
    label = f"RULED_URL_PATTERNS[{position}]"
    ok = (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "re"
        and node.func.attr == "compile"
        and len(node.args) == 1
        and not node.keywords
        and isinstance(node.args[0], ast.JoinedStr)
    )
    if not ok:
        raise AllowlistUnreadableError(f"{label}: not re.compile of an f-string")
    text = ""
    for part in node.args[0].values:  # type: ignore[attr-defined]
        if isinstance(part, ast.Constant) and isinstance(part.value, str):
            text += part.value
        elif (
            isinstance(part, ast.FormattedValue)
            and isinstance(part.value, ast.Name)
            and part.value.id in PLACEHOLDERS
            and part.conversion == -1
            and part.format_spec is None
        ):
            text += PLACEHOLDERS[part.value.id]
        else:
            raise AllowlistUnreadableError(f"{label}: an f-string part is not a known name")
    return text


def read_allowlist(source_text: str) -> dict:
    """The allowlist a transport source text declares; raises on anything unknown."""
    assigns = _assignments(ast.parse(source_text))
    for name, pinned in HELPER_DEFINITIONS.items():
        if ast.unparse(_single(assigns, name)) != pinned:
            raise AllowlistUnreadableError(f"{name}: defined differently from its pinned text")
    reading: dict = {key: _string(assigns, name) for key, name in _STRING_NAMES.items()}
    reading["methods"] = _methods(_single(assigns, "ALLOWED_HTTP_METHODS"))
    patterns = _single(assigns, "RULED_URL_PATTERNS")
    if not isinstance(patterns, ast.Tuple):
        raise AllowlistUnreadableError("RULED_URL_PATTERNS: not a tuple literal")
    reading["path_templates"] = [_template(el, i) for i, el in enumerate(patterns.elts)]
    return reading


def list_a(repository_root: Path) -> dict:
    """List A with the transport's path and sha256 bound to it."""
    raw = (repository_root / TRANSPORT_RELATIVE_PATH).read_bytes()
    if b"\r" in raw:
        raise AllowlistUnreadableError("the transport source holds a CR byte")
    reading = read_allowlist(raw.decode("utf-8"))
    names: list[str] = []
    for template in reading["path_templates"]:
        if not template.startswith(TEMPLATE_ROOT):
            raise AllowlistUnreadableError(f"template outside the repository root: {template}")
        suffix = template[len(TEMPLATE_ROOT) :]
        if suffix not in PATH_NAMES:
            raise AllowlistUnreadableError(f"template with no pinned name: {template}")
        names.append(PATH_NAMES[suffix])
    reading["transport_source"] = {
        "path": TRANSPORT_RELATIVE_PATH,
        "sha256": hashlib.sha256(raw).hexdigest(),
    }
    reading["scheme"] = reading["base_url"].partition("://")[0]
    reading["path_names"] = names
    reading["pinned_statement"] = LIST_A_PINNED_STATEMENT.format(
        owner=reading["repository_owner"], name=reading["repository_name"]
    )
    return reading
