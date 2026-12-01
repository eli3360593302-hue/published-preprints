# All facets of the single-output bi-causal polytope

[Read the full proof](../../proof-notes/2026-12-01/open-systems/all-facets-of-the-single-output-bi-causal-polytope-3af1600e-356.md)

**Independently checked answer**

## Original problem

Derive all facet-defining inequalities for the n-party single-output bi-causal correlation polytope, including beyond the minimally strong graphical inequalities and twisted cylinder.

All n>=2, actual scenarios of Definitions 1 and 10 with public ordered sender-receiver labels, binary x and output, arbitrary bicausal split/resource. Full correlation polytope matters in addition to the not-strong digraph image.

[Published flow p.15 Section 6 second explicit problem, Definitions 1,10-12, Theorem 5, curvilinear cases Theorem 6 and Fig.8; preprint Section 6 https://arxiv.org/html/2511.22552v1#S6](https://doi.org/10.1016/j.jlamp.2026.101133)

## Result

On ordered sender–receiver pairs $e=(s,r)$, set $p_e^x=P(A=0\mid S=s,R=r,X=x)$ for $x\in\{0,1\}$. Use a nonempty arc support $F$ of size at most $4n-6$. Choose $|F|$ linearly independent directed-cut incidence rows of subsets that are nested or disjoint, each subset avoiding a fixed vertex, with either cut orientation allowed. Solve $Aw_F=\mathbf{1}$, extend $w$ by zero off $F$, and retain it when all entries on $F$ are positive and the minimum nontrivial directed-cut weight is at least one. The non-coordinate facets are precisely

$$
\sum_{e\in F}w_e\sigma_e(p_e^0-p_e^1)\leq\sum_{e\in F}w_e-1,\qquad \sigma_e\in\{-1,1\},
$$

after merging identical rows. Add the coordinate facets $0\leq p_e^x\leq 1$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
