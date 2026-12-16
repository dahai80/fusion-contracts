# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated, Any

from pydantic import Field

from fusion_contracts.base import ContractModel


class BestRevision(ContractModel):
    revision: Annotated[int, Field(title="Revision")]
    pptx_uri: Annotated[str, Field(title="Pptx Uri")]
    harness_score: Annotated[float, Field(ge=0.0, le=1.0, title="Harness Score")]
    remaining_warnings: Annotated[int, Field(ge=0, title="Remaining Warnings")] = 0
    diagnostics_snapshot: Annotated[
        list[dict[str, Any]], Field(title="Diagnostics Snapshot")
    ] = []
