# The pole residues of Av(4231,4123,4312) exclude every first-order algebraic differential equation

**Partial progress**

## Original problem

Is the length generating function of Av(4231,4123,4312) differentially transcendental?

Count all classical avoiders of the three listed patterns by length, including the empty permutation, formal series F over characteristic zero. Target is no nonzero polynomial differential equation over Q(x).

[Conjecture 5.8 §5; Albert–Homberger–Pantone–Shar–Vatter 2018 Conj.5.3.](https://arxiv.org/html/2602.16355v4#S5.Thmtheorem8)

## Result

Suppose $P(t,F,F')=0$ for a nonzero polynomial $P=\sum p_{ab}(t)X^aY^b$ after clearing denominators. The analytic germ identity extends meromorphically throughout the open unit disc by the identity theorem applied to the exact quotient. At each $t_j$ in (5) its highest possible Laurent pole order is $W=\max_{p_{ab}\ne0}(a+2b)$. The coefficient at order $-W$ gives

$$
Q(t_j,c_j)=0,\qquad
 Q(t,c)=\sum_{a+2b=W}(-1)^b p_{ab}(t)c^{a+b}.
$$

The exponents $a+b=W-b$ are distinct in this sum, so $Q$ is nonzero. If $Q=\sum_b q_b(t)c^b$, let $v_b$ be the finite vanishing order of each nonzero $q_b$ at 1. On the sequence (5) choose an exponent $b_0$ minimizing $v_b+2b$, breaking ties by smallest $b$. The term with exponent $b_0$ asymptotically dominates every other term. This follows from the factor $d^{v_b+2b}(\log(1/d))^{-b}$ and its nonzero limiting coefficient. Hence $Q(t_j,c_j)$ cannot vanish for every large $j$. A polynomial relation in $z,D,D'$ would give one of the excluded form by the rational substitution $z=z(t)$ and the invertible affine substitution on $F,F'$ supplied by $D(z(t))=1-z(t)F(t)$ and its derivative. Nonzero coefficients remain nonzero since $z(t)$ is nonconstant, and the linear coefficients of $F,F'$ in the successive substitutions are nonzero rational functions of $t$.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
