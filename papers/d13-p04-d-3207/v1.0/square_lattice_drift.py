
from fractions import Fraction as F
from collections import defaultdict,Counter
from functools import cache

O=(0,0)
E=[(1,0),(-1,0),(0,1),(0,-1)]
K=len(E)
@cache
def shape(S,H):
    best=None
    for b in S:
        for sw in (False,True):
            for h in [(1,1),(-1,1),(1,-1),(-1,-1)]:
                def rot(C):return tuple(sorted(((x[sw]-b[sw])*h[0],(x[1-sw]-b[1-sw])*h[1]) for x in C))
                key=(rot(S),rot(H))
                if best is None or key<best:best=key
    return best
def canon(S,H):return shape(frozenset(S),frozenset(H))
def nb(i):
    for u,v in E:yield i[0]+u,i[1]+v
@cache
def gen(s,h):
    S,H=set(s),set(h)
    G=Counter()
    def add(r,d,U,A,v):
        G[r,d,canon(U,A)]+=v
    for i in S-H:
        for j in nb(i):
            for U,sg in [((S-{i})|{j},1),(S,-1)]:
                for HH,c in [(H|{i},sg),(H|{i,j},-sg)]:
                    add(0,0,U,HH,F(c,K))
                    add(0,1,U|{j},HH,F(c,K))
    for i in H:
        for j in nb(i):
            for HH,c in [(H,-1),(H|{j},1)]:
                add(0,0,S,HH,F(c,K))
                add(0,1,S|{j},HH,F(c,K))
        for d,U in enumerate((S,S|{i})):
            add(1,d,U,H-{i},1)
            add(1,d,U,H,-1)
    return G
def eliminate(n,seed):
    Q=defaultdict(Counter)
    C=Counter()
    def put(r,d,X,v):
        C[r,d,X]+=v
        for (m,e,Y),u in gen(*X).items():
            if u and e+d<=1 and r+m+len(Y[1])<=n:Q[r+m,d+e,len(Y[1])][Y]+=v*u
    for key,v in seed.items():put(*key,v)
    for w in range(1,n+1):
        for d in (0,1):
            for l in range(w,0,-1):
                for X,v in list(Q[w-l,d,l].items()):
                    if v:put(w-l,d,X,-v/gen(*X)[0,0,X])
    assert not any(v for (r,d,l),b in Q.items() if l for v in b.values())
    return C,{(r,d):{label(X):v for X,v in b.items() if v} for (r,d,l),b in Q.items() if l==0 and any(b.values())}
def label(X):
    if len(X[0])==1:return O
    return tuple(abs(i) for i in X[0][0])
s=Counter()
s[0,0,canon({O},set())]=F(1)
for r,row in enumerate([
    {(1,0):F(1,2)},
    {(1,0):F(1,6),(1,1):F(7,9),(2,0):F(7,18)},
    {(1,0):-F(83,216),(1,1):-F(71,54),(2,0):-F(71,108),
     (2,1):F(169,72),(3,0):F(169,432)}]):
    for i,v in row.items():s[r,1,canon({O,i},set())]+=v
C,R=eliminate(3,s)
assert R=={(3,1):{O:-F(1,18),(1,0):F(1,18)}}
print(len(C),R)
