def circular_shift_left(a,n):
    n=n%32
    a=a&0xFFFFFFFF
    return ((a<<n) | (a>>(32-n))) & 0xFFFFFFFF

a = 0x11111111
b = 0x01020304
c = 0x9b8d6f43
d = 0x01234567

print("Before:")
print(hex(a),hex(b),hex(c),hex(d))


a+=b; d^=a; d=circular_shift_left(d,16);
c+=d; b^=c; b=circular_shift_left(b,12);
a+=b; d^=a; d=circular_shift_left(d,8);
c+=d; b^=c; b=circular_shift_left(b,7);


print("After:")
print(hex(a),hex(b),hex(c),hex(d))