import hashlib
import json
from pathlib import Path

import pytest
from pydantic import TypeAdapter, ValidationError

from fusion_contracts import (
    DeckAST,
    DeckJobState,
    DeleteSlideOp,
    InsertAfterOp,
    JobState,
    ResearchGateResult,
    SlideNode,
)
from fusion_contracts.generated.patch_operation_list import Model as PatchOperationList


def test_public_models_share_contract_types() -> None:
    from fusion_contracts.generated.patch_operation_list import InsertAfterOp as ListInsertAfterOp
    from fusion_contracts.generated.slide_node import SlideNode as CanonicalSlideNode

    assert SlideNode is CanonicalSlideNode
    assert InsertAfterOp is ListInsertAfterOp
    assert DeckAST.model_fields["slides"].annotation == list[SlideNode]


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT.parent / "fusion-site" / "contracts"
EXPECTED_MODELS = {
    "deck_ast": "DeckAST",
    "slide_node": "SlideNode",
    "deck_job_state": "DeckJobState",
    "delivery_result": "DeliveryResult",
    "job_state_enum": "JobState",
    "best_revision": "BestRevision",
    "budget_config": "BudgetConfig",
    "retry_counters": "RetryCounters",
    "slide_patch_history": "SlidePatchHistory",
    "research_gate_result": "ResearchGateResult",
    "static_gate_result": "StaticGateResult",
    "visual_gate_result": "VisualGateResult",
    "raw_search_hit": "RawSearchHit",
    "locked_source": "LockedSource",
    "vlm_slide_assessment": "VlmSlideAssessment",
}


def test_schema_manifest() -> None:
    manifest = json.loads((ROOT / "contracts" / "manifest.json").read_text())
    assert len(manifest) == 17
    for name, digest in manifest.items():
        migrated = ROOT / "contracts" / f"{name}.json"
        assert hashlib.sha256(migrated.read_bytes()).hexdigest() == digest
        original = SOURCE / f"{name}.json"
        if original.exists():
            assert migrated.read_bytes() == original.read_bytes()


def test_generated_schema_round_trip_preserves_canonical_constraints() -> None:
    for name in EXPECTED_MODELS:
        source = json.loads((ROOT / "contracts" / f"{name}.json").read_text())
        generated = __import__(f"fusion_contracts.generated.{name}", fromlist=["*"])
        model = getattr(generated, EXPECTED_MODELS[name])
        schema = model.model_json_schema() if hasattr(model, "model_json_schema") else TypeAdapter(model).json_schema()
        schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
        schema["$id"] = f"https://fusion.local/contracts/{name}.json"
        assert schema == source


def test_generated_models_validate_wire_payloads() -> None:
    deck = DeckAST.model_validate({"meta": {}, "theme": {}, "slides": []})
    assert deck.schema_version == "1.0"
    assert DeleteSlideOp.model_validate({"op": "delete_slide", "slide_id": "s1"}).slide_id == "s1"
    assert len(PatchOperationList.model_validate([]).root) == 0
    assert ResearchGateResult(passed=True, citation_count=0).gap_queries == []
    assert DeckJobState(job_id="j", user_prompt="p").state is JobState.INIT_TRIAGE
    with pytest.raises(ValidationError):
        DeleteSlideOp.model_validate({"op": "delete_slide", "slide_id": "s1", "extra": True})
    with pytest.raises(ValidationError):
        ResearchGateResult(passed=True, citation_count=-1)


def test_generated_python_contains_no_docstrings() -> None:
    for path in (ROOT / "src" / "fusion_contracts" / "generated").glob("*.py"):
        assert '"""' not in path.read_text(), path
        assert "disable_docstring" not in path.read_text(), path
