import socket

def xor_nonce(base_nonce,seq):
    seq_bytes = seq.to_bytes(12,'little')
    return bytes(a^b for a,b in zip(base_nonce,seq_bytes))


def build_packet(aad,ciphertext,tag):
    packet = len(aad).to_bytes(2,'little')
    packet += aad
    packet +=len(ciphertext).to_bytes(4,'little')
    packet += ciphertext
    packet += tag
    return packet


def parse_packet(packet):
    aad_len = int.from_bytes(packet[0:2],'little')
    aad = packet[2:2+aad_len]
    offset = 2 + aad_len
    ct_len = int.from_bytes(packet[offset:offset+4],'little')
    ciphertext = packet[offset+4:offset+4+ct_len]
    offset += 4+ct_len
    tag = packet[offset:offset+16]
    return (aad,ciphertext,tag)


def recv_exact(s,n):
    buffer = b''
    while(len(buffer)<n):
        chunk = s.recv(n-len(buffer))
        if(not chunk):
            return b''
        buffer += chunk
    return buffer

