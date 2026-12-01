# Fixed-point-forest depth: exponential rate and prefix-dependent upper bound

**Partial progress**

## Original problem

Determine the leading asymptotic of the expected number of steps from a uniform random permutation to the base of its component in the fixed-point forest.

Uniform permutation in S_n, exact repeat move-to-own-position on current first letter, stopped at first front 1, n→∞. Original follow-up fluctuation sentence is separate from the stated mean target.

[JSS EJP 22 no.18 Question 6.2 printed p.24; original earlier McKinley A Problem in Card Shuffling 2015 §5 physical pp.20–21.](https://arxiv.org/pdf/1605.09777v3#page=24)

## Result

Let $F(A)$ be the time until the marker is at the front. For $m=0$ it is zero. If $m\ge1$, let $M$ be the maximum of the active labels, initially at position $j$ in $A$. The interval before the first time $M$ is at the head is the same projected problem with stop marker $M$ and the $j-1$ labels initially preceding it. The state evolution up to this stop depends only on those preceding labels, because for any move, the true position of a marker is reduced by one exactly when the moved label lands at or beyond its current position. Its own face value is never inspected until it reaches the front. Hence the waiting time is at most $2^{j-1}-1$ by induction. When $M$ is played it leaves the active list, since $M\ge m+1$ for $m$ distinct labels all at least two. This gives one additional step and then an active list of $m-1$ labels. Induction thus proves the pointwise bound

$$
F(A)\le 2^{j-1}+2^{m-1}-1\le2^m-1.
 \tag{2}
$$

In a uniform permutation the active length $J=\pi^{-1}(1)-1$ is uniform on $0,\ldots,n-1$, so averaging (2) gives the right side of (1). McKinley already proved the global maximum $2^{n-1}-1$; the sharper dependence on the position of the actual 1 is what gains $n$ in its average. The max-split proof uses the same type of marker substitution as her Theorem 15, but makes the bound uniform for arbitrary distinct labels in a prefix.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
