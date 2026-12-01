# third-exchange modular diagnostics

**Result with limited scope**

## Original problem

Fix a nonzero complex number q that is not a root of unity, and work with level-zero U_q(\widehat{\mathfrak{sl}}_2). For each integer n\geq 1, let a word a_1\cdots a_k denote the ordered tensor product [a_1,a_1]\otimes\cdots\otimes[a_k,a_k] of two-dimensional evaluation modules with evaluation parameters q^{a_i}; thus 0=[0,0], 2=[2,2], and powers denote repeated concatenation. Is there an isomorphism of U_q(\widehat{\mathfrak{sl}}_2)-modules 00^n2^n0^n \cong 0^n2^n0^n0 for every n\geq 1 (equivalently, do the modules 0 and 0^n2^n0^n commute under the paper's ordered tensor product)? The paper proves this for n=1 and verifies it by brute-force computation for n=2.

[Section 11.4, Questions discussed in text](https://arxiv.org/abs/2505.11605v2)

## Result

The two words $0^4 2^3 0^3$ and $0^3 2^3 0^4$ were represented on the actual $2^{10}$-dimensional tensor modules of (2.2) and (2.4). The basis of weight $10-2k$ is the set of $k$-subsets of down sites. On an up site $j$, the lowering generators $f_1,e_0$ have coefficients $q^{-m_{\rm before}},q^{a_j-m_{\rm after}}$, respectively, where $m_{\rm before}$ and $m_{\rm after}$ are the finite-type weights of the sites on the indicated sides. On a down site the raising generators $e_1,f_0$ have coefficients $q^{m_{\rm after}},q^{m_{\rm before}-a_j}$. The shifts $a_j=0,2$ are precisely the original evaluation parameters.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
