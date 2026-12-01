# Infinite summation obstructs a one-arrow extension of contramodules

[Read the full proof](../../proof-notes/2026-12-01/open-systems/infinite-summation-obstructs-a-one-arrow-extension-of-contramodules-10e97be9-4ba.md)

**Independently checked answer**

## Original problem

Let k be a field and E a small k-linear category with no zero objects. Write x ⪯ y when there is a finite chain of nonzero morphisms from x to y, and x ≺ y when x ⪯ y but y ⪯̸ x. Assume every Hom_E(x,y) is finite-dimensional, every interval {z : x ⪯ z ⪯ y} is finite, and, for each y, there is a finite set X_y of objects x ≺ y such that every morphism z → y with z ≺ y is a finite sum of composites z → x → y with x ∈ X_y. Let C_E = ⊕_{x,y} Hom_E(x,y)^* be the coalgebra whose counit is dual to the identity morphisms and whose comultiplication is dual, componentwise, to composition. A left C_E-contramodule has an underlying left E-module (a covariant k-linear functor E → k-Vect), with its value at x given by the x-component of the contramodule’s canonical product decomposition. The underlying E-modules of locally finite contramodules, meaning those with finite-dimensional values at every x, are known to be closed under extensions. Does there exist such an E and a short exact sequence 0 → P' → P → P'' → 0 of left E-modules in which P' and P'' underlie left C_E-contramodules, but P does not underlie any left C_E-contramodule?

[Introduction](https://arxiv.org/abs/2307.13358)

## Result

On the other hand regard $g$ as the finite-support element of $\mathcal C_{\mathsf E}^*$ dual to $g^\vee$. Contraassociativity gives

$$
g\cdot\pi_{\mathfrak P}(\Phi)
  =\pi_{\mathfrak P}\bigl(c\mapsto
                     \sum_{(c)}g(c_{(1)})\Phi(c_{(2)})\bigr).
$$

This is the convention in which $f\in \mathsf E(z,v)$ acts covariantly from the $z$-component to the $v$-component; the first tensor factor in a nonzero contribution above would record the later arrow $g$. The map in parentheses is zero: its only proposed terms pair $g^\vee$ with $f_i^\vee$, whose coefficient in the coproduct of any basis vector is zero exactly because $g f_i=0$. The result is zero, a contradiction. This proves the asserted failure of extension closedness.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
