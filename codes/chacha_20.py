def circular_shift_left(a,n):
    n=n%32
    a=a&0xFFFFFFFF
    return ((a<<n) | (a>>(32-n))) & 0xFFFFFFFF

def quarter_round(state,x,y,z,w):
    state[x]=(state[x]+state[y]) % (2**32)
    state[w]^=state[x]
    state[w]=circular_shift_left(state[w],16)

    state[z]=(state[z]+state[w])% (2**32)
    state[y]^=state[z]
    state[y]=circular_shift_left(state[y],12)


    state[x]=(state[x]+state[y]) % (2**32)
    state[w]^=state[x]
    state[w]=circular_shift_left(state[w],8)


    state[z]=(state[z]+state[w])% (2**32)
    state[y]^=state[z]
    state[y]=circular_shift_left(state[y],7)

def inner_block(state):
    quarter_round(state, 0, 4, 8, 12)
    quarter_round(state, 1, 5, 9, 13)
    quarter_round(state, 2, 6, 10, 14)
    quarter_round(state, 3, 7, 11, 15)
    quarter_round(state, 0, 5, 10, 15)
    quarter_round(state, 1, 6, 11, 12)
    quarter_round(state, 2, 7, 8, 13)
    quarter_round(state, 3, 4, 9, 14)

def chacha_20_block(key,counter,nonce):
    constants = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574]
    key_words = []
    nonce_words = []
    for i in range(8):
        key_words.append(int.from_bytes(key[i*4:(i+1)*4],'little'))    

    for j in range(3):
        nonce_words.append(int.from_bytes(nonce[j*4:(j+1)*4],'little'))

    state = constants + key_words + [counter] + nonce_words
    return state

