from __future__ import annotations

from collections import defaultdict
import random

from app.config import AppConfig, DEFAULT_CONFIG
from app.localization import Localization
from app.models import AssessmentResult, Question, TaskSummary
from app.result_formatter import build_interpretation, build_next_actions
from app.session import AssessmentSession


class AdaptiveAssessmentEngine:
    def __init__(self, questions: list[Question], config: AppConfig = DEFAULT_CONFIG) -> None:
        self.questions = questions
        self.config = config
        self.questions_by_level = self._group_questions(questions)
        self.randomizer = random.SystemRandom()
        for level_questions in self.questions_by_level.values():
            self.randomizer.shuffle(level_questions)

    @staticmethod
    def _group_questions(questions: list[Question]) -> dict[int, list[Question]]:
        grouped: dict[int, list[Question]] = defaultdict(list)
        for question in questions:
            grouped[question.level].append(question)
        return dict(grouped)

    def next_question(self, session: AssessmentSession) -> Question | None:
        level_sequence = [session.current_level]
        if session.current_level > 1:
            level_sequence.append(session.current_level - 1)
        if session.current_level < self.config.max_level:
            level_sequence.append(session.current_level + 1)

        for level in level_sequence:
            for question in self.questions_by_level.get(level, []):
                if question.id not in session.asked_question_ids:
                    return question
        for level in range(1, self.config.max_level + 1):
            for question in self.questions_by_level.get(level, []):
                if question.id not in session.asked_question_ids:
                    return question
        return None

    def register_answer(self, session: AssessmentSession, question: Question, answer: str) -> bool:
        correct = question.is_correct(answer)
        session.register_answer(question, answer, correct)

        level_stats = session.per_level[question.level]
        if level_stats.asked >= self.config.min_questions_per_level and level_stats.accuracy >= 0.75:
            session.highest_confident_level = max(session.highest_confident_level, question.level)

        if correct:
            if (
                question.level == session.current_level
                and level_stats.asked >= self.config.min_questions_per_level
                and level_stats.accuracy >= 0.75
                and session.current_level < self.config.max_level
            ):
                session.current_level += 1
        else:
            if (
                question.level == session.current_level
                and level_stats.asked >= self.config.min_questions_per_level
                and level_stats.accuracy < 0.5
                and session.current_level > 1
            ):
                session.current_level -= 1

        return correct

    def should_stop(self, session: AssessmentSession) -> bool:
        if session.total_incorrect >= self.config.max_mistakes:
            return True
        if session.total_answered >= self.config.max_questions:
            return True
        current_stats = session.per_level.get(session.current_level)
        if (
            session.current_level == self.config.max_level
            and current_stats is not None
            and current_stats.asked >= self.config.min_questions_per_level
            and current_stats.accuracy >= 0.75
        ):
            return True
        if (
            current_stats is not None
            and current_stats.asked >= self.config.min_questions_per_level
            and current_stats.accuracy < 0.5
            and session.highest_confident_level >= session.current_level - 1
        ):
            return True
        return self.next_question(session) is None

    def estimate_level(self, session: AssessmentSession) -> int:
        weighted_score = 1.0
        for level, stats in session.per_level.items():
            weighted_score += level * stats.correct
            weighted_score -= 0.35 * level * (stats.asked - stats.correct)
        denominator = max(1, session.total_answered)
        smoothed = round(weighted_score / denominator)
        estimated = max(session.highest_confident_level, smoothed)
        if session.total_correct >= max(4, session.total_answered - 1):
            estimated = max(estimated, session.highest_level_seen)
        return max(1, min(self.config.max_level, estimated))

    def build_result(
        self,
        session: AssessmentSession,
        i18n: Localization,
        recommended_tasks: list[TaskSummary],
    ) -> AssessmentResult:
        level = self.estimate_level(session)
        return AssessmentResult(
            student_name=session.student_name,
            language=session.language,
            estimated_level=level,
            interpretation=build_interpretation(level, i18n),
            next_actions=build_next_actions(level, i18n),
            questions_answered=session.total_answered,
            correct_answers=session.total_correct,
            mistakes=session.total_incorrect,
            recommended_tasks=recommended_tasks,
            report_path=None,
        )
