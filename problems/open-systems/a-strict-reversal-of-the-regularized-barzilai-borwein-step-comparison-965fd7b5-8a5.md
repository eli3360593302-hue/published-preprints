# A strict reversal of the regularized Barzilai–Borwein step comparison

**Result with limited scope**

## Original problem

Let n\ge2 and minimize f(x)=\tfrac12x^T A x-b^T x, where A=diag(A_1,1), A_1=diag(a_1,\ldots,a_{n-1}), \lambda:=a_1\ge\cdots\ge a_{n-1}:=\gamma>1, and \lambda>2. For the RBB gradient iteration x_{j+1}=x_j-(\alpha_j^{RBB})^{-1}g_j, with g_j=Ax_j-b and \tau_j\ge0, define \alpha_j^{RBB}=(g_{j-1}^TAg_{j-1}+\tau_j g_{j-1}^TA^2g_{j-1})/(g_{j-1}^Tg_{j-1}+\tau_j g_{j-1}^TAg_{j-1}). At an index k for which g_{k-1}=((g_{k-1}^1)^T,g_{k-1}^{(n)})^T and g_k=((g_k^1)^T,g_k^{(n)})^T have both displayed components nonzero, define \eta_j,\bar{\eta}_j\in[\gamma/\lambda,1] by (g_j^1)^TA_1g_j^1=\eta_j\lambda\|g_j^1\|_2^2 and (g_j^1)^TA_1^2g_j^1=\bar{\eta}_j\eta_j\lambda^2\|g_j^1\|_2^2. Is it true, for every such k and every admissible choice of \tau_k,\tau_{k+1}\ge0, that \bar{\eta}_{k-1}\le\eta_k implies \alpha_k^{RBB}\le\alpha_{k+1}^{RBB}? Prove the implication or give a counterexample.

[Section 4, Adaptive choice of τ_k](https://arxiv.org/abs/2512.21972v1)

## Result

[Xin Xu, arXiv:2512.21972v1, §4 before Eq. (90) and §5.1](https://arxiv.org/pdf/2512.21972v1#page=14) suggests that $\bar\eta_{k-1}\le\eta_k$ should give $\alpha_k^{\rm RBB}\le\alpha_{k+1}^{\rm RBB}$ with high probability. The exact registered pointwise question asks whether the implication holds for every admissible diagonal example and every choice of the two regularization parameters. The source specifies no probability law for this sentence. We give a strict failure for every choice of the two parameters on the same open set of initial gradients.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
