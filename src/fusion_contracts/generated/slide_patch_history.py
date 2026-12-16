# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated

from pydantic import Field

from fusion_contracts.base import ContractModel


class SlidePatchHistory(ContractModel):
    patch_count: Annotated[int, Field(title="Patch Count")] = 0
    seen_hashes: Annotated[list[str], Field(title="Seen Hashes")] = []
    last_defect_count: Annotated[int, Field(title="Last Defect Count")] = 999
    l1_downgraded: Annotated[bool, Field(title="L1 Downgraded")] = False
