from __future__ import annotations

import json
import random
from pathlib import Path

from app.config import ENCRYPTED_QUESTION_DIR
from app.crypto_utils import decrypt_bytes
from app.models import Question, QuestionType


def load_questions(language: str) -> list[Question]:
    path = ENCRYPTED_QUESTION_DIR / f"{language}_questions.enc"
    encrypted_payload = path.read_bytes()
    decrypted = decrypt_bytes(encrypted_payload)
    raw_questions = json.loads(decrypted.decode("utf-8"))
    randomizer = random.SystemRandom()
    questions = []
    for item in raw_questions:
        options = list(item.get("options", []))
        randomizer.shuffle(options)
        questions.append(
            Question(
                id=item["id"],
                level=item["level"],
                language=item["language"],
                type=QuestionType(item["type"]),
                prompt=item["prompt"],
                options=options,
                correct_answer=item["correct_answer"],
                hint=item.get("hint"),
                tags=item.get("tags", []),
                explanation=item.get("explanation"),
            )
        )
    randomizer.shuffle(questions)
    return questions
