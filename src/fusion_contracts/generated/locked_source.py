# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated

from pydantic import Field

from fusion_contracts.base import ContractModel


class LockedSource(ContractModel):
    ref_id: Annotated[str, Field(title="Ref Id")]
    label: Annotated[str, Field(title="Label")]
    url: Annotated[str, Field(title="Url")]
    snippet: Annotated[str, Field(title="Snippet")]
