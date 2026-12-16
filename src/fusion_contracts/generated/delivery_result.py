# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated, Any

from pydantic import Field

from fusion_contracts.base import ContractModel
from fusion_contracts.generated.job_state_enum import JobState


class DeliveryResult(ContractModel):
    job_id: Annotated[str, Field(title="Job Id")]
    status: JobState
    pptx_uri: Annotated[str | None, Field(title="Pptx Uri")] = None
    revision: Annotated[int | None, Field(title="Revision")] = None
    harness_score: Annotated[float | None, Field(title="Harness Score")] = None
    degradation_flags: Annotated[list[str], Field(title="Degradation Flags")] = []
    residual_warnings: Annotated[
        list[dict[str, Any]], Field(title="Residual Warnings")
    ] = []
    fallback_markdown: Annotated[str | None, Field(title="Fallback Markdown")] = None
