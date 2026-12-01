# Exact log-concavity thresholds for partitions into powers

**Independently checked answer**

## Original problem

For each k in {2,3,4,5,6}, let p^k(n) denote the number of partitions of the integer n into perfect k-th powers. Prove that the least integer N_k such that p^k(n)^2 >= p^k(n-1)p^k(n+1) for every integer n>N_k is N_2=1041, N_3=15655, N_4=637854, N_5=2507860, and N_6=35577568.

Log-concavity holds for n large (asymptotic results, e.g. Gafni / Ulas-type); the question is the exact threshold.

[Section 3.1, The k-th power partition function](https://arxiv.org/abs/2404.03153)

## Result

Let $p_k(n)$ count partitions into positive integral $k$-th powers with unrestricted multiplicities. For $k=2,3,4,5,6$ in order, the least $N_k$ for which $p_k(n)^2\ge p_k(n-1)p_k(n+1)$ for every $n>N_k$ is

$$
(1041,\ 15655,\ 637854,\ 2507860,\ 35577568).
$$

For every $n>N_k$ the inequality is strict, and at $n=N_k$ its reverse is strict.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
