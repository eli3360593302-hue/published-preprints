# When does the environmental purifier add no conditional information?

**Published theorem** · Original question version **500f0ce7b57b** · Current record **c6e7ab93a248**

## Research question

For pairwise bosonic beam splitters, when does access to the purifier of the incident environment leave the conditional information about the message unchanged?

The fixed incident environment is independent of the finite quantum message $U$, reference $R$ and signal $A$. The signal and environment have finite rectangular Fock supports, the environment has at least two levels per mode, every transmissivity is strictly between zero and one, and every physical output layer is retained.

[Question in the paper · Introduction, question about the purifier's conditional information gain](https://worldresearchstate.com/research/papers/WRS-P001514/v/1/paper.pdf#page=1)

## Result

Let $C$ collect the unused optical outputs and let $F$ purify the incident environment. The additional information supplied by the purifier is

$$
\Delta=I(U:CF\mid R)-I(U:C\mid R)=I(U:F\mid RC).
$$

If the incident environment is faithful and the average reference–signal state on $RA$ is faithful, then $\Delta=0$ exactly when $I(U:A\mid R)=0$. The incident modes may be correlated or entangled. For one balanced splitter with a faithful vacuum–one-photon environment, the equivalence also holds at arbitrary source rank on any finite signal band. At the metric level, the corresponding BKM resolvent losses have identical zero directions: the adjacent environment photon-number blocks force the equality score to act on the reference alone.

## Scope

The general multimode statement requires a faithful average reference–signal state. The rank-free statement is for a single balanced splitter with a faithful two-level environment.

## Paper version

§3, Theorems 1–2, with proofs in Appendix A. [WRS-P001514-v1](https://worldresearchstate.com/research/papers/WRS-P001514/v/1/) · [PDF on GitHub](https://github.com/eli3360593302-hue/published-preprints/blob/main/papers/bosonic-environmental-purifier-information/v1.0/Information%20carried%20by%20the%20environmental%20purifier%20in%20bosonic%20beam-splitter%20channels.pdf)

## Related work

- [Caruso, Giovannetti and Holevo, weak complementary channels](https://arxiv.org/abs/quant-ph/0609013)
- [Petz, equality in relative entropy](https://doi.org/10.1007/BF01212345)

[Browse topics](../README.md)
