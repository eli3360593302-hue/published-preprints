def mul(a, b):
    value = 0
    while b:
        if b & 1:
            value ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 0b1011
    return value

def sq(a):
    return mul(a, a)

def cube(a):
    return mul(a, sq(a))

def tr(a):
    return a ^ sq(a) ^ sq(sq(a))

def apply(columns, x):
    value = 0
    for i, column in enumerate(columns):
        if x & (1 << i):
            value ^= column
    return value

def G(e, arg):
    x, y = arg & 7, arg >> 3
    alpha = 2
    xy = mul(x, y)
    xy2 = mul(x, sq(y))
    y3 = cube(y)
    f1 = (cube(x) ^ xy2 ^ mul(alpha, y3)
          ^ mul(sq(sq(alpha)), xy ^ mul(e, tr(xy))))
    f2 = (cube(x) ^ mul(sq(sq(1 ^ alpha)), mul(sq(x), y))
          ^ mul(sq(alpha), xy2 ^ y3) ^ mul(cube(alpha), xy ^ tr(xy)))
    return f1 | (f2 << 3)

T = (1, 60, 12, 9, 51, 31)
U = (17, 36, 15, 12, 47, 63)
C = (20, 32, 11, 41, 32, 54)
assert all(cube(z) ^ z ^ 2 for z in range(8))
assert len({apply(T, x) for x in range(64)}) == 64
assert len({apply(U, x) for x in range(64)}) == 64
assert all(G(1, apply(T, x)) == (apply(U, G(0, x)) ^ apply(C, x))
           for x in range(64))
print("64 identities verified, both maps invertible")
