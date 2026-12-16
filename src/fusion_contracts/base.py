from typing import Any

from pydantic import BaseModel, GetJsonSchemaHandler


class ContractModel(BaseModel):
    @classmethod
    def __get_pydantic_json_schema__(
        cls, core_schema: dict[str, Any], handler: GetJsonSchemaHandler
    ) -> dict[str, Any]:
        return preserve_canonical_schema(handler(core_schema))

    @classmethod
    def model_json_schema(cls, *args, **kwargs):
        schema = super().model_json_schema(*args, **kwargs)
        schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
        stem = cls.__module__.rsplit(".", 1)[-1]
        schema["$id"] = f"https://fusion.local/contracts/{stem}.json"
        return schema


def preserve_canonical_schema(schema: dict) -> dict:
    required = set(schema.get("required", []))
    for name, prop in schema.get("properties", {}).items():
        if name not in required and prop.get("type") == "object" and prop.get("default") == {}:
            del prop["default"]
        if name not in required and prop.get("type") == "array" and prop.get("default") == []:
            del prop["default"]
        if name not in required and set(prop) <= {"$ref", "default", "title"} and prop.get("default") == {}:
            del prop["default"]
    for definition in schema.get("$defs", {}).values():
        preserve_canonical_schema(definition)
    return schema
