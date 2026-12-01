# Rank-one minimizers persist past q=1 on every ellipsoid

[Research question card](../../../problems/graphs-and-geometry/rank-one-minimizers-persist-past-q-1-on-every-ellipsoid-c22ec2ab-238.md)

## Original problem

Let E\subset\mathbb{R}^d be an ellipsoid, let \mathcal Q be the class of seminorms H:\mathbb{R}^d\to\mathbb{R} such that H^2 is a quadratic form, and normalize H by \|H\|:=\sup_{\xi\ne0}H(\xi)/|\xi|=1. Define \lambda_H(E):=\inf_{u\in H_0^1(E)\setminus\{0\}}\int_E H^2(\nabla u)\,dx/\int_Eu^2\,dx, T_H(E):=\sup_{u\in H_0^1(E)\setminus\{0\}}(\int_Eu\,dx)^2/\int_EH^2(\nabla u)\,dx, F_{q,E}(H):=\lambda_H(E)T_H(E)^q, and \tilde m_q(E):=\inf\{F_{q,E}(H):H\in\mathcal Q,\ \|H\|=1\}. Let \mathcal H_1 be the rank-one seminorms H(\xi)=|\langle\xi,\eta\rangle| with \eta\ne0. Since for every q\le1 the minimizers of \tilde m_q(E) lie in \mathbb{S}(\mathcal H_1), is it true that for every q>1 no minimizer of \tilde m_q(E) belongs to \mathbb{S}(\mathcal H_1)?

[Section 4, after Corollary 4.7](https://arxiv.org/abs/2603.09851v1)

## Result

The middle estimate uses S≤dM and S−M≤S−b_1. Thus (A) again gives a strict inequality for higher rank. Equality is attained exactly by rank-one seminorms along a shortest semi-axis (arbitrary unit direction inside the shortest-axis eigenspace). This returns the actual quotient λ_H T_H^q, the entire normalized quadratic class, and the prescribed open exponents q>1.

## Proof and verification

Original problem: Giuseppe Buttazzo and Raul Fernandes Horta, On the relations between fundamental frequency and torsional rigidity in the case of anisotropic energies, arXiv:2603.09851v1, §4, paragraph between Corollary 4.7 and Proposition 4.8, https://arxiv.org/html/2603.09851v1#S4. The given expectation is that if q>1 then the minimizers of the infimum \tilde m_q(E) over normalized quadratic seminorms no longer have rank one. This expectation is false even for the ball, and indeed uniformly over all ellipsoids in each positive dimension.

**Scope.** 任意 d≥2 与任意非退化椭球 E，在 1<q≤1+1/(π²d) 内，最小值恰由沿最短半轴的秩一半范数取到，其他更高秩半范数严格较差。给出原预期的严格反例；不确定真正失优阈值。

## 1. Exact torsion and the rank-one optimum

After translation write E=L B_d with L nonsingular and B_d the unit ball. For H(ξ)²=ξ^T Aξ, A positive semidefinite with operator norm 1, put B=L^{-1} A L^{-T}, and write its ordered nonnegative eigenvalues b_1≥b_2≥...≥b_d and S=tr(B)>0. Set λ_0=π²/4, C_E=|E|/(d+2), and M=||L^{-1}||². Since A≤I, we have B≤L^{-1}L^{-T}, hence b_1≤M and S≤dM.

Change variables linearly and rotate on the ball. The Rayleigh quotient cancels the Jacobian, so λ_H(E)=λ_B(B_d). The torsion is T_H(E)=C_E/S. For all B≥0, including singular B, the polynomial w(y)=(1−|y|²)/(2S) belongs to H_0^1(B_d) and satisfies the weak identity

    ∫ (B∇w)·∇u = ∫ u.

Cauchy–Schwarz in the positive semidefinite energy gives that the torsional variational quotient is no larger than ∫w, and w attains equality. Integration yields |B_d|/[(d+2)S]; transforming the torsion quotient multiplies by |det L|, giving the stated formula. This also proves compatibility with the exact degenerate definition without limiting coercivity.

If rank(B)=1, then λ_B=b_1 λ_0. The lower bound comes from each e₁-directed fiber interval, whose length is at most 2. For the upper bound use a separated test function supported in a cylinder |y'|<ε and |y₁|<√(1−ε²); only derivatives in y₁ enter, and its quotient tends to b_1λ_0 as ε↓0. Hence the rank-one value is λ_0 C_E^q b_1^{1−q}. For q>1 this is minimized by b_1=M, available for A=ηη^T along a shortest semi-axis of E. Write the resulting value as F_* = λ_0 C_E^q M^{1−q}.

## 2. A uniform spectral surplus beyond the sum of fiber bounds

Let u∈C_c^∞(B_d) and extend it by zero. In the eigenbasis of B, the longest coefficient b_1 pays for the refined first fiber bound

    ∫ |∂_1 u|² ≥ λ_0 ∫ |u|²/(1−|y'|²)
                 ≥ λ_0 ∫ (1+|y'|²)|u|²,

where y'=(y₂,...,y_d). This is the exact Dirichlet-eigenvalue bound on every first-direction fiber interval of length 2√(1−|y'|²). Each other axis i has the base bound ∫|∂_i u|²≥λ_0∫|u|². Allocate a fraction η=1/(4λ_0) of each of those other derivative energies to its own quadratic confinement from the first fiber. The oscillator inequality, from expanding the square of √a ∂_i u+√c y_i u over R^d, is

    a∫|∂_i u|²+c∫ y_i²|u|²≥√(ac)∫|u|²     (a,c≥0).

Indeed the cross term is −√(ac)∫|u|² by integration by parts, also valid with complex u by taking real parts. Apply it with a=η b_i and c=λ_0 b_1. The leftover (1−η)b_i derivative still pays its base bound. Combining and summing all dimensions gives

    λ_B ≥ λ_0 S + ∑_{i=2}^d [(1/2)√(b_1 b_i)−b_i/4]
         ≥ λ_0 S + (S−b_1)/4.                                         (A)

The first inequality passes from smooth compactly supported tests to the original Rayleigh class H_0^1 by density. It covers arbitrary degeneracy; zero b_i simply contribute zero to the surplus. For any higher rank the linear surplus is strict relative to λ_0 S.

## 3. Return to the exact quotient

Let δ=q−1, 0<δ≤1/(π²d)=1/(4λ_0 d). Showing F_{q,E}(H)≥F_* is equivalent to

    λ_B ≥ λ_0 S (S/M)^δ.

If S≤M this follows from (A), strictly for higher rank. If S>M, since 0<δ<1 strict concavity of t^δ on t>0 gives

    λ_0 S[(S/M)^δ−1]
       < λ_0 δ S(S/M−1)
       ≤ λ_0 δ d (S−b_1)
       ≤ (S−b_1)/4.

The middle estimate uses S≤dM and S−M≤S−b_1. Thus (A) again gives a strict inequality for higher rank. Equality is attained exactly by rank-one seminorms along a shortest semi-axis (arbitrary unit direction inside the shortest-axis eigenspace). This returns the actual quotient λ_H T_H^q, the entire normalized quadratic class, and the prescribed open exponents q>1.

## Prior scope

The source Theorem 4.6 gives rank-one minimizers in the q≤1 regime. The paragraph after Corollary 4.7 asks about the threshold, and Proposition 4.8 constructs a competitor against rank one only for q larger than a geometry-dependent number q_E. The exact torsion formula and directional normalization are already consistent with source Corollary 2.6 and the computation in Prop.4.8. The new portion is the geometric transverse surplus (A) and its return to the q>1 contract. Thin-domain harmonic-oscillator asymptotics are mathematically related but an asymptotic along one degenerating ray would not control the full normalized class or yield the lower bound here. Source version/author links, title and identifier with directional-eigenvalue and rank-one aliases were checked across arXiv/journal and author pages, GitHub/Lean, MathDB and clawrXiv. No full prior counterexample under this original scope was located. Same-version independent audit pending.
