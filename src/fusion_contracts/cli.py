import argparse
import hashlib
import json
import logging

from fusion_contracts import CONTRACTS_DIR, __version__

logger = logging.getLogger(__name__)


def load_manifest() -> dict[str, str]:
    return json.loads((CONTRACTS_DIR / "manifest.json").read_text(encoding="utf-8"))


def verify_contracts() -> list[str]:
    manifest = load_manifest()
    failures = []
    for name, expected in manifest.items():
        path = CONTRACTS_DIR / f"{name}.json"
        if not path.is_file():
            failures.append(f"{name}: missing")
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != expected:
            failures.append(f"{name}: SHA-256 mismatch")
    logger.info("Verified %d canonical contracts with %d failures", len(manifest), len(failures))
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(prog="fusion-contracts")
    parser.add_argument("--version", action="version", version=__version__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    commands.add_parser("verify")
    show = commands.add_parser("path")
    show.add_argument("name", choices=sorted(load_manifest()))
    arguments = parser.parse_args()
    if arguments.command == "list":
        for name in load_manifest():
            print(name)
        return 0
    if arguments.command == "path":
        print(CONTRACTS_DIR / f"{arguments.name}.json")
        return 0
    failures = verify_contracts()
    if failures:
        for failure in failures:
            logger.error("%s", failure)
        return 1
    print(f"OK: {len(load_manifest())} contracts verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
