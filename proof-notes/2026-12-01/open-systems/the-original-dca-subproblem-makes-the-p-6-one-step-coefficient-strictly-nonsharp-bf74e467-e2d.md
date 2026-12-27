# The original DCA subproblem makes the $p_6$ one-step coefficient strictly nonsharp

[Research question card](../../../problems/open-systems/the-original-dca-subproblem-makes-the-p-6-one-step-coefficient-strictly-nonsharp-bf74e467-e2d.md)

## Original problem

Let F=f_1-f_2 be lower bounded on R^d, where f_j belongs to F_{μ_j,L_j}: this means that f_j is proper and lower semicontinuous, (L_j/2)||·||^2-f_j and f_j-(μ_j/2)||·||^2 are convex, with L_j∈(0,∞], μ_j<L_j, and when L_j=∞ only the latter condition is required. Assume at least one of f_1,f_2 is smooth and either μ_1+μ_2>0 or μ_1=μ_2=0. From x, select g_2∈∂f_2(x), select x^+∈argmin_w{f_1(w)-⟨g_2,w⟩}, and hence select g_1^+∈∂f_1(x^+) with g_1^+=g_2; also let g_1∈∂f_1(x) and g_2^+∈∂f_2(x^+). For each of the eight parameter regimes p_i in Table 1 of the one-step theorem, whose stated coefficients σ_i,σ_i^+≥0 give F(x)-F(x^+)≥(σ_i/2)||g_1-g_2||^2+(σ_i^+/2)||g_1^+-g_2^+||^2, is this regime-specific lower bound tight—namely, can no universal improvement of its corresponding objective-decrease lower bound be made within that regime?

[Section III](https://arxiv.org/abs/2403.16864)

## Result

The Table I coefficient multiplying $\|G\|^2/2$ is $(b-a)/a^2$ and its terminal coefficient is zero. Because $S>0$, $\ell<ab/(b-a)$. The function $(\ell+b)/\ell^2$ decreases strictly with $\ell>0$ and equals $(b-a)/a^2$ at $\ell=ab/(b-a)$. The improvement is therefore strict for every nontrivial admissible $p_6$ parameter tuple. It also changes the $N=1$ minimum-gradient lower bound if the reference in Conjecture III.1 to Theorem III.2 is read literally.

## Proof and verification

**Original contract.** Rotaru–Patrinos–Glineur arXiv:2403.16864v1, §II (DCA), Assumption II.1, §III Conjecture III.1 and Table I. Keep the prescribed resource \(x^+\in\arg\min_z[f_1(z)-\langle g_2,z\rangle]\), rather than merely enforcing the necessary stationarity equality \(g_1^+=g_2\). The conjecture says the objective decrease bounds are sharp across all eight regimes. We refute it in \(p_6\), giving the optimal replacement coefficient for the original weighted inequality throughout the nontrivial admissible part of this regime.

Write \(a=-\mu_1>0\), \(b=\mu_2>a\), and \(\ell=L_1\). In the nontrivial part compatible with \(F=f_1-f_2\) bounded below on \(\mathbb R^d\), one has \(\ell>b>a\). Indeed \(\ell<b\) makes \(F\) strongly concave and hence unbounded below. If \(\ell=b\), bounded-below concave \(F\) must be constant. In that case \(f_1=f_2+\mathrm{const}\) is \(b\)-strongly convex, so every DCA step is trivial. The finite-\(\ell\) restriction is automatic in \(p_6\): the table requires \(S=1/b-1/a+1/\ell>0\), impossible at \(\ell=\infty\). The source class has \(f_1\) real valued and differentiable for this finite \(\ell\).

**Exact improvement.** For arbitrary original admissible data in \(p_6\) with \(\ell>b\), set \(G=\nabla f_1(x)-g_2\) and \(d=x-x^+\). Then
\[
F(x)-F(x^+) \ \ge\ \frac{\ell+b}{2\ell^2}\,\|G\|^2 .
\]
To prove it, let \(H(z)=f_1(z)-\langle g_2,z\rangle\). The actual DCA update guarantees \(H(x^+)\le H(z)\) for every \(z\). Apply the upper curvature inequality at \(x\), to \(z=x-G/\ell\), to get
\[
H(x)-H(x^+)\ge H(x)-H(x-G/\ell)\ge \frac{\|G\|^2}{2\ell}.
\]
The lower \(b\)-curvature inequality gives \(f_2(x^+)-f_2(x)-\langle g_2,x^+-x\rangle\ge b\|d\|^2/2\), also when \(L_2=\infty\) and any allowed \(g_2\) is selected. These two terms add exactly to \(F(x)-F(x^+)\). Finally \(G=\nabla f_1(x)-\nabla f_1(x^+)\) because \(H\) is differentiable and \(x^+\) minimizes it. The upper and lower curvatures \(\ell\) and \(-a>-\ell\) imply \(\ell\)-Lipschitz gradient. For example \(f_1+\ell\|\cdot\|^2/2\) is convex and \(2\ell\)-smooth, and its cocoercivity yields the Lipschitz inequality on expanding both sides. Thus \(\|G\|\le\ell\|d\|\). Combine the paid terms to get the claimed lower bound.

The Table I coefficient multiplying \(\|G\|^2/2\) is \((b-a)/a^2\) and its terminal coefficient is zero. Because \(S>0\), \(\ell<ab/(b-a)\). The function \((\ell+b)/\ell^2\) decreases strictly with \(\ell>0\) and equals \((b-a)/a^2\) at \(\ell=ab/(b-a)\). The improvement is therefore strict for every nontrivial admissible \(p_6\) parameter tuple. It also changes the \(N=1\) minimum-gradient lower bound if the reference in Conjecture III.1 to Theorem III.2 is read literally.

**Attainment in the original class.** In one dimension take \(f_1(z)=\ell z^2/2\), \(f_2(z)=b(z-1)^2/2\), \(x=1\), \(x^+=0\). Then \(g_2=0\), and \(x^+=0\) is the actual global subproblem minimizer. These objectives are in the original curvature classes (the bounds in \(\mathcal F_{\mu,L}\) are inclusive for each particular function), and \(F\) is bounded below since \(\ell>b\). Here \(\|G\|=\ell\) and \(F(1)-F(0)=(\ell+b)/2\), attaining the improved coefficient. A concrete parameter tuple is \((\mu_1,\mu_2,L_1,L_2)=(-1,11/10,6/5,2)\), with \(S=49/66>2/5=\max\{0,L_2^{-1}(2+L_1/\mu_1)\}\), so it is in the strict interior of \(p_6\). Old and exact new coefficients are \(1/10\) and \(115/72\), respectively.

**Why the symmetry argument does not extend to sharpness.** Along a merely stationary pair one can choose \(f_1\) locally of curvature \(\mu_1=-a\) with the pivot at \(x^+\). That point is then a local maximum of the tilted first function, not a legal output of (DCA). The source explicitly uses only stationarity in its smooth upper-bound derivation. That relaxation preserves validity of its lower guarantee while losing sharpness. The refutation above uses the defining optimization separately from the stationarity equality and has no reliance on the known empty \(p_8\) regime.

**Priority.** Exact primary arXiv:2403.16864v1, §II and §III. AISTATS 2025 proceedings Rotaru et al. https://proceedings.mlr.press/v258/rotaru25a.html restricts the first term to convex and has an independently specified rate contract. The same authors' arXiv:2506.01791 and the [2026 Evidence Press candidate on the DCA gradient-mapping conjecture](https://doi.org/10.5281/zenodo.24525074) concern the displacement/gradient mapping and a convex first term, not this gradient-residual \(p_6\) range with \(\mu_1<0\) and the exact global subproblem. Pham Dinh–Le Thi and Abbaszadehpeivasti–de Klerk–Zamani handle classical convex DC or different metrics. Exact-title, author, GitHub and successive DCA searches found the 2024 public statement and related works above but no intervening same-range refutation of this one-step claim. The many-step Conjectures III.2 and III.3 are separate original contracts.
