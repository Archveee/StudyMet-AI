from studiq.ai.prompts import build_quiz_prompt
from studiq.ai.provider import generate_structured_response
from studiq.ai.response_parser import parse_ai_response
from studiq.schemas.quiz_schema import QuizResult

def generate_quiz(
    api_key: str,
    text: str,
    num_questions: int = 10,
    difficulty: str = "medium",
    title: str = "Materi Belajar",
) -> dict:
    prompt = build_quiz_prompt(
        text=text,
        num_questions=num_questions,
        difficulty=difficulty,
        title=title,
    )
    last_error = None
    for _ in range(2):
        try:
            raw_json = generate_structured_response(
                api_key=api_key,
                prompt=prompt,
                response_schema=QuizResult,
            )
            return parse_ai_response(raw_json, QuizResult)
        except Exception as e:
            last_error = e
    raise RuntimeError(f"Gagal menghasilkan kuis tervalidasi: {last_error}")

def calculate_score(quiz: dict, user_answers: dict) -> dict:
    questions = quiz.get("questions", [])
    total = len(questions)
    if total == 0:
        return {"score": 0, "correct_count": 0, "total": 0}

    correct_count = sum(
        1 for q in questions
        if user_answers.get(q["question_id"]) == q["correct_answer"]
    )
    score = round((correct_count / total) * 100)
    return {
        "score": score,
        "correct_count": correct_count,
        "total": total,
    }