# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated, Any, Literal, cast

from pydantic import Field

from fusion_contracts.base import ContractModel
from fusion_contracts.generated.best_revision import BestRevision
from fusion_contracts.generated.budget_config import BudgetConfig
from fusion_contracts.generated.job_state_enum import JobState
from fusion_contracts.generated.retry_counters import RetryCounters
from fusion_contracts.generated.slide_patch_history import SlidePatchHistory


class DeckJobState(ContractModel):
    job_id: Annotated[str, Field(title="Job Id")]
    user_prompt: Annotated[str, Field(title="User Prompt")]
    route_mode: Annotated[Literal["deep_research", "direct_authoring"], Field(title="Route Mode")] = "deep_research"
    state: Annotated[JobState, Field(title="JobState", validate_default=True)] = "INIT_TRIAGE"
    deck_schema: Annotated[dict[str, Any] | None, Field(title="Deck Schema")] = None
    research_dossier: Annotated[
        dict[str, Any] | None, Field(title="Research Dossier")
    ] = None
    research_gap_queries: Annotated[list[str], Field(title="Research Gap Queries")] = []
    last_citation_count: Annotated[int, Field(title="Last Citation Count")] = 0
    research_stagnant_rounds: Annotated[
        int, Field(title="Research Stagnant Rounds")
    ] = 0
    deck_id: Annotated[str | None, Field(title="Deck Id")] = None
    current_revision: Annotated[int, Field(title="Current Revision")] = 0
    current_pptx_uri: Annotated[str | None, Field(title="Current Pptx Uri")] = None
    current_ast: Annotated[dict[str, Any] | None, Field(title="Current Ast")] = None
    slide_manifest: Annotated[list[dict[str, Any]], Field(title="Slide Manifest")] = []
    last_diagnostics: Annotated[
        list[dict[str, Any]], Field(title="Last Diagnostics")
    ] = []
    pending_previews: Annotated[
        list[dict[str, Any]], Field(title="Pending Previews")
    ] = []
    visual_defects: Annotated[dict[str, list[str]], Field(title="Visual Defects")] = {}
    best_revision: BestRevision | None = None
    last_static_score: Annotated[float, Field(title="Last Static Score")] = 0.0
    last_composite_score: Annotated[float, Field(title="Last Composite Score")] = 0.0
    dirty_slide_ids: Annotated[list[str], Field(title="Dirty Slide Ids")] = []
    slide_patch_history: Annotated[
        dict[str, SlidePatchHistory],
        Field(title="Slide Patch History", validate_default=True),
    ] = {}
    pending_l1_instructions: Annotated[
        dict[str, str], Field(title="Pending L1 Instructions")
    ] = {}
    retries: Annotated[RetryCounters, Field(validate_default=True)] = cast(
        "RetryCounters", {}
    )
    budget: Annotated[BudgetConfig, Field(validate_default=True)] = cast(
        "BudgetConfig", {}
    )
    used_tokens: Annotated[int, Field(title="Used Tokens")] = 0
    degradation_flags: Annotated[list[str], Field(title="Degradation Flags")] = []
