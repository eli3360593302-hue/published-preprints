# Exact onsite measurement comparison and a five-sector criterion

**Result with limited scope**

## Original problem

For the D4 quantum double on Sajith et al.'s cylinder under iid E-charge decoherence, for every fixed p strictly below the information-theoretic S^(2) central-qubit recovery threshold, can the full five-dimensional logical qudit be recovered with vanishing logical diamond error after only the one complete on-site irrep syndrome record S^(2)?

Authors' smooth/flux-condensed cylinder in thermodynamic size, fixed E-charge-only incoherent noise channel, S^(2) on-site measurement record and conditioned recovery with no additional syndrome/fusion measurement. Preserve full logical input with arbitrary reference. Identify the threshold via central recovery in the same geometry; estimate ~0.165 only as a numerical marker.

[Sajith–Li–Song–Lu–Zhang §V.1 and §III.5 Eqs. (118)–(119).](https://arxiv.org/html/2610.05901v1#S5.SS1)

## Result

Write H=G^V for all site gauge transformations, U(h) for their unitary representation on the physical edges, and V_0 for the isometric encoding of the five-dimensional code. Every U(h)V_0=V_0. For a group configuration $\mathbf g$ ($g_e\in G$) and local gauges $h$, write $g_e^h=h_{i_e}g_e h_{f_e}^{-1}$. The two relative edge labels $g_e k_e^{-1}$ and $g_e^h(k_e^h)^{-1}=h_{i_e}(g_e k_e^{-1})h_{i_e}^{-1}$ are conjugate. The scalar $K_{E,p}$ is a class function. Eq.(40) therefore proves covariance for every matrix unit, including with an untouched arbitrary reference. As a result each encoded noisy operator $B=\mathcal N_p(V_0 X V_0^\dagger)$ commutes with every U(h), hence with all product character projectors $P_s$, for every logical operator X. Thus

$$
\sum_s P_s B P_s=B.
$$

The onsite measurement channel $\mathcal J(B)=\sum_s |s\rangle\!\langle s|\otimes P_s B P_s$ is a postprocessing of B, and discarding its classical flag restores exactly B on the image of $\mathcal N_p V_0$. Both channels have precisely the same optimal logical diamond recovery error at every finite lattice and p, whenever the optimizer ranges over unrestricted coherent CPTP recovery. The source's classical ML errors may still depend on the syndrome granularity. The argument is for onsite central projectors of the gauge representation; no claim of covariance or commuting output for the physically different pair-fusion projectors is needed.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
