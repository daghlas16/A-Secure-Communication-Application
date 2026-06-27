from y_aead import chacha_20_aead_encrypt

plaintext = b"Ladies and Gentlemen of the class of '99: If I could offer you only one tip for the future, sunscreen would be it."

aad = bytes.fromhex('50515253c0c1c2c3c4c5c6c7')

key  = bytes.fromhex('808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9f')

iv = bytes.fromhex('4041424344454647')

fixed_part = bytes.fromhex('07000000')

(ciphertext,tag) = chacha_20_aead_encrypt(aad,key,iv,fixed_part,plaintext)

print("The Cipher Text is :")
print(ciphertext.hex())
print("\nThe Tag is :")
print(tag.hex())