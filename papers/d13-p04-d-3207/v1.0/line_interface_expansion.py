import sympy as sp
F=lambda x:sp.Integer(int(x))
from functools import cache
a,b=sp.symbols("a b",positive=True)
@cache
def coef(n,k,A,B):
    deg=k+len(A)+len(B)
    if n<deg: return F(0)
    if not deg: return F(n==0)
    val=F(0); diag=0
    for left,rate,S,T in [(True,a,A,B),(False,b,B,A)]:
        def c(l,j,U):
            U=tuple(sorted(U))
            return coef(l,j,U,T) if left else coef(l,j,T,U)
        S=set(S)
        z=F(0)
        for i in S:
            z+=c(n-1,k,S-{i})-c(n-1,k,S)
            for j in (i-1,i+1):
                if j in S: continue
                diag+=rate
                if j>0: z+=c(n,k,S|{j})
        if k: diag+=rate
        else: z-=c(n,1,S)
        if 1 not in S: z+=c(n,k+1,{i-1 for i in S})
        z-=c(n-1,k,S)
        for h in range(n-len(S)-len(T)):
            H=set(range(1,h+1))|{i+h+1 for i in S}
            k0=max(0,k-h-1)
            z+=c(n-1,k0,H)-c(n-1,k0,H|{h+1})
        val+=rate*z
    return sp.factor(val/diag)
for n in range(1,5):
    left=sum(coef(n,0,tuple(range(1,i+1)),()) for i in range(1,n+1))
    right=sum(coef(n,0,(),tuple(range(1,i+1))) for i in range(1,n+1))
    f=lambda a,b:[0,sp.Rational(1,2),sp.Rational(1,4),sp.Rational(7,32),
        sp.Rational(1,8)+3*(5*a+2*b)/(32*(3*a+b))
        -(15*a*a+3*a*b+2*b*b)/(64*(3*a+b)**2)][n]
    assert sp.factor(left-f(a,b))==sp.factor(right-f(b,a))==0
    mu=3*a*b*(a-b)*(5*a*a+38*a*b+5*b*b)/(64*(a+3*b)**2*(3*a+b)**2)
    assert sp.factor(a*b*(right-left)/(a+b)-(mu if n==4 else 0))==0
    print(n,sp.factor(left),sp.factor(right))
