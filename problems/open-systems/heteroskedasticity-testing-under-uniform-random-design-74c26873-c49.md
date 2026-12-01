# Heteroskedasticity testing under uniform random design

**Partial progress**

## Original problem

Fix α>0, 0<β<1/2, and a sufficiently large Hölder-class radius M. In the random-design analogue of Y_i=f(X_i)+V(X_i)^{1/2}ξ_i, i=0,…,n, with random design points X_i in [0,1], unknown f∈H_α(M), and i.i.d. errors ξ_i of mean 0, variance 1, and finite fourth moment, test H_0: V≡σ² for some 0≤σ²≤M against H_1: V∈H_β(M), V≥0, and ||V−V̄1||_{L²([0,1])}≥ε, where V̄=∫_0^1V(x)dx. Does the minimax separation rate squared avoid the fixed-design discretization contribution n^{-2β}—which, for the fixed grid x_i=i/n, appears in ε*(α,β)²≍n^{-4α}+n^{-4β/(4β+1)}+n^{-2β} because the L² functional is approximated from grid-point observations—and, if so, what is the resulting random-design rate?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 6, Discussion; quote: "We expect the n^{-2β} does not persist in a random design setting."](https://arxiv.org/abs/2310.12424)

## Result

When ||R||≤1/2 the equal sign mixture has conditional χ²+1 equal to [det(I−R²)^{-1/2}+det(I+R²)^{-1/2}]/2. This follows by diagonalizing R after whitening and integrating the two Gaussian likelihood ratios coordinatewise. Expanding log(1±u) with u≤1/4 bounds the result by exp(C(tr R²)²), using cosh z≤exp(z²/2) and tr R⁴≤(tr R²)². Consequently on any design event with δ⁴Σ_B D_B² small enough, the full conditional χ² is small and each required operator norm bound holds. Counting two pairs sharing zero, one, or both indices gives
E Σ_B D_B² ≤ C(n^4 b h² + n³ h² + n² h):
the probabilities for fixed disjoint pairs to be close within the same coarse bin sum to O(bh²) by integrating the first location of each pair, shared-vertex pairs have probability O(h²), and a single pair is close with probability O(h). By the choices of b,h, r² n⁴ b h²=O(1), nh=O(1), and r² n² h=O(r^{1−1/(4β)})=O(1) for β≥1/4. Markov shows the bad-design probability, as well as the conditional TV on good designs, can be made as small as needed by decreasing c.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
