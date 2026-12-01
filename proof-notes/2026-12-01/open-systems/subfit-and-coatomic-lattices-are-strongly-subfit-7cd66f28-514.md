# Subfit and coatomic lattices are strongly subfit

[Research question card](../../../problems/open-systems/subfit-and-coatomic-lattices-are-strongly-subfit-7cd66f28-514.md)

## Original problem

Let L be an arbitrary frame. Assume that L is subfit: for every distinct a,b in L, there is c in L such that either a ∨ c = 1_L and b ∨ c ≠ 1_L, or b ∨ c = 1_L and a ∨ c ≠ 1_L. Assume also that L is coatomic: every q < 1_L lies below a coatom r (that is, r < 1_L and there is no x with r < x < 1_L). Must L be strongly subfit, namely, for every distinct p,q in L, does there exist a coatom r in L such that either p ∨ r = 1_L and q ∨ r ≠ 1_L, or q ∨ r = 1_L and p ∨ r ≠ 1_L?

[Section 5.2, Question 5.2.12](https://arxiv.org/abs/2411.13482)

## Result

Gehrke–Pozzan–Viale, *Reflecting compact T1-spaces into bounded distributive lattices*, [arXiv:2411.13482v3, Question 5.2.12](https://arxiv.org/html/2411.13482v3#S5.SS2). Its answer is yes for every frame, and the proof only uses the bounded join-semilattice structure and these separation axioms.

## Proof and verification

Gehrke–Pozzan–Viale, *Reflecting compact T1-spaces into bounded distributive lattices*, [arXiv:2411.13482v3, Question 5.2.12](https://arxiv.org/html/2411.13482v3#S5.SS2). Its answer is yes for every frame, and the proof only uses the bounded join-semilattice structure and these separation axioms.

For any distinct \(p,q\), exchange the names if necessary so that \(p\not\le q\). By subfitness, some \(c\) satisfies \(p\vee c=1\) and \(q\vee c<1\). (Equivalently one can use subfitness on the strict ordered pair \(q<p\vee q\).) Definition 5.2.1 gives a coatom \(r\ge q\vee c\). Then \[
p\vee r\ge p\vee c=1,\qquad q\vee r=r<1.
\]
So \(r\) is a witness under Definition 5.2.9. No compactness or spatiality is required. For the reverse direction in a bounded distributive lattice, as noted in the source, strong subfitness gives coatomicity by separating \(1\) from any \(q<1\), and gives ordinary subfitness by separating \(q<p\vee q\). Combined with the paper's Proposition 5.2.10, in the frame setting this implies that m-spatiality is equivalent to subfitness together with coatomicity.

The current arXiv v3 contains the literal question. The [Fundamenta Mathematicae listing](https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/accepted) and [institutional record](https://iris.unito.it/handle/2318/2165831) publicly list the article as accepted/in press, without separate accessible final text found. An exact question and equivalence search plus author and GitHub/Lean-oriented checks surfaced the public original and associated talks, with no verified same-range published answer in those results. Lemma 5.2.15 in the original gives a compact result. The coatom extension above eliminates compactness under the precise coatomic hypothesis.
