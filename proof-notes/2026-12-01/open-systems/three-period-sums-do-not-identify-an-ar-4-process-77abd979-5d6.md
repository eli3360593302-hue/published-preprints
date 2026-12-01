# Three-period sums do not identify an AR(4) process

[Research question card](../../../problems/open-systems/three-period-sums-do-not-identify-an-ar-4-process-77abd979-5d6.md)

## Original problem

For all positive integer AR order p and aggregation length q satisfying Assumptions 1–4, the law of the sequence of disjoint q-block sums y_t=Σ_{j=0}^{q−1} x_{tq−j} identifies exactly both the real latent AR(p) coefficient vector φ and its Gaussian innovation variance v>0.

Stable φ roots λ_i reciprocal to zeroes of AR polynomial |λ_i|<1, nonzero terminal coefficient (all λ_i≠0), distinct λ_i^q and iid N(0,v) innovations. Equal observed law means all second-order autocovariances in this centered Gaussian model. Flow sum is fixed. Snapshot observation is Conjecture 1.

[Marko Mlikota, version dated 2026-09-10, Conjecture 2 p.2, eqs. (1),(3), Assumptions 1–4, Proposition 7 and Appendix A.4.](https://arxiv.org/abs/2608.13224v2)

## Result

Three-period sums do not identify an AR(4) process.

The conjecture is false at $p=4,q=3$. The two certified stable real AR(4) models have distinct coefficient vectors and positive, different innovation variances. Each has four different nonzero cubed roots. The corresponding complete stationary Gaussian laws of the sampled flow process coincide.

## Proof and verification

**Original question.** Marko Mlikota, [arXiv:2608.13224v2, Conjecture 2, p. 2](https://arxiv.org/pdf/2608.13224v2#page=3), asks for exact identification of the stable real Gaussian AR parameters and innovation variance from consecutive, nonoverlapping \(q\)-period sums. Assumptions 1–4 require nonzero roots of the true order, pairwise different \(q\)-th powers, and independent identically distributed centered Gaussian innovations with positive variance. The explicit prior cases in Proposition 7 include \(q=2\) and odd \(q\) with real roots.

**Scope.** The conjecture is false at \(p=4,q=3\). The two certified stable real AR(4) models have distinct coefficient vectors and positive, different innovation variances. Each has four different nonzero cubed roots. The corresponding complete stationary Gaussian laws of the sampled flow process coincide.

## 1. Exact observables and the relation among their residues

Let \(P(z)=\prod_{i=1}^4(1-\lambda_i z)\), where the multiset of roots in this parameterization is invariant under conjugation and \(0<|\lambda_i|<1\); assume \(\mu_i=\lambda_i^3\) are pairwise distinct. The innovations have variance \(v\). The high-frequency autocovariances are coefficients in the Laurent expansion of
\[
\frac{v}{P(z)P(z^{-1})}.
\]
Indeed \(1/P\) is the causal transfer function with exponentially summable coefficients. At an outer simple pole \(1/\lambda_i\), the partial fraction \(K_i/(1-\lambda_i z)\) has coefficient
\[
K_i=\frac{v}{\displaystyle\prod_{j\ne i}(1-\lambda_j/\lambda_i)
                      \prod_j(1-\lambda_j\lambda_i)}.
\tag{1}
\]
The rational function tends to zero at infinity, and partial fractions from its inner poles contribute only negative powers in the annulus containing the unit circle. Hence the high-frequency covariance \(\gamma_X(h)=\sum_i K_i\lambda_i^h\) for \(h\ge1\). For the flow \(Y_t=\sum_{r=0}^{2}X_{3t-r}\), every high-frequency lag in a positive output lag is positive. The corresponding formula is
\[
\begin{aligned}
\gamma_Y(h)&=\sum_i L_i\mu_i^h,\qquad h\ge1,\\
L_i&=K_i(1+\lambda_i+\lambda_i^2)(1+\lambda_i^{-1}+\lambda_i^{-2})
      =\frac{(1-\mu_i)^2}{\mu_i}\,R_i,\qquad
R_i=\frac{\lambda_i K_i}{(1-\lambda_i)^2}.
\end{aligned}
\tag{2}
\]
Both models below take \(v=P(1)^2\). This makes the zero-frequency value of the flow spectrum equal to 3. To see this, sum the exact double finite sum for \(\gamma_Y(h)\) over all integer \(h\). For each fixed index \(r\in\{0,1,2\}\), the integers \(3h+r-s\) range over every integer once as \((h,s)\) runs over \(\mathbb Z\times\{0,1,2\}\). Absolute convergence gives \(\sum_h\gamma_Y(h)=3\sum_h\gamma_X(h)=3v/P(1)^2=3\).

The rational flow spectrum also tends to zero at complex infinity. For a direct check, define \(\rho(w)=\prod_i(1-\mu_i w)\). Filtering \(Y\) by \(\rho\) at the sampled rate amounts to filtering \(X\) by \(\rho(z^3)\) before sampling. Since \(\rho(z^3)/P(z)=\prod_i(1+\lambda_i z+\lambda_i^2 z^2)\) has degree 8, the composed filter on the high-frequency innovations of \(Y\) after this operation is
\[
d(z)=(1+z+z^2)\rho(z^3)/P(z)
\]
of degree 10. The filtered sampled sequence has covariance zero beyond three sampled lags, since two impulse windows of length 11 shifted by \(3h\) do not meet for \(|h|\ge4\). Therefore the flow spectrum is \(N(w)/[\rho(w)\rho(w^{-1})]\), with \(N\) Laurent of degree at most 3 on each side. As \(\deg\rho=4\), this tends to zero at infinity.

Compare two models with the same ordered \(\mu_i\) and with the above normalization. In differences, write \(\delta \gamma_0=\gamma_Y(0)-\gamma_{\widetilde Y}(0)\) and \(\delta L_i=L_i-\widetilde L_i\). The two conditions just proved give
\[
\delta\gamma_0+2\sum_i\frac{\mu_i}{1-\mu_i}\delta L_i=0,\qquad
\delta\gamma_0-\sum_i\delta L_i=0.
\tag{3}
\]
For the second equality, the positive- and negative-lag geometric series in (2) extend to \(\mu_i w/(1-\mu_i w)+\mu_i w^{-1}/(1-\mu_i w^{-1})\), tending to \(-1\) at infinity. Combining (2) and (3) yields the exact real relation
\[
\sum_i(\mu_i^{-1}-\mu_i)\,\delta R_i=0 .
\tag{4}
\]

## 2. An exact stationary pair from three equations

Put \(\omega=(-1+i\sqrt3)/2\), \(a=x+iy\), and \(b=z+i c\) with \(c=0.9444090821321931\) exact. The ordered root lists are
\[
(a,b,\bar a,\bar b),\qquad
(\omega^2a,\omega b,\overline{\omega^2a},\overline{\omega b}).
\]
They have the same ordered cubes \(\mu\). For each list choose its own \(v=P(1)^2\) (strictly positive because the modulus of every root is smaller than 1). The quantities \(R_1,R_2\) are evaluated using (1)–(2) with this normalization. Set
\[
F(x,y,z)=(\Re\delta R_1,\Im\delta R_1,\Re\delta R_2).
\]
The appendix certifies a zero of \(F\) in the closed max-norm ball \(B=[m-r,m+r]\), with
\[
m=(0.09713136642141687585,\ 0.40597820038146243405,\ 0.10233643655288054070),\qquad r=10^{-9}.
\]
On this entire ball, all roots have moduli between \(0.4\) and \(0.97\), the four cubes have pairwise distances greater than \(0.1\), and the imaginary part of each cube has magnitude greater than \(0.05\). The interval check also verifies \(|a-\omega^2a|>0.6\). The cube matching is unique, so this last inequality forbids equal coefficient vectors. The two innovation variances belong to \((2.76,2.78)\) and \((4.27,4.29)\), respectively.

At the zero of \(F\), conjugation gives \(\delta R_1=\delta R_3=0\) and \(\delta R_2=i s,\ \delta R_4=-i s\) for some real \(s\). Equation (4) then reads \(-2s\,\Im(\mu_2^{-1}-\mu_2)=0\). Since \(\Im(\mu_2^{-1}-\mu_2)=-(1+|\mu_2|^{-2})\Im\mu_2\ne0\), this forces \(s=0\). By (2) all positive-lag covariances coincide. Equation (3) recovers equality at lag zero and stationarity supplies negative lags. The centered Gaussian process law is determined by this covariance sequence. This is an observational equivalence with both the autoregression vector and innovation variance different.

## 3. Verification and scope of the computation

The appendix uses complex rectangular ball arithmetic and interval differentiation in the three real inputs. All variables being differentiated are real, so the conjugation rule is \(\partial_j\bar f=\overline{\partial_j f}\). The printed bounds use 160-bit Arb with python-flint 0.9.0. For the exact decimal matrix \(C\) encoded in the appendix, the checks bound \(\|CF(m)\|_\infty<10^{-20}\) and \(\|I-CD F(x)\|_\infty<10^{-5}\) throughout \(B\). Strict interval comparisons give these rational upper bounds. At the center the latter bound implies \(CD F(m)\) is invertible, so \(C\) is invertible. The map \(G(x)=x-CF(x)\) is a strict contraction on \(B\) and maps it to itself, since \(\|G(x)-m\|\le10^{-5}r+10^{-20}<r\). Its fixed point is an exact zero of \(F\). Division checks cover every denominator throughout \(B\). No decimal candidate is treated as an exact zero.

**Prior and transfer.** [Mlikota v2](https://arxiv.org/pdf/2608.13224v2) Proposition 7(i) supplies the identified-set conditions (lag zero and all filtered residues); the proof here derives the three-equation representation from the projected numerator degree and certifies an actual nontrivial solution. The candidate lies outside the explicitly proved cases in Proposition 7(ii)–(iv). It concerns the flow channel, distinct from Conjecture 1's direct subsampling. Exact identifier, title, author, and public repository searches found neighboring aggregation results and the author's numerical tests, with no solution covering this counterexample. A reusable implication is that a sampled numerator of degree at most \(p-1\) and a matched low-frequency gain force the two linear relations (3) on residue changes.

## Appendix. Executable interval certificate

Copy the block to a Python file and run it with Python and python-flint 0.9.0. The block uses no external data or solution finder.

```python
from functools import reduce
from operator import mul
from flint import acb, arb, ctx

ctx.prec = 160
N = 3
ZERO = (acb(0),) * N


class Jet:
    def __init__(self, value, derivative=ZERO):
        self.value = acb(value)
        self.derivative = derivative

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Jet) else Jet(value)

    def __neg__(self):
        return Jet(-self.value, tuple(-a for a in self.derivative))

    def __add__(self, other):
        other = self.coerce(other)
        return Jet(self.value + other.value, tuple(a+b for a,b in zip(self.derivative, other.derivative)))

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other) + (-self)

    def __mul__(self, other):
        other = self.coerce(other)
        return Jet(self.value * other.value, tuple(a*other.value + self.value*b for a,b in zip(self.derivative, other.derivative)))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.coerce(other)
        assert not other.value.contains(0)
        quot = self.value / other.value
        return Jet(quot, tuple((a-quot*b)/other.value for a,b in zip(self.derivative, other.derivative)))

    def conjugate(self):
        return Jet(self.value.conjugate(), tuple(a.conjugate() for a in self.derivative))


def product(items):
    return reduce(mul, items, Jet(1))


I = acb(0, 1)
omega = acb(-arb(1)/2, arb(3).sqrt()/2)
height = arb('0.9444090821321931')


def roots(values):
    x, y, z = (Jet(u, tuple(acb(i == j) for j in range(N))) for i,u in enumerate(values))
    a, b = x+y*I, z+Jet(acb(0, height))
    shifted_a, shifted_b = a*(omega*omega), b*omega
    return ((a, b, a.conjugate(), b.conjugate()),
            (shifted_a, shifted_b, shifted_a.conjugate(), shifted_b.conjugate()))


def residues(nodes):
    p_at_one = product(1-w for w in nodes)
    return [u*p_at_one*p_at_one / ((1-u)*(1-u) *
            product(1-w/u for j,w in enumerate(nodes) if j != k) *
            product(1-u*w for w in nodes)) for k,u in enumerate(nodes[:2])]


def evaluate(values):
    orig, shifted = roots(values)
    old, new = residues(orig), residues(shifted)
    a, b = old[0]-new[0], old[1]-new[1]
    return ([a.value.real, a.value.imag, b.value.real],
            [[z.real for z in a.derivative], [z.imag for z in a.derivative],
             [z.real for z in b.derivative]])


center = [arb('0.09713136642141687585'), arb('0.40597820038146243405'),
          arb('0.10233643655288054070')]
radius = arb('0.000000001')
box = [a+arb(0, radius) for a in center]
preconditioner = [
    [arb('-0.382117040807338087'), arb('-1.46867746669174863'), arb('0.0206821605138469974')],
    [arb('0.474553701325917693'), arb('-0.935578188796653828'), arb('0.00506921858277119619')],
    [arb('1.58299381092588828'), arb('0.781174642425736733'), arb('0.00551715065400512632')],
]

f, _ = evaluate(center)
_, jacobian = evaluate(box)
for i in range(N):
    c = preconditioner[i]
    displacement = abs(sum(c[k]*f[k] for k in range(N)))
    contraction = sum(abs(int(i == j)-sum(c[k]*jacobian[k][j] for k in range(N)))
                      for j in range(N))
    print('step, derivative row bound=', displacement.abs_upper(), contraction.abs_upper())
    assert displacement < arb('1e-20')
    assert contraction < arb('1e-5')

orig, shifted = roots(box)
for nodes in (orig, shifted):
    for u in nodes:
        assert arb('0.4') < abs(u.value) < arb('0.97')
powers = [u.value*u.value*u.value for u in orig]
for i, p in enumerate(powers):
    assert abs(p.imag) > arb('0.05')
    for j in range(i):
        assert abs(p-powers[j]) > arb('0.1')
assert abs(orig[0].value-shifted[0].value) > arb('0.6')
for nodes, lo, hi in ((orig, '2.76', '2.78'), (shifted, '4.27', '4.29')):
    p_at_one = product(1-u for u in nodes).value.real
    variance = p_at_one*p_at_one
    print('innovation variance:', variance)
    assert arb(lo) < variance < arb(hi)
print('contraction, viability and exact observational-equivalence conditions certified')
```
