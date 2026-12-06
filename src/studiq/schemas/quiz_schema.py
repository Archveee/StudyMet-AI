from typing import Literal
from pydantic import BaseModel, Field, model_validator

class QuizOption(BaseModel):
    id: Literal["A", "B", "C", "D"]
    text: str = Field(min_length=1)

class QuizQuestion(BaseModel):
    question_id: str
    question: str = Field(min_length=1)
    question_type: Literal["single_choice"] = "single_choice"
    options: list[QuizOption]
    correct_answer: Literal["A", "B", "C", "D"]
    explanation: str = Field(min_length=1)
    source_ref: str = Field(default="Materi Utama")

    @model_validator(mode="after")
    def validate_options(self):
        option_ids = [opt.id for opt in self.options]
        if len(option_ids) != 4 or set(option_ids) != {"A", "B", "C", "D"}:
            raise ValueError("Setiap soal wajib memiliki tepat 4 opsi: A, B, C, dan D.")
        if self.correct_answer not in option_ids:
            raise ValueError("Kunci jawaban tidak sesuai opsi yang tersedia.")
        return self

class QuizResult(BaseModel):
    quiz_id: str
    title: str
    difficulty: Literal["easy", "medium", "hard"] = "medium"
    total_questions: int = Field(ge=5, le=15)
    questions: list[QuizQuestion]

    @model_validator(mode="after")
    def validate_question_count(self):
        if len(self.questions) != self.total_questions:
            raise ValueError(f"Jumlah soal diharapkan {self.total_questions}, tetapi diterima {len(self.questions)}.")
        return self