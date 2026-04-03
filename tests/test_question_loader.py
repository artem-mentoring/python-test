from app.question_loader import load_questions


def test_load_questions_uses_encrypted_bank() -> None:
    questions = load_questions("en")
    assert questions
    assert questions[0].language == "en"
    assert questions[0].options
    assert questions[0].correct_answer
    assert len(questions) == 150

    prompts_by_level: dict[int, set[str]] = {}
    for question in questions:
        prompts_by_level.setdefault(question.level, set()).add(question.prompt)
    assert all(len(prompts) == 10 for prompts in prompts_by_level.values())


def test_load_questions_for_russian() -> None:
    questions = load_questions("ru")
    assert questions
    assert questions[0].language == "ru"
    assert len(questions) == 150
