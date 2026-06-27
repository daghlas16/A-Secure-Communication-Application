import socket
from y_handshake import perform_handshake_server
from y_aead import chacha_20_aead_encrypt,chacha_20_aead_decrypt
from y_utiles import xor_nonce,build_packet,parse_packet,recv_exact

pre_shared_key = b'yamen_hamza_secure_psk_32bytes!!'

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
server.bind(('localhost',6666))
server.listen(1)
print("Server Listening On Port 6666...")

(conn,addr) = server.accept()
print(f"Client Connected from {addr}")

try:
    (client_key,server_key,recv_nonce,send_nonce) = perform_handshake_server(conn,pre_shared_key)
    print("HandShake Completed")
except Exception as e:
    print(f"HandShake Failed: {e}")
    conn.close()

send_seq = 0
recv_seq = -1

while True:
    raw_len = recv_exact(conn,4)
    if(not raw_len):
        break
    packet = recv_exact(conn,int.from_bytes(raw_len,'little'))
    (aad,ciphertext,tag) = parse_packet(packet)

    seq_recv = int.from_bytes(aad[8:16],'little')
    if(seq_recv <= recv_seq):
        print("Replay Detected")
        continue
    recv_seq = seq_recv

    plaintext = chacha_20_aead_decrypt(aad=aad,key=client_key,
                                       nonce=xor_nonce(recv_nonce,seq_recv),ciphertext=ciphertext,tag=tag)

    if(plaintext is None):
        print("Tampered Message")
        break
    print(f"Client: {plaintext.decode()}")

    replay = input("You (Server) : ").encode()
    if(replay==b'quit'):
        break

    aad_send = b'v1' + b'server' + send_seq.to_bytes(8,'little')
    (ciphertext_out,tag_out) = chacha_20_aead_encrypt(aad=aad_send,key=server_key,
                                                      nonce=xor_nonce(send_nonce,send_seq),plaintext=replay) 

    packet_out = build_packet(aad_send,ciphertext_out,tag_out)
    conn.send(len(packet_out).to_bytes(4,'little') + packet_out)
    send_seq+=1

conn.close()
server.close()