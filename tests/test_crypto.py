from app.crypto_utils import decrypt_bytes, encrypt_bytes


def test_encryption_round_trip() -> None:
    payload = b'{"hello": "world"}'
    encrypted = encrypt_bytes(payload)
    assert encrypted != payload
    assert decrypt_bytes(encrypted) == payload
