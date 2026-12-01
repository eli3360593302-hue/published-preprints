# The six tensor nuclear-norm decomposability bounds

**Independently checked answer**

## Original problem

Fix an order d \ge 3 and an ambient real tensor space R^{n_1\times\cdots\times n_d}. For each tensor T, let V_k=spn_k(T) be the column space of its mode-k matricization, and, for I\subseteq[d], let \mathbb{T}^I(T)=span(\bigotimes_{k=1}^d W_k), where W_k=V_k^\perp for k\in I and W_k=V_k otherwise. Put X_{\ge r}(T)=\bigoplus_{I\subseteq[d],\ |I|\ge r}\mathbb{T}^I(T). With \|A\|_\sigma=max_{\|x_k\|_2=1}\langle A,x_1\otimes\cdots\otimes x_d\rangle and \|T\|_* the corresponding tensor nuclear norm, define Z(T)={0} if T=0 and otherwise Z(T)={Z\in\mathbb{T}^{\varnothing}(T):\langle Z,T\rangle=\|T\|_*,\ \|Z\|_\sigma=1}. Define \underline{\tau}(X_{\ge r}) to be the minimum over T of the largest t such that \|Z+X\|_\sigma\le1 for every Z\in Z(T) and X\in X_{\ge r}(T) with \|X\|_\sigma\le t, and define \overline{\tau}(X_{\ge r}) to be the maximum over T of max{\|X\|_\sigma:Z\in Z(T),\ X\in X_{\ge r}(T),\ \|Z+X\|_\sigma\le1}. Prove that \underline{\tau}(X_{\ge2})=1/\sqrt{3} and \overline{\tau}(X_{\ge2})=2/\sqrt{3} when d=3; that \underline{\tau}(X_{\ge2})\le((d-2)/d)^{(d-2)/2}, hence lim_{d\to\infty}\underline{\tau}(X_{\ge2})\le1/e, and \underline{\tau}(X_{\ge2})\ge1/(d-1) for every d\ge3; that \overline{\tau}(X_{\ge2})\le2(d-2)/(d-1) for every d\ge5; that \overline{\tau}(X_{\ge1})\le2d/(d+1); and that lim_{d\to\infty}\overline{\tau}(X_{\ge2})\ge\overline{\tau}(X_{\ge2}) evaluated at d=200 \ge1.319.

[Section (conjecture)](https://arxiv.org/abs/2510.04647)

## Result

For $X\in E_2$, group the multilinear expansion by the first and second orthogonal-complement factors $i<j$. In that group the remaining slots $k>j$ remain their original unit vectors, and all earlier slots except $i$ are core. Thus

$$
|X(x)|\le \|X\|_\sigma\sum_{i<j}s_i s_j\prod_{\substack{k<j\\k\ne i}}c_k.
$$

Put $w_i=(\prod_{k<i}c_k)(1-c_i)$. Each summand is at most $w_i+w_j$. Indeed $s_i s_j\le1-c_i c_j=(1-c_i)+c_i(1-c_j)$. Multiply by $(\prod_{k<i}c_k)(\prod_{i<k<j}c_k)$, and in the first term drop the second product. Summing pays each $w_i$ exactly $d-1$ times, and $\sum_iw_i=1-C$. Consequently $|Z(x)+X(x)|\le1$ whenever $\|X\|_\sigma\le1/(d-1)$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
