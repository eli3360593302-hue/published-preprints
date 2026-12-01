# Exact flat-flow computation for the weighted-tree Narayana question

**Partial progress**

## Original problem

For any labelled tree T and any positive integer base coordinates and edge lengths, determine if the sum over unweighted DISTINCT lattice points of the translated tree zonotope of products of ordinary Narayana polynomials is real-rooted and if it is log-concave.

All paths including trees with one or two vertices; positive integers a_v and m_e. Lattice points counted once, no binomial multiplicities from edge copies. Both questions logically distinct after a non-real-root witness.

[Question 9.4, version 1 PDF p. 30; Theorem 6.5 just before covers unit forest edges only; Proposition 9.5 gives a non-zonotope non-LC example.](https://arxiv.org/html/2611.13479v1#S9.SS2)

## Result

There is also an exact limit on a possible proof via the stronger independently shifted Appell output. Write $\eta_d$ for the author's signed Appell family in §6.1, so $\eta_0(t)=1,\eta_1(t)=t,\eta_2(t)=t^2-1$. For the single length-two edge, both base coordinates $1$, imposing opposite real shifts gives

$$
\eta_2(t+c)+\eta_1(t+c)\eta_1(t-c)+\eta_2(t-c)
       =3t^2+c^2-2.
$$

This has two nonreal zeros when $c^2>2$. In Q9.4 the shift in both coordinates is tied. At $c=0$ the displayed output has real zeros. The independent-shift failure therefore rules out an overly strong transfer lemma and leaves the original tied-diagonal question untested by the counterexample.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
