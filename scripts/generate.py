import importlib
import json
import logging
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
logger = logging.getLogger(__name__)


def restore_pydantic_defaults(schema: dict) -> dict:
    required = set(schema.get("required", []))
    for name, prop in schema.get("properties", {}).items():
        if name not in required and "default" not in prop:
            if prop.get("type") == "array":
                prop["default"] = []
            elif prop.get("type") == "object" and "$ref" not in prop:
                prop["default"] = {}
            elif "$ref" in prop and prop["$ref"].split("/")[-1] in schema.get("$defs", {}):
                prop["default"] = {}
        if name in {"state", "route_mode", "retries", "budget"}:
            prop["validate_default"] = True
        if name == "route_mode" and set(prop.get("enum", [])) == {"deep_research", "direct_authoring"}:
            prop["enum"] = ["deep_research"]
    for definition in schema.get("$defs", {}).values():
        restore_pydantic_defaults(definition)
    return schema


def generate_python() -> None:
    output = ROOT / "src" / "fusion_contracts" / "generated"
    sources = [path for path in sorted((ROOT / "contracts").glob("*.json")) if path.name != "manifest.json"]
    if len(sources) != 17:
        raise SystemExit(f"Expected 17 canonical schemas, found {len(sources)}")
    output.mkdir(parents=True, exist_ok=True)
    for path in output.glob("*.py"):
        path.unlink()
    logger.info("Cleared stale generated Python modules from %s", output)
    with tempfile.TemporaryDirectory(prefix="fusion-contracts-generate-") as temporary:
        input_directory = Path(temporary)
        for source in sources:
            schema = restore_pydantic_defaults(json.loads(source.read_text(encoding="utf-8")))
            (input_directory / source.name).write_text(json.dumps(schema, indent=4) + "\n", encoding="utf-8")
        arguments = [
            sys.executable,
            "-m",
            "datamodel_code_generator",
            "--input",
            str(input_directory),
            "--input-file-type",
            "jsonschema",
            "--output",
            str(output),
            "--output-model-type",
            "pydantic_v2.BaseModel",
            "--target-python-version",
            "3.11",
            "--disable-timestamp",
            "--use-double-quotes",
            "--use-title-as-name",
            "--use-standard-collections",
            "--collapse-root-models",
            "--use-annotated",
            "--strict-nullable",
            "--use-default",
            "--field-extra-keys",
            "validate_default",
            "--base-class",
            "fusion_contracts.base.ContractModel",
            "--custom-template-dir",
            str(ROOT / "templates"),
            "--custom-file-header",
            "# Generated from canonical JSON Schema. Do not edit manually.",
        ]
        result = subprocess.run(arguments, cwd=ROOT, capture_output=True, text=True, check=False)
        if result.returncode:
            logger.error("Python generation failed: %s%s", result.stdout, result.stderr)
            raise SystemExit(result.returncode)
        enum_arguments = arguments.copy()
        enum_arguments[enum_arguments.index("--input") + 1] = str(input_directory / "job_state_enum.json")
        enum_arguments[enum_arguments.index("--output") + 1] = str(output / "job_state_enum.py")
        enum_arguments[enum_arguments.index("--custom-template-dir") + 1] = str(ROOT / "templates")
        enum_arguments.remove("--collapse-root-models")
        enum_result = subprocess.run(enum_arguments, cwd=ROOT, capture_output=True, text=True, check=False)
        if enum_result.returncode:
            logger.error("Enum generation failed: %s%s", enum_result.stdout, enum_result.stderr)
            raise SystemExit(enum_result.returncode)
    (output / "__init__.py").write_text("")
    shared_imports = {
        "deck_ast.py": ["from fusion_contracts.generated.slide_node import SlideNode"],
        "deck_job_state.py": [
            "from fusion_contracts.generated.best_revision import BestRevision",
            "from fusion_contracts.generated.budget_config import BudgetConfig",
            "from fusion_contracts.generated.retry_counters import RetryCounters",
            "from fusion_contracts.generated.slide_patch_history import SlidePatchHistory",
        ],
        "patch_operation.py": ["from fusion_contracts.generated.slide_node import SlideNode"],
        "patch_operation_list.py": [
            "from fusion_contracts.generated.patch_operation import DeleteSlideOp",
            "from fusion_contracts.generated.patch_operation import InsertAfterOp",
            "from fusion_contracts.generated.patch_operation import ReorderSlidesOp",
            "from fusion_contracts.generated.patch_operation import ReplaceSlideOp",
            "from fusion_contracts.generated.slide_node import SlideNode",
        ],
    }
    for filename, imports in shared_imports.items():
        target = output / filename
        text = target.read_text(encoding="utf-8")
        for import_line in imports:
            class_name = import_line.rsplit(" ", 1)[-1]
            text = re.sub(rf"class {class_name}\(.*?(?=\nclass |\Z)", "", text, flags=re.DOTALL)
            marker = "from fusion_contracts.base import ContractModel\n"
            if import_line not in text:
                text = text.replace(marker, marker + import_line + "\n")
        target.write_text(text, encoding="utf-8")
    root_exports = {
        "best_revision": ["BestRevision"],
        "budget_config": ["BudgetConfig"],
        "deck_ast": ["DeckAST"],
        "deck_job_state": ["DeckJobState"],
        "delivery_result": ["DeliveryResult"],
        "job_state_enum": ["JobState"],
        "locked_source": ["LockedSource"],
        "patch_operation": ["DeleteSlideOp", "InsertAfterOp", "ReorderSlidesOp", "ReplaceSlideOp"],
        "raw_search_hit": ["RawSearchHit"],
        "research_gate_result": ["ResearchGateResult"],
        "retry_counters": ["RetryCounters"],
        "slide_node": ["SlideNode"],
        "slide_patch_history": ["SlidePatchHistory"],
        "static_gate_result": ["StaticGateResult"],
        "visual_gate_result": ["VisualGateResult"],
        "vlm_slide_assessment": ["VlmSlideAssessment"],
    }
    exports = [
        "from fusion_contracts.generated.patch_operation import Model as PatchOperation",
        "from fusion_contracts.generated.patch_operation_list import Model as PatchOperationList",
    ]
    for module, names in root_exports.items():
        exports.append(
            f"from fusion_contracts.generated.{module} import "
            + ", ".join(f"{name} as {name}" for name in names)
        )
    public_names = ["PatchOperation", "PatchOperationList"]
    public_names.extend(name for names in root_exports.values() for name in names)
    (output / "__init__.py").write_text(
        "\n".join(sorted(exports)) + f"\n\n__all__ = {sorted(public_names)!r}\n"
    )
    initializer = ROOT / "src" / "fusion_contracts" / "__init__.py"
    text = initializer.read_text(encoding="utf-8")
    text = re.split(r"\nfrom fusion_contracts\.\w+ import \*", text, maxsplit=1)[0].rstrip()
    public_names.extend(["CONTRACTS_DIR", "PACKAGE_ROOT", "__version__"])
    deck_body_module = importlib.import_module("fusion_contracts.deck_body")
    deck_body_names = sorted(getattr(deck_body_module, "__all__", []))
    public_names.extend(deck_body_names)
    text += "\nfrom fusion_contracts.deck_body import *  # noqa: E402,F403\n"
    text += "from fusion_contracts.generated import *  # noqa: E402,F403\n\n"
    text += f"__all__ = {sorted(public_names)!r}  # noqa: F405\n"
    initializer.write_text(text, encoding="utf-8")
    vlm_slide_assessment = output / "vlm_slide_assessment.py"
    text = vlm_slide_assessment.read_text(encoding="utf-8")
    text = re.sub(r"class CriticalDefect\([^)]*\):.*?(?=\nclass |\Z)", "", text, flags=re.DOTALL)
    text = text.replace("from typing import Annotated", "from typing import Annotated, Literal")
    text = text.replace("from enum import StrEnum\n", "")
    text = text.replace(
        "list[CriticalDefect], Field",
        'list[Literal["text_truncated", "element_occluded", "unreadable_contrast"]], Field',
    )
    vlm_slide_assessment.write_text(text, encoding="utf-8")
    deck_job_state = output / "deck_job_state.py"
    text = deck_job_state.read_text(encoding="utf-8")
    text = re.sub(r"class RouteMode\([^)]*\):.*?(?=\nclass |\Z)", "", text, flags=re.DOTALL)
    text = re.sub(r"class JobState\([^)]*\):.*?(?=\nclass |\Z)", "", text, flags=re.DOTALL)
    text = re.sub(
        r"    route_mode: Annotated\[.*?(?=    state:)",
        '    route_mode: Annotated[Literal["deep_research", "direct_authoring"], Field(title="Route Mode")] = "deep_research"\n',
        text,
        flags=re.DOTALL,
    )
    start = text.index("    state: Annotated[")
    end = text.index("    deck_schema:", start)
    text = text[:start] + '    state: Annotated[JobState, Field(title="JobState", validate_default=True)] = "INIT_TRIAGE"\n' + text[end:]
    text = text.replace("from typing import Annotated,", "from typing import Annotated, Literal,")
    text = text.replace(
        "from fusion_contracts.base import ContractModel",
        "from fusion_contracts.base import ContractModel\nfrom fusion_contracts.generated.job_state_enum import JobState",
    )
    deck_job_state.write_text(text, encoding="utf-8")
    delivery_result = output / "delivery_result.py"
    text = delivery_result.read_text(encoding="utf-8")
    start = text.index("class JobState(")
    end = text.index("class DeliveryResult", start)
    text = text[:start] + text[end:]
    text = text.replace(
        "from fusion_contracts.base import ContractModel",
        "from fusion_contracts.base import ContractModel\nfrom fusion_contracts.generated.job_state_enum import JobState",
    )
    delivery_result.write_text(text, encoding="utf-8")
    lint_result = subprocess.run(
        [sys.executable, "-m", "ruff", "check", "--fix", "--quiet", str(output)],
        cwd=ROOT,
        check=False,
    )
    if lint_result.returncode:
        raise SystemExit(lint_result.returncode)
    logger.info("Generated Python models in %s", output)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    generate_python()
    node = shutil.which("node")
    if node is None:
        raise SystemExit("Node.js is required to generate TypeScript declarations")
    result = subprocess.run([node, str(ROOT / "scripts" / "generate-typescript.mjs")], cwd=ROOT, check=False)
    raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
