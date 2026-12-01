# A nonexponential reset clock can beat every Poisson rate in finite-time area exploration

[Research question card](../../../problems/open-systems/a-nonexponential-reset-clock-can-beat-every-poisson-rate-in-finite-time-area-exploration-c4b431d5-795.md)

## Original problem

Can a non-exponential waiting-time strategy strictly improve the expected visited area of the same active-particle search, observed until true outer first exit or a finite cutoff? Give a rigorous witness at equal mean and compare against the optimized Poisson family.

Planar disk ABP with strictly positive translational and rotational diffusivities and positive speed. Independent iid waits and independent uniform heading resets to disk center. Actual trajectory footprint coverage, same arena and same fixed finite cutoff for both clocks. No extra feedback or reset state control.

[PRL 137 057102, published End Matter, Temporal cutoff and non-Poissonian strategies, second paragraph and Figure 6(b); model (1), actual outer stop and fixed cutoff.](https://user.thphy.uni-duesseldorf.de/hlowen/doc/op/op0549.pdf)

## Result

For every footprint radius $a>0$, arena radius $R\ge4a$, and speed $v>0$, there are strictly positive translational and angular diffusivities, one finite deterministic observation cutoff, and a gamma renewal clock that strictly beats *every* Poisson reset rate in expected area. The same parameters work for the circular continuum footprint and for the paper's rounded spatial grid $\delta=0.4a$. Uniform waits on a specified interval also give the comparison. All clocks reset to the disk center, redraw their headings independently and uniformly, and stop at true first exit or the common cutoff. The theorem settles the existential question, including at the same mean. It does not select an optimal renewal law or predict a benefit at every set of physical parameters.

## Proof and verification

Original question: Olsen, Löwen and Caprini, [*Optimal Area Exploration by Resetting Active Particles*, PRL 137, 057102, End Matter, “Temporal cutoff and non-Poissonian strategies”](https://doi.org/10.1103/sytg-m4ms), [published full text](https://user.thphy.uni-duesseldorf.de/hlowen/doc/op/op0549.pdf), [corresponding arXiv v1 §.3](https://arxiv.org/html/2510.01087v1#A3). The authors ask whether a nonexponential clock can improve their area exploration, and compare a gamma clock and the exponential clock with the same mean numerically.

**Scope.** For every footprint radius \(a>0\), arena radius \(R\ge4a\), and speed \(v>0\), there are strictly positive translational and angular diffusivities, one finite deterministic observation cutoff, and a gamma renewal clock that strictly beats *every* Poisson reset rate in expected area. The same parameters work for the circular continuum footprint and for the paper's rounded spatial grid \(\delta=0.4a\). Uniform waits on a specified interval also give the comparison. All clocks reset to the disk center, redraw their headings independently and uniformly, and stop at true first exit or the common cutoff. The theorem settles the existential question, including at the same mean. It does not select an optimal renewal law or predict a benefit at every set of physical parameters.

## 1. An interval of productive reset times

Write \(X_s\) for a free excursion of the paper's model, with initial direction \(e\). Independently on each excursion, let \(e\) be uniform, and let \(W,B\) be independent standard two- and one-dimensional Brownian motions. With angular diffusivity \(d\) and translational diffusivity \(D\),
$$
X_s=v\int_0^s e_{\Theta_0+\sqrt{2d}B_u}\,du+\sqrt{2D}\,W_s .
$$
Put
$$
m_-=\frac{R-a/4}{v},\qquad m_+=\frac{R-a/8}{v},\qquad
H=\frac{R+a/16}{v},\qquad \eta=\frac a{64}.
\tag{1}
$$
Let \(\zeta\) be the probability bound for path deviation \(>\eta\) before \(H\),
$$
\zeta=\frac{64 D H+32v^2dH^3}{\eta^2}.
\tag{2}
$$
Indeed, the center's deviation from \(vse\) is bounded by \(\sqrt{2D}\sup_{s\le H}|W_s|+vH\sqrt{2d}\sup_{s\le H}|B_s|\). The \(L^2\) maximal inequality and a union bound at \(\eta/2\) give (2), uniformly in \(e\).

For each target \(x\), choose headings within angle \(a/(16R)\) of its radius, taking an arbitrary radius at \(x=0\). Their probability is \(q=a/(16\pi R)>0\). At \(s=\min\{|x|/v,m_-\}\) the ideal ray's distance to \(x\) is at most \((|x|-vm_-)_{+}+a/16\). On the good event in (2), a flight with wait in \([m_-,m_+]\) reaches this point by reset and never leaves the arena: its center remains within radius \(vm_++\eta<R\). Let \(h=\delta/\sqrt2\). Even if the spatial grid includes every cell meeting the disk, its target centers lie within radius \(R+h\), and rounding the current center adds at most \(h\). The bound \(a/4+a/16+\eta+2h<a\) gives strict detection margin for every target, with or without rounding.

Take cutoff \(T=N m_+\). On the event that the first \(N\) ideal renewal intervals all lie in \([m_-,m_+]\) and their paths are good, all \(N\) excursions are completed by \(T\), with no outer exit. For independent waits having exceptional probability \(\epsilon_w\), the probability of missing any specified target is at most
$$
(1-q)^N+N(\zeta+\epsilon_w).
\tag{3}
$$
The first term is the probability that none of the first \(N\) fresh directions belongs to its cone. The second term bounds the probability of any wait or path exception before the end of those flights. Consequently (3) bounds the expected fraction of uncovered area in either measurement. Uniform waits on \([m_-,m_+]\) give \(\epsilon_w=0\). For any shape \(k\), a gamma clock of mean \(\mu=(m_-+m_+)/2\) and scale \(\mu/k\) has
$$
\epsilon_w\le \frac{\mu^2}{k[(m_+-m_-)/2]^2}.
\tag{4}
$$

## 2. A rate-uniform lower bound on the Poisson deficit

Use the cap \(C=B((-3a,0),a/4)\), contained in the arena. For continuum coverage it has area fraction \(|C|/(\pi R^2)>0\). In the source grid centered on the reset point, \(C\) contains the target with coordinate \((-7\delta,0)=(-2.8a,0)\). Write \(w>0\) for the smaller fraction of the total continuum area and the total grid targets represented by \(C\).

Suppose a first heading is within \(\pi/6\) of the positive horizontal axis, an event of probability \(p=1/6\). Every \(x\in C\) then satisfies \(x\cdot e<-2a\). If the excursion has deviation at most \(\eta\) up to \(H\), its radius at \(H\) has crossed \(R\). Before this exit it misses the entire cap for both measurements. In fact the projection of the unrounded center is at least \(-\eta\) throughout this excursion and rounding changes it by at most \(h\). If the first exponential wait is longer than \(H\), this excursion is the whole stopped trajectory, provided \(T\ge H\). For \(D,d\) chosen so \(\zeta\le1/2\), the expected missing fraction is therefore at least
$$
\frac{wp}{2}e^{-rH}.
\tag{5}
$$
This includes \(r=0\).

For the other rate range, every detection of a target in \(C\) requires some excursion's true center to reach radius at least \(a\), since \(|x|\ge 11a/4\) and \(11a/4-a-h>a\). A union over the four signed coordinate directions reduces reaching that radius to a projection hitting \(a/2\). On the same Brownian coordinate, a signed projection of the center is bounded above by \(vs+\sqrt{2D}\,W_s^{(1)}\) for each \(s\). For an independent exponential wait of rate \(r\) this drifted Brownian motion hits \(a/2\) before reset with probability \(\exp(-ak_{r,D}/2)\), where \(k_{r,D}>0\) solves \(r=vk_{r,D}+Dk_{r,D}^2\). This Laplace transform follows by applying the exponential martingale at the one-sided hitting time and then sending a deterministic stopping bound to infinity (on paths not yet hitting \(a/2\), the remaining exponential is bounded by \(e^{ak_{r,D}/2-rt}\)). The deterministic \(D=0\) expression has \(k_{r,0}=r/v\).

The expected number of starts by \(T\) for the unabsorbed reset schedule is \(1+rT\), and each start event is independent of that excursion's noises and its following wait. Summing without the outer death condition gives an upper bound on the probability of hitting any particular cap target in the actual stopped search,
$$
4(1+rT)e^{-a k_{r,D}/2}.
\tag{6}
$$

Set \(t_0=a/(4v)\), and \(r_c=(3/t_0)\log(1+T/t_0)\). Choose \(D\le v^2/r_c\). At \(r_c\), \(k_{r_c,D}\ge r_c/(2v)\), as follows by inserting \(r_c/(2v)\) into \(vk+Dk^2\). In the variable \(k\), the logarithmic derivative of (6) is bounded above by \(2/k-a/2\). For \(T\) sufficiently large, \(k_{r_c,D}\ge4/a\). Thus the right side in (6) is nonincreasing for \(r\ge r_c\) and bounded there by
$$
4(1+r_cT)(1+T/t_0)^{-3}.
\tag{7}
$$
For sufficiently large \(T\), this is at most \(1/2\). The expected missing fraction at any \(r\ge r_c\) is then at least \(w/2\). At \(0\le r\le r_c\), use (5). For all rates together, the resulting lower bound is
$$
b(T)=\frac{wp}{2}(1+T/t_0)^{-3H/t_0}>0 .
\tag{8}
$$
The bound controls the supremum of Poisson coverage, including sequences of rates depending on any of the chosen physical parameters.

## 3. Fix a finite cutoff and return to positive diffusion

Choose an integer \(N\) large enough that \(T=N m_+\ge H\), that the estimates leading to (7) apply, and that \((1-q)^N<b(T)/4\). This is possible because (8) decreases only polynomially with \(N\). Now choose strictly positive \(D,d\) satisfying \(D\le v^2/r_c\) and \(\zeta<\min\{1/2,b(T)/(4N)\}\). These choices leave \(T\) and every comparative Poisson rate fixed. Finally for the gamma clock take a finite \(k\) making the right side of (4) less than \(b(T)/(4N)\). Its missing fraction in (3) is strictly less than \(3b(T)/4\), whereas that of *any* Poisson rate is at least \(b(T)\). The Poisson rate \(1/\mu\) is included with no further comparison.

The angular margins also permit periodic observations within the stopped paths if their time mesh \(\Delta\) satisfies \(v\Delta<a/16\) and observation at resets includes the center (or use the first available sample when the chosen target time is within \(\Delta\) of the start). The ideal distance changes by at most \(v\Delta\), and \(a/4+a/16+\eta+2h+a/16<a\). Fewer samples can only reduce Poisson detection and do not invalidate (5)–(7). This discrete observation comparison requires no model of experimental measurement error.

## Prior scope and reuse

The experiments and simulations in the original Figure 6(b) already suggest an improvement for a specific finite-shape gamma law at a common mean. They do not establish the strict rate-uniform comparison above. [Evans–Ray, PRL 134, 247102 (2025)](https://doi.org/10.1103/PhysRevLett.134.247102) compare resetting laws for passive first-passage objectives and target uncertainty, which gives no ordering of these stopped path areas. [Biroli–Mori–Majumdar, J. Phys. A 55, 244001 (2022)](https://arxiv.org/abs/2202.04906) treat distinct visited sites with resetting in the unbounded passive walk. Same-question primary-source and exact-title searches on 2026-12-01 found no analytic proof under this simultaneous boundary, cutoff and active-coverage contract.

The prior source companion #27480 supplies the excursion-start union and the one-sided killed reach estimate reused in (6). That result handles Poisson target coverage and its sharp fast-reset scaling. The new comparison comes from the opposing constraint in (5) and the common productive interval in (1), which yield an inequality uniform over Poisson rates. These are the additional steps needed to answer the separately printed non-Poisson question.
