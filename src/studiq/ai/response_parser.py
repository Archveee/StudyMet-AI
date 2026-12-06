import json
from typing import TypeVar
from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)

def parse_ai_response(raw_json: str, schema_cls: type[T]) -> dict:
    cleaned = raw_json.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.startswith("json"):
            cleaned = cleaned[4:].strip()
    data = json.loads(cleaned)
    validated = schema_cls.model_validate(data)
    return validated.model_dump()