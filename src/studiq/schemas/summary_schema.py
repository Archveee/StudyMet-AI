from typing import Literal
from pydantic import BaseModel, Field

class KeyPointItem(BaseModel):
    heading: str = Field(min_length=1)
    content: str = Field(min_length=1)

class ImportantTermItem(BaseModel):
    term: str = Field(min_length=1)
    definition: str = Field(min_length=1)

class SummaryResult(BaseModel):
    style: Literal["bullet_points", "tldr", "eli5"]
    title: str = Field(min_length=1)
    overview: str = Field(min_length=1)
    key_points: list[KeyPointItem] = Field(min_length=1)
    key_takeaways: list[str] = Field(min_length=1)
    important_terms: list[ImportantTermItem] = Field(default_factory=list)