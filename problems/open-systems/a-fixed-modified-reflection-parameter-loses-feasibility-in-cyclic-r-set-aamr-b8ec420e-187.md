# A fixed modified-reflection parameter loses feasibility in cyclic $r$-set AAMR

**Independently checked answer**

## Original problem

Let H be a real Hilbert space, let m >= 3, let C_0,...,C_{m-1} be nonempty closed convex subsets of H with int(intersection_{i=0}^{m-1} C_i) nonempty, fix r in {2,...,m-1}, and fix alpha,beta in (0,1). For d >= 1, set (D_{d,0},...,D_{d,r-1})=(C_{((r-1)d-(r-1)) mod m},...,C_{((r-1)d) mod m}), define the r-sets AAMR operator A_d=(1-alpha)Id+alpha(2 beta P_{D_{d,r-1}}-Id)...(2 beta P_{D_{d,0}}-Id), and set Q_A=A_m...A_1. Can the Section 3 convergence analysis for the cyclic r-sets-DR operator be extended to this r-sets-AAMR construction, in particular by proving an analogue of the paper's weak-convergence result for the iteration x^{k+1}=Q_A x^k that solves the convex feasibility problem intersection_{i=0}^{m-1} C_i?

[Section 3, Remark 3.13](https://arxiv.org/abs/1801.00480v2)

## Result

Let $r$ be odd and $U=F_{D_r}^\beta\cdots F_{D_1}^\beta$, with nonempty closed convex $D_j$ in a real Hilbert space. Compare two starting points, and let $d_j$ be the difference of their iterates after $j$ raw reflections. Let $p_j$ be the difference of projections at the $j$-th raw step. Firm nonexpansiveness of $P_{D_j}$ gives

$$
d_j=-d_{j-1}+2\beta p_j,\qquad
 \|d_j\|^2\le\|d_{j-1}\|^2-4\beta(1-\beta)\|p_j\|^2.
$$

Set $D=\sum_j\|p_j\|^2$. Odd parity yields

$$
d_r=-d_0+e,\qquad \|e\|^2\le4\beta^2rD,\qquad
 \|d_0\|^2\le\tfrac12\|d_0-d_r\|^2+2\beta^2rD .
$$

For $A=(1-\alpha)I+\alpha U$, the squared-norm identity for an average gives

$$
\|A(x)-A(y)\|^2
 \le \|d_0\|^2-\alpha(1-\alpha)\|d_0-d_r\|^2
                   -4\alpha\beta(1-\beta)D
 \le (1-c)\|d_0\|^2,
$$

where $c=\min\{2\alpha(1-\alpha),\,2\alpha(1-\beta)/(\beta r)\}>0$. This proves that every odd block and hence its fixed cyclic product are contractions. No assumption on the intersection was used for this conclusion. The failure above is a failure of the limit to solve the original feasibility problem, even with strong linear convergence to that limit.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
