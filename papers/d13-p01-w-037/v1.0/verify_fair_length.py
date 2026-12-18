from itertools import product

def F(m):
    if m < 8:
        return (0,1,2,2,2,2,3,3)[m]
    q,r = divmod(m-8,16)
    return 5*q + (4,4,4,5,5,5,5,6,6,6,7,7,8,8,8,8)[r]

def D(x):
    return sum(2*i+1-len(x) for i,b in enumerate(x) if b=='b')

def table(x):
    d = [0]
    for j in range(1,len(x)+1):
        d.append(1+min(d[i] for i in range(j) if D(x[i:j])==0))
    return d

for n in range(8):
    assert max(table(''.join(z))[-1] for z in product('ab',repeat=n)) == F(n)

# Upper bound
def advance(s,h,b):
    r,x,d = s
    y = x+b
    e = 1 + min(d[-k] for k in range(1,len(y)+1) if D(y[-k:])==0)
    if e <= h:
        return None
    return ((r-1)%16, y[-11:], tuple(t-h for t in d[-11:]+(e,)))

def finish(s,m):
    assert m>0
    for b in 'ab':
        u = advance(s,F(m)-F(m-1),b)
        if u is not None:
            finish(u,m-1)

todo = [(r,'',(0,)) for r in range(16)]
seen = set()
while todo:
    s = todo.pop()
    if s in seen:
        continue
    seen.add(s)
    r = s[0]
    if r == 8:
        finish(s,8)
    h = F(16+r)-F(15+r)
    for b in 'ab':
        u = advance(s,h,b)
        if u is not None:
            todo.append(u)
print(len(seen),sum(s[0]==8 for s in seen))

# Lower bound
A,V,B = 'aaaaababb','aabababb','aabababbaababb'
for x in (A,V,B):
    assert all(D(x[i:j])!=0 for i in range(len(x)) for j in range(i+6,len(x)+1))
for a in (A,V[1:]):
    for b in (B,V[:-1]):
        for i in range(len(a)+1):
            for j in range(len(b)+1):
                x,y = a[i:],b[:j]
                z,t = D(x+y),D(x+V+y)
                assert t*(t-z)>0
                assert z!=0 or len(x+y)<=5
for start,limit,L in ((8,10,2),(11,14,5),(15,17,9),(18,19,12),(20,23,14)):
    for n in range(start,limit+1):
        U,W = A[-(n-L):],B[:L]
        X = U+V*2
        assert table(X)[-5:]==[7,7,7,7,8]
        assert table(X+V*2)[-5:]==[12,12,12,12,13]
        assert len(U+W)==n
        assert table(U+W)[-1]==F(n)
        assert table(X+W)[-1]==F(n)+5
print("OK")
