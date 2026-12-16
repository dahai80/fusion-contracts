import hashlib
import json
import logging
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT.parent / "fusion-site" / "contracts"
DESTINATION = ROOT / "contracts"
logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    sources = sorted(SOURCE.glob("*.json"))
    if len(sources) != 17:
        raise SystemExit(f"Expected 17 source contracts, found {len(sources)}")
    DESTINATION.mkdir(exist_ok=True)
    manifest = {}
    for source in sources:
        data = source.read_bytes()
        target = DESTINATION / source.name
        target.write_bytes(data)
        manifest[source.stem] = hashlib.sha256(data).hexdigest()
        logger.info("Migrated %s sha256=%s", source.name, manifest[source.stem])
    (DESTINATION / "manifest.json").write_text(json.dumps(manifest, indent=4) + "\n")


if __name__ == "__main__":
    main()
