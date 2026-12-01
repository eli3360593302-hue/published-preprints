# The common-descendant law of adjacent roots

[Research question card](../../../problems/open-systems/the-common-descendant-law-of-adjacent-roots-8de1e077-dd7.md)

## Original problem

For each fixed integer d≥2, determine whether n^{-(d−1)/d}|D_n∩D_{n+1}| converges in distribution and identify the limiting law, where D_i consists of vertices reachable from i by directed paths in the same recursive d-DAG.

Each j≥2 chooses d arrows independently and uniformly from [j−1], with replacement. The adjacent roots are in one growth coupling; normalize by n. The original question also asks convergence of the expectation and its constant.

[Fabian Burghart, arXiv:2606.30475v1 §1 question (i); antecedent Svante Janson, RSA 64(3), 768–803, Problem 9.7 (p.798), DOI 10.1002/rsa.21195 for d=2.](https://arxiv.org/abs/2606.30475v1)

## Result

Put b_j=(j+1)...(j+d-1) and W_j=b_jY_j. Then b_{j-1}(1+(d-1)/j)=b_j. The conditional mean loss of W between j and j-1 is nonnegative and at most C W_j^2/j^{d+1}: the loss is b_{j-1}d times E Z_j-P(Z_j>=1), bounded by b_{j-1} d E[Z_j(Z_j-1)]/2. Its conditional difference variance is at most C j^{d-2} W_j: -Z_j+d I_j changes by at most d on replacing one Bernoulli bit, and the resampling inequality gives variance <=C Y_j/j before multiplying by b_{j-1}^2. Here and below C may depend on d. Consequently E W_j=O(n^{d-1}) uniformly. Conditional squared means are at most W_j^2 because 0<=E(W_{j-1}|F_j)<=W_j; summing the variances gives E W_j^2=O(n^{2d-2}) uniformly. In particular P(I_j=1)<= C n^{d-1}/j^d.

## Proof and verification

Janson, [Problem 9.7](https://arxiv.org/html/2302.12467v2#S9.SS2), asks the distributional question for d=2. Burghart, [§1 question (i), Theorem 2](https://arxiv.org/html/2606.30475v1#S1), treats all fixed d>=2 and proves the first-moment asymptotics. In the same shared graph each j>=2 chooses d independent uniform targets in [j-1]. Let D_j consist of reachable vertices. Including the starting vertices only affects counts by O(1).

Write s=n^{(d-1)/d}, let G_1,G_2 be independent unit-scale gamma variables of shape d/(d-1), and set K_d=(d-1)^{1/d} pi/(d sin(pi/d)). Then

    |D_n intersect D_{n+1}|/s
      => K_d (G_1^{1/d}+G_2^{1/d}-(G_1+G_2)^{1/d}).              (1)

The two marginal sizes and the union converge jointly to K_d times G_1^{1/d}, G_2^{1/d} and (G_1+G_2)^{1/d}, respectively. The last seed uses the *same* two Gamma variables. All fixed positive moments of the intersection converge.

## Shared frontier

Condition on n+1 not having a direct edge to n, whose complement has probability at most d/n. The d targets of each top vertex are now independently uniform in [n-1], and the lower graph is unchanged. For each of the three explorations (two individual and their union), reveal edges in descending order only at the moment their endpoint may equal the current vertex. If Y_j is its active edge count into [j] and Z_j the number arriving at j, then, for j>=2,

    Z_j | F_j ~ Bin(Y_j,1/j),  I_j=1_{Z_j>=1},
    Y_{j-1}=Y_j-Z_j+d I_j.                                      (2)

The starting Y_{n-1} is d,d,2d, respectively. The filtration here is internal to each exploration, and no independence is asserted once the sets share graph vertices. The explored counts are sums of I_j plus at most three boundary vertices.

Put b_j=(j+1)...(j+d-1) and W_j=b_jY_j. Then b_{j-1}(1+(d-1)/j)=b_j. The conditional mean loss of W between j and j-1 is nonnegative and at most C W_j^2/j^{d+1}: the loss is b_{j-1}d times E Z_j-P(Z_j>=1), bounded by b_{j-1} d E[Z_j(Z_j-1)]/2. Its conditional difference variance is at most C j^{d-2} W_j: -Z_j+d I_j changes by at most d on replacing one Bernoulli bit, and the resampling inequality gives variance <=C Y_j/j before multiplying by b_{j-1}^2. Here and below C may depend on d. Consequently E W_j=O(n^{d-1}) uniformly. Conditional squared means are at most W_j^2 because 0<=E(W_{j-1}|F_j)<=W_j; summing the variances gives E W_j^2=O(n^{2d-2}) uniformly. In particular P(I_j=1)<= C n^{d-1}/j^d.

Let k=floor(n/log n) and Xi_i=W^i_k/n^{d-1}, i=1,2,U. Couple the two shared explorations to independent ones down through j=k+1, stopping the coupling at the first common discovered vertex. Up to that time the outgoing edges of newly visited vertices use independent previously unseen arrays. The probability of a stop is bounded by the sum of products of the two independent hit probabilities, at most O(n^{2d-2} k^{1-2d})=o(1). Until a stop each frontier edge has a distinct source from edges in the other frontier (coinciding *unrevealed targets* do not change this count). The union frontier at k therefore adds the two counts with probability 1-o(1). Janson §8 (8.24) gives the one-root early seed with law (d-1)G, so

    (Xi_1,Xi_2,Xi_U) => (d-1)(G_1,G_2,G_1+G_2).                 (3)

## The late count retains its own seed

For (2) starting with either d or 2d edges and Xi=W_k/n^{d-1}, we show

    X/s - [pi/(d sin(pi/d))] Xi^{1/d} -> 0 in probability,       (4)

where X is its reached count. This is the quantitative response to a specified early frontier and holds on the original space of that recursion.

For j=floor(Ts), T fixed, the difference of the centred martingale parts from k down to j has variance O(n^{d-1}k^{d-1})=o(n^{2d-2}) by the conditional bounds above. The expected accumulated mean loss is O(n^{2d-2}/(Ts)^d)=O(n^{d-1}/T^d). Thus W_j/n^{d-1}-Xi tends to zero in probability in the iterated limit n then T to infinity. All these normalized frontiers are uniformly tight. The expected count above Ts is at most C s T^{1-d}+O(1) by the hit-probability bound.

For fixed 0<a<T, consider the interpolation of y(j/s)=Y_j/s on this interval. The martingale noise of the scaled Euler increments is o_p(1) uniformly by Doob's inequality: its total variance is O(1/s), since E(Y_j/j)<=C n^{d-1}/j^d and j>=as. The supremum of W_j/n^{d-1} is tight by the nonnegative supermartingale maximal inequality, which bounds y on [a,T] with arbitrarily high probability independently of n. On bounded sets the binomial drift in (2) agrees with -y/t+d(1-exp(-y/t)) up to O(1/s) in the unscaled increment. It is Lipschitz in y for t>=a. Summing the discretization errors and using discrete Gronwall (after subtracting the cumulative martingale noise) gives uniform o_p(1) difference from the backward ODE with the same terminal value at t_n=floor(Ts)/s:

    y'(t)=y/t-d(1-exp(-y/t)),
    y(t)=t log(1+H/t^d),  H=t_n^d (exp(Y_{floor(Ts)}/floor(Ts))-1).

The solution follows by differentiating log(exp(y/t)-1) when y>0; H=0 covers the zero solution. Its values on [a,T] are uniformly bounded for bounded terminal values.

For I_j the normalized centred noise is also o_p(1), as the total variance is O(1/s). Summing the conditional means and using the displayed solution shows that the normalized count on [a,T] is int_a^T H/(H+t^d) dt+o_p(1). By b_j/j^{d-1}->1 and s^d=n^{d-1}, H is T^d(exp((W_j/n^{d-1})/T^d)-1)+o_p(1) for fixed T. On bounded w>=0, T^d(exp(w/T^d)-1)=w+O(T^-d), so H-Xi is negligible in the same iterated limit. The omitted lower count divided by s is <=a+O(1/s). On a bounded set of H the tails of the limiting integral are <=a+C T^{1-d}. Its full value is pi H^{1/d}/(d sin(pi/d)) by scaling and the beta integral. Tightness and continuity give (4).

Apply (4) to the three marginal processes; their approximation errors vanish jointly by a union bound without importing independence after the first shared vertex. Equation (3) and inclusion-exclusion give (1). Uniform integrability of any desired positive power follows by bounding by a single-root count and using Janson Theorem 1.4 at a strictly higher moment on the original unconditioned space. The gamma mean formula for (1) is exactly Burghart (6).

## Source comparison

Burghart's arXiv Extended Theorem 2 and [AofA proceedings](https://doi.org/10.4230/LIPIcs.AofA.2026.7) give the first moment. Janson Theorem 9.4 gives marginal asymptotic independence, not the coupling of the union. Janson §10.1 changes the number of bottom roots and is not the present 2d-edge union at the top. This result combines the shared early frontier with the matching late count response before inclusion-exclusion. A bounded search of authors, titles, successor articles and code repositories found no same-scope limit law.
