# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated

from pydantic import Field

from fusion_contracts.base import ContractModel


class BudgetConfig(ContractModel):
    max_wall_sec: Annotated[float, Field(title="Max Wall Sec")] = 180.0
    max_tokens: Annotated[int, Field(title="Max Tokens")] = 120000
    max_research_retries: Annotated[int, Field(title="Max Research Retries")] = 2
    max_static_patch_rounds: Annotated[int, Field(title="Max Static Patch Rounds")] = 3
    max_visual_patch_rounds: Annotated[int, Field(title="Max Visual Patch Rounds")] = 2
    max_slide_patches: Annotated[int, Field(title="Max Slide Patches")] = 3
    max_total_patch_calls: Annotated[int, Field(title="Max Total Patch Calls")] = 5
    min_score_gain_per_round: Annotated[
        float, Field(title="Min Score Gain Per Round")
    ] = 0.05
