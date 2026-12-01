# Ordinary square-grid double-dimer loops have density 1/16

**Independently checked answer**

## Original problem

Prove or refute that the density of ordinary loops of the classical double-dimer model on the infinite square grid Z² is exactly 1/16 per vertex. The model is the superposition of two independent uniform bulk square-grid perfect matchings, and doubled edges do not count.

Uniform liquid square-grid law in infinite volume; ordinary loops of all lengths. Uniform even torus approximants have the same bulk limit.

[§1.6 second numerical density statement and §6.3.1 last sentence, square-grid value](https://arxiv.org/html/2510.07543v3#S6.SS3.SSS1)

## Result

We use the square-grid bulk μ, the translation-invariant uniform liquid law. The Kasteleyn local formulas and toroidal convergence are those of Kenyon–Okounkov–Sheffield, *Dimers and Amoebae* (KOS), Thms 2.1, 4.3. The inverse entries in a fixed periodic Kasteleyn gauge are O((1+distance)^−1), and the variance of a height difference is O(log(2+distance)); see KOS Lemma 4.4 and Thm 4.5. For applicability at uniform weights, one may use the two-vertex square fundamental cell, periods (1,1),(1,−1), horizontal entries 1 and vertical i, with the black representative a unit step east from white. The characteristic polynomial, after multiplication by a monomial and the torus phase changes z→−iz, w→−iw, is 1+z+w−zw. Its torus zeros (i,−i),(−i,i) are transverse: solving w=−(1+z)/(1−z) gives Re(z)=0, and the two angular derivatives at each zero are linearly independent over R. A partition into the two simple zeros and the smooth remainder gives the quoted inverse bound. In particular the phase is liquid, and KOS Thm 4.8 gives infinitely many enclosing double-dimer loops and hence no bi-infinite component almost surely. As usual, the orientation signs of any finite set of ordinary cycles are conditionally fair and independent given the uncolored union, by exchanging the two local matching colors on each cycle separately.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
