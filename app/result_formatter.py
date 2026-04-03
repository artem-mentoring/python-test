from __future__ import annotations

from app.localization import Localization
from app.models import AssessmentResult


def build_interpretation(level: int, i18n: Localization) -> str:
    if level <= 3:
        return i18n.t("result.interpretation.beginner", level=level)
    if level <= 7:
        return i18n.t("result.interpretation.growing", level=level)
    if level <= 11:
        return i18n.t("result.interpretation.confident", level=level)
    return i18n.t("result.interpretation.advanced", level=level)


def build_next_actions(level: int, i18n: Localization) -> list[str]:
    if level <= 3:
        return [
            i18n.t("result.next_actions.beginner.1"),
            i18n.t("result.next_actions.beginner.2"),
            i18n.t("result.next_actions.beginner.3"),
        ]
    if level <= 7:
        return [
            i18n.t("result.next_actions.middle.1"),
            i18n.t("result.next_actions.middle.2"),
            i18n.t("result.next_actions.middle.3"),
        ]
    return [
        i18n.t("result.next_actions.advanced.1"),
        i18n.t("result.next_actions.advanced.2"),
        i18n.t("result.next_actions.advanced.3"),
    ]


def format_result_lines(result: AssessmentResult, i18n: Localization) -> list[str]:
    return [
        i18n.t("summary.name", name=result.student_name),
        i18n.t("summary.language", language=Localization.language_label(result.language)),
        i18n.t("summary.questions", count=result.questions_answered),
        i18n.t("summary.correct", count=result.correct_answers),
        i18n.t("summary.mistakes", count=result.mistakes),
        i18n.t("summary.level", level=result.estimated_level),
        result.interpretation,
    ]
