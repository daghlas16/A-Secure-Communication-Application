from hmac import hmac
from hmac_sha256 import hmac_sha256

def hkdf_extract(salt: bytes, ikm: bytes) -> bytes:
    if not salt:
        salt = b'\x00' * 32
    return hmac_sha256(salt, ikm)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    output = b''
    t = b''
    counter = 1
    while len(output) < length:
        t = hmac_sha256(prk, t + info + bytes([counter]))
        output += t
        counter += 1
    return output[:length]