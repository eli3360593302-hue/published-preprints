# Can a balanced bosonic channel have zero capacities beyond the antidegradability cutoff?

**Published theorem** · Question version **2256f141cf76**

## Research question

Can a single fixed environment make physical simulation of the receiver impossible at some photon cutoffs while the full complement still dominates the receiver in conditional information at all finite block lengths?

Use a 50:50 splitter with incident environment $\sigma=\left(\begin{smallmatrix}3/4&1/10\\1/10&1/4\end{smallmatrix}\right)$ on vacuum and one photon. Each signal input is supported on $A_K=\operatorname{span}\{|0\rangle,\ldots,|K\rangle\}$. Write $E=CF$ for the full complement and $B$ for the receiver.

[Question in the paper · §5, fixed two-level environment and optical separation](https://zenodo.org/records/24737024/files/Antidegradability%20and%20observable%20shadows%20of%20balanced%20bosonic%20channels.pdf#page=4)

## Result

Yes. The hard-cutoff channel is antidegradable exactly for $K\le14$. For every finite block of $n$ uses and arbitrary finite quantum message $U$ and reference $R$, at every cutoff $K\le20$ one has

$$
I(U:E^n\mid R)\ge I(U:B^n\mid R),\qquad
\text{equality iff } I(U:A^n\mid R)=0.
$$

Thus the ordinary quantum and private capacities are zero under the hard support constraint even for $15\le K\le20$, where physical simulation fails. Exact primal and dual certificates give the $14/15$ antidegradability transition. A strict rational contraction at $K=20$ gives the information ordering and its equality condition, and the comparison inherits to smaller cutoffs.

## Scope

The channel and the per-use support restriction are fixed. The certificate gives the information comparison through $K=20$ and does not establish the range above 20. A mean-energy bound alone is a different input condition.

## Paper version

§5, Theorem 3, with exact feasibility and contraction checks in Supplementary §§S4–S5. [Version DOI 10.5281/zenodo.24737024](https://doi.org/10.5281/zenodo.24737024)

## Related work

- [Zhu and Wang, Definition S3 and following less-noisy criterion](https://arxiv.org/html/2607.24693v3#Thmtheorem3)

[Browse topics](../README.md)
