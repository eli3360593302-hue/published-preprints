# The Gaussian tropical rule of signs in every degree

**Independently checked answer**

## Original problem

For every nonzero finite real polynomial P=Σa_kx^k, are its positive and its negative real-root counts each at most the corresponding essential tropical root count of max_k(k ξ + ln|a_k| − k²)? Count original real roots with multiplicity; count positive tropical pairs by sign changes of a_k, negative by sign changes of (−1)^k a_k, along all supported indices on the weighted upper hull in increasing order, including supported collinear ties.

w_k=e^(−k²) exactly, all degrees, all real signed coefficients, omitted zero coefficients and nonzero roots only. Analyze both signs separately. The original definition counts a positive-negative essential pair on both sides.

[Forsgård–Novikov–Shapiro, Conjecture 12 and (7); source Definition of essential roots pp. 2–3; arXiv:1510.03257 and IMRN doi:10.1093/imrn/rnw118.](https://arxiv.org/html/1510.03257#Thmconjecture12)

## Result

The Gaussian tropical rule of signs in every degree.

**Theorem.** For any nonzero real polynomial $P(x)=\sum_k a_k x^k$, its numbers of strictly positive and strictly negative roots, counted with multiplicity, are respectively bounded by the corresponding numbers of essential tropical roots of

$$
\max_{a_k\ne0}\{k\xi+\log|a_k|-k^2\}.
$$

The tropical sign convention is exactly that in Conjecture 12. Supported collinear points on the upper hull may even be discarded for this upper bound.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
