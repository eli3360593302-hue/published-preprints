from fractions import Fraction as F

def iv(value):
    value = F(value)
    return value, value

def add(x, y):
    return x[0] + y[0], x[1] + y[1]

def neg(x):
    return -x[1], -x[0]

def sub(x, y):
    return add(x, neg(y))

def mul(x, y):
    candidates = tuple(a * b for a in x for b in y)
    return min(candidates), max(candidates)

def scale(x, n):
    return mul(x, iv(n))

def div(x, y):
    assert y[0] > 0
    return mul(x, (1 / y[1], 1 / y[0]))

def fields(u, epsilon):
    us = mul(u, u)
    four_us_minus_one = sub(scale(us, 4), iv(1))
    t = mul(u, sub(scale(us, 4), iv(3)))
    tp = sub(scale(us, 12), iv(3))
    r = add(iv("2.3"), mul(epsilon, t))
    v = sub(scale(us, 2), iv(1))
    w = sub(r, v)
    p = sub(scale(mul(mul(epsilon, four_us_minus_one), w), 3),
            scale(mul(u, r), 2))
    dp_de = sub(scale(mul(four_us_minus_one, add(w, mul(epsilon, t))), 3),
                scale(mul(u, t), 2))
    dp_du = sub(
        scale(mul(epsilon, add(scale(mul(u, w), 8),
                               mul(four_us_minus_one, sub(mul(epsilon, tp), scale(u, 4))))), 3),
        scale(add(r, mul(u, mul(epsilon, tp))), 2),
    )
    first_hit = sub(mul(r, v), iv(1))
    delta = div(mul(mul(sub(iv(1), us), dp_du), w), mul(r, first_hit))
    return p, dp_du, dp_de, delta, first_hit, w

u0, u1 = F("0.9178"), F("0.987")
e0, e1 = F("0.35638"), F("0.36")
assert 9 * e0 * (F("1.3") + e0) < 2 * (F("2.3") + e0)
assert 9 * F("0.358") * (F("1.3") + F("0.358")) > 2 * (F("2.3") + F("0.358"))
assert fields(iv(u0), iv(e1))[0][1] < 0 < fields(iv(u1), iv(e0))[0][0]
assert fields(iv("0.91786"), iv(e1))[0][1] < 0 < fields(iv("0.91787"), iv(e1))[0][0]
nu, ne = 100, 12
low, high = [], []
for i in range(nu):
    u = (u0 + (u1-u0)*i/nu, u0 + (u1-u0)*(i+1)/nu)
    for j in range(ne):
        e = (e0 + (e1-e0)*j/ne, e0 + (e1-e0)*(j+1)/ne)
        _, pu, pe, dp, entering, w = fields(u, e)
        assert pu[0] > 0 and pe[0] > 0
        assert 0 < dp[0] <= dp[1] < 1
        assert entering[0] > 0 and w[0] > 0
        low.append(dp[0])
        high.append(dp[1])
assert min(low) > F(1, 10000) and max(high) < F(1, 3)
print(f"{nu * ne} exact rational rectangles verified")
print("0.0001 < T'(theta)+1 < 1/3 on the symmetric cycle branch")
