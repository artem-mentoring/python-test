from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.config import ENCRYPTED_QUESTION_DIR, RAW_QUESTION_DIR
from app.crypto_utils import encrypt_bytes


def main() -> None:
    ENCRYPTED_QUESTION_DIR.mkdir(parents=True, exist_ok=True)
    for language in ("en", "ru"):
        raw_path = RAW_QUESTION_DIR / f"{language}_questions.json"
        target_path = ENCRYPTED_QUESTION_DIR / f"{language}_questions.enc"
        target_path.write_bytes(encrypt_bytes(raw_path.read_bytes()))
        print(f"Encrypted {raw_path.name} -> {target_path.name}")


if __name__ == "__main__":
    main()
