from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path


class QuestionType(StrEnum):
    MULTIPLE_CHOICE = "multiple_choice"
    TRUE_FALSE = "true_false"
    TEXT = "text"
    CODE = "code"


@dataclass(frozen=True)
class Question:
    id: str
    level: int
    language: str
    type: QuestionType
    prompt: str
    options: list[str]
    correct_answer: str
    hint: str | None = None
    tags: list[str] = field(default_factory=list)
    explanation: str | None = None

    def is_correct(self, answer: str) -> bool:
        return answer.strip().casefold() == self.correct_answer.strip().casefold()


@dataclass(frozen=True)
class TaskSummary:
    level: int
    task_id: str
    title: str
    description: str
    relative_path: str


@dataclass(frozen=True)
class AssessmentResult:
    student_name: str
    language: str
    estimated_level: int
    interpretation: str
    next_actions: list[str]
    questions_answered: int
    correct_answers: int
    mistakes: int
    recommended_tasks: list[TaskSummary]
    report_path: Path | None = None
    report_csv_path: Path | None = None


@dataclass(frozen=True)
class AnswerOutcome:
    question: Question
    given_answer: str
    correct: bool


@dataclass
class LevelPerformance:
    asked: int = 0
    correct: int = 0

    @property
    def accuracy(self) -> float:
        if self.asked == 0:
            return 0.0
        return self.correct / self.asked
