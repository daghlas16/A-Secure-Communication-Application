import socket
from y_handshake import perform_handshake_server
from y_aead import chacha_20_aead_encrypt,chacha_20_aead_decrypt
from y_utiles import xor_nonce,build_packet,parse_packet,recv_exact


pre_shared_key = b'yamen_hamza'
host = 'localhost'
port = 6666
s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.connect((host,port))
print("Connected to {host} : {port}")

try:
    (client_key,server_key,recv_nonce,send_nonce) = perform_handshake_server(s,pre_shared_key)
    print("HandShake Completed")
except Exception as e:
    print(f"HandShake Failed: {e}")
    s.close()

send_seq = 0
recv_seq = -1

while True:
    message = input("You (Client) : ").encode()
    if(message==b'quit'):
        break

    aad = b'v1' + b'client' + send_seq.to_bytes(8,'little')
    (ciphertext,tag) = chacha_20_aead_encrypt(aad=aad,key=client_key)