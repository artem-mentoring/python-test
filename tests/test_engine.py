from app.engine import AdaptiveAssessmentEngine
from app.models import Question, QuestionType
from app.session import AssessmentSession


def make_question(level: int, index: int, correct_answer: str = "A") -> Question:
    return Question(
        id=f"q-{level}-{index}",
        level=level,
        language="en",
        type=QuestionType.MULTIPLE_CHOICE,
        prompt=f"Question {level}-{index}",
        options=["A", "B", "C", "D"],
        correct_answer=correct_answer,
        tags=[],
    )


def test_progression_moves_up_after_two_successes_on_same_level() -> None:
    questions = [make_question(2, 1), make_question(2, 2), make_question(3, 1)]
    engine = AdaptiveAssessmentEngine(questions)
    session = AssessmentSession(student_name="Ada", language="en", current_level=2)

    engine.register_answer(session, questions[0], "A")
    assert session.current_level == 2

    engine.register_answer(session, questions[1], "A")
    assert session.current_level >= 3


def test_mistake_limit_stops_assessment() -> None:
    questions = [make_question(2, 1)]
    engine = AdaptiveAssessmentEngine(questions)
    session = AssessmentSession(student_name="Ada", language="en", current_level=2)

    for _ in range(4):
        engine.register_answer(session, questions[0], "B")

    assert engine.should_stop(session) is True


def test_estimate_level_uses_smoothed_performance() -> None:
    questions = [make_question(2, 1), make_question(2, 2), make_question(3, 1), make_question(3, 2), make_question(4, 1)]
    engine = AdaptiveAssessmentEngine(questions)
    session = AssessmentSession(student_name="Ada", language="en", current_level=2)

    engine.register_answer(session, questions[0], "A")
    engine.register_answer(session, questions[1], "A")
    engine.register_answer(session, questions[2], "A")
    engine.register_answer(session, questions[3], "A")
    engine.register_answer(session, questions[4], "B")

    estimated = engine.estimate_level(session)
    assert 2 <= estimated <= 4


def test_strong_run_can_continue_toward_super_levels() -> None:
    questions = [make_question(level, index) for level in range(2, 15) for index in (1, 2)]
    engine = AdaptiveAssessmentEngine(questions)
    session = AssessmentSession(student_name="Ada", language="en", current_level=2)

    for question in questions[:12]:
        engine.register_answer(session, question, "A")

    assert session.current_level >= 8
    assert engine.should_stop(session) is False
