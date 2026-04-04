from __future__ import annotations

import csv
import hashlib
import hmac
import json
import re
from datetime import UTC, datetime
from pathlib import Path

from app.config import RESULTS_DIR
from app.models import AssessmentResult
from app.session import AssessmentSession


# This key is stored in the application code, so the signature protects against
# casual tampering rather than providing strong cryptographic authenticity.
REPORT_SIGNATURE_PASSPHRASE = "adaptive-python-assessment-report-signature"


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip()).strip("-").lower()
    return slug or "student"


def _task_payload(result: AssessmentResult) -> list[dict[str, object]]:
    return [
        {
            "level": task.level,
            "task_id": task.task_id,
            "title": task.title,
            "description": task.description,
            "relative_path": task.relative_path,
        }
        for task in result.recommended_tasks
    ]


def _answer_payload(session: AssessmentSession) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for index, outcome in enumerate(session.answers, start=1):
        question = outcome.question
        rows.append(
            {
                "order": index,
                "question_id": question.id,
                "question_level": question.level,
                "question_language": question.language,
                "question_type": question.type.value,
                "question_prompt": question.prompt,
                "question_options": question.options,
                "given_answer": outcome.given_answer,
                "correct": outcome.correct,
                "correct_answer": question.correct_answer,
                "question_tags": question.tags,
                "hint": question.hint,
                "explanation": question.explanation,
            }
        )
    return rows


def _per_level_payload(session: AssessmentSession) -> dict[str, dict[str, object]]:
    payload: dict[str, dict[str, object]] = {}
    for level in sorted(session.per_level):
        stats = session.per_level[level]
        payload[f"{level:02d}"] = {
            "asked": stats.asked,
            "correct": stats.correct,
            "accuracy": round(stats.accuracy, 4),
        }
    return payload


def _report_base_name(session: AssessmentSession) -> str:
    started_at = session.started_at
    return f"{started_at.strftime('%Y%m%dT%H%M%SZ')}_{_slugify(session.student_name)}_{session.session_id[:8]}"


def _canonical_json(payload: dict[str, object]) -> str:
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sign_report_payload(payload: dict[str, object]) -> str:
    return hmac.new(
        REPORT_SIGNATURE_PASSPHRASE.encode("utf-8"),
        _canonical_json(payload).encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()


def verify_report_payload(payload: dict[str, object]) -> bool:
    signature = payload.get("signature")
    if not isinstance(signature, dict):
        return False
    if signature.get("algorithm") != "hmac-sha256":
        return False
    provided = signature.get("value")
    if not isinstance(provided, str):
        return False

    unsigned_payload = dict(payload)
    unsigned_payload.pop("signature", None)
    expected = sign_report_payload(unsigned_payload)
    return hmac.compare_digest(provided, expected)


def report_signature_status(payload: dict[str, object]) -> str:
    if "signature" not in payload:
        return "legacy-unsigned"
    return "valid" if verify_report_payload(payload) else "invalid"


def _build_payload(session: AssessmentSession, result: AssessmentResult) -> dict[str, object]:
    completed_at = session.completed_at or datetime.now(UTC)
    return {
        "schema_version": 2,
        "saved_at": datetime.now(UTC).isoformat(),
        "session": {
            "session_id": session.session_id,
            "student_name": session.student_name,
            "language": session.language,
            "started_at": session.started_at.isoformat(),
            "completed_at": completed_at.isoformat(),
            "duration_seconds": round((completed_at - session.started_at).total_seconds(), 2),
            "current_level_at_end": session.current_level,
            "highest_level_seen": session.highest_level_seen,
            "highest_confident_level": session.highest_confident_level,
            "total_answered": session.total_answered,
            "total_correct": session.total_correct,
            "total_incorrect": session.total_incorrect,
            "correct_streak_at_end": session.correct_streak,
        },
        "result": {
            "student_name": result.student_name,
            "language": result.language,
            "estimated_level": result.estimated_level,
            "interpretation": result.interpretation,
            "next_actions": result.next_actions,
            "questions_answered": result.questions_answered,
            "correct_answers": result.correct_answers,
            "mistakes": result.mistakes,
            "recommended_tasks": _task_payload(result),
        },
        "teacher_review": {
            "review_status": "pending",
            "reviewed_by": None,
            "reviewed_at": None,
            "teacher_notes": [],
            "tags": [],
        },
        "per_level_performance": _per_level_payload(session),
        "answers": _answer_payload(session),
    }


def _write_csv_report(csv_path: Path, payload: dict[str, object]) -> None:
    session = payload["session"]
    result = payload["result"]
    per_level = payload["per_level_performance"]
    answers = payload["answers"]
    signature = payload.get("signature", {})

    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["section", "key", "value"])
        if signature:
            for key, value in signature.items():
                writer.writerow(["signature", key, value])
        for key, value in session.items():
            writer.writerow(["session", key, json.dumps(value, ensure_ascii=False) if isinstance(value, (list, dict)) else value])
        for key, value in result.items():
            writer.writerow(["result", key, json.dumps(value, ensure_ascii=False) if isinstance(value, (list, dict)) else value])
        for level_key, stats in per_level.items():
            writer.writerow(["per_level", level_key, json.dumps(stats, ensure_ascii=False)])

        writer.writerow([])
        writer.writerow(
            [
                "answer_order",
                "question_id",
                "question_level",
                "question_language",
                "question_type",
                "question_prompt",
                "question_options",
                "given_answer",
                "correct",
                "correct_answer",
                "question_tags",
            ]
        )
        for answer in answers:
            writer.writerow(
                [
                    answer["order"],
                    answer["question_id"],
                    answer["question_level"],
                    answer["question_language"],
                    answer["question_type"],
                    answer["question_prompt"],
                    json.dumps(answer["question_options"], ensure_ascii=False),
                    answer["given_answer"],
                    answer["correct"],
                    answer["correct_answer"],
                    json.dumps(answer["question_tags"], ensure_ascii=False),
                ]
            )


def save_assessment_report(session: AssessmentSession, result: AssessmentResult) -> tuple[Path, Path]:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    base_name = _report_base_name(session)
    report_path = RESULTS_DIR / f"{base_name}.json"
    csv_path = RESULTS_DIR / f"{base_name}.csv"

    payload = _build_payload(session, result)
    payload["signature"] = {
        "algorithm": "hmac-sha256",
        "value": sign_report_payload(payload),
    }
    report_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    _write_csv_report(csv_path, payload)
    return report_path, csv_path
