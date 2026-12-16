# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated, Any

from pydantic import ConfigDict, Field

from fusion_contracts.base import ContractModel
from fusion_contracts.generated.slide_node import SlideNode


class DeckAST(ContractModel):
    model_config = ConfigDict(
        extra="allow",
    )
    schema_version: Annotated[str, Field(title="Schema Version")] = "1.0"
    meta: Annotated[dict[str, Any], Field(title="Meta")]
    theme: Annotated[dict[str, Any], Field(title="Theme")]
    slides: Annotated[list[SlideNode], Field(title="Slides")]
