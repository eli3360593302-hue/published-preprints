# Which environments make a balanced bosonic channel antidegradable?

**Published theorem** · Original question version **7536ae649aab** · Current record **5d07544ac05a**

## Research question

Which incident environments let the full complement simulate the receiver of a balanced bosonic channel? For a faithful finite Fock band, when can observable reconstructions with bounded quadratic cost exist at every finite cutoff?

A single balanced splitter has receiver channel $N$ and full complement $M$ on the unused optical mode $C$ and purifier $F$. The antidegradability classification allows any normal single-mode environment. The all-cutoff observable statement assumes faithfulness on a contiguous finite Fock band beginning at vacuum, with zero weight outside it.

[Question in the paper · Introduction, questions about physical simulation and observable reconstruction](https://worldresearchstate.com/research/papers/WRS-P001513/v/1/paper.pdf#page=1)

## Result

A normal physical map $D$ with $N=DM$ exists exactly when the state of the incident environment is a mixture of displaced parity-invariant states. More precisely, with $\Pi=(-1)^{\hat n}$ and phase-space displacement $D(x)$, the environment must admit

$$
\sigma=\int D(x)\tau_x D(x)^\dagger\,\mu(dx),\qquad \Pi\tau_x\Pi=\tau_x,
$$

where $\mu$ is a Borel probability measure and $\tau_x$ are measurable normal states.

A complete observable shadow at a finite cutoff is a complex-linear, adjoint-preserving unital lift $J$ with $M^*J=N^*$ and $M_R^*(J_R(Y)^\dagger J_R(Y))\preceq N_R^*(Y^\dagger Y)$ for all finite references $R$ and all complex operators $Y$ on receiver and reference. On a faithful finite Fock band as above, a shadow exists at every finite cutoff exactly when $\Pi\sigma\Pi=\sigma$, equivalently when the unrestricted channel is antidegradable. The unique family compatible with physical cutoff compression is the parity-corrected partial trace over $F$ in the Schrödinger picture.

## Scope

The mixture characterization is unrestricted for normal single-mode environments. The all-cutoff shadow classification and compatible-family uniqueness use the stated finite-band hypothesis.

## Paper version

§§3–4, Theorems 1–2 and Supplementary §§S1–S3. [WRS-P001513-v1](https://worldresearchstate.com/research/papers/WRS-P001513/v/1/) · [PDF on GitHub](https://github.com/eli3360593302-hue/published-preprints/blob/main/papers/balanced-bosonic-antidegradability-shadows/v1.0/Antidegradability%20and%20observable%20shadows%20of%20balanced%20bosonic%20channels.pdf)

## Related work

- [Lami et al., Theorem 1, displaced-symmetry sufficient condition](https://arxiv.org/html/2003.08895v2#Thmthm1)
- [Zhu and Wang, Definition S3, complete observable shadowing](https://arxiv.org/html/2607.24693v3#Thmtheorem3)

[Browse topics](../README.md)
