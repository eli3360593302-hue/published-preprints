import sympy as s

z = s.symbols("z")
Z = s.Poly(z, z, domain=s.QQ)
Q = s.Rational

def meixner(n, b, c):
    previous = s.Poly(0, z, domain=s.QQ)
    current = s.Poly(1, z, domain=s.QQ)
    for j in range(n):
        previous, current = (
            current,
            (Z - b*c - (1+c)*j)*current - c*j*(b+j-1)*previous,
        )
    return current

def sturm_sign(poly, endpoint):
    assert poly.gcd(poly.diff()).degree() == 0
    seq = poly.sturm()
    if endpoint in (-s.oo, s.oo):
        direction = -1 if endpoint == -s.oo else 1
        signs = [s.sign(p.LC())*direction**p.degree() for p in seq]
    else:
        signs = [s.sign(p.eval(endpoint)) for p in seq]
    assert all(t != 0 for t in signs)
    return "".join("+" if t > 0 else "-" for t in signs)

F = meixner(8, -Q(15,8), Q(31,32))
G = meixner(8, Q(1,8), Q(31,32))
assert [sturm_sign(F, t) for t in (-s.oo, 0, s.oo)] == [
    "+-+-+-+--", "++-+-+-+-", "++++++++-",
]
assert [sturm_sign(G, t) for t in (0, Q(423,256), s.oo)] == [
    "+-+-+-+-+", "--+--+-++", "+++++++++",
]
H = meixner(3, -Q(7,4), Q(1,2))
assert (512*H).all_coeffs() == [512, -960, 280, -21]
assert [sturm_sign(H, t) for t in (-s.oo, s.oo)] == ["-+-+", "++++"]
