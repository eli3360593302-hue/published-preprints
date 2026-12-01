# The sharp single-rate sensitivity of first-passage precision is $1+\sqrt2$

**Independently checked answer**

## Original problem

Decide the original single-edge bound for dimensionless first-passage precision E[T]^2/Var(T), equivalently CV or CV^2, and give the sharp universal magnitude over all finite absorbing continuous-time chains.

Finite absorbing CTMC, almost sure absorption, fixed initial state, strictly positive physical rate under perturbation. Vary one directed edge at a time. Precision is mean squared divided by central variance, and the inverse/square-root conventions follow by exact derivative factors.

[Liang–Bao arXiv:2608.06368v2 §VI paragraph beginning with homogeneity, independently lists first-passage precision as a quantity for which a local unit response may or may not travel. Eqs. (1)–(3) specify the directed-edge log response.](https://arxiv.org/html/2608.06368v2#S6)

## Result

For every finite absorbing continuous-time Markov chain starting in a specified transient state, with almost sure absorption and positive physical rate $k$ on the one directed edge varied, the optimal universal bound is
$$
\left|\partial_{\log k}\log\frac{(\mathbb ET)^2}{\operatorname{Var}T}\right|\le 1+\sqrt2 .
\tag{1}
$$
Both signs can be approached by finite kinetic networks. The same absolute constant holds for $\mathrm{CV}^2$, and the optimal constant for $\mathrm{CV}$ or its inverse is $(1+\sqrt2)/2$. The sensitivities of dimensionless precision sum to zero when summed over all individual rate channels. Even the square-root precision convention therefore fails the mean first-passage time's unit bound.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
