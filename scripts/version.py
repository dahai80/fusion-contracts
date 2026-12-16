import json
import logging
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    version = sys.argv[1].removeprefix("v")
    if not re.fullmatch(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)", version):
        raise SystemExit("Release version must be a semantic major.minor.patch version")
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    for current in (project["project"]["version"], package["version"]):
        if current != version:
            raise SystemExit(f"Version mismatch: repository declares {current}, tag requests {version}")
    logger.info("Verified release version %s", version)


if __name__ == "__main__":
    main()
