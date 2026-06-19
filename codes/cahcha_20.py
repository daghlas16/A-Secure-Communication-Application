def circular_shift_left(a,n):
    n=n%32
    a=a&0xFFFFFFFF
    return ((a<<n) | (a>>(32-n))) & 0xFFFFFFFF

def quarter_round(x,y,z,w,state):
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

