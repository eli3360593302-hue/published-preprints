# Unique optimal coloring of $G(n,1/2)$ does not hold a.a.s.

[Research question card](../../../problems/graphs-and-geometry/unique-optimal-coloring-of-g-n-1-2-does-not-hold-a-a-s-a96f3bcb-9cf.md)

## Original problem

A graph G is uniquely colorable if it has only one optimal coloring up to permutation of the colors, i.e. only one partition of V(G) into χ(G) independent sets. Question (verbatim structure): is it false that G(n,1/2) is uniquely colorable asymptotically almost surely? Literal reading: is it not the case that P(G(n,1/2) is uniquely colorable)→1. Natural strong reading: does P(G(n,1/2) has at least two optimal partitions)→1 (a.a.s. not uniquely colorable)? A resolution should say which reading it settles (the strong reading implies the literal one).

Erdős–Rényi G(n,1/2); colorings counted as unlabeled partitions into χ(G) independent sets.

[Section "Graphs, Hypergraphs, Set Systems, Designs", bullet on uniquely colorable graphs (☺, Cooper's own problem)](https://people.math.sc.edu/cooper/combprob.html)

## Result

Unique optimal coloring of $G(n,1/2)$ does not hold a.a.s.

Set $u_n=\Pr[G(n,1/2)\text{ has exactly one partition into }\chi(G(n,1/2))\text{ nonempty independent sets}]$. Then

$$
\limsup_{N\to\infty}\frac1N\sum_{n=1}^{N}u_n
        \ \le\ \frac{1}{2-e^{-1}}.
$$

In particular

$$
\limsup_{n\to\infty}(1-u_n)\ \ge\ \frac{1-e^{-1}}{2-e^{-1}}>0 .
$$

## Proof and verification

**Source and scope.** Joshua Cooper, [Combinatorial problems](https://people.math.sc.edu/cooper/combprob.html), “Graphs, Hypergraphs, Set Systems, Designs”, the author's bullet on unique colorability, AMR-030-0026. The literal outer negation in “Is it false that $G(n,1/2)$ is uniquely colorable (aas)?” is answered yes: the probability of unique optimal coloring does not tend to one. The result below gives a positive Cesàro lower bound for nonuniqueness. The stronger assertion that the probability of nonuniqueness tends to one remains a separate open obligation.

## Proposition

Set $u_n=\Pr[G(n,1/2)\text{ has exactly one partition into }\chi(G(n,1/2))\text{ nonempty independent sets}]$. Then
$$
        \limsup_{N\to\infty}\frac1N\sum_{n=1}^{N}u_n
        \ \le\ \frac{1}{2-e^{-1}}.
$$
In particular
$$
      \limsup_{n\to\infty}(1-u_n)\ \ge\ \frac{1-e^{-1}}{2-e^{-1}}>0 .
$$

### One-vertex transition

Couple $G_n$ as the induced graphs on $\{1,\ldots,n\}$ in a single infinite graph with independent fair edges. Write $\chi_n=\chi(G_n)$, $U_n$ for unique optimal coloring and $\delta_n=\Pr[\chi_n>\chi_{n-1}]$. For given $G_{n-1}$ on $U_{n-1}$, write its unique partition as $\{C_1,\ldots,C_k\}$. The new vertex can join $C_i$ if all its edges to $C_i$ are absent. These events are independent over $i$, with probabilities $p_i=2^{-|C_i|}$, because the classes are disjoint and the new edges are independent conditional on the entire old graph.

On the event $\chi_n=\chi_{n-1}=k$, restriction of any optimal partition of $G_n$ to the old vertex set must hit all $k$ classes. Otherwise the restriction would give an old coloring with at most $k-1$ parts. Thus on $U_{n-1}\cap\{\chi_n=\chi_{n-1}\}$ every optimal partition is obtained by joining one of the compatible $C_i$, with distinct choices yielding distinct unordered partitions. In particular on $U_{n-1}\cap U_n\cap\{\chi_n=\chi_{n-1}\}$ there is exactly one compatible class.

Every class of a unique optimal partition is dominating. Indeed, if $v\notin C_i$ has no neighbor in $C_i$, move $v$ to $C_i$. If its source class was a singleton, this reduces the number of classes. Otherwise it gives a different partition with the same number of classes. Both conclusions contradict the defining condition.

For $m=n-1$, let $b_m=\lfloor\tfrac12\log_2 m\rfloor$ and $D_m$ be the event that $G_m$ has a dominating set of size at most $b_m$. For all sufficiently large $m$,
$$
 \Pr(D_m)\le \sum_{j=1}^{b_m}\binom mj
                           (1-2^{-j})^{m-j}
       \le b_m m^{b_m}\exp\big(-(m-b_m)m^{-1/2}\big)=o(1).
$$
For a fixed $j$-set the outside-vertex domination trials are independent, which gives the probability appearing in the union bound.

Hence on $U_{n-1}\cap D_{n-1}^{\,c}$, the maximum $p_i$ is bounded by $\eta_n=2^{-b_{n-1}}\to0$. With $s=\sum_i p_i$, the conditional probability of exactly one compatible class is
$$
   \prod_i(1-p_i)\sum_i\frac{p_i}{1-p_i}
      \ \le\ e^{-s}\frac{s}{1-\eta_n}
      \ \le\ \frac{e^{-1}}{1-\eta_n}.
$$
Allowing the two exceptional events gives
$$
 \Pr(U_{n-1}\cap U_n)
       \le (e^{-1}+o(1))u_{n-1}+\Pr(D_{n-1})+\delta_n .
$$
Since $u_n\le 1-u_{n-1}+\Pr(U_{n-1}\cap U_n)$,
$$
           u_n+(1-e^{-1})u_{n-1}\le 1+o(1)+\delta_n.       \tag{1}
$$

### Average chromatic increments

The chromatic number rises by either zero or one at a one-vertex step. Consequently $\sum_{n=2}^N\delta_n=\mathbb E[\chi_N]-1$. A short proof that $\mathbb E[\chi_N]=o(N)$ follows. Fix any integer $r\ge2$. In every $s$-element vertex set one can greedily select at least
$\binom{s}{2}/\binom r2^2$ $r$-sets that share no vertex pairs, rounding the lower bound up if necessary. A chosen $r$-set discards at most $\binom r2\binom{s-2}{r-2}$ candidates from the $\binom sr$ initial $r$-sets. The selected sets are independent-set trials depending on disjoint edges, each with probability $2^{-\binom r2}$. Thus the probability an $s$-set has no independent $r$-set is at most $\exp(-c_r s^2)$ for all $s\ge r$, with $c_r>0$. For $s=\lceil \sqrt N\log N\rceil$, a union bound over at most $2^N$ subsets proves that with probability $1-o(1)$ all $s$-sets contain an independent $r$-set. Greedily color an independent $r$-set at a time and color the fewer than $s$ remaining vertices individually. This gives $\mathbb E[\chi_N]/N\le 1/r+o(1)$. The bound holds for each fixed $r$, so letting $r$ increase after $N\to\infty$ gives the stated $o(N)$.

Sum (1) and divide by $N$. The shift of one index changes the average by at most $1/N$, and the average of the jump probabilities tends to zero. This yields the claimed bound and the literal conclusion. $\square$

### Nearest public work

Krivelevich, [Sparse graphs usually have exponentially many optimal colorings, EJC 9 (2002), R27](https://doi.org/10.37236/1643), [author PDF](https://www.math.tau.ac.il/~krivelev/39.pdf), Thm. 1 and §4, proves a many-colorings result for specified polynomially sparse models. It explicitly singles out fixed $p=1/2$ for the stronger superpolynomial optimal-coloring conjecture. Its fixed-$n$ edge-count switching and chromatic concentration bounds in Lemma 4 and Thm. 1 do not give the one-vertex Cesàro conclusion above for dense graphs. [arXiv:cond-mat/0309518](https://arxiv.org/pdf/cond-mat/0309518), §3, records a small finite experiment and deterministic changes along an edge process, without the stated asymptotic conclusion. Searches by Cooper's exact wording, AMR-030-0026, fixed-density optimal-coloring terminology, author bibliographies, arXiv, MathDB, Hexagon/clawrXiv and GitHub/Lean did not locate a same-contract full result.
