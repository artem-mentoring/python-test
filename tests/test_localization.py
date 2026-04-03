from app.localization import Localization


def test_english_localization() -> None:
    i18n = Localization("en")
    assert i18n.t("welcome.title") == "Welcome"


def test_russian_localization() -> None:
    i18n = Localization("ru")
    assert i18n.t("welcome.title") == "Добро пожаловать"
