"""D35-12 / R35-P2 tests: the zero-argument seam contract, the no-provider-import contract, and the
unchanged demo1a providers injected as two of the six seams.

Every contract check carries a planted negative control, so a check that cannot fire is caught
here and not in a later phase. Nothing here is a developer ruling.
"""

from __future__ import annotations

import ast
import inspect
import subprocess
import types
from pathlib import Path
from typing import Final, Protocol

import test_aa4_launcher_purity
from test_aa4_launcher_purity import _targets
from test_demo1a_evidence_acquisition import _real_seams
from test_demo2_supplied_artifact_seam import _kwargs as _supplied_kwargs

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo2_supplied_artifact_seam as seam

REPO_ROOT = Path(__file__).resolve().parent.parent
_PROVIDER_FILES: Final[tuple[str, ...]] = (
    "src/hayes_verify/demo1a_repository_evidence_provider.py",
    "src/hayes_verify/demo1a_platform_evidence_provider.py",
)
_CERTIFIED_COMMIT: Final[str] = "c5d7a56df4"

_DEMO2_MODULES: Final[tuple[tuple[object, str], ...]] = (
    (acquisition, "hayes_verify.demo2_evidence_acquisition"),
    (seam, "hayes_verify.demo2_supplied_artifact_seam"),
)

# Written out in full: the point of the check is that none of these ever appears in an import
# statement of a demo2 module. Providers reach the orchestrator only by injection (R35-P2).
_FORBIDDEN_IMPORTS: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify.demo1a_evidence_acquisition",
        "hayes_verify.demo1b_evidence_acquisition",
        "hayes_verify.demo1a_repository_evidence_provider",
        "hayes_verify.demo1a_platform_evidence_provider",
        "hayes_verify.demo1a_git_reader",
        "hayes_verify.demo1b_live_repository_evidence_provider",
        "hayes_verify.demo1b_live_platform_evidence_provider",
        "hayes_verify.demo1b_github_transport",
    }
)
_SEAM_MODULE_NAME: Final[str] = "hayes_verify.demo2_supplied_artifact_seam"


def _seam_signature_offenders(module: object) -> list[str]:
    """Every public class the module itself defines whose `__call__` takes a parameter list other
    than exactly `("self",)`. Restricted by `__module__` equality, so a class imported into the
    module's namespace is never mistaken for one it defines."""
    offenders: list[str] = []
    for name, obj in vars(module).items():
        if name.startswith("_") or not isinstance(obj, type):
            continue
        if obj.__module__ != getattr(module, "__name__", None):
            continue
        if "__call__" not in obj.__dict__:
            continue
        if tuple(inspect.signature(obj.__dict__["__call__"]).parameters) != ("self",):
            offenders.append(name)
    return offenders


def _forbidden_imports(source: str, module_name: str, forbidden: frozenset[str]) -> set[str]:
    """Every member of `forbidden` that `source` imports under any alias. AST-based, never a
    substring scan: a docstring may name a provider in prose. Targets come from
    `test_aa4_launcher_purity._targets`, so `import X as Y` and `from X import Y` both resolve."""
    found: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            found.update(_targets(node, module_name))
    return found & forbidden


def _source_of(module: object) -> str:
    return Path(inspect.getsourcefile(module)).read_text(encoding="utf-8")  # type: ignore[arg-type]


# ---------------------------------------------------------------------------------------------
# Zero-argument seams
# ---------------------------------------------------------------------------------------------


def test_every_demo2_seam_call_signature_is_zero_argument() -> None:
    for module, _name in _DEMO2_MODULES:
        assert _seam_signature_offenders(module) == [], module.__name__
    protocols = (
        acquisition.ProfileProvider,
        acquisition.TargetProvider,
        acquisition.RepositoryEvidenceProvider,
        acquisition.PlatformEvidenceProvider,
        acquisition.SuppliedEvidenceProvider,
    )
    assert len(protocols) == 5
    for protocol in protocols + (seam.SuppliedArtifactSeam,):
        parameters = tuple(inspect.signature(protocol.__call__).parameters)
        assert parameters == ("self",), (protocol.__name__, parameters)


def test_the_signature_check_fires_on_a_planted_one_argument_seam() -> None:
    class PlantedSeam(Protocol):
        def __call__(self, repository_root: object) -> object:
            ...

    assert tuple(inspect.signature(PlantedSeam.__call__).parameters) != ("self",)
    PlantedSeam.__module__ = "planted_module"
    fake_module = types.ModuleType("planted_module")
    fake_module.PlantedSeam = PlantedSeam  # type: ignore[attr-defined]
    assert _seam_signature_offenders(fake_module) == ["PlantedSeam"]


# ---------------------------------------------------------------------------------------------
# No provider or demo1 orchestrator import
# ---------------------------------------------------------------------------------------------


def test_demo2_modules_import_no_provider_or_demo1_orchestrator() -> None:
    for module, name in _DEMO2_MODULES:
        found = _forbidden_imports(_source_of(module), name, _FORBIDDEN_IMPORTS)
        assert found == set(), (name, sorted(found))
    # The orchestrator never reaches the seam module either: its closure stays typing only.
    orchestrator = _forbidden_imports(
        _source_of(acquisition),
        "hayes_verify.demo2_evidence_acquisition",
        frozenset({_SEAM_MODULE_NAME}),
    )
    assert orchestrator == set()
    assert test_aa4_launcher_purity._targets is _targets


def test_the_import_scan_fires_on_a_planted_provider_import() -> None:
    host = "hayes_verify.demo2_evidence_acquisition"
    git_reader = "hayes_verify." + "demo1a_git_reader"
    platform = "hayes_verify." + "demo1a_platform_evidence_provider"
    seam_module = "hayes_verify." + "demo2_supplied_artifact_seam"
    plain = "im" + "port " + git_reader + "\n"
    from_form = "from hayes_verify im" + "port demo1a_git_reader\n"
    aliased = "im" + "port " + platform + " as _p\n"
    assert _forbidden_imports(plain, host, _FORBIDDEN_IMPORTS) == {git_reader}
    assert _forbidden_imports(from_form, host, _FORBIDDEN_IMPORTS) == {git_reader}
    assert _forbidden_imports(aliased, host, _FORBIDDEN_IMPORTS) == {platform}
    planted_seam = "im" + "port " + seam_module + "\n"
    assert _forbidden_imports(planted_seam, host, frozenset({seam_module})) == {seam_module}
    assert _forbidden_imports('"""' + plain + '"""\n', host, _FORBIDDEN_IMPORTS) == set()


# ---------------------------------------------------------------------------------------------
# The real demo1a providers, injected unchanged
# ---------------------------------------------------------------------------------------------


def _recording(provider) -> tuple[object, list]:
    """A zero-argument seam calling `provider` and keeping the one envelope it returns."""
    kept: list = []

    def _seam() -> dict:
        envelope = provider()
        kept.append(envelope)
        return envelope

    return _seam, kept


def _supplied_seams() -> dict:
    ids = {
        "EMS_SERVICE_EVIDENCE": ("service_evidence_provider", "EV-9101"),
        "EMS_ORGANIZATIONAL_EVIDENCE": ("organizational_evidence_provider", "EV-9102"),
        "EMS_APPLICATION_EVIDENCE": ("application_evidence_provider", "EV-9103"),
        "EMS_EMS_EVIDENCE": ("ems_evidence_provider", "EV-9104"),
    }
    return {
        keyword: seam.SuppliedArtifactSeam(**_supplied_kwargs(cls, evidence_record_id=record_id))
        for cls, (keyword, record_id) in ids.items()
    }


def _git_diff_is_quiet(paths: tuple[str, ...]) -> bool:
    completed = subprocess.run(
        ["git", "diff", "--quiet", _CERTIFIED_COMMIT, "--", *paths],
        cwd=REPO_ROOT,
        check=False,
        capture_output=True,
    )
    return completed.returncode == 0


def test_the_demo1a_providers_are_injected_as_two_of_six_seams(tmp_path: Path) -> None:
    real = _real_seams(tmp_path)
    repository_seam, repository_kept = _recording(real["repository_evidence_provider"])
    platform_seam, platform_kept = _recording(real["platform_evidence_provider"])
    result = acquisition.acquire_six_class_evidence(
        profile_provider=real["profile_provider"],
        target_provider=real["target_provider"],
        repository_evidence_provider=repository_seam,
        platform_evidence_provider=platform_seam,
        minimum_counts=dict.fromkeys(acquisition.SIX_EVIDENCE_SOURCE_CLASSES, 1),
        **_supplied_seams(),
    )
    assert result["run"]["state"] == acquisition.RUN_ACCEPTED, result["run"]
    statuses = {cls: entry["status"] for cls, entry in result["classes"].items()}
    assert statuses == dict.fromkeys(acquisition.SIX_EVIDENCE_SOURCE_CLASSES, "ACQUIRED"), statuses
    assert len(repository_kept) == 1 and len(platform_kept) == 1

    fields = acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS
    for cls, kept in (
        ("EMS_REPOSITORY_EVIDENCE", repository_kept[0]),
        ("EMS_PLATFORM_EVIDENCE", platform_kept[0]),
    ):
        projected = tuple({field: record[field] for field in fields} for record in kept["records"])
        assert projected, f"{cls} returned no record, so the projection proves nothing"
        assert result["classes"][cls]["records"] == projected
    assert acquisition.observation_binding_problems(result) == []

    assert _git_diff_is_quiet(_PROVIDER_FILES), "a certified provider differs from c5d7a56df4"


def test_a_real_repository_seam_on_another_commit_is_refused_alone(tmp_path: Path) -> None:
    real = _real_seams(tmp_path, bind_repository_to_root_commit=True)
    result = acquisition.acquire_six_class_evidence(
        profile_provider=real["profile_provider"],
        target_provider=real["target_provider"],
        repository_evidence_provider=real["repository_evidence_provider"],
        platform_evidence_provider=real["platform_evidence_provider"],
        minimum_counts=dict.fromkeys(acquisition.SIX_EVIDENCE_SOURCE_CLASSES, 1),
        **_supplied_seams(),
    )
    assert result["run"]["state"] == acquisition.RUN_ACCEPTED
    repository = result["classes"]["EMS_REPOSITORY_EVIDENCE"]
    assert repository["status"] == "EVIDENCE_REPOSITORY_COMMIT_MISMATCH"
    assert repository["records"] == () and repository["observations"] == ()
    others = {
        cls: entry["status"]
        for cls, entry in result["classes"].items()
        if cls != "EMS_REPOSITORY_EVIDENCE"
    }
    assert others == dict.fromkeys(others, "ACQUIRED")
    assert len(others) == 5
