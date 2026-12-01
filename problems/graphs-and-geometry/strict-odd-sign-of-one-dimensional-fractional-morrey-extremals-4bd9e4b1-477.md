# Strict odd sign of one-dimensional fractional Morrey extremals

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/strict-odd-sign-of-one-dimensional-fractional-morrey-extremals-4bd9e4b1-477.md)

**Independently checked answer**

## Original problem

Fix 0<s<1 and 1<p<∞ with sp>1, and put α=s−1/p. Let u:ℝ→ℝ be a nonconstant continuous function with ∫∫_{ℝ²}|u(x)−u(y)|^p/|x−y|^{1+sp} dx dy<∞. Suppose u attains equality in the sharp fractional Morrey inequality sup_{x≠y}|u(x)−u(y)|/|x−y|^α ≤ C_* (∫∫_{ℝ²}|u(x)−u(y)|^p/|x−y|^{1+sp} dx dy)^{1/p}, where C_* is the best constant, and suppose the supremum is attained at x=1 and y=−1, with u(1)=1 and u(−1)=−1. The corresponding strict sign property is proved in dimensions n≥2. Must u(x)>0 for every x>0 and u(x)<0 for every x<0?

u nonconstant continuous with finite W^{s,p} seminorm.

[Section 1, Introduction](https://arxiv.org/abs/2309.06818)

## Result

For $x>0$ set $v(x)=|u(x)|$, then extend oddly and set $v(0)=0$. This is continuous and retains the two traces. If $w$ is odd, reflection expresses its full energy as

$$
E(w)=2\iint_{(0,\infty)^2}
\left(\frac{|w(x)-w(y)|^p}{|x-y|^\gamma}
+\frac{|w(x)+w(y)|^p}{(x+y)^\gamma}\right)\,dx\,dy .
\tag{1}
$$

For $u(x)u(y)\ge0$ the two terms are unaltered by $u\mapsto v$. For $u(x)u(y)<0$, the two numerators are exchanged, moving the larger one from the nearer to the farther kernel. In that case the decrease in the integrand inside parentheses is precisely

$$
\big((|u(x)|+|u(y)|)^p-\big||u(x)|-|u(y)|\big|^p\big)
\big(|x-y|^{-\gamma}-(x+y)^{-\gamma}\big)>0 .
$$

In particular (1) proves finite energy of $v$ and $E(v)\le E(u)$. By uniqueness $u=v$. This gives $u\ge0$ on the whole positive half-line before proving that its minimum is attained anywhere. Equivalently, if a negative point existed, continuity and $u(1)=1$ would already yield a strict integrated decrease.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
