# circular ribbon LLT transpose reciprocity and its exact cycle term

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/circular-ribbon-llt-transpose-reciprocity-and-its-exact-cycle-term-71304745-eba.md)

**Independently checked answer**

## Original problem

Does transpose omega reciprocity (Lemma 21, swapping strict and weak corners and q to 1/q) generalize to every circular decorated ribbon LLT diagram?

Every legal cyclic area sequence and simultaneous strict and weak outer corner marks from Definition 18. Marked strict edges impose x(u)<x(v), weak impose x(u)>=x(v), ordinary arcs alone carry ascents.

[Question 23 after Lemma 21, p.15; Definitions 18 and Proposition 19 give colored circular arc conventions and symmetry.](https://arxiv.org/pdf/1705.10353v2#page=15)

## Result

For $B\subseteq A$, $T\subseteq W$, let $D_{B,T}$ have all vertices and arc set $S\cup B\cup T$. The exact formula is

$$
q^{|A|}G_{\nu^\star}(\mathbf x;q^{-1})-\omega G_\nu(\mathbf x;q)
 =
 \sum_{\substack{B\subseteq A,\ T\subseteq W\\D_{B,T}\ \mathrm{cyclic}}}
 (q-1)^{|B|}(-1)^{|T|}L_{D_{B,T}}(\mathbf x). \tag{1}
$$

The difference is a polynomial, and the right-hand side is symmetric as a whole. With $W=\varnothing$, the uncorrected transpose law holds identically if and only if $A\cup S$ is acyclic. For general markings, if $A\cup S\cup W$ is acyclic the correction vanishes. This includes the ordinary diagram family of Lemma 21, where every arc and corner respects the same linear order.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
