# The specified Hopkins–Williams cyclic sieving product in type A

[Research question card](../../../problems/paths-and-posets/the-specified-hopkins-williams-cyclic-sieving-product-in-type-a-f54b4687-ea7.md)

## Original problem

For the positive root poset of type A_n, ordinary jeu-de-taquin promotion on linear extensions (ordinary staircase SYT) exhibits cyclic sieving for (1−q²)(1−q⁴)…(1−q^{n(n+1)}) lim_{m→∞}Cat(W,m;q), and that product lies in N[q].

All n≥1. Ordinary staircase, with abstract cyclic action of order n(n+1). Other coincidental types are closed in the source and are excluded from the residual research obligation.

[Hopkins Order polynomial product formulas and poset dynamics arXiv:2006.01568v6 Conj.4.9 p.13, ascribed to Nathan Williams for type A; original q-multi-Catalan definition §3.3.](https://arxiv.org/pdf/2006.01568v6#page=13)

## Result

The type $A_n$ degrees are $2,\ldots,n+1$ and the Coxeter number is $n+1$. The multi-Catalan product of Hopkins §3.3 gives

$$
f_n(q)=\frac{\prod_{j=1}^{N}(1-q^{2j})}
{\prod_{1\le i\le j\le n}(1-q^{i+j})}.
\tag{1}
$$

Indeed, in its formal limit the multiplicity of $1-q^t$ in the denominator after cancellation is $A(t)-A(t-n-1)$, where $A(t)$ counts the integers in $[2,n+1]$ at most $t$ of the same parity as $t$. This gives $\lfloor t/2\rfloor$ for $2\le t\le n+1$, and $n+1-\lceil t/2\rceil$ for $n+2\le t\le 2n$, and zero outside these ranges. These are precisely the multiplicities of $i+j=t$ with $1\le i\le j\le n$. For $t\ge2n+3$, both terms are complete parity counts. If $n+1$ is even the parities coincide, and if $n+1$ is odd the two parity counts are equal.

## Proof and verification

Original contract: [Hopkins, Order polynomial product formulas and poset dynamics, Conjecture 4.9, v6 p.13](https://arxiv.org/pdf/2006.01568v6#page=13). The source reduces the conjecture to \(A_n\), the case attributed there to Nathan Williams. Let \(\delta_n=(n,n-1,\ldots,1)\) be the ordinary staircase and \(N=n(n+1)/2\). The abstract cyclic group of order \(2N\) acts on \(\operatorname{SYT}(\delta_n)\) by ordinary promotion. We prove that the **specified** polynomial
\[
f_n(q)=
\left(\prod_{j=1}^{N}(1-q^{2j})\right)
\lim_{m\to\infty}\operatorname{Cat}(A_n,m;q)
\]
is in \(\mathbb N[q]\) and that its root evaluations give the exact promotion fixed points, for all \(n\ge1\). The domain is standard tableaux of the ordinary staircase, not bounded plane partitions or standard tableaux of the shifted staircase. Reversing the convention for promotion leaves fixed sets of its powers unchanged.

## 1. The product and its coefficients

The type \(A_n\) degrees are \(2,\ldots,n+1\) and the Coxeter number is \(n+1\). The multi-Catalan product of Hopkins §3.3 gives
\[
f_n(q)=\frac{\prod_{j=1}^{N}(1-q^{2j})}
{\prod_{1\le i\le j\le n}(1-q^{i+j})}.
\tag{1}
\]
Indeed, in its formal limit the multiplicity of \(1-q^t\) in the denominator after cancellation is \(A(t)-A(t-n-1)\), where \(A(t)\) counts the integers in \([2,n+1]\) at most \(t\) of the same parity as \(t\). This gives \(\lfloor t/2\rfloor\) for \(2\le t\le n+1\), and \(n+1-\lceil t/2\rceil\) for \(n+2\le t\le 2n\), and zero outside these ranges. These are precisely the multiplicities of \(i+j=t\) with \(1\le i\le j\le n\). For \(t\ge2n+3\), both terms are complete parity counts. If \(n+1\) is even the parities coincide, and if \(n+1\) is odd the two parity counts are equal.

Let
\[
g_n(q)=\frac{\prod_{j=1}^{N}(1-q^j)}
{\prod_{1\le i\le j\le n}(1-q^{i+j-1})}.
\]
This is the shifted-staircase linear-extension major-index polynomial and has nonnegative integer coefficients by [Hopkins Theorem 4.8](https://arxiv.org/pdf/2006.01568v6#page=13), applied to the shifted staircase \(DS(n,0)\) with ranks \(i+j-2\). Telescoping in \(j\) shows
\[
\frac{f_n(q)}{g_n(q)}
=\left(\prod_{j=1}^{N}(1+q^j)\right)
 \prod_{i=1}^n\frac{1-q^{2i-1}}{1-q^{n+i}}
=\prod_{j=n+1}^{N}(1+q^j).
\tag{2}
\]
For the last equality, the first \(n\) factors \(1+q^i\) and the factors \(1-q^{2i-1}\) combine to \(\prod_{i=1}^n(1-q^{n+i})\), by splitting \(\prod_{j=1}^{2n}(1-q^j)\) into even and odd factors. This proves the required coefficient statement.

## 2. Roots of even order

Write \(\zeta\) for a primitive \(2N\)-th root. When \(q=\zeta^a\) has order \(r\mid 2N\), promotion to the \(a\)-th power has the same fixed points as promotion to the \(2N/r\)-th power. Indeed the two powers generate the same subgroup of the acting cyclic group. At \(n=1\) the table set is a singleton and (1) is 1, for both roots. For \(n\ge2\) and \(r\) even, \(2N/r\) divides \(N\). By the ordinary staircase promotion theorem [Hopkins Theorem 4.4](https://arxiv.org/pdf/2006.01568v6#page=12), promotion to the \(N\)-th power acts by transpose. Its fixed set is empty: the distinct entries in cells \((1,2)\) and \((2,1)\) cannot be equal.

Put \(r=2s\), so \(s\mid N\). If \(N/s\) is odd, then \(q^N=-1\) and the last factor of (2) gives zero. If \(N/s\) is even, \(q^{N-s}=-1\) and \(N-s\ge N/2\). For \(n\ge4\), \(N/2>n\), so this is also a factor of (2). For \(n=2\), \(N=3\) is odd. For \(n=3\), \(N=6\), and the only even-quotient case where \(N-s\le3\) is \(s=3\). Then \(q\) is primitive sixth, \(g_3(q)=0\) by its displayed product since the numerator has exponent 6 and the largest denominator exponent is 5. This proves all even-order evaluations.

## 3. Odd root specialization

Now let \(r\) be odd with \(r\mid 2N\), so \(r\mid N\). Write \(n=A r+b\) with \(0\le b<r\), and \(M=N/r\). For \(0\le s<r\), let \(p_s\) count the numbers in \([n]\) in residue \(s\). Thus \(p_0=A\), with \(p_s=A+1\) for \(1\le s\le b\) and \(p_s=A\) for the other nonzero residues.

Let \(D_t\) count the pairs \(1\le i\le j\le n\) with \(i+j\equiv t\pmod r\). Twice this is the number of all ordered pairs of that residue plus the number of diagonal pairs. Since 2 is invertible modulo \(r\), we obtain
\[
2D_t=\sum_{s\bmod r}p_s p_{t-s}+p_{t/2}.
\]
In particular,
\[
2(M-D_0)
=\frac{b(b+1)}r-\max(0,2b-r+1).
\tag{3}
\]
Here the convolution at 0 is \(rA^2+2Ab+\max(0,2b-r+1)\), and \(p_{0}=A\). The right side of (3) is nonnegative, equaling \(b(b+1)/r\) on the first range and \((r-b)(r-b-1)/r\) on the second. It vanishes exactly when \(b=0\) or \(b=r-1\). The numerator of (1) has \(M\) factors vanishing at a primitive \(r\)-th root. Thus all cases \(0<b<r-1\) give zero.

For \(b=0\) all \(p_s=A\), giving \(D_t=M\) for every residue. For \(b=r-1\), put \(P=A+1\); then \(p_s=P-\mathbf 1_{s=0}\). The convolution is \(r P^2-2P+\mathbf 1_{t=0}\) and the diagonal term is \(P-\mathbf 1_{t=0}\). Again \(D_t=M\) for every residue. Hence at any primitive \(r\)-th root all nondivisible factors cancel in the limit, because \(\{2,4,\ldots,2N\}\) contains \(M\) exponents in each residue too.

For the vanishing factors, \((1-q^{rj})/(1-q^r)\) tends to \(j\). With \(P=A\) if \(b=0\) and \(P=A+1\) if \(b=r-1\), the value of (1) at the root is
\[
\frac{2^M M!}
{\left(\prod_{1\le u\le v\le A}(u+v)\right)
 \left(\prod_{0\le u,v<P}(u+v+1)\right)^{(r-1)/2}}.
\tag{4}
\]
To see the denominator, divide each \(i+j\) divisible by \(r\) by \(r\). The pairs with both residues zero give \(u+v\), with \(1\le u\le v\le A\). Each pair of opposite nonzero residues contributes the full range \(u+v+1\) with \(0\le u,v<P\), choosing the element of one residue and the element of its opposite irrespective of which is smaller. These are all the pairs. Formula (4) includes \(r=1\).

## 4. Counting the diagonally symmetric ribbon tableaux

[Purbhoo, A marvellous embedding of the Lagrangian Grassmannian, Theorem 5.1(ii)](https://arxiv.org/pdf/1403.0984#page=23) counts the fixed points of promotion to \(2M\) on the ordinary staircase by the diagonally symmetric standard \(r\)-ribbon tableaux of the \(n\times(n+1)\) rectangle. In his introductory diagonal convention, the reflection sends \((i,j)\) with \(i\ge j\) to \((j,i+1)\). Ribbon labels are ordered \(1'<1<2'<2<\dots<M'<M\). A prefix ending after a pair of ribbons of labels \(k',k\) must be invariant under this reflection, with no requirement that the two individual ribbons themselves be mirror images. Conversely, a chain of two ordinary additions of \(r\)-ribbons per pair whose even prefixes are invariant under this reflection is one of the counted tableaux. The shape of each even prefix ensures that every newly added pair occupies an invariant difference, so matching pairs do have the same value when primes are ignored. The full ordinary chain recovers the individual ribbon labels.

We use the usual integer beta-set of a partition \(\lambda\),
\[
\mathcal B_\lambda=\{\lambda_i-i:i\ge1\}.
\]
The empty shape gives all negative integers, and addition of a single ordinary \(r\)-ribbon exchanges an occupied \(x\) for an unoccupied \(x+r\). One way to see the latter fact is to read the boundary steps of \(\lambda\): interchange a horizontal and a vertical step \(r\) places apart, which adds the \(r\) consecutive diagonal cells of the ribbon. This is the ordinary abacus operation underlying [Fomin–Stanton, Rim Hook Lattices, §2](https://www-users.cse.umn.edu/~stant001/PAPERS/hook2.pdf). A diagonally symmetric shape of the stated kind has one cell to the right of its diagonal for each cell weakly below it, with diagonal index \(c-i\) reflected to \(1-(c-i)\). In Frobenius notation its arms \(s\) and corresponding legs are \(s-1\). Equivalently,
\[
\mathcal B_\lambda
=S\ \cup\ \bigl(\mathbb Z_{<0}\setminus(-S)\bigr),
\qquad S\subset\mathbb Z_{>0}\text{ finite}.
\tag{5}
\]
Indeed the positive beta positions are the arms, and the holes among the negative positions are minus one minus the legs. This condition exactly describes the symmetrized diagrams, with \(S\), in decreasing order, the row lengths of the strict upper shifted half. In particular 0 is always unoccupied at an even prefix. For the terminal rectangle, \(S=[n]\).

Every \(r\)-ribbon addition balances occupancy within each residue progression, relative to the empty shape. At the terminal rectangle, the newly occupied positive positions in residue \(s\) number \(p_s\), and vacated negative positions in that progression number \(p_{-s}\). Thus \(p_s=p_{-s}\) is necessary. Given the residue counts in §3, for \(r>1\) this means \(b=0\) or \(b=r-1\), since a proper nonempty set of extra residues \(1,\ldots,b\) contains \(1\) but not \(r-1\). For \(r=1\) this holds automatically. In particular there are no counted tableaux in the zero cases of (3).

Here is the exact two-ribbon update for odd \(r\). From one even prefix to the next, if the two bead moves have four distinct endpoints, then the pair of removed endpoints and the pair of added endpoints must be negatives of one another by (5). The moves are \(x\to x+r\) and \(-x-r\to -x\): the possibility \(x+r=-x\) is ruled out by oddness. The endpoints are disjoint, so either order is legal, and these are exactly the two intermediate shapes. If the moves share an endpoint, the change must instead be a bead moving from \(x\) to \(x+2r\) in two consecutive jumps, since each addition moves strictly to the right. Condition (5) forces \(x=-r\). The intermediate bead goes through 0, initially vacant, so there is exactly one order, \(-r\to0\to r\). This argument uses symmetry of the pair only, including when the two ribbons overlap in their diagonal ranges.

For a nonzero residue pair \(s,-s\), choose \(1\le s\le(r-1)/2\). Normalize the positions of the \(s\)-progression by \(y=(x-s)/r\). Starting with all negative \(y\) occupied, its beta-set of charge zero specifies an ordinary partition, as equality of the charge is preserved by unit jumps. The opposite progression is determined by (5). Each independent mirrored pair now adds exactly one box to the ordinary partition in the chosen progression, with the two orders described above. At the terminal rectangle its normalized beta-set is
\[
\{0,\ldots,P-1\}\ \cup\ \{y:y\le-P-1\},
\]
which specifies the \(P\times P\) square.

For residue 0 normalize by \(y=x/r\). The positive occupied positions form a strict partition according to (5). A move pair with all endpoints distinct increases one of its existing positive parts by one without repetition, exactly one off-diagonal shifted box, and admits the two intermediate orders. The shared-endpoint case increases the shape by appending part 1, a first-diagonal box, with just one order. The terminal strict shape is \(\delta_A\) in the shifted convention. Its size is \(N_A=A(A+1)/2\), and along any saturated chain it has \(A\) first-diagonal additions and \(N_A-A\) off-diagonal additions.

These operations on the residue pairs and residue 0 are independent, so their chains can be interleaved in every order. Conversely each such interleaving, with an allowed local order at each step, reconstructs the original ribbon tableau, since beta-sets specify the ordinary shapes and the intermediate moves specify the smaller and larger labels of each pair. The shapes always stay within the final rectangle, as all the ordinary moves add ribbons. The sizes obey \(M=N_A+((r-1)/2)P^2\), directly in both cases \(b=0,r-1\).

Let \(U_A\) be the number of unmarked standard shifted staircase tableaux of size \(N_A\), and \(V_P\) the number of ordinary standard square tableaux of size \(P^2\). Choosing the interleaving and the allowed orders gives the following total count:
\[
\frac{M!}{N_A!((P^2)!)^{(r-1)/2}}\,
2^{N_A-A} U_A
\left(2^{P^2}V_P\right)^{(r-1)/2}.
\tag{6}
\]
The two hook products are \(U_A=N_A!/\prod_{1\le u\le v\le A}(u+v-1)\) (also \(g_A(1)\)) and \(V_P=(P^2)!/\prod_{0\le u,v<P}(u+v+1)\). The simple telescoping identity
\[
\prod_{1\le u\le v\le A}\frac{u+v}{u+v-1}
=\prod_{u=1}^{A}\frac{A+u}{2u-1}=2^A
\]
turns (6) into (4). This proves agreement at every odd-order root, and §§1–2 prove the remaining polynomial and root requirements.

## 5. Source and method scope

The diagonal ribbon fixed-count theorem is inherited from Purbhoo. Fomin–Stanton already give the related decomposition of the unmarked shifted rim-hook lattice. The precise interleaving above keeps the extra choice of order inside each pair of ordinary ribbons, which is required for the unshifted staircase count. The result here is the comparison of that count at every root with the specified Hopkins–Williams polynomial, together with the coefficient-positive factorization (2). The arbitrary-polynomial formulation of the older staircase CSP question and the recent bounded rowmotion results concern different conclusions. Exact-title and author searches with arXiv, GitHub and Lean did not reveal an earlier all-root identification for this specified polynomial in the inspected sources.

The companion CORESEARCH_27197_CHECK.py verifies the full literal promotion orbit data on 293,651 ordinary staircase tableaux through rank 5, and independently counts paired ribbons through rank 7 by traversing ordinary partitions and checking the actual diagonal reflection at even prefixes. It also checks 1,482 exact root panels through rank 80 by residue counters and compares every polynomial coefficient in (2) through rank 12. These computations check the normalization and the two possible ribbon orders without replacing the full-rank argument.
