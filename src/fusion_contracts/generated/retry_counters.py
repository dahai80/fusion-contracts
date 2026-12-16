# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated

from pydantic import Field

from fusion_contracts.base import ContractModel


class RetryCounters(ContractModel):
    research: Annotated[int, Field(title="Research")] = 0
    static_patch: Annotated[int, Field(title="Static Patch")] = 0
    visual_patch: Annotated[int, Field(title="Visual Patch")] = 0
    total_patch_calls: Annotated[int, Field(title="Total Patch Calls")] = 0
    infra_transient: Annotated[int, Field(title="Infra Transient")] = 0
    revision_conflict: Annotated[int, Field(title="Revision Conflict")] = 0
