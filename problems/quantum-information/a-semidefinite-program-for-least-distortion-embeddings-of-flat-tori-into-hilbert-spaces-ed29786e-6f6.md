# A semidefinite program for least distortion embeddings of flat tori into Hilbert spaces — 5

**Independently checked answer**

## Original problem 1

For every integer n >= 1, every n-dimensional lattice L subset R^n, and every least-distortion Euclidean embedding phi:R^n/L -> H into a Hilbert space, where R^n/L has metric d([x],[y])=min_{v in L}|x-y-v| and V(L)={x in R^n: |x| <= |x-v| for every v in L}, is every pair of distinct points attaining max_{a != b} d(a,b)/||phi(a)-phi(b)||, after a common torus translation and choosing the difference representative y in V(L)\{0}, of the form (0,y) with y the Euclidean center of a face of V(L)?

[Section 9, Discussion and open questions](https://arxiv.org/abs/2210.11952v3)

## Original problem 2

For every integer n >= 1 and every n-dimensional lattice L subset R^n, let L^* = {u in R^n : u^T v is an integer for every v in L}, let V(L) = {x in R^n : |x| <= |x-v| for every v in L}, and let (C,z) be an optimal solution of the paper's least-distortion program, where z in l^1(L^*) satisfies z(u)=z(-u)>=0 and induces the translation-invariant least-distortion embedding phi_z:R^n/L -> l^2(L^*) given by phi_z(x)=(sqrt(z(u)) exp(2 pi i u^T x))_{u in L^*}. Is the set of most contracted representatives M_z = argmax_{x in V(L)\{0}} |x|/||phi_z(x)-phi_z(0)|| always finite?

[Section 9](https://arxiv.org/abs/2210.11952)

## Result

### A strictly interior most-contracted difference in an optimal flat-torus embedding

The Voronoi cell of L is the Cartesian product V(Λ)×[-1/2,1/2], again by separability of squared distances. A face of this product is a product of faces, since the maximizer set of a linear functional splits across factors. The last component of the center of any product face belongs to {−1/2,0,1/2}: the last factor is either an endpoint or an interval symmetric in that coordinate. This holds in particular for the centroid of the face, or the center defined by averaging its vertices. The shortest difference (0,y_*) has last component strictly between 0 and 1/2, and it lies in the interior since 0∈int V(Λ). No other Voronoi representative of that difference can change this conclusion, because its representative is in the interior. This gives the claimed counterexample.

Evidence · Counterexample checked independently within the stated scope.

### Infinitely many most-contracted representatives in an optimal flat-torus embedding

Choose an even smooth cutoff χ valued in [0,1], supported in [-1,1] and equal to 1 on [-1/2,1/2]. We will take a sufficiently large fixed M and then a sufficiently small δ. Let Δ=Mδ² and set

$$
s_t(y)=p_t(y)-c_t y^2,\qquad
 h_{t,\delta}(y)=\chi\!\left(\frac{y-y_t}{\delta}\right)
      \left(s_t(y)+\Delta(1-y^2/y_t^2)\right)
 \quad (0\le y\le 1/2).
$$

Extend h evenly and periodically. The support stays away from 0 and 1/2 and disjoint from the support of b_δ if δ is small uniformly in t. The desired kernel is

$$
H_{t,\delta}(y)=p_t(y)+\Delta(1-b_\delta(y))-h_{t,\delta}(y). \tag{3}
$$

We show that, uniformly in t, it has nonpositive Fourier coefficients outside zero, a finite positive Lipschitz square, and the lower bound

$$
H_{t,\delta}(y)\ \ge\ (c_t+\Delta/y_t^2)y^2\quad (0\le y\le 1/2),
 \qquad \text{equality when } |y-y_t|\le \delta/2. \tag{4}
$$

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
