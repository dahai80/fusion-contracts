# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated

from pydantic import Field

from fusion_contracts.base import ContractModel


class RawSearchHit(ContractModel):
    title: Annotated[str, Field(title="Title")]
    authors: Annotated[str, Field(title="Authors")] = ""
    year: Annotated[int | None, Field(title="Year")] = None
    venue: Annotated[str, Field(title="Venue")] = ""
    url: Annotated[str, Field(title="Url")]
    snippet: Annotated[str, Field(title="Snippet")]
    arxiv_id: Annotated[str | None, Field(title="Arxiv Id")] = None
