# Fixed cubic and higher coefficient damping decreases nonreal zeros

[Research question card](../../../problems/paths-and-posets/fixed-cubic-and-higher-coefficient-damping-decreases-nonreal-zeros-fcdd610b-541.md)

## Original problem

Does the diagonal multiplier with γₖ=exp(−kᵖ) satisfy Zc(Tγ f)≤Zc(f) for every real polynomial f, for each integer p≥3?

Integer p≥3, all k≥0, amplitude exactly one, all real finite polynomials. Zc counts nonreal roots with multiplicities.

[§2.2 Problem 20, p. 6, with #18 definition. Related Fischer/Cardon zero-sector problem is distinct.](https://aimath.org/WWN/polyaschurlax/polyaschurlax.pdf)

## Result

**Theorem.** For every integer $p\ge 3$ and every nonzero real polynomial $P(x)=\sum a_kx^k$, the number of nonreal zeros of $\sum e^{-k^p}a_k x^k$ is at most the number for $P$. In fact neither of the counts of strictly positive and strictly negative roots decreases. Zeros at the origin retain their multiplicity.

## Proof and verification

**Original problem.** [AIM Pólya–Schur–Lax workshop report, Problem 20, p. 11](https://aimath.org/pastworkshops/polyaschurlaxrep.pdf#page=11); identical as [Problem 11 in the edited compilation](https://www.aimath.org/WWN/polyaschurlax/compilation.pdf#page=3). The cubic case also appears in [Craven–Csordas, Problem 4.8(a), p. 26](https://math.hawaii.edu/~tom/mathfiles/czdssurvey.pdf#page=26). All roots in counts below carry multiplicity.

**Theorem.** For every integer \(p\ge 3\) and every nonzero real polynomial \(P(x)=\sum a_kx^k\), the number of nonreal zeros of \(\sum e^{-k^p}a_k x^k\) is at most the number for \(P\). In fact neither of the counts of strictly positive and strictly negative roots decreases. Zeros at the origin retain their multiplicity.

We prove a uniform weighted tropical sign rule and then convert its sign variations to actual output roots.

## 1. A uniform weighted tropical sign rule

Let \(w_k>0\) satisfy
\[
 2\log w_k-\log w_{k-1}-\log w_{k+1}\ge 4
 \quad(k\ge 1).
 \tag{1}
\]
Let \(v_0<\cdots<v_s\) be the vertices of the upper polygonal hull of \((k,\log(w_k|a_k|))\) over the nonzero coefficients. Interior collinear points of an edge need not be included. The smallest and largest supported indices are vertices. For a single supported index the rule is trivial, so assume \(s\ge1\). We show that the number of strictly positive zeros of \(P\) is at most the number \(m\) of sign changes of \((a_{v_0},\ldots,a_{v_s})\).

For every sign-changing gap \((v_i,v_{i+1})\), place a separator at its midpoint \(r_i=(v_i+v_{i+1})/2\). Let \(B(y)\) be the polynomial \(\prod_i(y-r_i)\) over these \(m\) separators, with the empty product equal to 1. The values \(a_vB(v)\) over the vertices have the same nonzero sign. Indeed \(B(v_i)\) and \(B(v_{i+1})\) have opposite signs exactly for selected gaps. Put \(Q(x)=\sum a_kB(k)x^k\). For arbitrary real \(r\) and \(x>0\),
\[
 (x\partial_x-r)F(x)=x^{r+1}\frac{d}{dx}[x^{-r}F(x)] .
\]
If a nonzero \(F\) has \(z\) positive zeros counted with multiplicity, this operation leaves at least \(z-1\), provided the output is nonzero. This follows from one fewer count at each distinct zero and one zero in every interval between consecutive distinct zeros. The extreme support indices are never separators, so no intermediate polynomial vanishes identically. Thus \(Q\) has at least \(Z_+(P)-m\) positive roots. It remains to show \(Q\) has none.

Fix consecutive vertices \(u<v\), let \(L=v-u\), and take an integer \(u<k<v\). Set \(\theta=(k-u)/L\) and \(d_k=(k-u)(v-k)\). If \(a_k=0\) it contributes nothing. Otherwise, by the upper hull and the discrete concavity of \(\log w_j+2j^2\) on the gap, 
\[
 |a_k|\le |a_u|^{1-\theta}|a_v|^\theta e^{-2d_k}.
 \tag{2}
\]
Here discrete concavity implies the value is on or above its chord, and \((1-\theta)u^2+\theta v^2-k^2=d_k\).

We need a joint amplification bound for all separators. If this gap itself has a separator, the ratio of its absolute factor at \(k\) to the geometric interpolation of that factor at the endpoints is
\[
 \frac{|k-(u+v)/2|}{L/2}\le 1.
\]
It remains to bound the factors for separators outside \([u,v]\). Any two separators are at least one unit apart, since their gaps have disjoint interiors and integer endpoints. All separators on the left are \(\le u-1/2\), and all on the right are \(\ge v+1/2\). Write \(H(j)=\sum_{r\notin[u,v]}\log|j-r|\), over the selected outside separators. At any integer \(u<j<v\) the distances to successive separators on either side are at least \(3/2,5/2,\ldots\). Consequently
\[
\begin{split}
2H(j)-H(j-1)-H(j+1)
 &=\sum_{r\notin[u,v]}-\log(1-|j-r|^{-2})\\
 &\le 2\sum_{a=0}^\infty \log\frac{(a+3/2)^2}{(a+1/2)(a+5/2)}
 = 2\log 3.
\end{split}
\tag{3}
\]
The product through \(a=M\) is \(3(M+3/2)/(M+5/2)\) and tends to 3. Thus \(H(j)+(\log 3)j^2\) is discretely convex, so its value at \(k\) lies on or below the chord. Including the optional factor from this gap, the bound is
\[
 |B(k)|\le |B(u)|^{1-\theta}|B(v)|^\theta e^{(\log 3)d_k}.
 \tag{4}
\]
The same bound holds if \(k\) itself is a separator and the left side is zero.

For \(x>0\), denote \(A_v=|a_v B(v)|x^v\) at every vertex. Combining (2) and (4), with \(q=3e^{-2}<1/2\), yields
\[
 |a_kB(k)|x^k\le q^{d_k} A_u^{1-\theta}A_v^\theta
 \le q^{d_k}(A_u+A_v).
 \tag{5}
\]
For every gap of width \(L\ge2\), the exponent \(d_k\) is at least \(L-1\). Hence the whole gap contributes at most \((L-1)q^{L-1}(A_u+A_v)\le q(A_u+A_v)\). The last inequality follows from the ratio \((h+1)q/h\le2q<1\) for \(h\ge1\). A gap of width one contributes zero. Summing (5) over all gaps gives total magnitude of all omitted monomials at most \(2q\sum_v A_v\), since each vertex bounds at most two gaps. All vertex monomials have common sign and total magnitude \(\sum_v A_v>0\). Since \(2q<1\), \(Q(x)\) is nonzero for every \(x>0\). This proves the weighted tropical rule. For negative roots, use \(P(-x)\), which has the same weighted hull and vertex signs \((-1)^v a_v\).

## 2. Convert every variation to an output zero

Take \(w_k=e^{-k^p+k^2}\). For integer \(p\ge3\) and \(k\ge1\),
\[
 (k+1)^p+(k-1)^p-2k^p
 =2\sum_{\substack{j\text{ even}\\2\le j\le p}}\binom pj k^{p-j}
 \ge p(p-1)k^{p-2}\ge 6.
\]
Thus (1) holds. At each upper hull vertex \(v\), there is a finite positive \(x_v\) at which \(w_v|a_v|x_v^v\) is maximal among the monomials in absolute value, including for the extreme vertices. These \(x_v\) are nondecreasing with \(v\): for \(u<v\), dominance at \(u\) and then at \(v\) gives \(x_u^{v-u}\le w_u|a_u|/(w_v|a_v|)\le x_v^{v-u}\). At the point \(y_v=x_v e^{2v}\), the ratio of the absolute \(k\)-th output term to the \(v\)-th is at most
\[
 \frac{w_k|a_k|x_v^k}{w_v|a_v|x_v^v}\,
 e^{-k^2+v^2+2v(k-v)}\le e^{-(k-v)^2}.
\]
The sum for \(k\ne v\) is at most \(2\sum_{h\ge1}e^{-h^2}\le 2e^{-1}/(1-e^{-3})<1\); use \(h^2\ge1+3(h-1)\) and \(e>8/3\). Therefore the sign of the output at \(y_v\) is the sign of \(a_v\). The \(y_v\) are strictly increasing, and every change forces a zero in a distinct open interval. By Section 1, the output positive-root count is therefore at least \(Z_+(P)\). Applying the same argument to \(P(-x)\) gives the negative-root count since this substitution commutes with the coefficient operator. The supports agree, so both the degree and the multiplicity at zero agree. The theorem follows.

## 3. Relation to prior work

[Forsgård–Novikov–Shapiro, arXiv:1510.03257, Theorems 10, 32 and 33 and its generalized Rolle step](https://arxiv.org/html/1510.03257) provide a degree-dependent sufficient curvature for the tropical rule, a conversion via central indices, and a conditional answer to the present problem using the different conjecture that \(e^{-k^2}\) is a real-to-tropical root preserver. They establish that latter assertion through degree four. We keep their division into a tropical count and a central-index lower count. The new step uses midpoints in sign-changing gaps, bounds the second differences of the product of all outside factors by the telescoping product (3), and compares each hidden monomial to its own adjacent weighted vertices. This gives the sufficient curvature four uniformly in degree. The result does not require, or settle, their Gaussian conjecture with curvature two.

The [small-amplitude cubic family counterexample and Lean certificate](https://itsdavis.com/solved-conjectures/results/cardon-zero-sector/proof/) concerns a different amplitude and a sector question; it does not refute the fixed-amplitude theorem. No lower bound on the optimum uniform curvature is claimed here.
