from y_chacha_20 import chacha_20_encrypt

key = bytes.fromhex('000102030405060708090a0b0c0d0e0f'
                    '101112131415161718191a1b1c1d1e1f')

counter = 1

nonce = bytes.fromhex('000000000000004a00000000')

plaintext = b"Ladies and Gentlemen of the class of '99: If I could offer you only one tip for the future, sunscreen would be it."

ciphertext = chacha_20_encrypt(key,counter,nonce,plaintext)

print(ciphertext.hex())