from typing import Literal
from pydantic import BaseModel, Field

class QAResponse(BaseModel):
    answer: str = Field(min_length=1)
    confidence: Literal["high", "medium", "low"]
    references: list[str] = Field(default_factory=list)
    follow_up_questions: list[str] = Field(default_factory=list)