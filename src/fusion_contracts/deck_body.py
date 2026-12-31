# Strict deck slide body models mirroring office_api.deck_ast (deck v1).
# office-api owns rendering-side defaults; this module is the cross-repo
# validation source so upstream producers (deck pipeline patcher, compilers)
# can reject invalid payloads before they reach office-api. Keep in sync with
# services/office-api/src/office_api/deck_ast.py — the field sets below were
# copied verbatim from that file.
from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator

LayoutType = Literal[
    "cover",
    "section_divider",
    "kpi_grid",
    "comparison_matrix",
    "timeline",
    "two_column_split",
    "card_grid",
    "architecture_flow",
    "chart_callout",
]


class CoverBody(BaseModel):
    model_config = ConfigDict(extra="ignore")
    kind: Literal["cover"] = "cover"
    badges: list[str] = Field(default_factory=list, max_length=3)


class SectionDividerBody(BaseModel):
    model_config = ConfigDict(extra="ignore")
    kind: Literal["section_divider"] = "section_divider"
    section_index: str
    framing_question: str


class KpiCard(BaseModel):
    model_config = ConfigDict(extra="ignore")
    value: str
    label: str
    delta: str | None = None
    sentiment: Literal["positive", "negative", "neutral"] = "neutral"
    detail: str


class KpiGridBody(BaseModel):
    model_config = ConfigDict(extra="ignore")
    kind: Literal["kpi_grid"] = "kpi_grid"
    cards: list[KpiCard] = Field(min_length=1, max_length=4)


class MatrixColumn(BaseModel):
    model_config = ConfigDict(extra="ignore")
    key: str
    header: str
    highlight: bool = False


class ComparisonMatrixBody(BaseModel):
    model_config = ConfigDict(extra="ignore")
    kind: Literal["comparison_matrix"] = "comparison_matrix"
    columns: list[MatrixColumn] = Field(min_length=2, max_length=8)
    rows: list[dict[str, str]] = Field(min_length=1, max_length=12)
    footnote: str | None = None


class TimelineMilestone(BaseModel):
    model_config = ConfigDict(extra="ignore")
    period: str
    headline: str
    summary: str
    tag: str | None = None


class TimelineBody(BaseModel):
    model_config = ConfigDict(extra="ignore")
    kind: Literal["timeline"] = "timeline"
    milestones: list[TimelineMilestone] = Field(min_length=2, max_length=5)


class CodeBlock(BaseModel):
    model_config = ConfigDict(extra="ignore")
    language: str
    code: str = Field(max_length=4000)


class ColumnItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    label: str
    detail: str


class ColumnPane(BaseModel):
    model_config = ConfigDict(extra="ignore")
    heading: str
    tone: Literal["positive", "negative", "neutral"] = "neutral"
    items: list[ColumnItem] | None = None
    code_block: CodeBlock | None = None


class TwoColumnSplitBody(BaseModel):
    model_config = ConfigDict(extra="ignore")
    kind: Literal["two_column_split"] = "two_column_split"
    variant: Literal["contrast", "text_plus_code", "balanced"] = "balanced"
    left: ColumnPane
    right: ColumnPane


class ContentCard(BaseModel):
    model_config = ConfigDict(extra="ignore")
    tag: str | None = None
    heading: str
    points: list[str] = Field(min_length=1, max_length=3)


class CardGridBody(BaseModel):
    model_config = ConfigDict(extra="ignore")
    kind: Literal["card_grid"] = "card_grid"
    grid: Literal["2x2", "1x3", "2x3"]
    cards: list[ContentCard] = Field(min_length=1, max_length=6)


class ArchNode(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    label: str
    sublabel: str | None = None
    tone: Literal["primary", "neutral", "warn"] = "neutral"


class ArchLayer(BaseModel):
    model_config = ConfigDict(extra="ignore")
    layer_id: str
    label: str
    nodes: list[ArchNode] = Field(min_length=1, max_length=16)


class ArchEdge(BaseModel):
    model_config = ConfigDict(extra="ignore", populate_by_name=True)
    from_node: str = Field(alias="from")
    to_node: str = Field(alias="to")
    label: str | None = None
    style: Literal["solid", "dashed"] = "solid"


class ArchitectureFlowBody(BaseModel):
    model_config = ConfigDict(extra="ignore", populate_by_name=True)
    kind: Literal["architecture_flow"] = "architecture_flow"
    direction: Literal["LR", "TB"] = "LR"
    layers: list[ArchLayer] = Field(min_length=1, max_length=8)
    edges: list[ArchEdge] = Field(default_factory=list)


class ChartSeries(BaseModel):
    model_config = ConfigDict(extra="ignore")
    name: str
    values: list[float] = Field(min_length=1, max_length=12)


class ChartSpec(BaseModel):
    model_config = ConfigDict(extra="ignore")
    chart_type: Literal["bar", "line", "scatter"] = "bar"
    categories: list[str] = Field(min_length=1, max_length=12)
    series: list[ChartSeries] = Field(min_length=1, max_length=4)
    unit: str | None = None


class ChartInsight(BaseModel):
    model_config = ConfigDict(extra="ignore")
    heading: str
    detail: str


class ChartCalloutBody(BaseModel):
    model_config = ConfigDict(extra="ignore")
    kind: Literal["chart_callout"] = "chart_callout"
    chart: ChartSpec
    insights: list[ChartInsight] = Field(min_length=1, max_length=3)


DeckBody = (
    CoverBody
    | SectionDividerBody
    | KpiGridBody
    | ComparisonMatrixBody
    | TimelineBody
    | TwoColumnSplitBody
    | CardGridBody
    | ArchitectureFlowBody
    | ChartCalloutBody
)


class DeckSlidePayload(BaseModel):
    # The strict slide shape office-api validates on every patch. Slide id
    # pattern, layout/body agreement and the full body union all match
    # office_api.deck_ast.SlideNode.
    model_config = ConfigDict(extra="ignore", populate_by_name=True)
    slide_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{2,48}$")
    layout: LayoutType
    kicker: str | None = None
    title: str = Field(min_length=1)
    takeaway: str | None = None
    citations: list[dict[str, Any]] = Field(default_factory=list, max_length=8)
    speaker_notes: str | None = None
    body: DeckBody

    @model_validator(mode="after")
    def _layout_matches_body(self) -> "DeckSlidePayload":
        if self.layout != self.body.kind:
            raise ValueError(f"layout {self.layout!r} does not match body.kind {self.body.kind!r}")
        return self


def validate_deck_slide_payload(slide: Any) -> list[str]:
    # Validate a slide payload against the strict office-api shape. Returns
    # the list of validation error locations (empty list = valid). Non-dict
    # input is invalid by definition.
    if not isinstance(slide, dict):
        return ["slide: value is not an object"]
    try:
        DeckSlidePayload.model_validate(slide)
    except ValidationError as exc:
        return [f"{'.'.join(str(p) for p in err['loc'])}: {err['msg']}" for err in exc.errors()]
    return []


__all__ = [
    "ArchEdge",
    "ArchLayer",
    "ArchNode",
    "ArchitectureFlowBody",
    "CardGridBody",
    "ChartCalloutBody",
    "ChartInsight",
    "ChartSeries",
    "ChartSpec",
    "CodeBlock",
    "ColumnItem",
    "ColumnPane",
    "ComparisonMatrixBody",
    "ContentCard",
    "CoverBody",
    "DeckBody",
    "DeckSlidePayload",
    "KpiCard",
    "KpiGridBody",
    "MatrixColumn",
    "SectionDividerBody",
    "TimelineBody",
    "TimelineMilestone",
    "TwoColumnSplitBody",
    "validate_deck_slide_payload",
]
