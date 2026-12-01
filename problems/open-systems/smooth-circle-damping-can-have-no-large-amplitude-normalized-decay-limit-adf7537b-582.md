# Smooth circle damping can have no large-amplitude normalized decay limit

**Independently checked answer**

## Original problem

For every smooth positive-semidefinite Hermitian matrix damping a on S^1, does the finite limit lim_{lambda→∞} C_infty(lambda a)/lambda exist, with C_infty from the actual normalized energy decay along the circle geodesic transport? Resolve the explicitly named smooth-circle case.

One fixed smooth PSD Hermitian field on S^1; both geodesic directions; finite-dimensional matrix fiber, all real positive amplitudes. A real symmetric uniformly positive example also qualifies.

[§2.4 end, printed pp.43–44, after Eq. (2.33), sentence about even the smooth circle](https://publication-theses.unistra.fr/public/theses_doctorat/2018/Klein_Guillaume_2018_ED269.pdf#page=52)

## Result

Indeed every transfer is contractive and $\|E_l-I\|=1-e^{-\lambda w_l}\le\lambda w_l$, so telescoping proves convergence and (1). Finite products are the actual circle ODE transfers truncated just past the $n$-th pulse. Continuity of the fundamental solution in its arc endpoint proves that their limit is the actual transfer across the accumulation point. The same tail bound gives convergence uniformly on compact positive $\lambda$-intervals.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
