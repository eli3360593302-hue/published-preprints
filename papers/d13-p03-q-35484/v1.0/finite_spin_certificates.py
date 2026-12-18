from fractions import Fraction as Q
from functools import cache
from math import comb, isqrt

@cache
def c(m):
    return Q(comb(2*m, m), 4**m)

def u(d):
    return c((d-1)//2)

@cache
def g(x):
    return c(x//2) * (x if x % 2 else 1)

@cache
def edge(d, a):
    return c(a) * Q(d+2*a, d) * u(d+2*a) / u(d)

def envelope(L, beta, alpha):
    k = 21
    total = Q(0)
    for i in range(alpha, L, 2):
        for b in range(1-alpha, L, 2):
            s = abs(b-i)
            d = s*k
            z = Q(2, 3*d) / u(k)
            if beta and b > i:
                left = (i*k+1)//2
                right = ((L-1-b)*k+1)//2
                total += edge(d, left)*edge(d, right)/s
            elif beta:
                total += z*z
            else:
                steps = i if b > i else L-1-i
                total += z*edge(d, (steps*k+1)//2)
    return total

def check_gram(k, labels, w):
    x, y = labels[::2], labels[1::2]
    m = len(y)
    C = [[Q(1, b-a) for b in y] for a in x]
    H = [[(u(k)**2 if i == j else 0) - w[y[j]]*sum(
          w[a]*row[i]*row[j] for a, row in zip(x, C))
          for j in range(m)] for i in range(m)]
    for i in range(m):
        pivot = H[i][i]
        assert pivot > 0
        for row in range(i+1, m):
            t = H[row][i]/pivot
            for col in range(i+1, m):
                H[row][col] -= t*H[i][col]

assert max(envelope(L, beta, alpha)
           for L in range(3, 13) for beta in (0, 1)
           for alpha in (0, 1)) < Q(999, 1000)
count = 0
for k in range(3, 21, 2):
    for n in range(3*k, 12*k):
        w = [g(l)*g(n-l) for l in range(n+1)]
        for r in range(k):
            check_gram(k, list(range(r, n+1, k)), w)
            count += 1
assert count == 11961

def sqrt_upper(value):
    scale = 100000
    z = value*scale**2
    n = isqrt(z.numerator//z.denominator)
    return Q(n if n*n == z else n+1, scale)

@cache
def ratios(k, r, parity, minimum):
    start = r % 2
    delta = r-k*start
    first = max(minimum, start)
    first += (parity-first) % 2
    tail = 18+parity
    assert first <= tail
    table = [(x, g(k*x+delta)/g(x))
             for x in range(first, tail, 2)]
    if parity:
        square = max(Q(k), (k*tail+delta+Q(3,5))/(tail+Q(1,2)))
    else:
        square = max(Q(1,k), (tail+Q(2,3))/(k*tail+delta+Q(1,2)))
    return table + [(None, sqrt_upper(square))]

def product_cap(left, right, d):
    return max(a*b for p, a in left for q, b in right
               if p is None or q is None or p+q >= d)

def check_tail(k, r, v, parity, d):
    S = g(k)**2
    if parity == 0:
        A = product_cap(ratios(k,r,0,0), ratios(k,v,0,0), d)
        B = product_cap(ratios(k,r,1,1), ratios(k,v,1,1), d)
        assert A*B < S
        return
    A = product_cap(ratios(k,r,0,2), ratios(k,v,1,1), d)
    B = product_cap(ratios(k,r,1,1), ratios(k,v,0,2), d)
    C, F = A, B
    if r % 2 == 0:
        C = max(A, g(r)*max(z for _, z in ratios(k,v,1,d)))
    if v % 2 == 0:
        F = max(B, g(v)*max(z for _, z in ratios(k,r,1,d)))
    h2 = u(d)**2 if r % 2 == v % 2 == 0 else Q(0)
    trace = C*B + A*F + (C-A)*(F-B)*h2
    det = A*B*C*F
    assert trace < 2*S and S*S-trace*S+det > 0

count = 0
for k in range(3, 17, 2):
    for parity in (0, 1):
        for r in range(k):
            for v in range(k):
                d = (13*k-1-r-v)//k + r % 2 + v % 2
                d += (parity-d) % 2
                if (k, parity) == (3, 1) and (r, v) in ((0,1),(1,0)):
                    continue
                check_tail(k, r, v, parity, d)
                count += 1
assert count == 1356
