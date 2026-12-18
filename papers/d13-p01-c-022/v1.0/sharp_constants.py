#!/usr/bin/env python3
"""Replay rational inequalities for the all-n onset (no floating point)."""
from fractions import Fraction as F
from math import factorial

N = 300
q = F(8, 9)
half = F(1, 2)

def geom(t):
    return (
        1/(1-t),
        t/(1-t)**2,
        t*(1+t)/(1-t)**3,
        t*(1+4*t+t*t)/(1-t)**4,
    )

Q, R = geom(q), geom(half)
U = [F(9, 4)*Q[k] + 2*R[k] for k in range(4)]
V = [13*Q[k] + 6*Q[k+1] + 9*R[k] + 2*R[k+1] for k in range(3)]
assert U == [F(97, 4), 166, 2766, 70198]
assert V == [571, 8310, 203074]
# Each listed positive term decreases in n >= N; this ratio covers all n
# powers used, for both the q^(n/2) and q^n terms.
assert q*F(N+1, N)**12 < 1

near_size = 3*U[1]/N + 10*U[2]/N**2
middle_size = 7*F(17, 4)*9*q**(N//4)
far_size = (N*N+1)*F(17, 4)*9*q**(N//2)
terminal_size = F(17, 8)*N**3*q**N
analytic_size = F(39, 4)*N**5*q**N
assert near_size + middle_size + far_size + terminal_size + analytic_size < F(9, 4)
assert F(400, 89)-F(9, 4)>2

near_deriv = U[1]+V[0]/3+F(3,N)*(U[2]+V[1]/3)+F(10,N*N)*(U[3]+V[2]/3)
middle_deriv = 8*q**(N//4)*(63*(N//4)+576)
far_deriv = N*N*q**(N//2)*(63*(N//2+1)+576)
terminal_deriv = (N+2)*F(17, 8)*N**3*q**N
analytic_deriv = N**3*(80+24*N+F(13, 2)*N*N)*q**N
assert (near_deriv+middle_deriv+far_deriv+terminal_deriv
        +analytic_deriv+(N+2)*analytic_size) < 500 < 2*(N+2)

bulk_r = F(6, 5)
assert F(N+1, N)**2 < bulk_r
assert 24*55000*N*N/bulk_r**N < F(1, 1000)
e_tail_bound = sum(F(7, 5)**k/factorial(k) for k in range(13)) + 2*F(7, 5)**13/factorial(13)
assert e_tail_bound < F(21, 5)
assert F(24)/(N-F(3, 2)) < F(1, 12)
assert F(11, 12)-F(1, 1000)>F(9,10)
assert F(3,10)*F(9,10) > F(1,6)+F(2,1000)
assert N*F(9,10) > 15*F(13,12)+F(1,1000)

fib = [1, 1]
for n in range(2, 101):
    fib.append(fib[-1]+fib[-2])
sq = [sum(fib[j]*fib[i-j] for j in range(i+1)) for i in range(98)]
b100 = sum(h*2**(98-j) for j,h in enumerate(sq))
assert b100 > F(399,100)*2**100
assert 100**2*F(5,6)**100 < F(1,1000)
assert F(101,100)**2 * F(5,6) < 1
assert F(103,200) / (F(399,100)*F(499,500)) < F(13,100)
assert F(499,500)*F(399,100)*F(6,5)**100 > F(13,100)*101**2
assert F(102,101)**2 < F(6,5)
print("PASS n>=300 rational bulk/edge margins and all n>=100 root separation")
