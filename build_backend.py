import logging
import shutil
from pathlib import Path

from setuptools import build_meta

logger = logging.getLogger(__name__)


def stage_public_assets() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    root = Path(__file__).resolve().parent
    target = root / "src" / "fusion_contracts"
    for name in ("contracts", "typescript"):
        destination = target / name
        if destination.exists():
            shutil.rmtree(destination)
        shutil.copytree(root / name, destination)
        logger.info("Staged %s in %s", name, destination)
    (target / "py.typed").write_text("", encoding="utf-8")


def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    stage_public_assets()
    return build_meta.build_wheel(wheel_directory, config_settings, metadata_directory)


def build_editable(wheel_directory, config_settings=None, metadata_directory=None):
    stage_public_assets()
    return build_meta.build_editable(wheel_directory, config_settings, metadata_directory)


def get_requires_for_build_editable(config_settings=None):
    return build_meta.get_requires_for_build_editable(config_settings)


def build_sdist(sdist_directory, config_settings=None):
    stage_public_assets()
    return build_meta.build_sdist(sdist_directory, config_settings)
