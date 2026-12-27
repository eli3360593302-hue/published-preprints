# Can a strictly Wigner-positive environment enable quantum communication at balance?

**Published theorem** · Original question version **c5b561e512d4** · Current record **ca4027dbdfab**

## Research question

Can a fixed environment with a strictly positive Wigner function give positive unassisted quantum capacity at a 50:50 beam splitter, and how small can its Fock support and rank be?

The incident environment is prepared independently and identically at each use and is inaccessible to the receiver. The mean input photon budget is imposed per use. Strict Wigner positivity is pointwise at every finite phase-space point.

[Question in the paper · Introduction, question about the incident environment](https://worldresearchstate.com/research/papers/WRS-P001511/v/1/paper.pdf#page=1)

## Result

Yes. An environment supported on vacuum and one photon attains positive capacity with the minimum possible Fock cutoff (one) and rank (two). Mix the two-level state with one-photon population $e=1/10$ and real coherence $c=\sqrt{2}/5$ with a vacuum fraction $10^{-12}$. The resulting environment is strictly Wigner positive and achieves $Q_E>6.2\times10^{-8}$ qubits per use at $E=25653/(5249\cdot10^6)$.

For a faithful two-level environment let $d=e(1-e)-|c|^2>0$. For $e>0$, strict Wigner positivity is certified by $1-2e-|c|^2/e>0$. The population–coherence polynomial is

$$
G(e,|c|)=|c|^2(e-|c|^2)^2-ed^2.
$$

If $G>0$, then $Q_E>0$ for every $E>0$. The same condition is necessary and sufficient for a mixture of two coherent states to have positive coherent information. At $e=1/10$ and $c=7/25$, put probability $1/10000$ on the coherent state of amplitude $10$ and the rest on vacuum. The average signal has a positive Glauber–Sudarshan measure and gives $Q_{1/100}>4.665\times10^{-24}$ qubits per use.

## Scope

The rates are achievable lower bounds for two different fixed channels. The necessity of the sign test concerns mixtures of two coherent states. The sign at or below zero leaves the capacity with general inputs undetermined.

## Paper version

**v1.1.** Sections 2 and 3 and Appendices A–D contain the minimal-resource witness and the binary coherent-state classification. Sections 4 and 5 and Appendices E–F add loss-prepared environments and the fixed-phase response. [WRS-P001511-v2](https://worldresearchstate.com/research/papers/WRS-P001511/v/2/) · [PDF on GitHub](https://github.com/eli3360593302-hue/published-preprints/blob/main/papers/balanced-beam-splitter/v1.1/Quantum%20communication%20through%20a%20balanced%20beam%20splitter%20with%20strictly%20Wigner-positive%20environments.pdf)

**v1.0.** §§3–6, Theorems 1–3 and the positive Glauber–Sudarshan example. [WRS-P001511-v1](https://worldresearchstate.com/research/papers/WRS-P001511/v/1/) · [PDF on GitHub](https://github.com/eli3360593302-hue/published-preprints/blob/main/papers/wigner-positive-balanced-capacity/v1.0/Quantum%20communication%20through%20a%20balanced%20beam%20splitter%20with%20strictly%20Wigner-positive%20environments.pdf)

## Related work

- [Lami et al., Supplement Example S10, a balanced-channel precursor](https://arxiv.org/html/2003.08895v2#Thmthm10)

[Browse topics](../README.md)
