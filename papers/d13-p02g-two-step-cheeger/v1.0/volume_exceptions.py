def exceptions(m):
    lo = m // 4 + 1

    def visit(a, A, U):
        r = len(a)
        ell = 2*m - A
        if r and ell >= m - r*(r-1)//2:
            if m >= 4 or ell == 0:
                D = min(abs(A-2*u) for u in U)
                if 4*(D-ell) > m:
                    yield (a, ell, D)
        if r < 7:
            hi = min(a[-1] if a else m, ell)
            for x in range(lo, hi+1):
                yield from visit(a+(x,), A+x,
                                 U | {u+x for u in U})

    yield from visit((), 0, {0})

for m in range(1, 40):
    for a, ell, D in exceptions(m):
        print(m, a, ell, D)
