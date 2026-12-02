# Can the purifier’s information gain vanish quadratically at low energy?

**Published theorem** · Question version **d02a1f4c0449**

## Research question

Can the conditional gain from adjoining the purifier grow quadratically while input information grows linearly, even when both the signal letters and the fixed environment are strictly Wigner positive?

Use one balanced splitter and the faithful vacuum–one-photon environment with diagonal $(3/4,1/4)$ and real coherence $1/10$. The reference is trivial. Fix any finite $K\ge3$ and any positive upper bound on each signal letter's mean photon number.

[Question in the paper · §4, question about the scale of the strictly positive information gain](https://zenodo.org/records/24737028/files/Information%20carried%20by%20the%20environmental%20purifier%20in%20bosonic%20beam-splitter%20channels.pdf#page=3)

## Result

Yes. For sufficiently small fixed $w>0$, let $\rho_0=(1-w)|0\rangle\langle0|+[w/(K-1)]\sum_{j=2}^K|j\rangle\langle j|$. With $0<a<1$, take equally probable letters $(1-p)\rho_0+p|1\rangle\langle1|$ at $p=(1-a)\epsilon$ and $p=(1+a)\epsilon$. The letters can be faithful, strictly Wigner positive and satisfy the given energy bound. In nats,

$$
I(U:A)=c_a\epsilon+O(\epsilon^2),\qquad
I(U:F\mid C)=\tfrac12a^2 L_0\epsilon^2+O(\epsilon^3),
$$

where $c_a=[(1+a)\ln(1+a)+(1-a)\ln(1-a)]/2$ and $L_0>0$. The one-photon term opens an input eigendirection but its images under the full complement and the optical complement already lie in their old supports. Thus the complementary entropies have regular second derivatives as the input response becomes singular.

## Scope

The family rules out a uniform lower bound $I(U:F\mid C)\ge c I(U:A)^r$ for fixed $c>0$ and $r<2$ under the stated constraints. It does not assert a uniform lower bound at exponent two.

## Paper version

§4, Theorem 3, with the analytic expansion and support proof in Appendix B and the supplement. [Version DOI 10.5281/zenodo.24737028](https://doi.org/10.5281/zenodo.24737028)

[Browse topics](../README.md)
