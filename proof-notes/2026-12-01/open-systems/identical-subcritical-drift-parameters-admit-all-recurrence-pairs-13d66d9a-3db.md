# Identical subcritical drift parameters admit all recurrence pairs

[Research question card](../../../problems/open-systems/identical-subcritical-drift-parameters-admit-all-recurrence-pairs-13d66d9a-3db.md)

## Original problem

Determine whether a subcritical recurrence versus diffusive transience classification for X and Z follows from the original drift exponents and B/M/E, as in the source parameter-only superdiffusive theorem.

Original bounded innovations B, localized nonnegative innovation mean in horizontal component M, martingale vertical component and vertical ellipticity E, arbitrary allowed half-plane walk. Keep same positive horizontal drift rho(n+1)^(-beta) with both exponents alpha,gamma zero and beta strictly between 1/2 and 1 across witnesses.

[arXiv:2401.07813v2 §2 Open problem after Example 2.6 and before Remark 2.7; exact (2.1)–(2.6) B/M/E, journal SPA 176 104420](https://arxiv.org/html/2401.07813v2#S2)

## Result

For **each** $1/2<\beta<1$, $0<\rho\le1/8$, and $\alpha=\gamma=0$, and any fixed common initial point in the half-plane, three walks with identical parameters and identical admissibility constants realize all logically possible pairs of almost-sure behaviors:
$(X,Z)=(\mathrm{recurrent},\mathrm{recurrent})$, $(\mathrm{recurrent},\mathrm{transient})$, and $(\mathrm{transient},\mathrm{transient})$. In the second example the planar escape has almost-sure logarithmic exponent $1/2$. In the third the horizontal escape has exponent $1-\beta<1/2$, and the planar norm has two different logarithmic subsequential exponents. Therefore neither the classification nor a recurrence-versus-diffusive-escape dichotomy is determined by the stated drift parameters and assumptions. A finer classification can use additional information about the innovations.

## Proof and verification

Original question: da Costa, Menshikov, Shcherbakov and Wade, [*Superdiffusive planar random walks with polynomial space–time drifts*, arXiv:2401.07813v2 §2, Open problem following Example 2.6](https://arxiv.org/html/2401.07813v2#S2), published as SPA 176 (2024), 104420. The question asks for recurrence versus diffusive transience of \(X\) and \(Z=(X,Y)\) in the region \(1+\gamma\le \alpha+2\beta\). Its model assumptions (B), (M), (E) impose bounded innovations, a localized reflection allowance in the horizontal conditional mean, and uniform vertical ellipticity, without a horizontal ellipticity or planar covariance hypothesis.

**Scope.** For **each** \(1/2<\beta<1\), \(0<\rho\le1/8\), and \(\alpha=\gamma=0\), and any fixed common initial point in the half-plane, three walks with identical parameters and identical admissibility constants realize all logically possible pairs of almost-sure behaviors:
\((X,Z)=(\mathrm{recurrent},\mathrm{recurrent})\), \((\mathrm{recurrent},\mathrm{transient})\), and \((\mathrm{transient},\mathrm{transient})\). In the second example the planar escape has almost-sure logarithmic exponent \(1/2\). In the third the horizontal escape has exponent \(1-\beta<1/2\), and the planar norm has two different logarithmic subsequential exponents. Therefore neither the classification nor a recurrence-versus-diffusive-escape dichotomy is determined by the stated drift parameters and assumptions. A finer classification can use additional information about the innovations.

## 1. Same exact drift and admissibility conditions

For the fixed parameters above, the horizontal drift from source (2.1) is

$$
\kappa_n=\frac{\rho}{(1+n)^\beta}
\tag{1}
$$

at every point. Write \(e_1=(1,0), e_2=(0,1)\). We first construct two walks using probability coins, a centered reference coin law and a tilted law at each site. In the tilted law add \(\kappa_n/2\) to the labeled \(+e_1\) probability and subtract \(\kappa_n/2\) from the labeled \(-e_1\) probability, leaving every other label fixed. The reference probabilities of these two labels are both a common \(p_*\ge1/8\) for each construction. Hence the tilted probabilities remain positive. If \(J=(J_1,J_2)\) is the resulting proposed step, apply the actual fold

$$
X_{n+1}=|X_n+J_1|,\qquad Y_{n+1}=Y_n+J_2 .
\tag{2}
$$

Reference steps are centered. In the tilted system the proposed conditional mean is \((\kappa_n,0)\). If \(\xi\) is defined by the source (2.2)–(2.3), then

$$
\mathbb E(\xi_{n+1}^{(1)}\mid\mathcal F_n)
=2\mathbb E\big[(-X_n-J_1)_+\mid\mathcal F_n\big],
\qquad \mathbb E(\xi_{n+1}^{(2)}\mid\mathcal F_n)=0 .
\tag{3}
$$

All proposed steps have Euclidean norm one. The fold does not increase \(|X_{n+1}-X_n|\) beyond \(|J_1|\), so \(\|\xi_{n+1}\|\le1+\rho<2\). The first expectation in (3) is bounded by \(2\,\mathbf1_{\{X_n\le1\}}\). Each walk keeps the unmodified vertical labels \(\pm e_2\) with at least \(1/4\) total probability. Thus (B), (M) and (E) hold with \(B=2\), \(\delta=1/4\), under the strictly positive same \(\kappa_n\).

There is exact equivalence of the centered and tilted **infinite path** laws, so almost-sure path events of the centered references carry to the actual positive-drift models. Include the sampled coin labels in the filtration even when distinct labels describe coincident directions. Conditional on the past under the reference, the one-step likelihood increment ratio \(L_{n+1}\) satisfies

$$
\mathbb E(L_{n+1}\mid\mathcal F_n)=1,\qquad
\mathbb E(L_{n+1}^2\mid\mathcal F_n)
=1+\frac{\kappa_n^2}{2p_*}.
\tag{4}
$$

The product likelihood is a martingale bounded in \(L^2\) because \(\sum_n\kappa_n^2<\infty\). Its \(L^1\) limit gives a density agreeing with the tilted path law on cylinders, hence on all path events. The reverse calculation under the tilted law yields a one-step second-moment bound \(1+C\kappa_n^2\), since both altered label probabilities stay bounded below. This gives reverse absolute continuity as well.

## 2. Planar recurrence and fully diffusive planar escape with recurrent X

For the recurrent pair take the reference coin to be uniform on \(\pm e_1,\pm e_2\), with \(p_*=1/4\). It is invariant under horizontal reflection. Accordingly the half-plane law in (2) is the projection of the ordinary planar simple walk by \((u,y)\mapsto(|u|,y)\). The planar walk returns to its initial point infinitely often. For example its \(2n\)-step return probabilities are \(\binom{2n}{n}^2/2^{4n}\), since the two diagonal coordinates gain independent symmetric signs at each step. These probabilities have divergent sum, which gives recurrence by the standard renewal return identity. Folding and (4) prove that both \(Z\) and \(X\) are recurrent for the tilted law.

For the second pair, give each axis direction probability \(1/8\) in the reference. At any nonzero point \(z\), give the two radial directions \(\pm z/|z|\) total probability \(1/8\), split equally, and its two orthogonal tangential directions total probability \(3/8\), split equally. At the origin choose the radial axis \(e_1\). The centered full-plane walk is equivariant under horizontal reflection, because the radial and tangential pairs transform as unordered pairs. The projection to the half-plane is again (2). The two reference probabilities to be tilted are the distinct axis labels \(p_*=1/8\).

In the full plane, the covariance matrix \(A\) has trace \(1\) and radial variance \(U=3/8\) at every nonzero point. This follows from \(1/4\) contributed by the axis mass and \(1/8\) by the radial pair. For \(a=1/2\), Taylor expansion of \(F(z)=|z|^{-a}\) at large \(r=|z|\) yields

$$
\mathbb E(F(Z^*_{n+1})-F(Z^*_n)\mid Z^*_n=z)
=\frac a2 r^{-a-2}\big[(a+2)U-\operatorname{tr}A\big]+O(r^{-a-3})
<0 .
\tag{5}
$$

Here \(Z^*\) denotes the full-plane reference walk. The cubic remainder is uniform as the jump length is one, the linear term vanishes, and the bracket is \(-1/16\). Define \(F\) by a bounded positive extension on the interior. For all \(r\ge R\) with \(R\) sufficiently large, stopping this supermartingale at a first entrance to radius \(R\) gives the bound

$$
\mathbb P_z(\text{ever hit }\{|z'|\le R\})\le(R/r)^a .
\tag{6}
$$

At entrance the radius is at least \(R-1\), where the extension agrees with the original power; its value is at least \(R^{-a}\).

The walk leaves every ball in finite time almost surely. From any point within a ball there is a uniform positive probability of enough consecutive \(+e_2\) axis labels to exit, and the argument can be iterated. Write \(\sigma_L\) for first exit to radius at least \(L\). By the Markov property at \(\sigma_L\), the probability of a subsequent visit to the \(R\)-ball is at most \((R/L)^a\). Letting \(L\to\infty\) excludes infinitely many visits to every fixed ball. This proves planar transience.

Meanwhile the folded horizontal coordinate returns to \([0,1]\) infinitely often. Away from \([0,1]\) its increments are centered and bounded before folding. Starting from \(x>1\), stop the coordinate upon hitting \([0,1]\) or \([L,\infty)\). This finite-interval exit is almost surely finite by the positive reference probability of a string of \(+e_1\) labels. The bounded stopped martingale gives probability at most \(x/L\) of the upper exit first. Sending \(L\to\infty\) gives eventual return to \([0,1]\) from all outside starts. The strong Markov or deterministic-time iteration then gives infinitely many returns. Both the planar escape and horizontal recurrence hold for the tilted model by (4).

For completeness this planar escape is diffusive in a strong sense. On the full-plane reference, \(R_n^2-n\) is a martingale, where \(R_n=|Z_n^*|\), because the steps are centered and have unit length. Stopping on exit to radius \(L\) yields \(\mathbb E\sigma_L\le(L+1)^2\). On dyadic \(n=2^k\), take \(L=n^{1/2-\epsilon/2}\) and \(R=n^{1/2-\epsilon}\) for \(0<\epsilon<1/2\). The probability of \(\sigma_L>n\) is \(O(n^{-\epsilon})\). The chance of a subsequent visit to radius \(R\) is \(O(n^{-a\epsilon/2})\) by (6). Both error sequences are summable over the dyadic blocks. Thus \(R_m\ge m^{1/2-\epsilon}\) up to a constant eventually, by applying the dyadic bounds to \(2^k\le m<2^{k+1}\). The opposite exponent bound follows from Azuma's inequality for the two bounded-increment centered coordinate martingales. Taking rational \(\epsilon\downarrow0\) gives

$$
\lim_{n\to\infty}\frac{\log |Z_n^*|}{\log n}=\frac12
\quad\text{almost surely}.
\tag{7}
$$

Folding preserves the norm and the equivalence (4) transfers (7).

## 3. Subdiffusive horizontal transience with the same drift

For the third pair use the exact model

$$
X_n=X_0+\sum_{j=0}^{n-1}\kappa_j,\qquad
Y_n=Y_0+S_n
\tag{8}
$$

where \(S_n\) is the one-dimensional simple symmetric random walk. The horizontal innovation vanishes, which is permitted by (M), and the vertical innovation is \(\pm1\) with equal probabilities. The same \(B=2,\delta=1/4\) work. The horizontal coordinate obeys \(X_n\sim \rho n^{1-\beta}/(1-\beta)\), so \(X_n\to\infty\), and \(|Z_n|\ge X_n\to\infty\).

The vertical walk returns to its initial ordinate infinitely many times, giving a planar logarithmic exponent \(1-\beta\) on that subsequence. The law of the iterated logarithm of \(S_n\) and the displayed horizontal growth give planar limsup exponent \(1/2\). These are respectively the liminf and limsup, by the matching lower bound from \(X_n\) and the iterated-logarithm upper bound for all times. Thus this is a transient walk whose horizontal escape is strictly subdiffusive and whose planar norm does not have an almost-sure single diffusive escape exponent.

All three possibilities are exhausted at the level of recurrence pairs because \(X_n\le |Z_n|\) forces horizontal recurrence whenever the planar path is recurrent. Each possibility occurs at every fixed parameter choice (1). In particular there can be no partition of the original parameter region alone into universally recurrent and diffusively transient regimes under (B), (M), and (E). In the two stochastic horizontal examples the horizontal labels of the proposed step retain a fixed lower probability. The planar difference in those two examples comes from the radial/tangential covariance, whereas the deterministic example uses the allowed lack of a horizontal variance floor.

## Precedence and scope

- [Georgiou, Menshikov, Mijatović and Wade, *Adv. Appl. Probab.* (2016), Theorem 2.2](https://doi.org/10.1017/apr.2016.44) give the underlying radial covariance mechanism for zero-drift full-plane walks. Equations (5)–(6) are its simple bounded-increment version. The exact new return here is the fold and the square-summable tilt (2)–(4), paying the original strictly positive, non-summable-in-time horizontal drift and admissibility bounds, with all three pairs under identical parameters.
- [Abramov, arXiv:2311.07796](https://arxiv.org/abs/2311.07796), studies specific one-dimensional time-inhomogeneous random-walk conditions. Those results do not impose an answer across the original B/M/E innovation class here, in particular across the three allowable horizontal and planar laws above.
- The separate excluded-volume conjecture in the same source, and classifications after adding covariance or joint-increment restrictions, are distinct. The result addresses exactly what the stated drift and original B/M/E conditions can determine.
