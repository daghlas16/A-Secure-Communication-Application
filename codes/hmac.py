from sha256 import sha256_compress
def hmac(key: bytes, message: bytes) -> bytes:
    block_size = 64
    if len(key) > block_size:
        key = sha256_compress(key)  # Fixed here
    if len(key) < block_size:
        key = key + b'\x00' * (block_size - len(key))

    ipad = bytes([b ^ 0x36 for b in key])
    opad = bytes([b ^ 0x5c for b in key])

    return sha256_compress(opad + sha256_compress(ipad + message))