from itertools import product,combinations,combinations_with_replacement as combrep
from math import gcd
T=list(product([-1,0,1],repeat=6))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def solve(p):
    odd=range(1,56,2); even=range(2,56,2)
    right=[v+w for v in combrep(odd,p-3) for w in combrep(even,6-p)]
    Z=[z for z in T if -1 in z and 1 in z and sum(z[:p])%2==0]
    Q=[]
    for r in product([-1,1],repeat=p):
        if r[0]==1 and (r.count(1)>=2 and r.count(-1)>=2 or p==4 and sum(r)==4):
            Q.append([z for z in Z if dot(r,z)>=4])
    Q += [[z for z in Z if z[i]==z[j]==1] for i,j in combinations(range(6),2)]
    Q.sort(key=len)
    def enc(a):return a[0]*9+a[1]*3+a[2]+13
    import numpy as np
    left=list(combrep(odd,3))
    W=np.array(list(product([-1,0,1],repeat=3)),dtype='int16')
    P=np.array(left,dtype='int16')@W.T
    R=np.array(right,dtype='int16')@W.T
    masks=[]
    for y in R.T:
        lookup=[0]*331
        for i,t in enumerate(y.tolist()):lookup[165-t]|=1<<i
        masks.append(lookup)
    qs=[[(enc(z[:3]),masks[enc(z[3:])]) for z in q] for q in Q]
    out=set()
    for a,L in zip(left,P.tolist()):
        hits=(1<<len(right))-1
        for q in qs:
            ok=0
            for i,M in q:ok |= M[165+L[i]]
            hits &= ok
            if not hits:break
        while hits:
            t=hits&-hits;hits-=t
            b=right[t.bit_length()-1]
            if a[-1]<=b[0] and gcd(*a,*b)==1:out.add(tuple(sorted(a+b)))
    print(p,len(out),"")
    return out
cands=set().union(*(solve(p) for p in (4,5,6)))
def basis(a):
    B={}
    for z in T:
        if dot(a,z):continue
        v=z[:5]
        for i,w in B.items():
            if v[i]:v=tuple(x*w[i]-v[i]*y for x,y in zip(v,w))
        if any(v):B[next(i for i,x in enumerate(v) if x)]=v
        if len(B)==5:return True
    return False
keep=[a for a in sorted(cands) if basis(a)]
print(len(keep),"")

from sympy import Matrix
import numpy as np
def check(a):
    rows=[z[:5] for z in T if not dot(z,a)]
    M=Matrix(rows)
    B=Matrix([rows[i] for i in M.T.rref()[1]])
    inv=B.inv()
    den=int(abs(B.det()))
    Z=np.array((den*inv).tolist(),dtype=np.int64)@np.array(list(product([-1,0,1],repeat=5))).T
    test=np.array(rows)@Z
    ok=np.all((test%den==0)&(np.abs(test)<=den),axis=0)
    def allowed(v):
        j=next(i for i in range(6) if all(v[i]*a[k]>=v[k]*a[i] for k in range(6)))
        H=[den*a[j]]+[v[j]*a[i]-a[j]*v[i] for i in range(6)]
        return sum(t>0 for t in H)==6 and sum(H)>=sum(a)*gcd(*H)
    for w in Z[:,ok].T.tolist():
        if not any(w):continue
        if not any(allowed([s*t for t in w]+[0]) for s in [-1,1]):return False
    print("survives",a,sum(ok))
    return True
for a in keep:check(a)
