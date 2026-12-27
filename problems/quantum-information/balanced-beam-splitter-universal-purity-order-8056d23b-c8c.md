# Is receiver purity always at least full-complement purity at balance?

**Published theorem** · Original question version **db1113131b5e** · Current record **e3a72361b06a**

## Research question

For an arbitrary finite block of balanced beam splitters, is the receiver output always at least as pure as the full complementary output, and what does that comparison imply for quantum codes?

The signal and incident environment are independent normal states, with arbitrary correlations within either block and no photon-number or energy restriction. The full complement includes the unused optical modes and the purifier of the fixed environment.

[Question in the paper · Introduction and §2, full complementary purity question](https://worldresearchstate.com/research/papers/WRS-P001512/v/1/paper.pdf#page=1)

## Result

Yes. Let $N\rho$ be the receiver output, $M\rho$ the full complement and $p(X)=\operatorname{Tr}X^2$. For an $m$-mode state $X$, mix two copies pairwise on balanced splitters and discard the sum modes to get the relative state $\mathcal R_m(X)$. Let $P_-$ project to odd total relative photon number. Then

$$
p(N\rho)-p(M\rho)=2\operatorname{Tr}\!\left[P_-\mathcal R_m(\rho)P_-\mathcal R_m(\sigma)\right]\ge0.
$$

With independent copies of a faithful vacuum–one-photon environment, equality holds exactly for pure signals, including at finite block length with entangled signals. In one mode the gap in $e_2(X)=(1-p(X))/2$ equals $\det(\sigma)\langle1|\mathcal R_1(\rho)|1\rangle$, with the determinant taken on the two-level support. Its ratio to $1-p(\rho)$ tends to zero on the equal mixture of vacuum and $|K\rangle$ as $K\to\infty$.

For an isometrically encoded $d\ge2$ dimensional code, let $\rho_{\rm code}$ be its encoded maximally mixed state and $p_E=p(M\rho_{\rm code})$. Every decoder obeys

$$
1-F_e\ge \frac{(d-1)^2p_E^2}{4(d+1)^2}.
$$

Thus no such finite-block code is exactly correctable. A faithful two-level environment and signal can satisfy strict purity order while the coherent information $S(N\rho)-S(M\rho)$ is positive.

## Scope

The universal purity order permits correlated environments. The pure-signal equality criterion uses independent identical copies of the faithful two-level environment. The finite-code bound depends on complementary purity, which can decrease with the block size.

## Paper version

§§2–5, Theorems 1–2, Corollary 3 and the entropy-order example. [WRS-P001512-v1](https://worldresearchstate.com/research/papers/WRS-P001512/v/1/) · [PDF on GitHub](https://github.com/eli3360593302-hue/published-preprints/blob/main/papers/balanced-bosonic-complementary-purity/v1.0/A%20universal%20purity%20law%20for%20balanced%20bosonic%20channels%20and%20their%20full%20complements.pdf)

## Related work

- [Griffet et al., two-copy interferometry](https://doi.org/10.1103/PhysRevA.108.023730)
- [Hertz et al., beam-splitter overlap identities](https://arxiv.org/html/2501.02047v1)

[Browse topics](../README.md)
