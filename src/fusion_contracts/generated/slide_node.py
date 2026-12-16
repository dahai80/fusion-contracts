# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated, Any

from pydantic import ConfigDict, Field

from fusion_contracts.base import ContractModel


class SlideNode(ContractModel):
    model_config = ConfigDict(
        extra="allow",
    )
    slide_id: Annotated[str, Field(pattern="^[a-zA-Z0-9_-]{2,48}$", title="Slide Id")]
    layout: Annotated[str, Field(title="Layout")]
    kicker: Annotated[str, Field(title="Kicker")] = ""
    title: Annotated[str, Field(title="Title")] = ""
    takeaway: Annotated[str, Field(title="Takeaway")] = ""
    body: Annotated[dict[str, Any], Field(title="Body")] = {}
    citations: Annotated[list[dict[str, Any]], Field(title="Citations")] = []
    speaker_notes: Annotated[str, Field(title="Speaker Notes")] = ""
