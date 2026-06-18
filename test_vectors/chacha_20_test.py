import math
state = [
    0x879531e0 ,0xc5ecf37d ,0x516461b1 ,0xc9a62f8a ,
    0x44c20ef3 ,0x3390af7f ,0xd9fc690b ,0x2a5f714c ,
    0x53372767 ,0xb00a5631 ,0x974c541a ,0x359e9963 ,
    0x5c971061 ,0x3d631689 ,0x2098d9d6 ,0x91dbd320
]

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



print("Before:")
print(hex(state[2]),hex(state[7]),hex(state[8]),hex(state[13]))

quarter_round(2,7,8,13,state)

print("After:")
print(hex(state[2]),hex(state[7]),hex(state[8]),hex(state[13]))
