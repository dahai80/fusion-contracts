# Generated from canonical JSON Schema. Do not edit manually.

from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from fusion_contracts.generated.patch_operation import (
    DeleteSlideOp,
    InsertAfterOp,
    ReorderSlidesOp,
    ReplaceSlideOp,
)


class Op(RootModel[Literal["delete_slide"]]):
    root: Annotated[Literal["delete_slide"], Field(title="Op")]



class Op5(RootModel[Literal["insert_after"]]):
    root: Annotated[Literal["insert_after"], Field(title="Op")]


class Op6(RootModel[Literal["reorder_slides"]]):
    root: Annotated[Literal["reorder_slides"], Field(title="Op")]



class Op7(RootModel[Literal["replace_slide"]]):
    root: Annotated[Literal["replace_slide"], Field(title="Op")]



class Model(
    RootModel[list[ReplaceSlideOp | InsertAfterOp | DeleteSlideOp | ReorderSlidesOp]]
):
    root: list[ReplaceSlideOp | InsertAfterOp | DeleteSlideOp | ReorderSlidesOp]
