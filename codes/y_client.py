import socket
from y_handshake import perform_handshake_client
from y_aead import chacha_20_aead_encrypt,chacha_20_aead_decrypt
from y_utiles import xor_nonce,build_packet,parse_packet,recv_exact


pre_shared_key = b'yamen_hamza_secure_psk_32bytes!!'
host = 'localhost'
port = 6666
s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.connect((host,port))
print(f"Connected to {host} : {port}")

try:
    (client_key,server_key,send_nonce,recv_nonce) = perform_handshake_client(s,pre_shared_key)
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
    (ciphertext,tag) = chacha_20_aead_encrypt(aad=aad,key=client_key,
                                              nonce=xor_nonce(send_nonce,send_seq),plaintext=message)
    packet = build_packet(aad,ciphertext,tag)
    s.send(len(packet).to_bytes(4,'little') + packet)
    send_seq += 1

    raw_len = recv_exact(s,4)
    if(not raw_len):
        break
    packet = recv_exact(s,int.from_bytes(raw_len,'little'))
    (aad_recv , ciphertext_recv,tag_recv) = parse_packet(packet)

    seq_recv = int.from_bytes(aad_recv[8:16],'little')
    if(seq_recv <= recv_seq):
        print("Replay Detected")
        continue
    recv_seq = seq_recv

    plaintext = chacha_20_aead_decrypt(aad=aad_recv,key=server_key
                                       ,nonce=xor_nonce(recv_nonce,seq_recv),ciphertext=ciphertext_recv,tag=tag_recv)
    if(plaintext is None):
        print("Tampered Message")
        break
    print(f"Server: {plaintext.decode()}")

s.close()