from __future__ import annotations

import base64
import hashlib

from cryptography.fernet import Fernet


# This key is shipped with the code, so it protects content against casual reading
# rather than providing strong secret storage.
PASSPHRASE = "adaptive-python-assessment-demo-key"


def build_fernet() -> Fernet:
    digest = hashlib.sha256(PASSPHRASE.encode("utf-8")).digest()
    key = base64.urlsafe_b64encode(digest)
    return Fernet(key)


def encrypt_bytes(payload: bytes) -> bytes:
    return build_fernet().encrypt(payload)


def decrypt_bytes(payload: bytes) -> bytes:
    return build_fernet().decrypt(payload)
