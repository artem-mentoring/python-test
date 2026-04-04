from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
RAW_QUESTION_DIR = DATA_DIR / "raw_questions"
ENCRYPTED_QUESTION_DIR = DATA_DIR / "encrypted"
I18N_DIR = ROOT_DIR / "i18n"
LEVELS_DIR = ROOT_DIR / "levels"
TEACHER_DIR = ROOT_DIR / ".teacher"
RESULTS_DIR = DATA_DIR / "results"


@dataclass(frozen=True)
class AppConfig:
    start_level: int = 2
    max_level: int = 15
    super_level_start: int = 13
    max_mistakes: int = 4
    min_questions_per_level: int = 2
    max_questions: int = 30
    pause_seconds: float = 1.2


DEFAULT_CONFIG = AppConfig()
