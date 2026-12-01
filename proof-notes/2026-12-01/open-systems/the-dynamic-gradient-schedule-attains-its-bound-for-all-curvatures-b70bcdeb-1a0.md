# The dynamic gradient schedule attains its bound for all curvatures

[Research question card](../../../problems/open-systems/the-dynamic-gradient-schedule-attains-its-bound-for-all-curvatures-b70bcdeb-1a0.md)

## Original problem

Let L>0, mu<L, kappa=mu/L, and N be an integer with N>=1. For a bounded-below function f:R^d->R in F_{mu,L}, meaning that (L/2)||.||^2-f and f-(mu/2)||.||^2 are convex, let f_*:=inf_x f(x)>-infinity and generate x_{i+1}=x_i-gamma_i nabla f(x_i) from x_0 for i=0,...,N-1. Define [kappa]_+:=max{kappa,0}, s_{-1}(kappa):=0, and, recursively, let s_{i+1}(kappa) be the unique s_+ in (1,2/(1+[kappa]_+)) satisfying s_+((2-s_+)(2-kappa s_+)-1)/(2-s_+(1+kappa))+s_i(kappa)/(2-s_i(kappa)(1+kappa))=0. For kappa<0, let gstar(kappa) be the unique root in [1,2) of -kappa(1+kappa)t^3+[3kappa+(1+kappa)^2]t^2-4(1+kappa)t+4=0, and set gamma_i L=min{s_i(kappa),gstar(kappa)}; for kappa>=0 set gamma_i L=s_i(kappa). Is the bound (1/(2L))min_{0<=i<=N}||nabla f(x_i)||^2 <= (f(x_0)-f_*)/[1+sum_{i=0}^{N-1} gamma_i L(2-gamma_i L)(2-kappa gamma_i L)/(2-gamma_i L(1+kappa))] tight for every such L, mu, and N, i.e. does there exist a dimension d, an f in F_{mu,L}, and an initial point x_0 attaining equality?

[Section 2.6.2](https://arxiv.org/abs/2406.17506)

## Result

Use f(x)=x²/2, x_0=1, and x_{i+1}=(1−t_i)x_i, so the nonzero smallest gradient norm is |x_N|. For κ≥0 all t_i=s_i satisfy 1<t_i<2 and a(t_i)+b(t_{i-1})=0, with t_{-1}=0, by Definition 2.16. Direct algebra gives a(t)+b(t)(1−t)²=1−(1−t)². Hence 2(f_i−f_{i+1})=a(t_i)x_i²+b(t_i)x_{i+1}². Summing leaves b(t_{N-1})x_N². Also Σ_i P(t_i)=b(t_{N-1}), so including f_N−f_* gives equality. This quadratic is in F_{κ,1}.

## Proof and verification

Original source. Rotaru–Glineur–Patrinos arXiv:2406.17506v2 §2.6.2, Definition 2.16 and Theorem 2.18 Eq. (19), conjecture in the next sentence. The exact scheduled bound is attained for every L>0, μ<L, and N≥1, in dimension one when μ≥0 and at most two otherwise. The example is bounded below and the minimum gradient norm along the run is positive.

Divide the objective by L, so κ=μ/L and t_i=γ_i L; rescale by L at the end. Set
b(t)=t/[2-(1+κ)t],
a(t)=b(t)[(2-t)(2-κt)-1], and
P(t)=a(t)+b(t)=t(2-t)(2-κt)/[2-(1+κ)t].
The desired equality is (1/2) min_i ||g_i||²=(f(x_0)−f_*)/[1+Σ_i P(t_i)].

## Convex and strongly convex

Use f(x)=x²/2, x_0=1, and x_{i+1}=(1−t_i)x_i, so the nonzero smallest gradient norm is |x_N|. For κ≥0 all t_i=s_i satisfy 1<t_i<2 and a(t_i)+b(t_{i-1})=0, with t_{-1}=0, by Definition 2.16. Direct algebra gives a(t)+b(t)(1−t)²=1−(1−t)². Hence 2(f_i−f_{i+1})=a(t_i)x_i²+b(t_i)x_{i+1}². Summing leaves b(t_{N-1})x_N². Also Σ_i P(t_i)=b(t_{N-1}), so including f_N−f_* gives equality. This quadratic is in F_{κ,1}.

## The weakly convex angles are acute and nondecreasing

Put ε=−κ>0. Define c(t)=[1+(1−t)(1+εt)]/[2−t+εt]=1−εt²/(2−t+εt), so P(t)=t(1+c(t)). Let T_0∈(1,2) be the unique solution of ε T_0(T_0−1)=2−T_0; this is the zero of c. The function c strictly decreases on [1,2), since the derivative of εt²/(2−t+εt) has the sign of 4+(ε−1)t>0. Also P'(1)>0 (it equals 2/[1+ε]²). The derivative of P is twice the Eq. (17) cap polynomial divided by (2−t+εt)², with its unique zero t_*∈[1,2) from Proposition 2.15. Substituting ε=(2−t)/(t(t−1)) into P'(t) at t=T_0 gives 2(t−1)/[t(t−2)]<0. Therefore 1<t_*<T_0. Now t_i=min(s_i,t_*) are nondecreasing by Proposition 2.17. The angles θ_i=arccos c(t_i) are nondecreasing and in (0,π/2).

## Proof of the full set of interpolation inequalities

Use real angles φ_0=0, φ_{i+1}=φ_i+(-1)^i θ_i and unit g_i=(cosφ_i,sinφ_i). The closed intervals I_i with endpoints φ_i,φ_{i+1} are nested: each move starts at the preceding endpoint, reverses direction and is at least as long. Thus earlier angles φ_j, j≤i, are in I_i, and later angles φ_j, j≥i+1, lie outside its interior (each is one of the endpoints of a containing interval). The total angular spread is less than π/2.

With x_0=0 set x_{i+1}=x_i−t_i g_i. Choose f_N=0 and f_i−f_{i+1}=t_i(1+c(t_i))/2. Put
D=1−κ, F_i=f_i−κ||x_i||²/2, q_i=g_i−κx_i,
y_i=x_i−q_i/D=(x_i−g_i)/D, ψ_i=F_i−||q_i||²/(2D).
It suffices to show ψ_j≥ψ_i+⟨q_i,y_j−y_i⟩ for every ordered pair. Indeed H(y)=max_i[ψ_i+⟨q_i,y−y_i⟩] then has H(y_i)=ψ_i and q_i∈∂H(y_i). Its D-Moreau envelope min_y[H(y)+D||x−y||²/2] is convex, D-smooth and interpolates (x_i,q_i,F_i). Adding κ||x||²/2 gives the required F_{κ,1} class.

Let v_k=(t_k−1)g_k+g_{k+1}. Then y_{k+1}−y_k=−v_k/D, and the adjacent identity f_{k+1}−f_k=⟨(g_k+g_{k+1})/2,x_{k+1}−x_k⟩ gives
ψ_{k+1}−ψ_k=⟨(q_k+q_{k+1})/2,y_{k+1}−y_k⟩.
Moreover q_{k+1}−q_k=g_{k+1}−(1−κt_k)g_k is perpendicular to v_k by
1−(1−κt_k)(t_k−1)−[2−(1+κ)t_k]c(t_k)=0.
Thus either endpoint q_k or q_{k+1} supplies the exact adjacent ψ difference.

The direction of v_k lies in I_k and is closer to φ_{k+1} than to φ_k, since t_k−1<1. The smallest dot product with v_k among unit directions in I_k is at φ_k. Among directions outside the interior of I_k within the full acute interval the largest dot product is at φ_{k+1}. Also every g_ℓ has positive dot product with v_k. For i≤k<j these facts give
D⟨q_k−q_i,y_{k+1}−y_k⟩
=⟨g_i−g_k,v_k⟩+ε Σ_{ℓ=i}^{k−1}t_ℓ⟨g_ℓ,v_k⟩≥0
and
D⟨q_j−q_{k+1},y_{k+1}−y_k⟩
=⟨g_{k+1}−g_j,v_k⟩+ε Σ_{ℓ=k+1}^{j−1}t_ℓ⟨g_ℓ,v_k⟩≥0.
Telescoping the adjacent identities with the left and right endpoints respectively proves ψ_j−ψ_i≥⟨q_i,y_j−y_i⟩ and ψ_i−ψ_j≥⟨q_j,y_i−y_j⟩. This includes repeated angles, a cap that binds on the first step, any interior cap transition, and a cap not reached by time N.

By the source's Lemma 5.5 Eq. (39), for μ≤0 any such verified interpolable data have a same-dimensional interpolant with attained global minimum min_i(f_i−||g_i||²/2). Here all norms are 1 and f_i strictly decrease, so this interpolant has f_*=f_N−1/2. The gradient method follows the specified iterates because of the gradient data. Thus 2(f_0−f_*)=1+Σ_i t_i(1+c(t_i))=1+Σ_i P(t_i), giving the exact Eq. (19).

## Source and range

The cited preprint v2 explicitly leaves Eq. (19) as a numerical conjecture. Its Proposition 5.9 supplies the local equality and alternating angles for a short-step conjecture, and Proposition 5.10 proves interpolation in the constant-step regime. The new implication is that nested acute angular intervals pay both directions of all nonconsecutive support inequalities, including past the one-step threshold. The argument verifies the weakly convex interpolation for any nondecreasing t_i∈[1,t_*] and does not claim the unrestricted nonmonotone contract of their separate §5 Conjecture 1. The source GitHub teo2605/GD_tight_rates gives numerical comparisons, not this proof; checked Kim 2412.04427 (constant schedule), 2203.00775 (different short-step guarantees), 2506.01791 (DC), and title/author/GitHub/Lean successor searches without a matching full dynamic Eq. (19) conclusion.
