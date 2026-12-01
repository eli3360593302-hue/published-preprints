# Generic sign-identifiability at the Ledermann equality

**Independently checked answer**

## Original problem

Let G=(V union H,D) be a full-ZUTA factor analysis graph: V and H are finite disjoint observed and latent node sets, D is a set of edges from H to V, and there is an ordering H={h_1,...,h_m} such that ch(h_1)=V and ch(h_{i+1})=ch(h_i) minus {v_i} for some v_i in ch(h_i). Thus, for p=|V|, its number of edges is |D|=p(m+1)-binom(m,2)-p. Consider the model Sigma=Omega+Lambda Lambda^T, where Omega is a positive diagonal p by p matrix and Lambda is a real p by m matrix whose nonzero entries are exactly indexed by D. For every such G satisfying the Ledermann-bound equality |V|+|D|=binom(|V|+1,2), is G generically sign-identifiable; that is, for Lebesgue-almost every (Omega,Lambda), are all parameter pairs (Omega-tilde,Lambda-tilde) with Omega-tilde+Lambda-tilde Lambda-tilde^T=Omega+Lambda Lambda^T necessarily of the form Omega-tilde=Omega and Lambda-tilde=Lambda Psi for a diagonal Psi with entries in {+1,-1}? Equivalently, determine which, if any, full-ZUTA models at this equality are generically sign-identifiable, given that they are generically sign-identifiable below the bound and are not generically sign-identifiable above it.

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3, Existing Criteria; quote: "Hence, the only remaining open cases where identifiability of full-ZUTA graphs is unknown are models “at the Ledermann bound” where |V| + |D| = (|V|+1 choose 2)."](https://arxiv.org/abs/2502.02986)

## Result

**Result.** Let $p$ be the observed size and $m$ the latent size. In the nonempty-latent class at Ledermann equality, generic sign-identifiability holds exactly at $(p,m)=(3,1)$. In every other positive-latent boundary size there is a nonempty Euclidean-open set of parameters, with all permitted loadings nonzero and all unique variances positive, whose covariance has at least two decompositions, each regular and with different positive uniqueness vectors. If zero latent factors are allowed, the one-observable zero-factor equality case is trivially identifiable. The result decides whether identifiability holds for almost every parameter. Its negative assertion does not require ambiguity at almost every parameter.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
