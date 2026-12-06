import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from studiq.services.quiz_service import calculate_score

def test_quiz_scoring():
    sample_quiz = {
        "questions": [
            {"question_id": "Q1", "correct_answer": "A"},
            {"question_id": "Q2", "correct_answer": "B"},
            {"question_id": "Q3", "correct_answer": "C"},
            {"question_id": "Q4", "correct_answer": "D"},
        ]
    }
    answers = {"Q1": "A", "Q2": "B", "Q3": "A", "Q4": "D"}
    result = calculate_score(sample_quiz, answers)
    assert result["correct_count"] == 3
    assert result["score"] == 75