from chacha_20 import circular_shift_left,quarter_round,chacha_20_block

key = bytes.fromhex('000102030405060708090a0b0c0d0e0f'
                    '101112131415161718191a1b1c1d1e1f')

counter = 1

nonce = bytes.fromhex('000000090000004a00000000')

state = chacha_20_block(key,counter,nonce)

print([hex(num) for num in state])
