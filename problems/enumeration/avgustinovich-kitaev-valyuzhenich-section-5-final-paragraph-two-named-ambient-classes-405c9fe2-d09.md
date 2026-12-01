# Avgustinovich–Kitaev–Valyuzhenich Section 5 final paragraph, two named ambient classes

**Independently checked answer**

## Original problem 1

Enumerate West two-stack-sortable n-permutations avoiding boxed 123, for all n. Restrict the compressed exact transfer or construct a structural coefficient formula.

Usual deterministic West stack map s. Two-stack sortable means s(s(π)) is the identity. Avoidance refers to actual empty rectangles and no extra 231 restriction on π itself. All n≥0.

[§5 final paragraph, author PDF physical p14; DAM 161 (2013) 43–51, DOI 10.1016/j.dam.2012.08.015.](https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/mesh.pdf#page=14)

## Original problem 2

Enumerate n-permutations with alternating adjacent comparisons and avoiding boxed 123. Treat both parity orientations or derive an exact equivalence. Give an exact all-size series or effective summarized transfer distinct from testing all permutations.

A classical increasing triple is boxed if its rectangle contains no other point. Alternation is in consecutive positions, with a prescribed first rise or first fall, and all n≥0. No classical 231 assumption.

[§5 final paragraph before References, author PDF physical p14; VOR Discrete Applied Mathematics 161 (2013) 43–51, DOI 10.1016/j.dam.2012.08.015.](https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/mesh.pdf#page=14)

## Result

### Alternating permutations avoiding boxed $123$

After reading the first $j$ positions, an entry is active if fewer than two larger entries have appeared after it. An active item is stored with its position and current number $r\in\{0,1\}$ of such larger followers, in increasing order of its actual value. At step $j$, record $\delta_j$, the number of previously active entries below the new value. Increment the counts of the first $\delta_j$ active entries, remove those that reach count $2$, and insert the new position $j$ with count $0$ just after the surviving part of that initial segment. Let $\mathcal R_j$ be the set of removed positions and $a_j$ the resulting active-list size; $a_0=0$. The list ordered by value can be simulated using this trace only. A trace is feasible if and only if this decoding is possible, that is, $0\le \delta_j\le a_{j-1}$ at every step. To realize any feasible trace, successively choose distinct real values in the indicated gap among the active values and standardize at the end.

Evidence · Proof checked independently within the stated scope.

### Boxed $123$ among West two-stack-sortable permutations

A new boxed $123$ must have lower endpoint $x$ from $X$ and upper endpoint $y$ from $Y$, with the position of $x$ earlier than that of $y$. Count interior points of $Z$ as follows:

$$
\begin{split}
\ell(x,y)&=\min(2,\#\{\text{$X$-entries after $x$, before $y$, above $x$}\}),\\
h(x,y)&=\min(2,\#\{\text{$Y$-entries after $x$, before $y$, below $y$}\}).
\end{split}
\tag{1}
$$

Then $(x,y)$ are the extremes of a boxed $123$ if and only if $\ell(x,y)+h(x,y)=1$. The single interior entry, when present, is the unique middle entry. Read $\ell$ from the forward trace of $X$ at the prefix just before the position of $y$. Read $h$ from the trace of $Y^\star$ at the reversed prefix containing the $Y$-entries after $x$. The positions needed for these prefixes are fixed by the mask. Thus whether a merge creates a box is determined entirely by the two states and the mask.

Evidence · Proof checked independently within the stated scope.

Avgustinovich–Kitaev–Valyuzhenich Section 5 final paragraph, two named ambient classes

[Browse topics](../README.md)
