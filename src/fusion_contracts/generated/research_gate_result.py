# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated

from pydantic import Field

from fusion_contracts.base import ContractModel


class ResearchGateResult(ContractModel):
    passed: Annotated[bool, Field(title="Passed")]
    citation_count: Annotated[int, Field(ge=0, title="Citation Count")]
    gap_queries: Annotated[list[str], Field(title="Gap Queries")] = []
