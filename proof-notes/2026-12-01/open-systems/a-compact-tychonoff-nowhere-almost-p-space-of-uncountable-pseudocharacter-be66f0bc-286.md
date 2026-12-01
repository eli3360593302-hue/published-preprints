# A compact Tychonoff nowhere almost P-space of uncountable pseudocharacter

[Research question card](../../../problems/open-systems/a-compact-tychonoff-nowhere-almost-p-space-of-uncountable-pseudocharacter-be66f0bc-286.md)

## Original problem

Let X be a Tychonoff space, let C(X) be the ring of real-valued continuous functions on X, and let T''(X) be the set of all real-valued functions on X that are continuous on some dense cozero set coz(f)={x in X:f(x) != 0}, where f is in C(X). Call X a nowhere almost P-space when the characteristic function chi_{ {p} } belongs to T''(X) for every p in X. If X is a nowhere almost P-space, must X have countable pseudocharacter, i.e. must every singleton {p} be a G_delta set in X?

[Section 6](https://arxiv.org/abs/2502.15358)

## Result

This answers the explicit original §6(7) existence question positively and the converse negatively. The shared step from the separate Remark 3.6 proof is only the dense cozero criterion to kill a singleton indicator. Here the witness zero set is a whole fiber with empty interior, rather than a singleton. The two original conclusions are logically distinct: the cube is Tychonoff, whereas the example for Remark 3.6 fails regularity and has countable pseudocharacter.

## Proof and verification

Original: Dey–Bag–Mandal, [arXiv:2502.15358v1, §6(7)](https://arxiv.org/html/2502.15358v1#S6), the converse to Proposition 5.4 under Definition 5.1. The converse fails even for a compact connected cube.

Let \(I\) be uncountable and \(X=[0,1]^I\) with the product topology. It is compact Hausdorff and hence Tychonoff, and it is connected as a product of connected spaces. Fix any coordinate \(\alpha\in I\). For every \(p\in X\), let \(g_p(x)=|x_\alpha-p_\alpha|\). Its zero set is the coordinate fiber \(F_p=\{x:x_\alpha=p_\alpha\}\). No nonempty basic open box is contained in \(F_p\), since the allowed set in coordinate \(\alpha\), even if restricted, contains a value different from \(p_\alpha\). The complement is thus dense and cozero. Since it misses \(p\), the indicator \(\chi_{\{p\}}\) is identically zero there. This verifies the original ring definition of nowhere almost P for every point.

No point is a \(G_\delta\). Indeed, if \(p\in\bigcap_{n\ge1}U_n\) with each \(U_n\) open, choose a basic product neighborhood \(B_n\) of \(p\) included in \(U_n\). The union of the finite restriction supports of the \(B_n\) is countable. Vary a coordinate outside this union to obtain \(x\ne p\) still in all \(B_n\), hence in all \(U_n\).

This answers the explicit original §6(7) existence question positively and the converse negatively. The shared step from the separate Remark 3.6 proof is only the dense cozero criterion to kill a singleton indicator. Here the witness zero set is a whole fiber with empty interior, rather than a singleton. The two original conclusions are logically distinct: the cube is Tychonoff, whereas the example for Remark 3.6 fails regularity and has countable pseudocharacter.

## Prior-work check

The original proposition and theorem are already sufficient to identify the relevant criterion, but the authors explicitly leave the converse open. The latest located same-author paper [On the classical ring of quotients of C(X)](https://www.tandfonline.com/doi/full/10.2989/16073606.2026.2730056) uses a classical quotient formulation. Its accessible abstract restates the one-way implication and the ordinal example. Its full text was inaccessible, so priority relative to any additional result there is unverified. Exact and equivalent phrase, author and GitHub/Lean-oriented queries did not expose a same-scope resolution in inspected records.
