import hashlib
import hmac


def hash_token(key: bytes, auth_token: str) -> str:
    return hmac.new(key, auth_token.encode(), hashlib.md5).hexdigest()
