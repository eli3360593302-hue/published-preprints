# The greedy monomial coefficient of a Dyck path is #P-complete

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/the-greedy-monomial-coefficient-of-a-dyck-path-is-p-complete-b87d768d-836.md)

**Independently checked answer**

## Original problem

Determine the exact counting complexity of the leading monomial coefficient [m_{lambda^gr(d)}] X_{G(d)} for an arbitrary Dyck path d, in particular whether this function of d is #P-complete.

The input is the Dyck path or its equivalently encoded ordered natural unit interval graph. Use exactly the deterministic first-fit weight lambda^gr(d), with the natural vertex order prescribed in the source. Coefficients are at q=1, with a fixed labeled-color multiplicity vector. The first question about arbitrary alpha and the co-bipartite #P-hardness result over general bipartite complements have broader input conditions.

[Remark 7.13 second question, page 24 of arXiv:2201.07333v4; Definition 4.5 and Proposition 4.6 prescribe the greedy weight, Lemma 4.11 proves dominance](https://arxiv.org/pdf/2201.07333v4#page=24)

## Result

For every finite Dyck path $d$, let $G(d)$ be the naturally ordered indifference graph of $d$, and let $\lambda^{\rm gr}(d)$ be the color multiplicity partition of the first-fit coloring in that order. Computing $[m_{\lambda^{\rm gr}(d)}]X_{G(d)}$ is #P-complete under polynomial-time metric counting reductions. In particular, the hardness reduction needs one greedy-coefficient query followed by polynomial-time exact integer postprocessing. This answers the second question in [Matherne–Morales–Selover, Selecta Mathematica 30 (2024), Remark 7.13](https://doi.org/10.1007/s00029-024-00928-4), with the same wording and the greedy coloring in [arXiv:2201.07333v4, §4.1 and Remark 7.13](https://arxiv.org/pdf/2201.07333v4#page=24).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
