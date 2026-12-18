"""Rational phase checks for JKR Remark 4.7; all arithmetic exact."""
from fractions import Fraction as F


def f(k, x):
    return x+F(1,2)-F(1,2)/x**k


def e(k, x):
    return f(k,x)**k-2*x**(k+1)+1


def mean_bounds(k, left, right):
    assert 0 < left < right and f(k,left)>0
    a0, a1 = left**k, right**k
    c0, c1 = f(k,left)**k, f(k,right)**k
    lower = k**5*a0*c0**2/(2*(1+c1)**2*(a1+c1)**2)
    upper = k**5*a1*c1**2/(2*(1+c0)**2*(a0+c0)**2)
    return lower, upper


cuts = (
    (4, 89289816, 140670635), (5, 89753411, 170533070),
    (6, 90817511, 194162537), (7, 91800015, 214990673),
    (8, 92630107, 234449496), (9, 93322131, 253144818),
    (10, 93901579, 271324922), (11, 94391310, 289098287),
)
for k, low_minus, low_plus in cuts:
    bounds = []
    for left_int, side in ((low_minus, "-"), (low_plus, "+")):
        left, right = F(left_int-1,10**8), F(left_int+2,10**8)
        assert left**(k+1)>F(1,2)
        if side=="-":
            assert left<right<1 and e(k,left)>0>e(k,right)
        else:
            assert 1<left<right and e(k,left)>0>e(k,right)
        low, high = mean_bounds(k,left,right)
        assert low>1 if k<=7 else high<1
        bounds.append("above one" if low>1 else "below one")
    print(k, *bounds)

# Lower branch tail; 2(11/20)x - 1 > (13/22)^k at x=(11/20)^(1/k).
assert F(37,40)**8<F(11,20)
assert F(11,10)*F(37,40)-1 > F(13,22)**8
assert 12**5*F(13,22)**24 < 1
assert F(13,12)**5*F(13,22)**2 < 1

# Upper branch tail; f_k(5/2)/(5/2) > 119/100 and its kth power > 5.
assert F(6,5)-F(1,5)*F(2,5)**10 > F(119,100)
assert F(119,100)**10 > 5
assert 10**5 < 8*F(5,2)**12
assert F(11,10)**5 < F(5,2)
print("JKR FIVE PERIOD EXTREMAL PHASE COMPARISONS VERIFIED")
