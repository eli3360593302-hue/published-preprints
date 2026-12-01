# Shifted vertical-strip LLT elementary coefficients can fail log-concavity and unimodality

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/shifted-vertical-strip-llt-elementary-coefficients-can-fail-log-concavity-and-unimodalit-d2922318-a99.md)

**Independently checked answer**

## Original problem

For every admissible vertical-strip LLT polynomial and each partition mu, writing the coefficient of e_mu in G(x;q+1) as a_mu(q)=sum_{j=0}^ell b_j q^j, is b_j^2≥b_{j-1}b_{j+1} for all 1≤j≤ell−1?

Use the actual skew vertical-strip/Schroeder class of the paper, ascending edges plus forced strict edges for reachability; count only ascending nonstrict edges in q. Ordinary Dyck paths are allowed. All partitions, with zeros interpreted as literal coefficient values. The purported location of the mode in the preceding sentence and the separate unimodality assertion are explicitly kept distinct.

[Open Problem 6.20 explicit second assertion, PDF p.43; Corollary 2.10, Section 2.10 and Definition of Schroeder graph.](https://arxiv.org/pdf/2004.09198v2#page=43)

## Result

Shifted vertical-strip LLT elementary coefficients can fail log-concavity and unimodality.

The coefficient log-concavity assertion in [Alexandersson–Sulzgruber, Open Problem 6.20, arXiv:2004.09198v2](https://arxiv.org/pdf/2004.09198v2#page=43) is false already for ordinary Dyck graphs. A graph on 18 vertices has elementary coefficient $q^3(17+9q+5q^2+q^3)$, with $9^2<17\cdot5$. A graph on 58 vertices has elementary coefficient $q^4(73+72q+98q^2+76q^3+35q^4+9q^5+q^6)$, which also refutes the standalone unimodality assertion in the same problem. Both graphs are disjoint unions of one complete graph and one path, each with its natural order.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
