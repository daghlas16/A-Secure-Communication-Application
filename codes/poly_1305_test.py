from poly_1305 import poly_1305_mac

key = bytes.fromhex('85d6be7857556d337f4452fe42d506a80103808afb0db2fd4abff6af4149f51b')

plaintext = b"Cryptographic Forum Research Group"

tag = poly_1305_mac(key,plaintext)

print(tag.hex())