# Johnson–Schilling–Slivken Question 6.5, Ewens and Mallows

**Independently checked answer**

## Original problem 1

Determine local weak behavior of the original fixed-point forest rooted at Mallows(n,q), including existence; if q>1 has an obstruction, identify the even and odd local laws. In the finite-bias permuton window identify the nonuniform Poisson local limit suggested by the paper.

Mallows(n,q) proportional to q^{inv}; every fixed q>0 and all fixed graph radii. Include parameter sequences with n log q_n converging to a finite real value. Same finite dynamics, standard locally finite rooted topology.

[JSS EJP 22 no.18 (2017), p.25 Q6.5 and following nonuniform Poisson sentence; Definitions 2.2–2.4 and Proposition 3.5, Theorem 3.6/Claim 3.7 pp.12–14.](https://arxiv.org/pdf/1605.09777v3#page=25)

## Original problem 2

Determine the local weak limit of the original fixed-point forest rooted at an Ewens-distributed permutation.

All fixed real Ewens parameters theta>0, n→∞ and all fixed ball radii. The finite graph and edge rules are those of JSS. Mallows is a separate named scope with different bias and can share this original-question family.

[JSS EJP 22 no.18 (2017), Question 6.5 printed/physical p.25; definitions 2.2–2.4 and Proposition 3.5, Theorem 3.6/Claim 3.7 pp.12–14.](https://arxiv.org/pdf/1605.09777v3#page=25)

## Result

### The fixed-point forest seen from an Ewens permutation

An exceptional tuple with $D+r$ distinct cells contributes zero if incompatible and otherwise $O(n^{-D-r})$ per term. There are $O(n^{D+r-1})$ of them. There is one extra case when a band cell and a pinned edge can literally be the same cell. Temporarily classify the coincidences by the particular band occurrences and pinned rows. Other band cells cannot duplicate each other: within a band and interval factorial indices are distinct, different intervals on that band are disjoint, and different bands prescribe different cells. Pinned rows are also distinct. If exactly $h$ band cells coincide with pinned cells, this fixes both their band row coordinates and the corresponding $h$ output variables $y_j=j+k$. Hence there are $O(n^{D+r-2h})$ candidates with $D+r-h$ distinct cells, giving $O(n^{-h})$ by (2). This proves (3).

Evidence · Proof checked independently within the stated scope.

### Mallows roots in the fixed-point forest

**Result.** The Mallows alternative in Johnson–Schilling–Slivken Question 6.5 has three different fixed-parameter answers for the probability law proportional to $q^{\operatorname{inv}}$. For $0<q<1$ the root degree escapes to infinity, so a locally finite limit fails. At $q=1$ the original JSS limit applies. For $q>1$ there are two distinct subsequential laws, one for even size and one for odd size. Each is described below as a deterministic all-radius bumping process on independent one-sided and two-sided Mallows permutations with parameter $1/q$. In the additional regime $n(1-q_n)\to\beta\in\mathbb R$, which includes the source's suggested nonuniform Poisson limit, the fixed-point tree converges to JSS's abstract process with independent Poisson layers of intensity $\rho_\beta(x,x)\,dx$ and independent ancestor marks of density $\rho_\beta(0,y)\,dy$, all independent initially. Here $\rho_\beta$ is Starr's Mallows permuton density in Mukherjee's parameter convention. Thus the fixed-$q$ nonuniform behavior and the thermodynamic-window conjectural picture have different answers. [Original Question 6.5 and following sentence, printed p.25](https://arxiv.org/pdf/1605.09777v3#page=25).

Evidence · Proof checked independently within the stated scope.

Johnson–Schilling–Slivken Question 6.5, Ewens and Mallows

[Browse topics](../README.md)
