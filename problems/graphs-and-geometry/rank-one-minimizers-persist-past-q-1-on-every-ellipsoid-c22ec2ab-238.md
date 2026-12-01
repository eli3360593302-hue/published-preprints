# Rank-one minimizers persist past q=1 on every ellipsoid

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/rank-one-minimizers-persist-past-q-1-on-every-ellipsoid-c22ec2ab-238.md)

**Independently checked answer**

## Original problem

Let E\subset\mathbb{R}^d be an ellipsoid, let \mathcal Q be the class of seminorms H:\mathbb{R}^d\to\mathbb{R} such that H^2 is a quadratic form, and normalize H by \|H\|:=\sup_{\xi\ne0}H(\xi)/|\xi|=1. Define \lambda_H(E):=\inf_{u\in H_0^1(E)\setminus\{0\}}\int_E H^2(\nabla u)\,dx/\int_Eu^2\,dx, T_H(E):=\sup_{u\in H_0^1(E)\setminus\{0\}}(\int_Eu\,dx)^2/\int_EH^2(\nabla u)\,dx, F_{q,E}(H):=\lambda_H(E)T_H(E)^q, and \tilde m_q(E):=\inf\{F_{q,E}(H):H\in\mathcal Q,\ \|H\|=1\}. Let \mathcal H_1 be the rank-one seminorms H(\xi)=|\langle\xi,\eta\rangle| with \eta\ne0. Since for every q\le1 the minimizers of \tilde m_q(E) lie in \mathbb{S}(\mathcal H_1), is it true that for every q>1 no minimizer of \tilde m_q(E) belongs to \mathbb{S}(\mathcal H_1)?

[Section 4, after Corollary 4.7](https://arxiv.org/abs/2603.09851v1)

## Result

The middle estimate uses S≤dM and S−M≤S−b_1. Thus (A) again gives a strict inequality for higher rank. Equality is attained exactly by rank-one seminorms along a shortest semi-axis (arbitrary unit direction inside the shortest-axis eigenspace). This returns the actual quotient λ_H T_H^q, the entire normalized quadratic class, and the prescribed open exponents q>1.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
