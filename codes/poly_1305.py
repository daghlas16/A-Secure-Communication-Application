from math import ceil
def poly_1305_mac(key,message):
    r = int.from_bytes(key[0:16],'little')
    r&= 0x0ffffffc0ffffffc0ffffffc0fffffff
    s = int.from_bytes(key[16:32],'little')
    acc = 0
    p = (1<<130) -5
    for i in range(ceil(len(message)/16)):
        block = message[(i*16):(i*16+16)]
        n = int.from_bytes(block + b'\x01','little')
        acc+=n
        acc = (r*acc) % p

    acc = (acc+s) % (2**128)
    return acc.to_bytes(16,'little')