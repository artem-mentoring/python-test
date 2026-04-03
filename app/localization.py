from __future__ import annotations

import json
from pathlib import Path

from app.config import I18N_DIR


class Localization:
    def __init__(self, language: str) -> None:
        self.language = language
        self.messages = self._load_messages(language)

    def _load_messages(self, language: str) -> dict[str, str]:
        path = I18N_DIR / f"{language}.json"
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)

    def t(self, key: str, **kwargs: object) -> str:
        template = self.messages.get(key, key)
        return template.format(**kwargs)

    @staticmethod
    def available_languages() -> dict[str, str]:
        return {"1": "en", "2": "ru"}

    @staticmethod
    def language_label(language: str) -> str:
        mapping = {"en": "English", "ru": "Русский"}
        return mapping[language]

    def format_level_label(self, level: int) -> str:
        if level >= 13:
            return self.t("level.super_label", level=level)
        return self.t("level.regular_label", level=level)
