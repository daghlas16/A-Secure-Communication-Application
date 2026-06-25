from hmac import hmac
from hkdf import hkdf_extract
from hmac_sha256 import hmac_sha256

def test_milestone():
    # RFC 4231 Test Case 1
    key = bytes.fromhex("0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b")
    msg = b"Hi There"
    expected_hmac = "b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7"
    print("HMAC PASS:", hmac_sha256(key, msg).hex() == expected_hmac)

    # RFC 5869 Test Case 1
    salt = bytes.fromhex("000102030405060708090a0b0c")
    ikm = bytes.fromhex("0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b")
    prk = hkdf_extract(salt, ikm)
    print("HKDF PASS:", prk.hex() == "077709362c2e32df0ddc3f0dc47bba6390b6c73bb50f9c3122ec844ad7c2b3e5")

if __name__ == "__main__":
    test_milestone()