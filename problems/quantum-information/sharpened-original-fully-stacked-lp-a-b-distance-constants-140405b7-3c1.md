# sharpened original fully stacked LP(A,b) distance constants

**Independently checked answer**

## Original problem

Improve the guaranteed constant in the distance bound of the original fully stacked LP(A,b) Theorem 36 for general b. Preserve all original restrictions, both sectors and the improvements when the scalar-modulus matrix is surjective. No claim of globally best constants is implicit in the source wording.

q arbitrary prime power; ℓ≥2; nonconstant b with b(0)≠0 and order e dividing ℓ, including repeated roots; A and A^T (α,β)-expanding and w-limited in the source symbol metric; 0<α<1, 0<β≤1, arbitrary positive row and column counts. The operation is fully stacked; this is separate from partial-stack distance.

[§VIII p.40 expressly asks to improve the constants in Theorem 36 for general b; exact starting hypotheses §V Proposition/Lemmas 31–35 and Theorem 36](https://arxiv.org/html/2611.15952v1#S8)

## Result

Use the source's positive matrix dimensions $r,n$, prime power $q$, lift $\ell\ge2$, $R_\ell=\mathbb F_q[x]/(x^\ell-1)$, nonconstant $b$ with $b(0)\ne0$, order $e\mid\ell$, $L=\ell/e$, and the same fully stacked source LP code. The physical symbol metric is Hamming weight on coefficients. Let $A,A^T$ be $w$-limited and $(\alpha,\beta)$-expanding, with $0<\alpha<1$, $0<\beta\le1$, exactly as in Theorem 36. Define

$$
b_w=|b|,\quad w'=\max(w,b_w),\qquad
 j=\left|(x^e-1)/b\right|,\qquad a=\frac{L-1}{L}.
$$

The quotient weight is its ordinary polynomial number of nonzero coefficients; $1\le j\le e$, since $b$ is nonconstant. In the length-$e$ ring $R_e=\mathbb F_q[x]/(x^e-1)$, let $\Delta_{\rm im}$ and $\Delta_{\rm ann}$ be the least nonzero symbol weights in the ideals $bR_e$ and $\operatorname{ann}_{R_e}(b)$, with value $+\infty$ for the zero ideal. The second ideal is nonzero because $b$ is a nonconstant divisor; in particular $\Delta_{\rm ann}\ge1$. Define

$$
C(k)=\frac{\alpha\ell k}{\max(j,2/\beta)},\qquad
 I=\frac{L\,\Delta_{\rm im}}{\max(1,2a b_w/\beta)},\qquad
 J=\frac{L\,\Delta_{\rm ann}}{1+2 a w/\beta}.
\tag{1}
$$

Then

$$
d_Z\ge\min\{C(n),I,J\},\qquad d_X\ge\min\{C(r),I,J\}.
\tag{2}
$$

If $A\bmod b$ is surjective, $d_Z\ge C(n)$; if $A^T\bmod b$ is surjective, $d_X\ge C(r)$, even when the residue ring has nilpotents. If there is no nondegenerate logical of an indicated type, use the usual distance $+\infty$. The original witness giving the upper bound $|(x^\ell-1)/b|$ for unequal dimensions is unaffected.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
