P = 2 ** 255 - 19
A24 = 121665


def x25519_ladder(scalar: bytes, u_coordinate: int) -> int:
    scalar_bits = bytearray(scalar)
    scalar_bits[0] &= 248
    scalar_bits[31] &= 127
    scalar_bits[31] |= 64

    x_1 = u_coordinate
    x_2, z_2 = 1, 0
    x_3, z_3 = u_coordinate, 1

    for t in reversed(range(255)):
        byte_idx = t // 8
        bit_idx = t % 8
        bit = (scalar_bits[byte_idx] >> bit_idx) & 1

        if bit:
            x_2, x_3 = x_3, x_2
            z_2, z_3 = z_3, z_2

        da = (x_3 - z_3) * (x_2 + z_2) % P
        cb = (x_3 + z_3) * (x_2 - z_2) % P
        x_3 = (da + cb) ** 2 % P
        z_3 = x_1 * (da - cb) ** 2 % P

        aa = (x_2 + z_2) ** 2 % P
        bb = (x_2 - z_2) ** 2 % P
        e = (aa - bb) % P
        x_2 = aa * bb % P
        z_2 = e * (aa + A24 * e) % P

        if bit:
            x_2, x_3 = x_3, x_2
            z_2, z_3 = z_3, z_2

    return (x_2 * pow(z_2, P - 2, P)) % P