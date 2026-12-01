# Strict odd sign of one-dimensional fractional Morrey extremals

[Research question card](../../../problems/graphs-and-geometry/strict-odd-sign-of-one-dimensional-fractional-morrey-extremals-4bd9e4b1-477.md)

## Original problem

Fix 0<s<1 and 1<p<∞ with sp>1, and put α=s−1/p. Let u:ℝ→ℝ be a nonconstant continuous function with ∫∫_{ℝ²}|u(x)−u(y)|^p/|x−y|^{1+sp} dx dy<∞. Suppose u attains equality in the sharp fractional Morrey inequality sup_{x≠y}|u(x)−u(y)|/|x−y|^α ≤ C_* (∫∫_{ℝ²}|u(x)−u(y)|^p/|x−y|^{1+sp} dx dy)^{1/p}, where C_* is the best constant, and suppose the supremum is attained at x=1 and y=−1, with u(1)=1 and u(−1)=−1. The corresponding strict sign property is proved in dimensions n≥2. Must u(x)>0 for every x>0 and u(x)<0 for every x<0?

u nonconstant continuous with finite W^{s,p} seminorm.

[Section 1, Introduction](https://arxiv.org/abs/2309.06818)

## Result

For $x>0$ set $v(x)=|u(x)|$, then extend oddly and set $v(0)=0$. This is continuous and retains the two traces. If $w$ is odd, reflection expresses its full energy as

$$
E(w)=2\iint_{(0,\infty)^2}
\left(\frac{|w(x)-w(y)|^p}{|x-y|^\gamma}
+\frac{|w(x)+w(y)|^p}{(x+y)^\gamma}\right)\,dx\,dy .
\tag{1}
$$

For $u(x)u(y)\ge0$ the two terms are unaltered by $u\mapsto v$. For $u(x)u(y)<0$, the two numerators are exchanged, moving the larger one from the nearer to the farther kernel. In that case the decrease in the integrand inside parentheses is precisely

$$
\big((|u(x)|+|u(y)|)^p-\big||u(x)|-|u(y)|\big|^p\big)
\big(|x-y|^{-\gamma}-(x+y)^{-\gamma}\big)>0 .
$$

In particular (1) proves finite energy of $v$ and $E(v)\le E(u)$. By uniqueness $u=v$. This gives $u\ge0$ on the whole positive half-line before proving that its minimum is attained anywhere. Equivalently, if a negative point existed, continuity and $u(1)=1$ would already yield a strict integrated decrease.

## Proof and verification

**Original target and result.** [Tavakoli, Ann. Fenn. Math. 49 (2024), 349–385, §1 p.350 property (v) and the following paragraph](https://afm.journal.fi/article/download/146266/93061#page=2), corresponding to [arXiv:2309.06818v1 §1 p.2 and §7 Proposition 7.1](https://arxiv.org/pdf/2309.06818v1#page=2), leaves the strict sign property open in dimension one. For every \(0<s<1\), \(1<p<\infty\) with \(sp>1\), and every normalized nonconstant extremal in the original finite-energy continuous class with its Hölder quotient attained at \(\pm1\), we prove
\[
u(t)>0\quad(t>0),\qquad u(t)<0\quad(t<0),\qquad u(-t)=-u(t).
\]
The proof needs no asymptotic behavior at infinity.

**Proof obligations.** The \(\pm1\) evaluations must remain fixed when changing the signs. The strict pointwise conclusion needs a local contact argument, including \(p\) in the singular range, after nonnegativity has been obtained. Neither a sign almost everywhere nor uniqueness by itself yields strict positivity.

## 1. The energy selects the half-line sign

Set \(\gamma=1+sp\) and 
\[
E(v)=\iint_{\mathbb R^2}|v(x)-v(y)|^p|x-y|^{-\gamma}\,dx\,dy .
\]
Since \(u\) attains equality with Hölder maximizer \((1,-1)\), it minimizes \(E\) over the same finite-energy continuous class with \(v(1)=1,v(-1)=-1\). Indeed every such \(v\) has Hölder seminorm at least \(2/2^{s-1/p}\), and the sharp inequality gives the energy lower bound met by \(u\). Strict convexity of \(|\cdot|^p\) makes this minimizer unique: two minimizers have the same differences for almost every pair by equality in the convexity inequality, hence differ by a constant almost everywhere and then everywhere by continuity. The common traces make that constant zero. In particular the reflected function \(-u(-x)\) has the same energy and traces, so \(u\) is odd. The truncation to \([-1,1]\) likewise keeps both traces and cannot increase energy, hence \(|u|\le1\).

For \(x>0\) set \(v(x)=|u(x)|\), then extend oddly and set \(v(0)=0\). This is continuous and retains the two traces. If \(w\) is odd, reflection expresses its full energy as
\[
E(w)=2\iint_{(0,\infty)^2}
\left(\frac{|w(x)-w(y)|^p}{|x-y|^\gamma}
+\frac{|w(x)+w(y)|^p}{(x+y)^\gamma}\right)\,dx\,dy .
\tag{1}
\]
For \(u(x)u(y)\ge0\) the two terms are unaltered by \(u\mapsto v\). For \(u(x)u(y)<0\), the two numerators are exchanged, moving the larger one from the nearer to the farther kernel. In that case the decrease in the integrand inside parentheses is precisely
\[
\big((|u(x)|+|u(y)|)^p-\big||u(x)|-|u(y)|\big|^p\big)
\big(|x-y|^{-\gamma}-(x+y)^{-\gamma}\big)>0 .
\]
In particular (1) proves finite energy of \(v\) and \(E(v)\le E(u)\). By uniqueness \(u=v\). This gives \(u\ge0\) on the whole positive half-line before proving that its minimum is attained anywhere. Equivalently, if a negative point existed, continuity and \(u(1)=1\) would already yield a strict integrated decrease.

## 2. A zero violates the equation at its own location

Fixed-trace minimality and compactly supported smooth variations away from \(\{-1,1\}\) give
\[
\iint_{\mathbb R^2}\frac{J_p(u(x)-u(y))(\psi(x)-\psi(y))}{|x-y|^\gamma}\,dx\,dy=0,\qquad
J_p(z)=|z|^{p-2}z .
\tag{2}
\]
Differentiation is justified by Hölder's inequality in the pair measure, since \(u,\psi\) have finite energy and \(p>1\). The continuous function \(u\) is bounded and has finite energy, hence belongs to \(W^{s,p}_{\mathrm{loc}}\) on the punctured domain and to the requisite \(L^{p-1}_{sp}\) tail class. Therefore (2) gives the viscosity supersolution property by [Korvenpää–Kuusi–Lindgren, J. Math. Pures Appl. 132 (2019), 1–26, DOI 10.1016/j.matpur.2017.10.004](https://doi.org/10.1016/j.matpur.2017.10.004), [arXiv:1605.03455v2 Theorem 1.2 and Definition 3](https://arxiv.org/pdf/1605.03455v2#page=6). The kernel \(|x-y|^{-\gamma}\) is exactly their standard model and \(u\) is its own lower semicontinuous representative.

Suppose \(t_0>0\) is a zero of \(u\), necessarily \(t_0\ne1\). For all small \(r>0\) write \(B_r=(t_0-r,t_0+r)\subset(0,\infty)\setminus\{1\}\). Choose an even integer \(m>\max\{2,sp/(p-1)\}\), independent of \(r\). On \(B_r\) the polynomial \(\phi(t)=-|t-t_0|^m\) touches \(u\) from below at \(t_0\). Its only critical point is \(t_0\) and the gradient and second derivative scale as distance to that point to powers \(m-1\) and \(m-2\). Thus it is in the admissible test class \(C_m^2(B_r)\), including the singular regime \(1<p\le2/(2-s)\). The patched test \(\phi_r\) equals \(\phi\) on \(B_r\) and \(u\) elsewhere. Its pointwise integral at \(t_0\) exists absolutely for fixed \(r\) by \(m(p-1)>sp\) and boundedness away from the test interval. The supersolution condition says
\[
0\le \int_{\mathbb R} J_p(-\phi_r(y))\,|t_0-y|^{-\gamma}\,dy .
\tag{3}
\]

Pair \(y>0\) outside \(B_r\) with \(-y\). Its contribution to (3) is
\[
-u(y)^{p-1}\left(|t_0-y|^{-\gamma}-(t_0+y)^{-\gamma}\right)\le0 .
\]
Choose a closed interval of positive length \(J\) about \(1\), disjoint from a fixed small neighborhood of \(t_0\) and with \(u(y)\ge1/2\) throughout. Its paired contribution is at most \(-\eta\) for a fixed \(\eta>0\), because the kernel difference is strictly positive on \(J\). For \(y\in B_r\) the unpaired contribution from \(-y\) is at most \(2r(2t_0-r)^{-\gamma}\), using \(0\le u(y)\le1\). The patched positive-side contribution is \(2r^{m(p-1)-sp}/(m(p-1)-sp)\). Hence the right side of (3) is bounded above by
\[
-\eta+2r(2t_0-r)^{-\gamma}
+\frac{2r^{m(p-1)-sp}}{m(p-1)-sp},
\]
strictly negative for small \(r\). This contradicts (3). Oddness gives the other strict sign.

## Source boundary and reusable step

Tavakoli's Proposition 5.3 already gives oddness and the bound, and §7 Proposition 7.1 proves the reflected-kernel sign argument after finding a global half-space minimum using a limit at infinity. The article explicitly says it does not have that limit-based route in one dimension. The strict-contact argument above uses that author's reflected sign mechanism and the inherited local viscosity theory. The new return to the missing dimension is (1): in the same fixed-trace problem moving the larger opposite-sign interaction to the farther reflected pair gives nonnegativity by energy minimality, so any putative zero is automatically a legal minimum and there is no search for an attained negative infimum. This comparison only needs a strictly decreasing radial pair kernel and two prescribed odd traces for the nonnegativity step. In the fractional model the actual local equation then gives strictness; the argument yields no limit of \(u\) at infinity. Searches by exact source, author, one-dimensional sign, polarization and antisymmetric maximum principle through journals/preprints, arXiv, Clawrxiv, MathDB, Hexagon and GitHub/Lean did not locate a completed same-contract result. The 2024 Brasco–Prinari–Sk paper gives fractional Morrey extremals and improved regularity, without supplying this strict sign argument in the literature checked.
