from y_poly_1305 import poly_1305_key_gen,poly_1305_mac
from y_chacha_20 import chacha_20_encrypt
def pad(x):
    if len(x) % 16 == 0 :
        return b''
    else: return b'\x00' * (16 - (len(x)%16))

def chacha_20_aead_encrypt(aad,key,iv,constant,plaintext):
    nonce = constant + iv
    otk = poly_1305_key_gen(key,nonce)
    ciphertext = chacha_20_encrypt(key,1,nonce,plaintext)
    mac_data = aad + pad(aad)
    mac_data += ciphertext + pad(ciphertext)
    mac_data += len(aad).to_bytes(8,'little')
    mac_data += len(ciphertext).to_bytes(8,'little')
    tag = poly_1305_mac(otk,mac_data)
    return(ciphertext,tag)


def chacha_20_aead_decrypt(aad, key, nonce, ciphertext, tag):
    otk = poly_1305_key_gen(key, nonce)
    mac_data  = aad + pad(aad)
    mac_data += ciphertext + pad(ciphertext)
    mac_data += len(aad).to_bytes(8, 'little')
    mac_data += len(ciphertext).to_bytes(8, 'little')
    expected_tag = poly_1305_mac(otk, mac_data)
    if expected_tag != tag:
        return None 
    plaintext = chacha_20_encrypt(key, 1, nonce, ciphertext)
    return plaintext