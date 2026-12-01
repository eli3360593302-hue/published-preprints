# Motzkin-size recurrence for two-stripe difference necklaces

**Result with limited scope**

## Original problem

Prove a substantially better asymptotic bound on the order than the labelled acyclic maximum-degree-two graph count cited in §5.

Let 0<a<b be coprime. N_a,b(n) counts Hamiltonian cycles in the interval distance graph with exactly two absolute differences; take the order of the minimal eventual recurrence.

[JIS 25 (2022) 22.5.3, §5 middle paragraph, physical p19, before Table 4.2](https://cs.uwaterloo.ca/journals/JIS/VOL25/White/white2.pdf#page=19)

## Result

All coprime integers $0<a<b$ in [White–Guy–Scheidler §5, p. 19](https://cs.uwaterloo.ca/journals/JIS/VOL25/White/white2.pdf#page=19). The order of the minimal eventual linear recurrence for $N_{a,b}(n)$ is at most $M_{a+b}$, the Motzkin number on $a+b$ positions. In particular the bound is $O(9^b/b^{3/2})$, uniformly over $a<b$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
