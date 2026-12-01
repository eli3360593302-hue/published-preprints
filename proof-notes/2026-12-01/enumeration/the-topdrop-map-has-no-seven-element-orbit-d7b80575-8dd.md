# The topdrop map has no seven-element orbit

[Research question card](../../../problems/enumeration/the-topdrop-map-has-no-seven-element-orbit-d7b80575-8dd.md)

## Original problem

Do any permutations in S_n, for some finite n, have topdrop orbit of size exactly seven?

Standard topdrop: take the first value k, reverse the first k positions and place them at the end. Distinct entries [n]. Complete cycle size exactly 7. Known no examples through n=14.

[Nathan R. Krause, The Dynamics and Orbit Structure of the Topdrop Map, arXiv:2510.16679v1, Definition and Remark 4.4 physical p8.](https://arxiv.org/pdf/2510.16679v1#page=8)

## Result

The topdrop map has no seven-element orbit.

**Result.** There are no seven-element orbits. The seventh iterate has no fixed permutation in $S_n$ for any $n\ge 2$. Two encodings in quantifier-free linear integer arithmetic and an internal cvc5 proof check certify the all-size result.

## Proof and verification

**Original question.** Nathan R. Krause, [The Dynamics and Orbit Structure of the Topdrop Map, arXiv:2510.16679v1, Remark 4.4](https://arxiv.org/pdf/2510.16679v1#page=8), asks whether there is a seven-element orbit for any deck size. Definition 2.1 reads the first value $a$, reverses the first $a$ entries, and appends them after the suffix.

**Result.** There are no seven-element orbits. The seventh iterate has no fixed permutation in $S_n$ for any $n\ge 2$. Two encodings in quantifier-free linear integer arithmetic and an internal cvc5 proof check certify the all-size result.

## Prescribed top values

Use positions $1,\ldots,n$. A move with top value $a$ sends a card at position $i$ to
\[
 f_a(i)=
 \begin{cases}
 n+1-i,&i\le a,\\
 i-a,&i>a,
 \end{cases}
 \qquad
 f_a^{-1}(j)=
 \begin{cases}
 j+a,&j\le n-a,\\
 n+1-j,&j>n-a.
 \end{cases}
 \tag{1}
\]
In [Krause §5](https://arxiv.org/pdf/2510.16679v1#page=18) the prescribed move acts on the positions by $\sigma_{n,a}$. Krause's necessary product identity is retained. His Remark 5.5 explains why the identity alone is insufficient.

Given chronological top values $a_0,\ldots,a_6$, let $G_0=\mathrm{id}$ and $G_{t+1}=f_{a_t}G_t$. The original position of the card required to have value $a_t$ is $u_t=G_t^{-1}(1)$. A permutation of the $n$ labels can realize the prescribed chronology if and only if
\[
 1\le a_t\le n,\qquad
 u_i=u_j\ \Longleftrightarrow\ a_i=a_j
 \quad(0\le i<j\le6).
 \tag{2}
\]
Equality of positions must be exactly equality of labels. Conversely, the stipulated pairs form a partial bijection that can be completed arbitrarily by the remaining positions and labels. Induction over the moves gives the prescribed chronology. The cards are distinct, so return is equivalent to $G_7=\mathrm{id}$ on positions. Rotation of the start along a returning orbit permits $a_0\le a_t$ for every $t$, including when several top values are minimal.

## A test of the product on at most sixteen positions

For each $t=0,\ldots,6$, use the probe $G_t^{-1}(a_t)$, and when $a_t<n$ also use $G_t^{-1}(a_t+1)$. Include $1$ and $n$. The condition that $G_7$ fix all these probes is equivalent to $G_7=\mathrm{id}$.

Take any adjacent original positions $i,i+1$. As long as their trajectories have used the same branch of (1) at each step, their positions remain adjacent. If there is a first step $t$ at which they take different branches, their positions just before it are $a_t$ and $a_t+1$, in one order or the other. Hence both original positions are probes. Cut the original position interval at every adjacency with such a first split. On each resulting consecutive interval there is a common branch at each step, since every consecutive pair there has identical itineraries. The restriction of the full product is affine of slope $1$ or $-1$. Every interval endpoint is a probe, either from a cut or from an end of the deck. Fixing both endpoints fixes the entire interval. A one-point interval is fixed by its only endpoint. Necessity follows immediately from the identity.

Thus (2) plus a bounded number of probe trajectories and the top inequalities describe the exact existence of a seventh-iterate return for all $n\ge2$. They use only integer addition, inequalities, Boolean connectives, and finite if-then-else expressions. The size of the description is independent of deck size.

## Exact computation and replay

The companion checker *krause_topdrop_period_seven_check.py* constructs and checks two encodings.

1. In the Z3 encoding, expand the inverse maps in (1) for all $u_t$ and for the cut probes. For a cut point $b$ at time $t$, propagate $b$ forward to time $7$ and require that the result equal $G_t^{-1}(b)$. The second cut is tested only if $a_t<n$. Propagate the endpoints $1,n$ through the whole product. There are eight integer variables, $n,a_0,\ldots,a_6$.
2. In the cvc5 encoding, every prescribed head, cut and endpoint has a separate forward trajectory. Its initial position is an integer in $[1,n]$. Each step implements (1), its designated time is anchored at the specified head or cut, and the final position equals the initial position. The equality of the heads' initial positions is constrained by (2). When $a_t=n$, the right cut duplicates the left cut. Every anchor is reached from a unique initial position because the moves are bijections. This encoding is also supplied as *krause_topdrop_period_seven_forward_qflia.smt2*.

Both computations return **UNSAT**, with no upper bound on $n$. The cvc5 solver uses *produce-proofs=true* and *check-proofs=true* and returns a nonempty native proof after its internal check. The checker also compares the probe test with evaluation on every position for 82,194 small prescribed words and compares the head-assignment count with literal deck dynamics at overlapping small sizes. Those finite comparisons test the encoding. The unbounded linear-arithmetic computation discharges the all-size claim.

For $n=1$ the only orbit has size one. A seven-element orbit would give a fixed point of the seventh iterate, so the unbounded computation refutes its existence. Conversely, a fixed point of the seventh iterate for $n\ge2$ would have period seven, since seven is prime and a single move sends the first card to the last position.

## Scope and attribution

The result concerns Definition 2.1 and the single open period in Remark 4.4. The prescribed-position product and orbit rotation are from the original article. The head-consistency criterion and adjacent-trajectory probe compression yield the all-size arithmetic certificate. A pre-submission search by the original wording, author and arXiv number found no matching solution in the local catalogue or the public Left to Solve repository.
