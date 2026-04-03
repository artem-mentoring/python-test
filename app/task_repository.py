from __future__ import annotations

import json

from app.config import LEVELS_DIR
from app.models import TaskSummary


def load_tasks_for_level(level: int) -> list[TaskSummary]:
    manifest_path = LEVELS_DIR / f"level_{level:02d}" / "tasks_manifest.json"
    with manifest_path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    return [
        TaskSummary(
            level=entry["level"],
            task_id=entry["task_id"],
            title=entry["title"],
            description=entry["description"],
            relative_path=entry["relative_path"],
        )
        for entry in data
    ]
