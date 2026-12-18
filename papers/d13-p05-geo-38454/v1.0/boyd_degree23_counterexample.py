'''Exact coefficient sign certificate for the degree-23 Boyd counterexample.'''
from sympy import Poly, Symbol, expand

a = Symbol("a")
shifted_a = a + 9
num = {0: shifted_a, 1: 1, 2: -1, 4: -1, 22: -1}
b = {}
for n in range(19):
    b[n] = expand(num.get(n, 0) + (shifted_a-1)*b.get(n-1, 0)
                  + b.get(n-2, 0) - sum(b.get(n-j, 0) for j in (3, 5, 23)))


def positive_at_all_nonnegative_arguments(poly):
    coefficients = Poly(poly, a).all_coeffs()
    assert coefficients[-1] > 0 and all(value >= 0 for value in coefficients)


for n in range(17):
    q = expand(b[n+1]**2 - b[n]*b[n+2])
    if n < 16:
        positive_at_all_nonnegative_arguments(q)
        positive_at_all_nonnegative_arguments(b[n]-q)
    else:
        positive_at_all_nonnegative_arguments(-q)
        positive_at_all_nonnegative_arguments(b[n]+q)
        assert Poly(q, a).degree() == 12
        assert Poly(q, a).LC() == -5

A = 2849
v = [int(b[n].subs(a, A-9)) for n in range(19)]
t = [A, A*A-A+1]
for n in range(2, 19):
    t.append(t[-1]**2//t[-2])
assert v[:18] == t[:18]
assert v[18] - t[18] == 1
assert v[17]**2 - v[16]*v[18] == -1422199164432070194489132504334307163834651
print("PASS: first mismatch at index 18 for each a >= 9; exact a=2849 verified.")
