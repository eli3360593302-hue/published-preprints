# Global square normal form for C² Polyak–Łojasiewicz functions

[Research question card](../../../problems/graphs-and-geometry/global-square-normal-form-for-c-polyak-ojasiewicz-functions-e9f05834-f96.md)

## Original problem

Let p be an integer with p >= 2. Let M be a non-empty, connected, complete, finite-dimensional smooth Riemannian manifold without boundary, and let f:M -> R be a C^p function satisfying f(x)-f^* <= ||grad f(x)||^2/(2 mu) for every x in M, for some mu>0 and f^*:=inf_{y in M} f(y). Writing S={x in M:grad f(x)=0}, for which finite p (in particular, does p=2 or p=3 suffice) do the structural conclusions proved in the smooth case persist: S is a connected properly embedded manifold and, if M is contractible and k=dim M-dim S, there is a global diffeomorphism psi=(pi,varphi):M -> S x R^k such that f(x)=f^*+||varphi(x)||^2 for every x in M? This cannot hold at mere C^1 regularity in general, since S may fail to be a manifold.

[Section 8, Perspectives](https://arxiv.org/abs/2604.07972v1)

## Result

Define Θ:S×R^k→M by Θ(s,0)=s. For z≠0, choose any σ∈(0,min{|z|,r(s)}), start at Γ(s,σ z/|z|), and run X for time |z|²−σ². The result does not depend on σ because the initial radial portions from any such two cross-sections agree. For |z|<r(s) it equals the collar Γ(s,z). On a neighborhood of each point with z≠0 one can use a fixed positive σ, so Θ is C¹ there by the C¹ flow theorem, as well as at zero by the collar identity. Its inverse sends x∈S to (x,0), and sends x∈M\S to the base and direction of the small-energy radial portion of its unique backward orbit, with normal length √F(x). This proves bijectivity. To see that the inverse is C¹ away from S, follow the flow to a fixed sufficiently small positive energy σ²; for all sufficiently close starting points the endpoint is still inside the radial collar. Then take its Γ^{-1} base and direction and multiply the direction by √F of the starting point, all C¹ operations away from F=0. On the inner collar the inverse is Γ^{-1}. Thus Θ is a global C¹ diffeomorphism and F(Θ(s,z))=|z|². Taking ψ=Θ^{-1} proves the required C² threshold.

## Proof and verification

Original problem: Nicolas Boumal, Christopher Criscitiello, Quentin Rebjock, Smooth, globally Polyak–Łojasiewicz functions are nonlinear least-squares, arXiv:2604.07972v1, §8 second open item, "Finite regularity", https://arxiv.org/html/2604.07972v1#S8, referring to Theorem 1.2 and footnote 3. Their question asks whether p≥2 or p≥3 suffices for the global structural conclusions. Finite regularity refers to a differentiable product normal form at the available regularity; a smooth normal form for an arbitrary finite-regularity function would already force the function itself to be smooth.

**Scope.** 原全域 PŁ 条件下 C² 即足以保证极小集为连通、properly embedded C¹ 子流形，并在可缩情形给出全局 C¹ 微分同胚 ψ:M→S×Rᵏ，且逐点 f=f*+|pr₂ψ|²。C¹ 假设本身的失败为源已知例。另证 C² 的全局 C¹ 正规形不能统一提高到 C²。

## 1. Complete level flow and the critical manifold

Let M be a connected complete finite-dimensional smooth Riemannian manifold without boundary, let f∈C² and F=f−f*, where f* is the finite infimum, and suppose |∇F|²≥2μF with μ>0. Put S=F⁻¹(0); the inequality and the criticality of every minimum give S=Crit f. On F>0, the C¹ vector field Y=∇F/|∇F|² has dF(Y)=1 and |Y|≤(2μF)^(-1/2).

Each level interval [a,b] strictly inside (0,∞) can be traversed in either time direction from any point on it, because the speed is bounded along the flow by (2μa)^(-1/2). At a putative finite maximal endpoint the path is Cauchy, converges in M by completeness, remains in F>0 by continuity of F, and hence extends by the C¹ flow theorem. On following the flow down to zero the path has length at most √(2/μ)√F(x), so it converges to a point of S. If F is constant it is zero; otherwise this also proves nonemptiness. Following downward for time −τF(x), for 0≤τ<1, and taking the endpoint for τ=1 gives a strong deformation retract onto S. The endpoint continuity follows because the remaining length at parameter τ is bounded by √(2/μ)√((1−τ)F(x)), locally uniformly in x. At x∈S all trajectories in this homotopy are stationary and the same length estimate proves joint continuity there. Hence S is connected, and it is contractible whenever M is. This is also the level-parametrized proof of the part of the original Proposition 4.2 that requires only C².

By Rebjock–Boumal, Math. Programming 213, 151–199, Thm.2.16 and Cor.2.17, https://doi.org/10.1007/s10107-024-02136-6, as restated in the original Lemma 2.2, the local PŁ inequality makes the C² critical/minimum set an embedded C¹ submanifold. At p∈S the Hessian has kernel T_pS and is bounded below by μ on the orthogonal normal complement. For C^p the same cited statement gives S of class C^{p−1}. Connectedness makes the dimension uniform, and closedness gives proper embedding. The rest of the proof assumes M contractible. If the codimension k is zero then S is open and closed and F≡0, with the identity as the product map. So suppose k≥1.

## 2. Normal coordinates with controlled transverse derivatives

The continuous metric normal bundle of the C¹ submanifold S is trivial because S is paracompact and contractible. Choose a continuous orthonormal normal frame and approximate it arbitrarily closely pointwise by a C¹ frame of T M|_S, followed by Gram–Schmidt. Such approximation of sections uses C¹ local trivializations and a locally finite C¹ partition of unity, with constant-coordinate approximations on sufficiently small neighborhoods. This gives a C¹ orthonormal transverse frame E₁,...,E_k whose span is close enough to the continuous normal space that orthogonal projection onto that normal space has least singular value at least 1/√2 there.

For y∈R^k small over s∈S put T(s,y)=exp_s(∑_i y_i E_i(s)). This map is jointly C¹ and its y derivatives of all positive orders are jointly C¹, since the exponential map is smooth and both s↦s and the frame are C¹ in charts. Along y=0 the inverse function theorem applies because the frame is transverse. After restricting to a small variable-radius fiber neighborhood this is a C¹ diffeomorphism onto a neighborhood of S. Here is an explicit global shrinking argument. At each zero-section point choose an open box U_i×B(0,ρ_i) on which T is injective with everywhere invertible derivative, covering S by the U_i. On S with its ambient metric define the positive 1-Lipschitz radius function d(s)=sup_i min{1,ρ_i,dist(s,S\U_i)}, taking the last term as ∞ if U_i=S. Use |y|<d(s)/100. If T(s,y)=T(t,z), the ambient distance δ(s,t) is at most |y|+|z|. By Lipschitz continuity this is less than 2d(s)/99. A box with min{1,ρ_i,dist(s,S\U_i)}>d(s)/2 then contains both bases and both vectors, so injectivity in it implies (s,y)=(t,z). Local invertibility is inherited from the boxes.

Let G(s,y)=F(T(s,y)). On the zero section G=0 and dG=0. In local coordinates of S, with estimates uniform on relatively compact coordinate neighborhoods, its transverse Taylor expansions are

    G(s,y) = (1/2)y^T H(s)y + o(|y|²),
    D_yG(s,y) = H(s)y + o(|y|),
    D_sG(s,y) = o(|y|).

Here H(s) is the restriction of Hess_s F to the transverse frame, so H(s)≥μI/2. The third estimate follows by combining dF(T(s,y))=Hess_s F[E(s)y,·]+o(|y|) in ambient coordinates with D_sT(s,y)=D_sT(s,0)+o(1) on compact sets and Hess_s F killing T_sS. In addition D_yG is jointly C¹, as dF, T and D_yT are C¹. Define L(s)=(H(s)/2)^(1/2), continuous, symmetric and ≥√μ I/2.

Smooth the continuous matrix L(s) in the base variables at positive scale t to get L_t(s) such that locally uniformly as t↓0,

    L_t→L,     t(D_s L_t,D_t L_t)→0.

For clarity, fix C¹ charts of S and a locally finite C¹ partition of unity with supports compactly contained in those charts. On a neighborhood of each support extend its continuous symmetric matrix entries to a Euclidean domain and convolve with a smooth compactly supported mollifier at scale t (with a smooth cutoff of the extension outside the chart). Sum the resulting matrices by the partition. The usual convolution identity, subtracting the value at the center from a differentiated integral of a kernel of integral 1, bounds each differentiated term by t^(-1) times the modulus of continuity on a slightly larger compact. Derivatives of the partition contribute bounded terms at small t. For t>0 this construction is jointly C¹ and D_tL_t is jointly C¹, since on each chart the mollification is smooth before multiplication by the C¹ partition. This includes a discrete base S by using constant local matrices. Shrink fiber radii so that L_t is positive definite everywhere used.

Set P(s,y)=L_|y|(s)y for y≠0 and P(s,0)=0. Then P is C¹ jointly, D_yP=L(s)+o(1), D_sP=o(1) as y→0, and D_yP is C¹ off the zero section. The derivative at zero is (0,L(s)): this follows from continuity of L(s) plus the estimates on L_|y|, and the derivatives above then extend continuously. Put N(s,y)=|P(s,y)|². It follows, locally uniformly, that

    G−N=o(|y|²),      D_{s,y}(G−N)=o(|y|).

Define, for y≠0, Φ(s,y)=√(G/N) P(s,y), and Φ(s,0)=0. We have N,G comparable to |y|² locally and dN=O(|y|). Differentiation gives d(G/N)=o(1/|y|), while √(G/N)→1. Thus Φ is C¹ across zero with D_yΦ(s,0)=L(s), D_sΦ(s,0)=0, and |Φ|²=G exactly. Moreover D_yΦ is C¹ off zero, as G,D_yG,P,D_yP are C¹ there. This is the derivative needed later. The coordinate change (s,y)↦(s,Φ(s,y)) is a local C¹ diffeomorphism near the zero section. After shrinking to convex small y-balls in each fiber it is globally injective on this fiber neighborhood because each D_yΦ(s,·) is close in operator norm to the fixed invertible L(s) along those balls, and the map preserves s.

Consequently there is a C¹ product collar Γ taking (s,z) in a neighborhood of the zero section of S×R^k to a neighborhood of S in M with Γ(s,0)=s, F(Γ(s,z))=|z|², and D_zΓ jointly C¹ off zero. The last property follows from D_zΓ=(D_yT)(D_yΦ)^(-1), evaluated at the C¹ inverse coordinates. At z=0, ||D_zΓ||≤2/√μ because E(s) is orthonormal and L(s)≥√μ I/2. Continuity and a variable-radius shrink give a constant K independent of s with ||D_zΓ||≤K on a collar containing |z|<4r(s) for a positive C¹ radius r on S. A C¹ radius below any prescribed positive local radii can be chosen by a locally finite partition of unity with the corresponding positive constant minorants, shrinking the base patches to have the stated radii available uniformly. We also choose r(s)<1/(4K), so d_M(Γ(s,z),s)<1 there by integration along the radial segment.

## 3. Extending the collar on the full manifold

On a punctured collar define the C¹ vector field

    X_r(Γ(s,z)) = D_zΓ(s,z)[z/(2|z|²)].

It has dF(X_r)=1, and norm bounded by K/(2√F). Choose a C¹ cutoff χ in collar coordinates equal to 1 for |z|≤r(s) and zero for |z|≥2r(s), using a smooth cutoff of |z|²/r(s)². Extend it by zero away from the collar. This is valid on M\S: if points with |z|≤2r(s) approach a point of M\S, the bases s stay within distance 1 of them, hence are in a compact set by completeness and Hopf–Rinow. A subsequence of bases and z's converges to parameters with |z|≤2r(s)<4r(s), so the limit is still in the collar. Paste X=χX_r+(1−χ)Y on M\S. It is jointly C¹, dF(X)=1, and |X|≤C/√F for a constant C. The previous completeness argument applies unchanged to this vector field: it admits all times that keep F positive, and every path followed down in F has a limit in S. Near that limit the path enters |z|<r(s). Once there, downward flow remains in that region, with constant s and z/|z| and |z|² equal to the current F.

Define Θ:S×R^k→M by Θ(s,0)=s. For z≠0, choose any σ∈(0,min{|z|,r(s)}), start at Γ(s,σ z/|z|), and run X for time |z|²−σ². The result does not depend on σ because the initial radial portions from any such two cross-sections agree. For |z|<r(s) it equals the collar Γ(s,z). On a neighborhood of each point with z≠0 one can use a fixed positive σ, so Θ is C¹ there by the C¹ flow theorem, as well as at zero by the collar identity. Its inverse sends x∈S to (x,0), and sends x∈M\S to the base and direction of the small-energy radial portion of its unique backward orbit, with normal length √F(x). This proves bijectivity. To see that the inverse is C¹ away from S, follow the flow to a fixed sufficiently small positive energy σ²; for all sufficiently close starting points the endpoint is still inside the radial collar. Then take its Γ^{-1} base and direction and multiply the direction by √F of the starting point, all C¹ operations away from F=0. On the inner collar the inverse is Γ^{-1}. Thus Θ is a global C¹ diffeomorphism and F(Θ(s,z))=|z|². Taking ψ=Θ^{-1} proves the required C² threshold.

If f is nonconstant, the smooth-manifold consequence M diffeomorphic to R^dim M also follows. Equip S with a compatible smooth structure (Whitney smoothing of a finite-dimensional C¹ manifold, via a C¹ diffeomorphism). Smoothly approximate the resulting C¹ diffeomorphism M→S×R^k in the strong C¹ topology to a smooth diffeomorphism. This uses the usual Whitney approximation and openness of the diffeomorphism condition in strong C¹ topology for manifolds without boundary; it is applied only to the abstract manifolds, not to the identity for F. The original Theorem 1.3 then applies to the contractible smoothed S and k≥1.

## 4. Sharp regularity at the threshold

The authors already give a globally PŁ C¹ example with crossing set of minimizers, in the footnote after their Theorem 1.2, so no smaller integer regularity suffices. The near-minimum normal coordinate generally also loses an order. Fix any integer p≥2, 0<α<1, and a smooth compactly supported cutoff η=1 near 0. On R take f(x)=x²+εη(x)|x|^(p+α). For small enough ε>0 the perturbation has globally bounded second derivative of size <1, so f''≥1 and f is strongly convex, hence globally PŁ with μ=1 by optimizing the strong convexity lower bound against any competitor. Here S={0}. Locally any real diffeomorphism ϕ with ϕ²=f is, up to one overall sign,

    ϕ(x)=x√(1+ε|x|^(p+α−2)),

because the sign must change at 0. The first nonzero correction to x has positive-side order p+α−1∈(p−1,p). It cannot have a C^p Taylor expansion at 0: its coefficients through degree p−1 would be zero, and a C^p expansion would make it O(x^p). In particular C¹ is the best general integer regularity of the product normal form for C² data. The positive conclusion for each p≥2 retains S of class C^{p−1} and the full C¹ structure; no higher optimal differentiability claim for p>2 is required for deciding the C² threshold.

## Prior scope

Rebjock–Boumal's 2025 Math. Programming Thm.2.16 and Cor.2.17 completely provide the critical-submanifold and normal Hessian input, and the original arXiv:2604.07972v1 Proposition 4.2 provides the gradient-flow retraction idea. Their Appendix A notes the finite-regularity loss in the Morse lemma for an isolated minimum; the parameter-dependent construction here over a C¹ base additionally proves a C¹ transverse derivative off the section and returns to a global exact all-level normal form. The successor arXiv:2608.08849v2 explicitly leaves finite regularity as a remaining question in its discussion. Source authors' EPFL presentation https://optim-epfl.gitlab.io/talks/globalPL/globalPL.html states the smooth contract. Checks on the journal/author channels, original and successor versions and aliases across GitHub/Lean, MathDB and clawrXiv located no complete finite-regularity global statement. Same-version independent audit pending.
