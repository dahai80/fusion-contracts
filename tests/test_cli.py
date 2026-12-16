import hashlib
import json
import subprocess
import sys
from pathlib import Path

from fusion_contracts import CONTRACTS_DIR
from fusion_contracts.cli import verify_contracts


def test_cli_verifies_manifest() -> None:
    assert verify_contracts() == []


def test_cli_lists_contracts_and_resolves_path() -> None:
    listed = subprocess.run(
        [sys.executable, "-m", "fusion_contracts.cli", "list"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    assert len(listed) == 17
    result = subprocess.run(
        [sys.executable, "-m", "fusion_contracts.cli", "path", "deck_ast"],
        check=True,
        capture_output=True,
        text=True,
    )
    path = Path(result.stdout.strip())
    assert path == CONTRACTS_DIR / "deck_ast.json"
    manifest = json.loads((CONTRACTS_DIR / "manifest.json").read_text())
    assert hashlib.sha256(path.read_bytes()).hexdigest() == manifest["deck_ast"]
