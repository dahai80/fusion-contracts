# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated, Literal

from pydantic import ConfigDict, Field

from fusion_contracts.base import ContractModel


class VlmSlideAssessment(ContractModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    slide_id: Annotated[str, Field(max_length=64, min_length=2, title="Slide Id")]
    critical_defects: Annotated[
        list[Literal["text_truncated", "element_occluded", "unreadable_contrast"]], Field(title="Critical Defects")
    ] = []
    actionable_fixes: Annotated[
        list[str], Field(max_length=3, title="Actionable Fixes")
    ] = []
    readability: Annotated[float, Field(ge=1.0, le=5.0, title="Readability")]
    hierarchy: Annotated[float, Field(ge=1.0, le=5.0, title="Hierarchy")]
    alignment: Annotated[float, Field(ge=1.0, le=5.0, title="Alignment")]
    density_balance: Annotated[float, Field(ge=1.0, le=5.0, title="Density Balance")]
