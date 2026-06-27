from y_poly_1305 import poly_1305_mac,poly_1305_key_gen

#key = bytes.fromhex('85d6be7857556d337f4452fe42d506a80103808afb0db2fd4abff6af4149f51b')

key  = bytes.fromhex('808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9f')

nonce = bytes.fromhex('000000000001020304050607')

key_gen = poly_1305_key_gen(key,nonce)

print(key_gen.hex())

#plaintext = b"Cryptographic Forum Research Group"

#tag = poly_1305_mac(key,plaintext)

#print(tag.hex())