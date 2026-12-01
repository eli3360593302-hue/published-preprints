# A real joint-spectral-radius maximizing word contains 12121122

[Research question card](../../../problems/open-systems/a-real-joint-spectral-radius-maximizing-word-contains-12121122-dce8e232-784.md)

## Original problem

Let A and B be arbitrary real 2-by-2 matrices, and for a nonempty binary word q define P(q) by replacing each 1 with A and each 2 with B. Write rho({A,B})=sup{rho(P(q))^(1/|q|): q is a nonempty binary word}; call a primitive word q a unique SMP for {A,B} if rho(P(q))^(1/|q|)=rho({A,B}) and this value is strictly larger than that for every primitive word not isospectral to q (where two words are isospectral when their products have the same spectrum for every pair of 2-by-2 matrices). Theorem 1 shows that the isospectral length-8 word 12121122 cannot be a unique SMP when considered among length-8 products, whereas 12121122 is a forbidden pattern for double rotations. Does the analogous JSR forbidden-pattern assertion fail: namely, do there exist finite binary words u and v, each possibly empty, and a pair {A,B} of real 2-by-2 matrices such that q=u12121122v is primitive and q is a unique SMP for {A,B}?

[Section 12](https://arxiv.org/abs/2406.17524)

## Result

The real binary matrix pair below has a primitive length-12 spectrum-maximizing word containing Vladimirov's $12121122$. Every primitive word outside its universal isospectral class has strictly smaller normalized spectral radius, at all lengths.

## Proof and verification

**Scope.** The real binary matrix pair below has a primitive length-12 spectrum-maximizing word containing Vladimirov's \(12121122\). Every primitive word outside its universal isospectral class has strictly smaller normalized spectral radius, at all lengths.

[Original: Vladimirov §11 Definition 11.1 and §12](https://arxiv.org/html/2406.17524v1#S12). The length-8 domination theorem in that paper remains valid. Here the specific primitive word is \(121211222121\). Use letters \(0,1\) for its digits minus one. Two defining words for the proof are \(w=111001010010\) and its reversal \(w'=010010100111\). Rotating \(w'\) left by three places gives \(010100111010\), the stated word. The original matrices, without any scale restrictions, are
\[
 A=\begin{pmatrix}17336632&56638099\\-57691531&56242815\end{pmatrix},\quad
 B=\begin{pmatrix}29203476&-89236979\\64002256&-19709813\end{pmatrix}.
\]
Let \(M_0=A,M_1=B\). Write products in standard word order, so their action on vectors reads letters from right to left.

## Exact geometric certificate

Set \(P=M_{w_1}\cdots M_{w_{12}}\), and \(\lambda=\rho(P)^{1/12}\). The matrices in the certificate below are \(L_b=M_b/\lambda\). A word and its reversal are universally isospectral for two \(2\times2\) matrices. For a generic pair over \(\mathbb C\), diagonalize the first matrix and use a diagonal change of basis to make the two off-diagonal entries of the second equal (both are generically nonzero). Both matrices are then symmetric, and transposition reverses the product. The characteristic polynomials agree for all pairs by the polynomial identity. Cyclic rotations also preserve trace and determinant. Both generators have strictly subunit absolute determinant after division by \(\lambda\), as checked below.

For \(j=0,1\), let \(w_0=w,w_1=w'\) and \(P_j\) be the corresponding product of the integer matrices. Let \(\mu_j\) be the larger-modulus eigenvalue of \(P_j\), which is real and simple. Take the eigenvector \(v_j=(x_j,x_j(\mu_j-(P_j)_{11})/(P_j)_{12})\), with \(x_0=1\), \(x_1=207591925456/10^{12}\), using 1-based matrix indices. A tag \((j,k,s)\) denotes the image of \(v_j\) under the first \(k\) letters of the reversed word \(w_j\), applied in sequence, followed by the letters of string \(s\) also applied in sequence, all using \(L_0,L_1\). The polygon is the convex hull of the 82 tagged vectors below and their negatives, with the supplied counterclockwise ordering on the concatenated list. The exact verification does the following.

1. It checks the signed orientation of every nonincident vertex against every edge, giving positive lower bounds and hence the specified convex polygon and all its vertices. Central symmetry and noncollinearity give an interior origin.
2. When \(s\) is empty, the next prescribed letter maps to the next phase tag, cyclically. Closure follows because applying the whole word acts on \(v_j\) by \(\mu_j/\lambda^{12}=\pm1\). When the tag for \(s\) with the applied letter appended is present, the image is exactly that tagged vertex by its definition.
3. For every other image of a tagged point, all oriented edge determinants are strictly positive. The corresponding checks for the negative points follow by central symmetry.

There are 82 vertex-to-vertex relations and 82 strict interior relations on the positive half of the tagged list (164 checked generator applications). With denominator \(10^{48}\), the smallest returned orientation lower numerators are \(9150030314423098314314689478418719861953802\) for the polygon, and \(990098655699171660547956180439163797318164\) for the strict images. The exact signs use directed integer rounding throughout. The packet gives the whole finite certificate below, including the verifier. No floating computation is used in verifying it.

## Every competing primitive product

Invariance makes the polygon norm nonincreasing under either \(L_b\), and \(P\) after normalization has spectral radius \(1\). Hence the original joint spectral radius is \(\lambda\). Now suppose a nonempty competing word has normalized spectral radius \(1\). Its product has absolute determinant less than \(1\), so it has a real eigenvalue \(\pm1\) with a corresponding nonzero real eigenvector; a nonreal unit eigenvalue would force a conjugate pair and absolute determinant \(1\). Scale the eigenvector to the boundary of the polygon. Iterating the product on that boundary point never enters the interior.

If the repeated letter sequence sent each initial vertex into the interior after a finite number of letters, taking a maximum over the finitely many vertices would send the entire polygon into the interior. To see persistence of an interior image, the polygon is the unit ball of its norm and each subsequent linear generator has norm at most one. This would contradict the unit eigenvector. Thus at least one initial vertex follows vertex-to-vertex edges forever. The only directed cycles of the allowed edges are the two phase cycles, also allowing sign changes at closure. A suffix edge starts or strictly lengthens a suffix, and after a nonempty suffix the only possible boundary edge lengthens it again, so it cannot occur on an infinite boundary path. Consequently the repeated action letters are repetitions of a phase rotation of the reversed \(w\) or reversed \(w'\). In the multiplication order the word is therefore a power of a rotation of \(w\) or \(w'\). A primitive word is a first power and belongs to the one universal isospectral class just proved. Every other primitive word has strictly smaller normalized spectral radius.

The [Laskawiec classification](https://arxiv.org/html/2406.16680#S11) leaves the region containing a complex eigenvalue in a generator open and describes non-Sturmian examples there. [Bochi–Laskawiec](https://doi.org/10.1137/23M1578990) and [Kozyakin](https://arxiv.org/abs/2407.10513v4) concern distinct spectrum-maximizing examples and general mechanisms. This packet proves the specific word-avoidance statement by a strict finite invariant polygon with the complete boundary transition graph. A short-product comparison or invariance alone would not certify the required strictness against every other primitive word.

## Certificate data

Save as JSON and pass its path to the verifier below.

```json
{"word":"111001010010","matrices":[[[17336632,56638099],[-57691531,56242815]],[[29203476,-89236979],[64002256,-19709813]]],"seed1_x_numerator":207591925456,"seed1_x_denominator":1000000000000,"tags":[[0,0,""],[0,1,""],[0,2,""],[0,3,""],[0,4,""],[0,5,""],[0,6,""],[0,7,""],[0,8,""],[0,9,""],[0,10,""],[0,11,""],[1,0,""],[1,1,""],[1,2,""],[1,3,""],[1,4,""],[1,5,""],[1,6,""],[1,7,""],[1,8,""],[1,9,""],[1,10,""],[1,11,""],[0,10,"0"],[1,1,"0"],[0,0,"1"],[0,2,"1"],[0,3,"1"],[0,5,"1"],[0,7,"1"],[0,8,"1"],[1,3,"1"],[1,4,"1"],[1,6,"1"],[1,8,"1"],[1,9,"1"],[1,11,"1"],[1,1,"00"],[0,10,"01"],[1,1,"01"],[0,0,"11"],[0,2,"11"],[0,5,"11"],[0,7,"11"],[1,3,"11"],[1,6,"11"],[1,8,"11"],[1,11,"11"],[0,10,"010"],[0,2,"110"],[0,7,"110"],[1,3,"110"],[1,8,"110"],[1,1,"001"],[0,0,"111"],[0,2,"111"],[0,5,"111"],[0,7,"111"],[1,6,"111"],[1,8,"111"],[1,11,"111"],[0,10,"0100"],[1,1,"0010"],[0,10,"0101"],[0,2,"1101"],[0,7,"1101"],[1,3,"1101"],[1,8,"1101"],[0,2,"1111"],[0,7,"1111"],[1,8,"1111"],[0,2,"11110"],[0,7,"11110"],[1,8,"11110"],[0,10,"01001"],[1,1,"00101"],[0,10,"010010"],[0,2,"111101"],[0,7,"111101"],[1,8,"111101"],[0,10,"0100101"]],"ccw":[95,121,158,163,160,80,161,149,65,150,66,33,110,36,113,122,146,55,141,57,143,108,34,111,37,93,99,4,104,9,38,62,56,142,58,32,109,35,112,96,1,101,6,12,24,63,77,72,156,73,52,132,53,133,98,3,103,8,25,49,123,46,125,48,0,100,5,105,10,54,75,69,153,70,45,124,47,126,97,2,102,7,13,39,76,81,78,162,79,67,147,68,148,115,28,118,31,40,64,137,59,139,61,26,116,29,119,11,17,86,22,91,120,144,138,60,140,114,27,117,30,14,83,19,88,94,106,145,159,154,74,155,134,50,135,51,16,85,21,90,107,131,41,128,43,130,82,18,87,23,92,136,157,151,71,152,127,42,129,44,15,84,20,89]}
```

## Standard-library verifier

```python
"""Exact integer certificate for a forbidden-pattern candidate in the real 2x2 JSR."""
import json
from math import isqrt
from pathlib import Path
import sys

S = 10**48

def integer(x):
    return (x*S, x*S)

def ratio(n,d):
    return (n*S//d,-(-n*S//d))

def plus(x,y):
    return (x[0]+y[0], x[1]+y[1])

def negative(x):
    return (-x[1],-x[0])

def minus(x,y):
    return plus(x,negative(y))

def mul(x,y):
    terms=[a*b for a in x for b in y]
    return (min(terms)//S,-(-max(terms)//S))

def reciprocal(x):
    assert x[0]>0 or x[1]<0
    return (S*S//x[1],-(-S*S//x[0]))

def div(x,y):
    assert y[0]>0 or y[1]<0
    return (min(a*S//b for a in x for b in y),max(-(-a*S//b) for a in x for b in y))

def floor_root(n,k):
    low,high=0,1<<((n.bit_length()+k-1)//k)
    while high-low>1:
        mid=(low+high)//2
        if mid**k<=n:
            low=mid
        else:
            high=mid
    return low if high**k>n else high

def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

def mv(a,v):
    return tuple(plus(mul(row[0],v[0]),mul(row[1],v[1])) for row in a)

def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]

def orientation(x,y,z):
    a,b=(minus(j,i) for i,j in zip(x,y))
    c,d=(minus(j,i) for i,j in zip(x,z))
    return minus(mul(a,d),mul(b,c))[0]

def verify(cfg):
    word=cfg['word']
    matrices=cfg['matrices']
    n=len(word)
    assert all(n%k or word!=word[:k]*(n//k) for k in range(1,n))
    assert '01010011' in word+word or '01010011' in word[::-1]+word[::-1]
    words=[word,word[::-1]]
    points=[]
    scales=[]
    for k,w in enumerate(words):
        prod=[[1,0],[0,1]]
        for bit in w:
            prod=mm(prod,matrices[int(bit)])
        trace=prod[0][0]+prod[1][1]
        delta=trace**2-4*det(prod)
        assert delta>0 and trace!=0 and prod[0][1]!=0
        d=isqrt(delta*S*S)
        signed=(d,d+1) if trace>0 else (-d-1,-d)
        mu=mul(plus(integer(trace),signed),ratio(1,2))
        magnitude=mu if trace>0 else negative(mu)
        assert magnitude[0]>0
        lo=floor_root(magnitude[0]*S**(n-1),n)
        hi=floor_root(magnitude[1]*S**(n-1),n)+1
        radius=(lo,hi)
        scales.append(radius)
        x=integer(1) if k==0 else ratio(cfg['seed1_x_numerator'],cfg['seed1_x_denominator'])
        y=mul(x,div(minus(mu,integer(prod[0][0])),integer(prod[0][1])))
        points.append((x,y))
    # Reversal has the same characteristic polynomial and its largest
    # modulus eigenvalue. The two independently computed intervals agree.
    assert scales[0]==scales[1]
    normalized=[[[div(integer(x),scales[0]) for x in row] for row in m] for m in matrices]
    assert all(abs(det(m))*S*S<scales[0][0]**2 for m in matrices)
    tags=[tuple(tag) for tag in cfg['tags']]
    assert len(set(tags))==len(tags)
    assert all((j,i,'') in tags for j in range(2) for i in range(n))
    values=[]
    for j,i,suffix in tags:
        assert 0<=j<2 and 0<=i<n
        v=points[j]
        for bit in words[j][::-1][:i]+suffix:
            v=mv(normalized[int(bit)],v)
        values.append(v)
    vertices=values+[tuple(negative(t) for t in v) for v in values]
    ordering=cfg['ccw']
    assert sorted(ordering)==list(range(len(vertices)))
    edges=list(zip(ordering,ordering[1:]+ordering[:1]))
    margin=min(orientation(vertices[a],vertices[b],vertices[i])
               for a,b in edges for i in ordering if i not in (a,b))
    assert margin>0,('polygon',margin)
    tagset=set(tags)
    internal=0
    forward=0
    min_image=None
    for i,(j,k,suffix) in enumerate(tags):
        for bit in '01':
            if not suffix and bit==words[j][::-1][k]:
                assert (j,(k+1)%n,'') in tagset
                forward+=1
                continue
            if (j,k,suffix+bit) in tagset:
                forward+=1
                continue
            v=mv(normalized[int(bit)],values[i])
            sign=min(orientation(vertices[a],vertices[b],v) for a,b in edges)
            assert sign>0,('image',tags[i],bit,sign)
            min_image=sign if min_image is None else min(min_image,sign)
            internal+=1
    print(json.dumps(dict(word=word,vertices=len(vertices),positive_side_interior=internal,
                          positive_side_boundary_destinations=forward,polygon_orientation_lower=str(margin),
                          image_orientation_lower=str(min_image),denominator=str(S),
                          normalized_determinants_strict=True)),flush=True)

if __name__=='__main__':
    verify(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')))

```
