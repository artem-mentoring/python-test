from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import uuid4

from app.models import AnswerOutcome, LevelPerformance, Question


@dataclass
class AssessmentSession:
    student_name: str
    language: str
    current_level: int
    session_id: str = field(default_factory=lambda: str(uuid4()))
    started_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    total_correct: int = 0
    total_incorrect: int = 0
    correct_streak: int = 0
    highest_level_seen: int = 0
    highest_confident_level: int = 1
    answers: list[AnswerOutcome] = field(default_factory=list)
    asked_question_ids: set[str] = field(default_factory=set)
    per_level: dict[int, LevelPerformance] = field(default_factory=dict)
    completed_at: datetime | None = None

    def register_answer(self, question: Question, given_answer: str, correct: bool) -> None:
        self.answers.append(AnswerOutcome(question=question, given_answer=given_answer, correct=correct))
        self.asked_question_ids.add(question.id)
        self.highest_level_seen = max(self.highest_level_seen, question.level)

        performance = self.per_level.setdefault(question.level, LevelPerformance())
        performance.asked += 1
        if correct:
            performance.correct += 1
            self.total_correct += 1
            self.correct_streak += 1
        else:
            self.total_incorrect += 1
            self.correct_streak = 0

    @property
    def total_answered(self) -> int:
        return len(self.answers)

    def mark_completed(self) -> None:
        self.completed_at = datetime.now(UTC)
