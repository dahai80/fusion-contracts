# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated

from pydantic import Field

from fusion_contracts.base import ContractModel


class VisualGateResult(ContractModel):
    passed: Annotated[bool, Field(title="Passed")]
    visual_score: Annotated[float, Field(ge=0.0, le=1.0, title="Visual Score")]
    failed_slide_defects: Annotated[
        dict[str, list[str]], Field(title="Failed Slide Defects")
    ] = {}
