# Ferrers corner tests for the completeness question

**Partial progress**

## Original problem

Do Vatter Prop.3.2 and Thms3.3–3.4 generate every single-pattern shape-Wilf equivalence?

All finite classical patterns. Shape-Wilf comparison ranges over full rook placements on every Ferrers board. Rule is common right direct sums from known equivalences, together with increasing versus decreasing and 231 versus 312; retain applicable board-preserving symmetries.

[Question 3.5 §3.](https://arxiv.org/html/2602.16355v4#S3.Thmtheorem5)

## Result

For a direct derivation of Pratt's formula, there are $(m+1)^2$ inverse insertions of one point by position and value. On a fixed original letter of rank $b$, the only insertion pairs producing identical permutations with adjacent removable letters are the pair before at rank $b$ and after at rank $b+1$, and the pair before at rank $b+1$ and after at rank $b$. They are the increasing and decreasing bonds. Every insertion presentation lies on at most one such edge to a slot on each side, and each edge changes the slot by one. Thus the graph consists of paths, with exactly $2m$ edges. The deletion criterion shows that every set of presentations of the same permutation forms one connected component. Subtracting edges from vertices gives $m^2+1$.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
