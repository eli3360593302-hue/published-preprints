# A square-root query overhead for one total Boolean output

**Independently checked answer**

## Original problem

For fixed bounded worst-case error 0<ε<1/2 (for example ε=1/3), is there a family of total Boolean functions f_n:{0,1}^n→{0,1} with Q_ε(f_n)≥n/2+c√n for an absolute c>0 and all sufficiently large n? Alternatively prove a universal upper bound n/2+o(√n) for single-bit outputs.

Quantum queries to a standard bit-response/phase input oracle and arbitrary oracle-independent operation. Total input domain, single-bit output, worst-case over inputs. No promise, Hamming-weight output, or full bit-string recovery.

[Deng, Hao, Lin, Liu, Mirrokni, Shao, Woodruff arXiv:2611.09809v1 §1 discussion immediately after the Hamming-weight corollary, following Thms1.1–1.4.](https://arxiv.org/html/2611.09809v1#S1)

## Result

**Theorem.** There is a family of total functions $f_n:\{0,1\}^n\to\{0,1\}$ such that, for every sufficiently large integer $n$,

$$
Q_{1/256}(f_n)>\frac n2+\frac{\sqrt n}{10}.
\tag{1}
$$

Here $Q_\varepsilon$ is worst-case quantum query complexity with error cap $\varepsilon$ in the standard bit oracle, equivalently the phase bit oracle with a control bit. By monotonicity the same lower bound holds for every $0\le\varepsilon\le 1/256$; larger errors (including $1/3$) are not asserted. The absolute positive constant in (1) provides the existence branch in the original question. Only standard oracle queries are used in the model; there is no symmetry, promise, restriction on adaptivity or multioutput requirement.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
