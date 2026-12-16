import importlib.util
import logging
from pathlib import Path
from unittest.mock import Mock, patch

import pytest

SCRIPT = Path(__file__).parents[1] / "scripts" / "generate-homebrew.py"
SPEC = importlib.util.spec_from_file_location("generate_homebrew", SCRIPT)
homebrew = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(homebrew)


def test_homebrew_generator_rejects_incompatible_pydantic_core(caplog):
    caplog.set_level(logging.INFO)

    def fake_download(package, version):
        metadata = {"info": {"version": version or "latest", "requires_dist": []}}
        if package == "pydantic":
            metadata["info"]["requires_dist"] = ["pydantic-core==2.0.0"]
        return f"https://example.invalid/{package}.tar.gz", "0" * 64, metadata

    with patch.object(homebrew, "download_sdist", side_effect=fake_download):
        with pytest.raises(ValueError, match="incompatible with pydantic"):
            homebrew.render("0.1.0")
    assert any(record.levelno == logging.ERROR for record in caplog.records)


def test_homebrew_generator_writes_verified_formula(tmp_path, caplog):
    caplog.set_level(logging.ERROR)
    output = tmp_path / "fusion-contracts.rb"
    versions = {
        "annotated-types": "0.8.0",
        "pydantic": "2.13.4",
        "pydantic-core": "2.50.5",
        "typing-extensions": "4.16.0",
        "typing-inspection": "0.4.5",
    }

    def fake_download(package, version):
        requirements = [f"pydantic-core=={versions['pydantic-core']}"] if package == "pydantic" else []
        metadata = {"info": {"version": version or versions[package], "requires_dist": requirements}}
        return f"https://files.pythonhosted.org/{package}.tar.gz", "0" * 64, metadata

    with patch.object(homebrew, "download_sdist", side_effect=fake_download):
        with patch.object(homebrew.sys, "argv", ["generate-homebrew.py", "--output", str(output)]):
            assert homebrew.main() == 0
    formula = output.read_text(encoding="utf-8")
    assert "virtualenv_install_with_resources" in formula
    assert 'system bin/"fusion-contracts", "verify"' in formula
    assert formula.count("resource ") == 5


def test_homebrew_formula_satisfies_style_rules():
    formula = homebrew.TEMPLATE
    assert "include Language::Python::Virtualenv\n\n  desc" in formula
    assert '"#{bin}/' not in formula.replace("#{{bin}}/", "")
    assert formula.index('depends_on "rust" => :build') < formula.index('depends_on "python@3.12"')


def test_homebrew_generator_does_not_write_when_publication_is_missing(tmp_path, caplog):
    caplog.set_level(logging.ERROR)
    output = tmp_path / "fusion-contracts.rb"
    download = Mock(side_effect=AssertionError("Published package is unavailable"))
    args = ["generate-homebrew.py", "--output", str(output)]
    with patch.object(homebrew, "download_sdist", download):
        with patch.object(homebrew.sys, "argv", args):
            with pytest.raises(AssertionError, match="unavailable"):
                homebrew.main()
    assert not output.exists()
    download.assert_called_once_with("fusion-contracts", "0.1.0")
    assert any(record.levelno == logging.ERROR for record in caplog.records)
