# The original DCA subproblem makes the $p_6$ one-step coefficient strictly nonsharp

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-original-dca-subproblem-makes-the-p-6-one-step-coefficient-strictly-nonsharp-bf74e467-e2d.md)

**Independently checked answer**

## Original problem

Let F=f_1-f_2 be lower bounded on R^d, where f_j belongs to F_{μ_j,L_j}: this means that f_j is proper and lower semicontinuous, (L_j/2)||·||^2-f_j and f_j-(μ_j/2)||·||^2 are convex, with L_j∈(0,∞], μ_j<L_j, and when L_j=∞ only the latter condition is required. Assume at least one of f_1,f_2 is smooth and either μ_1+μ_2>0 or μ_1=μ_2=0. From x, select g_2∈∂f_2(x), select x^+∈argmin_w{f_1(w)-⟨g_2,w⟩}, and hence select g_1^+∈∂f_1(x^+) with g_1^+=g_2; also let g_1∈∂f_1(x) and g_2^+∈∂f_2(x^+). For each of the eight parameter regimes p_i in Table 1 of the one-step theorem, whose stated coefficients σ_i,σ_i^+≥0 give F(x)-F(x^+)≥(σ_i/2)||g_1-g_2||^2+(σ_i^+/2)||g_1^+-g_2^+||^2, is this regime-specific lower bound tight—namely, can no universal improvement of its corresponding objective-decrease lower bound be made within that regime?

[Section III](https://arxiv.org/abs/2403.16864)

## Result

The Table I coefficient multiplying $\|G\|^2/2$ is $(b-a)/a^2$ and its terminal coefficient is zero. Because $S>0$, $\ell<ab/(b-a)$. The function $(\ell+b)/\ell^2$ decreases strictly with $\ell>0$ and equals $(b-a)/a^2$ at $\ell=ab/(b-a)$. The improvement is therefore strict for every nontrivial admissible $p_6$ parameter tuple. It also changes the $N=1$ minimum-gradient lower bound if the reference in Conjecture III.1 to Theorem III.2 is read literally.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
