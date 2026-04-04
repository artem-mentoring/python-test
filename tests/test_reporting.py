import json
from datetime import UTC, datetime

from app.models import AssessmentResult, Question, QuestionType, TaskSummary
from app.reporting import save_assessment_report, verify_report_payload
from app.session import AssessmentSession


def test_save_assessment_report_writes_full_json(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr("app.reporting.RESULTS_DIR", tmp_path)

    session = AssessmentSession(
        student_name="Ada",
        language="en",
        current_level=3,
        started_at=datetime(2026, 4, 4, 10, 0, tzinfo=UTC),
    )
    question = Question(
        id="en-L02-Q01",
        level=2,
        language="en",
        type=QuestionType.MULTIPLE_CHOICE,
        prompt="Which keyword starts a simple branch in Python?",
        options=["if", "for", "while", "def"],
        correct_answer="if",
        tags=["level_02"],
    )
    session.register_answer(question, "if", True)
    session.mark_completed()

    result = AssessmentResult(
        student_name="Ada",
        language="en",
        estimated_level=3,
        interpretation="Strong progress",
        next_actions=["Do more tasks"],
        questions_answered=1,
        correct_answers=1,
        mistakes=0,
        recommended_tasks=[
            TaskSummary(
                level=3,
                task_id="task_01",
                title="Grade Classifier",
                description="Turn a score into a grade message.",
                relative_path="levels/level_03/tasks/task_01",
            )
        ],
    )

    report_path, csv_path = save_assessment_report(session, result)

    payload = json.loads(report_path.read_text(encoding="utf-8"))
    csv_text = csv_path.read_text(encoding="utf-8")
    assert payload["signature"]["algorithm"] == "hmac-sha256"
    assert verify_report_payload(payload) is True
    assert payload["session"]["session_id"]
    assert payload["session"]["student_name"] == "Ada"
    assert payload["result"]["estimated_level"] == 3
    assert payload["teacher_review"]["review_status"] == "pending"
    assert payload["answers"][0]["question_id"] == "en-L02-Q01"
    assert payload["answers"][0]["correct_answer"] == "if"
    assert payload["per_level_performance"]["02"]["accuracy"] == 1.0
    assert "answer_order,question_id,question_level" in csv_text


def test_signature_detects_manual_changes(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr("app.reporting.RESULTS_DIR", tmp_path)

    session = AssessmentSession(
        student_name="Ada",
        language="en",
        current_level=3,
        started_at=datetime(2026, 4, 4, 10, 0, tzinfo=UTC),
    )
    question = Question(
        id="en-L02-Q01",
        level=2,
        language="en",
        type=QuestionType.MULTIPLE_CHOICE,
        prompt="Which keyword starts a simple branch in Python?",
        options=["if", "for", "while", "def"],
        correct_answer="if",
        tags=["level_02"],
    )
    session.register_answer(question, "if", True)
    session.mark_completed()

    result = AssessmentResult(
        student_name="Ada",
        language="en",
        estimated_level=3,
        interpretation="Strong progress",
        next_actions=["Do more tasks"],
        questions_answered=1,
        correct_answers=1,
        mistakes=0,
        recommended_tasks=[],
    )

    report_path, _ = save_assessment_report(session, result)
    payload = json.loads(report_path.read_text(encoding="utf-8"))
    payload["result"]["estimated_level"] = 99
    assert verify_report_payload(payload) is False
