# A-Secure-Communication-Application

## Team Members

- Yamen Daghlas 1230020
- Hamza Thalji  1230056

## Description

A ENCS4320 project aims to implement a secure communication channel using python.Two parties establish
a shared secret over an insecure network, authenticate each other,
and exchange messages with confidentiality, integrity, and
authenticity guarantees.

All cryptographic primitives are implemented directly from their
official RFC/FIPS specifications without using any cryptographic
libraries.

## Project Structure

A-Secure-Communication-Application/
├── codes/
   ├── h_sha256.py          # SHA-256 hash function
   ├── h_hmac_sha256.py     # HMAC-SHA256
   ├── h_hkdf.py            # HKDF extract and expand
   ├── y_chacha_20.py       # ChaCha20 stream cipher
   ├── y_poly_1305.py       # Poly1305 MAC
   ├── y_aead.py            # ChaCha20-Poly1305 AEAD
   ├── h_x25519.py          # X25519 key exchange
   ├── y_handshake.py       # Handshake protocol logic
   ├── y_utiles.py          # Shared utility functions
   ├── y_server.py          # TCP server
   |── y_client.py          # TCP client
   ├── chacha_20_test.py     # ChaCha20 test vectors (RFC 8439)
   ├── poly_1305_test.py     # Poly1305 test vectors (RFC 8439)
   ├── aead_test.py          # AEAD test vectors (RFC 8439)
   ├── test_primitives.py

## Requirements

Install dependencies:
bash
pip install -r requirements.txt

## Security Features
- Ephemeral X25519 key exchange (forward secrecy)
- PSK-based HMAC authentication (defeats MITM attacks)
- ChaCha20-Poly1305 AEAD (confidentiality + integrity)
- Strictly increasing sequence numbers (replay protection)
- Two directional session keys (client→server, server→client)
- Unique nonce per message (XOR base nonce with sequence number)

## Protocol Overview

Phase A — Handshake:
1. Client sends ephemeral public key (32 bytes)
2. Server sends ephemeral public key (32 bytes)
3. Both compute X25519 shared secret
4. Server sends HMAC(PSK, transcript) → client verifies
5. Client sends HMAC(PSK, transcript) → server verifies
6. Both derive session keys using HKDF

Phase B — Secure Messaging:
1. Build AAD: version + sender_id + sequence_number
2. Build nonce: base_nonce XOR sequence_number
3. Encrypt: ChaCha20-Poly1305(key, nonce, plaintext, AAD)
4. Send: [packet_length][aad_length][aad][ct_length][ciphertext][tag]
5. Receiver verifies tag then decrypts


## References

- FIPS 180-4: https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.180-4.pdf
- RFC 2104: https://www.rfc-editor.org/rfc/rfc2104
- RFC 5869: https://www.rfc-editor.org/rfc/rfc5869
- RFC 7748: https://www.rfc-editor.org/rfc/rfc7748
- RFC 8439: https://www.rfc-editor.org/rfc/rfc8439