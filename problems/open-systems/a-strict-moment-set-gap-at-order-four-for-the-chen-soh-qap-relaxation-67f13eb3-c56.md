# A strict moment-set gap at order four for the Chen–Soh QAP relaxation

**Partial progress**

## Original problem

For each integer n >= 1 and every pair of real symmetric matrices A,B in R^{n x n}, let q(A,B) be the minimum of tr(XAX^T B) over permutation matrices X. Let s(A,B) be the optimum of the SDP that minimizes <A otimes B, Xtilde> over X in DS(n) and Xtilde in R^{n^2 x n^2}, where DS(n)={X >= 0: X1=1 and X^T1=1}, ((Xtilde,vec(X));(vec(X)^T,1)) is positive semidefinite, Xtilde >= 0 entrywise, sum_{i,j in [n]} Xtilde_{(i,k),(j,l)}=sum_{i,j in [n]} Xtilde_{(k,i),(l,j)}=1 for every k,l in [n], and Xtilde_{(i,k),(j,k)}=Xtilde_{(k,i),(k,j)}=0 for every i != j and k in [n]. Determine the largest n for which s(A,B)=q(A,B) for every such A and B. The baseline is that this holds for n=3, while a pair with A and -B adjacency matrices gives s(A,B)<q(A,B) at n=6.

[Section 7.2](https://arxiv.org/abs/2409.08802)

## Result

If a nonnegative permutation law produced the same $H$, multiply its coefficients by 12000 and subtract $w$, obtaining differences $d_\pi$. Any entry recording two compatible assignments fixes two positions of a permutation and has exactly two completions. Therefore $d_\pi+d_{\pi t}=0$ whenever $t$ is a transposition of the two unfixed positions. Since the transpositions generate the permutation group, the entire difference is $\alpha\,\operatorname{sgn}(\pi)$ for some $\alpha$. The two negative weights occur at $(0,1,2,3)$ and $(1,2,3,0)$, of opposite parity. No such difference can make both these weights nonnegative. It follows that $H$ lies outside the permutation hull.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
