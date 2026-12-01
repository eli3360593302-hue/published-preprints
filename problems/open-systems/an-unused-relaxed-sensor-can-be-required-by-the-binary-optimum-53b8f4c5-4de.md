# An unused relaxed sensor can be required by the binary optimum

**Independently checked answer**

## Original problem

Let m,m_0 be integers with 1 <= m_0 <= m, let J:R^m -> R be continuous, and, for each p in [0,1], set K_{m_0}^p={w in R^m: 0 <= w_k <= 1 for k=1,...,m and sum_{k=1}^m w_k^p <= m_0}, with 0^0=0. Suppose w^* is a global minimizer of J over K_{m_0}^1 and w_k^*=0 for some k in {1,...,m}. Is it true that, for every p in [0,1) and every global minimizer w^{*p} of J over K_{m_0}^p, one has w_k^{*p}=0?

[Section 2, Optimality in the sensor placement problem](https://arxiv.org/abs/2410.16590v5)

## Result

The design $e_1$ is feasible for every such $p$. As $K^p_1$ is compact, optimizers exist, and every optimizer has $w_1>0$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
