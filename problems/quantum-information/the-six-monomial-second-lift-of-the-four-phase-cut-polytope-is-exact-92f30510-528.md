# The six-monomial second lift of the four-phase cut polytope is exact

**Independently checked answer**

## Original problem

Let CUT^4_∞ = conv{vv* : v ∈ C^4, |v_i| = 1 for i = 1,2,3,4}. The first semidefinite relaxation, the set of 4×4 Hermitian positive-semidefinite matrices with unit diagonal, strictly contains CUT^4_∞; the following second lifting excludes its rank-two extreme points. Order B_1 = {(0,0,0), (1,0,0), (0,1,0), (0,0,1), (-1,1,0), (-1,0,1)}. Let L(B_1) consist of all 4×4 leading principal submatrices X of matrices M indexed by B_1 for which M_{αβ} = y_{α−β}, where y is defined on B_1−B_1, y_0 = 1, y_{−γ} = conjugate(y_γ), and M is positive semidefinite. Is every X ∈ L(B_1) in CUT^4_∞, so that L(B_1) = CUT^4_∞?

[Section 6, Conjecture 1](https://arxiv.org/abs/2402.04731v3)

## Result

For use in finding (5), for every unitary extension $W$ of $U_0$ on $E$, $c=\langle a_2,W a_2\rangle=\langle a_3,W a_3\rangle$. The squared spectral weights of $a_2,a_3$ agree at every eigenvalue by the argument in Section 2. We will also use that $c$ belongs to the convex hull of
$$
 \{\langle b_1,W b_1\rangle : W\ \text{a unitary extension of }U_0\text{ on }E\}.
 \tag{6}
$$
Indeed for every $a\in A$, (1) implies $\langle a_1,a\rangle=\langle b_1,U_0a\rangle$. Hence $P_A W^*b_1=P_A a_1$. With $W$ varying, the remaining part of $W^*b_1$ has norm $\sqrt{1-\|P_A a_1\|^2}$ and traces its circle on $A^\perp\cap E$, a complex line. Thus $\langle W^*b_1,b_1\rangle$ traces a circle or singleton with center $\langle P_A a_1,b_1\rangle$ and radius
$\sqrt{1-\|P_A a_1\|^2}\|P_{A^\perp}b_1\|$. The desired $c=\langle a_1,b_1\rangle$ is in the closed disk by Cauchy–Schwarz, using the original ambient $A^\perp$ for $a_1$. This proves (6).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
