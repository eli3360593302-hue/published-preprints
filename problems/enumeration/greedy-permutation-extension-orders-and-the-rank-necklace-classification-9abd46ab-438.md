# Greedy permutation extension orders and the rank-necklace classification

**Independently checked answer**

## Original problem

Classify sequences of extension preferences that make the greedy overlap algorithm return a universal cycle. Include exact uniform rank-list order with arbitrary initial state and distinguish prescribed realized orders from adaptive policies.

All n≥2, arbitrary seed σ in S_(n−1), exact local rank extensions of §2.1. Alphabet optimization is a different question.

[§4.1, last paragraph, accepted original physical p11, lines following minimum alphabet](https://www.irif.fr/~steiner/universal_cycles.pdf#page=11)

## Result

**Result.** For an arbitrary seed, successful extensions are classified by a last-exit tree and the appropriate boundary test. The tree asks whether the schedule visits every pattern. The boundary test asks whether those same windows can be realized by one cyclic word. Two further tests distinguish literal truncation as any universal cycle from literal truncation preserving the exact window order. If the preference is a single fixed ordering of the $n$ ranks, used at every visit to every state, the following explicit classification of the last-exit stage requires only its last rank $r$. The boundary tests then classify its cyclic realization and its literal greedy cut, for every such preference:

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
