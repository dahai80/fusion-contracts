# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated, Literal

from pydantic import ConfigDict, Field, RootModel

from fusion_contracts.base import ContractModel
from fusion_contracts.generated.slide_node import SlideNode


class Op(RootModel[Literal["delete_slide"]]):
    root: Annotated[Literal["delete_slide"], Field(title="Op")]


class DeleteSlideOp(ContractModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    op: Annotated[Literal["delete_slide"], Field(title="Op")]
    slide_id: Annotated[str, Field(title="Slide Id")]


class Op1(RootModel[Literal["insert_after"]]):
    root: Annotated[Literal["insert_after"], Field(title="Op")]


class Op2(RootModel[Literal["reorder_slides"]]):
    root: Annotated[Literal["reorder_slides"], Field(title="Op")]


class ReorderSlidesOp(ContractModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    op: Annotated[Literal["reorder_slides"], Field(title="Op")]
    slide_ids: Annotated[list[str], Field(title="Slide Ids")]


class Op3(RootModel[Literal["replace_slide"]]):
    root: Annotated[Literal["replace_slide"], Field(title="Op")]



class InsertAfterOp(ContractModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    op: Annotated[Literal["insert_after"], Field(title="Op")]
    target_slide_id: Annotated[str, Field(title="Target Slide Id")]
    slide: SlideNode


class ReplaceSlideOp(ContractModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    op: Annotated[Literal["replace_slide"], Field(title="Op")]
    slide_id: Annotated[str, Field(title="Slide Id")]
    slide: SlideNode


class Model(
    RootModel[ReplaceSlideOp | InsertAfterOp | DeleteSlideOp | ReorderSlidesOp]
):
    root: ReplaceSlideOp | InsertAfterOp | DeleteSlideOp | ReorderSlidesOp
