# a merged decoder from the actually measured partial syndrome

**Independently checked answer**

## Original problem

Build and certify a merged-factor decoder using only the measured s<m trace syndromes of the original additive lifted-product code. At fixed q=4,s=1, preserve every likelihood of Bayesian inference on an original unsplit GF(4) Tanner check at given syndrome and run a sparse syndrome-based decoder, with rigorous comparison to the exact original posterior and no extra syndrome measurements.

Fix the source §IV stabilizer check matrices, ideal syndrome code-capacity model initially and source independent qudit noise prior. An additive syndrome constraint is the preimage coset of the measured s traces, allowing its full uncertainty. A useful first benchmark verifies exact factor messages on trees and checks against trace-additive BP on the actual code's 4-cycles; only general family performance with an explicit error target counts as the extension.

[§VIII merged decoder follow-up, §VI Algorithm 2 and Eq. (87), §VII determinant analysis.](https://arxiv.org/html/2611.15952v1)

## Result

Use the merged local factor $\phi_c(e_{\partial c})={\bf1}\{\sum_j L_{cj}(e_j)=y_c\}$ and the original independent one-site priors $\nu_j$. The unnormalized true posterior is $\prod_j\nu_j(e_j)\prod_c\phi_c$. This identity is pointwise, because $\phi_c$ is precisely the product of the $s$ actually measured scalar-trace indicators. It holds on every original graph with all shared symbols retained, hence preserves probabilities of every error word, logical class and marginal. Replace $\alpha$ by $\beta$ for X errors. For the joint depolarizing posterior use a $q^2$-entry joint one-site table and have each check act through the appropriate component; no X–Z stochastic factorization is required.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
