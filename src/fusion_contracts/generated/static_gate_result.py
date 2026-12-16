# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated

from pydantic import Field

from fusion_contracts.base import ContractModel


class StaticGateResult(ContractModel):
    passed: Annotated[bool, Field(title="Passed")]
    static_score: Annotated[float, Field(ge=0.0, le=1.0, title="Static Score")]
    blocking_slide_ids: Annotated[list[str], Field(title="Blocking Slide Ids")] = []
    error_count: Annotated[int, Field(ge=0, title="Error Count")] = 0
    warning_count: Annotated[int, Field(ge=0, title="Warning Count")] = 0
