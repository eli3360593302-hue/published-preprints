# Counterexample to Peng–Shlossberg Question 4.1

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/counterexample-to-peng-shlossberg-question-4-1-4eac48e1-742.md)

**Independently checked answer**

## Original problem

For every connected Lie group G, let Z(G) be its centre, let q:G→G/Z(G) be the quotient map, and let Inn(H) denote the group of inner automorphisms of a locally compact group H equipped with the Birkhoff topology, i.e. the coarsest group topology making its natural action on H continuous. Assume that G/Z(G) is centre-free. Must the canonical continuous group isomorphism ψ:Inn(G)→Inn(G/Z(G)), defined by ψ(I_g)=I_{q(g)} for every g∈G, be open, and hence be a topological group isomorphism?

[Section 4](https://arxiv.org/abs/2309.17065)

## Result

Upstairs fix $h=(0,1,0,0)$. Direct multiplication gives $g_n h g_n^{-1}=(0,1,t_n,0)$, which fails to tend to $h$. Evaluation at $h$ is continuous in the Birkhoff topology, so $I_{g_n}$ does not tend to the identity. If $\psi$ were open, its inverse would be continuous and would send $I_{q(g_n)}\to1$ to $I_{g_n}\to1$, a contradiction.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
