import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_generated_modules_match_manifest() -> None:
    manifest = json.loads((ROOT / "contracts" / "manifest.json").read_text())
    generated = (ROOT / "src" / "fusion_contracts" / "generated").glob("*.py")
    assert {path.stem for path in generated if path.stem != "__init__"} == set(manifest)


def test_public_assets_are_staged_for_python_distribution() -> None:
    package = ROOT / "src" / "fusion_contracts"
    manifest = json.loads((ROOT / "contracts" / "manifest.json").read_text())
    assert (package / "py.typed").exists()
    assert (package / "typescript" / "index.d.ts").exists()
    for name in manifest:
        assert (package / "contracts" / f"{name}.json").read_bytes() == (
            ROOT / "contracts" / f"{name}.json"
        ).read_bytes()


def test_package_versions_are_synchronized() -> None:
    import tomllib

    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    node_package = json.loads((ROOT / "package.json").read_text())
    source = (ROOT / "src" / "fusion_contracts" / "__init__.py").read_text()
    assert project["version"] == node_package["version"]
    assert f'__version__ = "{project["version"]}"' in source


def test_python_runtime_dependencies() -> None:
    import tomllib

    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    assert all(dependency.split(";")[0].startswith("pydantic") for dependency in project["dependencies"])
