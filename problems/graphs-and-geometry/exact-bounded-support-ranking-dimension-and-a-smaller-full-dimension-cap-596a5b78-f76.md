# Exact bounded-support ranking dimension and a smaller full-dimension cap

**Independently checked answer**

## Original problem

Determine the real semialgebraic dimension of A_{n,k} for every n≥2 and k≥1, where each independent ranking variable may have support size at most k.

On the real line, independent almost surely pairwise distinct variables; rank by strict ordering. Each support has cardinality ≤k. Dimension measured inside the ranking-law probability simplex.

[Turvey 2610.11895v1, §6 Problem 2 and Remark 1](https://arxiv.org/abs/2610.11895)

## Result

Let $\mathcal W_{n,k}$ be all words of length $nk$ that contain $k$ copies of each label $i\in[n]$. For a word $w$, write $I_{i,a}$ for the position of its $a$-th copy of $i$. Write $x_{i,k}=1$. For $a<k$ use the prescribed integer weights

$$
b=1+R! k^{nR},\qquad
 x_{i,a}=b^{(R+1)^{(i-1)(k-1)+a-1}},\qquad
 U_i=\sum_{a=1}^k x_{i,a}.
$$

Rank is taken over $\mathbb Q$. Rows of the integer matrix $M_w$ are indexed by $\sigma\in S_n$; columns by $i\in[n]$ and $1\le a<k$. For an $n$-tuple $h\in[k]^n$, let ${\rm ord}_w(h)$ be the permutation of the labels obtained by sorting $I_{i,h_i}$; there are no ties. Then set

$$
\begin{split}
 F_{w,\sigma}&=\sum_{{\rm ord}_w(h)=\sigma}\prod_{\ell=1}^n x_{\ell,h_\ell},\\
 (M_w)_{\sigma,(i,a)}
 &= U_i\sum_{\substack{{\rm ord}_w(h)=\sigma\\h_i=a}}\prod_{\ell\ne i}x_{\ell,h_\ell}
       -F_{w,\sigma}.
 \end{split}
$$

The answer is

$$
\boxed{\displaystyle \dim A_{n,k}=\max_{w\in\mathcal W_{n,k}}\operatorname{rank}_{\mathbb Q} M_w.} \tag{1}
$$

In particular, $1+\sum_{k=1}^{B_n-1}\mathbf1\{\text{right side of (1) at }k<d_n\}$ is an exact formula for the least support cap attaining full dimension. The weights are deliberately large to make (1) deterministic, with no real feasibility or random sampling step. A smaller alternative at the cost of more rank evaluations is to maximize over the integer grid $x_{i,a}\in\{1,\ldots,R+1\}$, using the same matrix.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
