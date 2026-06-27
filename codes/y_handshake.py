import os
from h_x25519 import x25519_ladder
from h_hkdf import hkdf_expand,hkdf_extract
from h_hmac_sha256 import hmac_sha256
from y_utiles import recv_exact

base_point = 9

def generate_keypair():
    private_key = os.urandom(32)
    private_key = bytearray(private_key)
    private_key[0] &= 248
    private_key[31] &= 127
    private_key[31] |= 64
    private_key = bytes(private_key)

    public_key = x25519_ladder(private_key,base_point)
    public_key = public_key.to_bytes(32,'little')
    return (private_key,public_key)



def derive_session_keys(shared_secret,pre_shared_key,transcript):
    prk = hkdf_extract(salt=pre_shared_key,ikm=shared_secret)


    client_key = hkdf_expand(prk,info=b'client key',length=32)
    server_key = hkdf_expand(prk,info=b'server key',length=32)
    client_nonce = hkdf_expand(prk,info=b'client nonce',length=12)
    server_nonce = hkdf_expand(prk,info=b'server nonce',length=12)

    return (client_key,server_key,client_nonce,server_nonce)

def perform_handshake_client(conn,psk):
    (client_private,client_public) = generate_keypair()

    conn.send(client_public)

    server_public = recv_exact(conn,32)

    shared_secret = x25519_ladder(client_private,int.from_bytes(server_public,'little'))

    shared_secret = shared_secret.to_bytes(32,'little')

    transcript = client_public + server_public

    server_mac = recv_exact(conn,32)
    expected_mac = hmac_sha256(psk,transcript)
    if(server_mac!=expected_mac):
        print("Server Authentication Failed")
        conn.close()

    client_mac = hmac_sha256(psk,transcript)
    conn.send(client_mac)

    (client_key,server_key,client_nonce,server_nonce) = derive_session_keys(shared_secret,psk,transcript)

    return (client_key,server_key,client_nonce,server_nonce)



def perform_handshake_server(conn,psk):

    client_public = recv_exact(conn,32)

    (server_private,server_public) = generate_keypair()

    conn.send(server_public)

    shared_secret = x25519_ladder(server_private,int.from_bytes(client_public,'little'))

    shared_secret = shared_secret.to_bytes(32,'little')

    transcript = client_public + server_public

    server_mac = hmac_sha256(psk,transcript)
    conn.send(server_mac)

    client_mac = recv_exact(conn,32)
    expected_mac = hmac_sha256(psk,transcript)
    if(client_mac!=expected_mac):
        print("Client Authentication Failed")
        conn.close()

    (client_key,server_key,client_nonce,server_nonce) = derive_session_keys(shared_secret,psk,transcript)
    
    return (client_key,server_key,client_nonce,server_nonce)