from math import isqrt, factorial
Q = 1 << 60

def lo(a, b): return a*Q//b
def hi(a, b): return -((-a*Q)//b)

def prod(*args):
    v = args[0]
    for x in args[1:]: v = v*x//Q
    return v

def upper(*args):
    v = args[0]
    for x in args[1:]: v = (v*x+Q-1)//Q
    return v

def root(a): return isqrt(a*Q)
def up_root(a): return root(a)+1

def pol(n):
    # 9/8 times the degree-16 Taylor polynomial at n/8.
    return sum(9*n**k*Q//(8**(k+1)*factorial(k))
               for k in range(17))

tans = [pol(j-1) for j in range(1, 25)]

def verify(x, y, l, r, kap, b, small):
    # x <= z <= y, l <= v <= r in fixed-point units.
    # b bounds b_0 below, or b_0/t^2 on a small band.
    if x*10**6 >= 999999*Q and l*10**6 >= 999999*Q:
        return True
    if y == Q and r == Q: return False
    def ul(a, h): return lo((Q+a)*h, Q*Q+a*h)
    def uh(a, h): return hi((Q+a)*h, Q*Q+a*h)
    U0, U1 = ul(x, l), uh(y, r)
    D0, D1 = ul(-y, l), uh(-x, r)
    R0, R1 = lo(l, 4*Q-3*l), hi(r, 4*Q-3*r)
    E0, E1 = 4*Q-3*r, 4*Q-3*l
    L0 = root((Q**4-y*y*r*r)//Q**3)
    L1 = up_root((Q**4-x*x*l*l)//Q**3)
    Y0 = root(lo(Q-y, Q+y))
    Y1 = up_root(hi(Q-x, Q+x))
    H0, H1 = prod(x, R0), upper(y, R1)
    M0 = Q-upper(H1, U1)+prod(H0, Y0, D0)
    M1 = Q-prod(H0, U0)+upper(H1, Y1, D1)
    if M0 < 0: return False
    G0 = U0+D0+kap-4*(Q-R0)
    G1 = U1+D1+kap-4*(Q-R1)
    Bv = hi((Q-l)*Q**2, (Q+x)*E0*E0)
    B0 = upper(r, Bv)
    C0 = (lo(2*l*(Q-r)*Q**2, Q**4-x*x*l*l)
          + prod(lo(Q*Q+Y0*Y0, Q*(Q+Y1)), D0))
    if small:
        aim = prod(L0, lo(b, Q-l), 2*Q)
        target = L0
        deficit = (aim-hi(r, Q+L0)+prod(lo(Q, E1), C0, Q+M0)
                   - upper(Bv, max(-G0, G1)**2//Q+1))
    else:
        if b >= 0:
            aim = prod(L0, b, 2*Q+prod(b, x, x))
            m = Q+prod(b, x, x)
        else:
            aim = -upper(L1, -b, 2*Q-prod(-b, x, x))
            m = Q-upper(-b, y, y)
        target = prod(L0, m, m)
        deficit = (aim-hi(r*r, Q*(Q+L0))+prod(R0, C0, Q+M0)
                   - upper(B0, max(-G0, G1)**2//Q+1))
    if (deficit <= 0 and
        target <= upper(M1, M1)+upper(y, y, B0, max(-G0, G1)**2//Q+1)):
        return False
    P1 = upper(H1, Y1, D1)
    BB = upper(y, y, B0)
    for j, base in enumerate(tans, 1):
        a = M1+(P1*j+3)//4
        e = max(-G0-j*(Q//2), G1+j*(Q//2))
        if target*base <= a*a+upper(BB, e, e)*Q: return False
    return True

def check(kap, bands, cap=90000):
    for l0, l1, r0, r1, k, n, small in bands:
        l, r = lo(l0, l1), hi(r0, r1)
        todo = [(0, Q, l, r, 0)]
        passed = depth = 0
        while todo:
            x, y, l, r, d = todo.pop()
            if verify(x, y, l, r, kap, lo(k, n), small):
                passed += 1
                depth = max(depth, d)
                if passed >= cap:
                    raise ValueError('budget', kap, k, n, passed)
                continue
            if d >= 76:
                raise ValueError('check', kap, k, n, x, y, l, r, passed)
            if y-x >= r-l:
                m = (x+y)//2
                todo.extend([(x, m, l, r, d+1), (m, y, l, r, d+1)])
            else:
                m = (l+r)//2
                todo.extend([(x, y, l, m, d+1), (x, y, m, r, d+1)])
        print(kap*2//Q, l0, l1, r0, r1, k, n, passed, depth, flush=True)

low = [(0, 1, 9, 109, 33, 100, True),
       (9, 109, 25, 41, 26, 1000, False)]
high = [(0, 1, 4, 29, 55, 100, True),
        (4, 29, 1, 2, 7, 100, False),
        (1, 2, 25, 41, 25, 1000, False)]
both = [(25, 41, 9, 13, 0, 1, False),
        (9, 13, 1, 1, -7, 100, False)]
if __name__ == '__main__':
    for kap, rows in [(3*Q//2, low+both), (Q, low+high+both),
                      (0, high+both)]:
        check(kap, rows)
