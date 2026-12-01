# A nonzero restricted-noise threshold for the period-six XYZ ruby memory

**Independently checked answer**

## Original problem

For the family of XYZ ruby codes on three-face-colorable ruby lattices of one-dimensional linear size s, run the period-6 rewinding measurement schedule [ZZ on every blue edge, XX on every red edge, YY on every green edge, ZZ on every blue edge, YY on every green edge, XX on every red edge], repeated periodically. In the restricted stochastic Pauli-fault model in which the elementary faults are a single-qubit X fault immediately after an XX measurement, a single-qubit Y fault immediately after a YY measurement, or a single-qubit Z fault immediately after a ZZ measurement (with faults on the other qubit(s) of the just-measured edge or triangle identified by the measurement-induced stabilizer equivalence), does there exist p_th > 0 and a decoding procedure such that, for every physical fault rate 0 < p < p_th, the logical failure probability tends to zero as s tends to infinity? Establish this threshold claim from the observed O(s) fault-distance scaling and the detector syndromes of individual elementary faults.

[Section V.C, The decoding problem of the XYZ ruby code](https://arxiv.org/abs/2407.08566)

## Result

We prove that there are size-independent $C,\Delta<\infty$ and a decoder with failure probability bounded by

$$
C s^2(T+1)
  \frac{(2\max(1,\Delta)^2\sqrt{p})^{\lfloor s/2\rfloor}}
       {1-2\max(1,\Delta)^2\sqrt p}
\tag{1}
$$

for all sufficiently large $s$ and positive $p$ with the denominator positive. In particular $p<(16\max(1,\Delta)^4)^{-1}$ suffices for a nonzero threshold.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
