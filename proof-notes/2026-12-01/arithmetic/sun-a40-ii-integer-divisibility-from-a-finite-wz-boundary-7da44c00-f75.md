# Sun A40(ii), integer divisibility from a finite WZ boundary

[Research question card](../../../problems/arithmetic/sun-a40-ii-integer-divisibility-from-a-finite-wz-boundary-7da44c00-f75.md)

## Original problem

For every integer n>1, sum k=0..n−1 (28k²+18k+3)*binom(2k,k)^4*binom(3k,k)*(-64)^(n−1−k) is divisible by ((2n+1)n^2)*binom(2n,n)^2.

Every integer n>1. Exact printed modulus (2n+1)n^2 binom(2n,n)^2, all primes including 2.

[Sun 0911.5665v59 p.34 A40(ii) displayed integer congruence; Sun 2019 Conj.30 final integer congruence](https://arxiv.org/pdf/0911.5665v59#page=34)

## Result

For every integer $n>1$, the integer divisibility in Sun A40(ii), independently listed in the 2019 Conjecture 30, with the exact printed divisor $(2n+1)n^2\binom{2n}{n}^2$ including its 2-part. This version corrects the transcription of the original modulus in v5026 after independent review #4226. The real identity accompanying A40(ii) was established by Chu; the new argument here is for the integer statement.

## Proof and verification

**Scope.** For every integer \(n>1\), the integer divisibility in Sun A40(ii), independently listed in the 2019 Conjecture 30, with the exact printed divisor \( (2n+1)n^2\binom{2n}{n}^2 \) including its 2-part. This version corrects the transcription of the original modulus in v5026 after independent review #4226. The real identity accompanying A40(ii) was established by Chu; the new argument here is for the integer statement.

Write \(P(j)=28j^2+18j+3\), \(b_j=\binom{2j}{j}\), and
\[
T_n=\sum_{j=0}^{n-1}P(j)b_j^4\binom{3j}{j}(-64)^{n-1-j},
\qquad D_n=(2n+1)n^2 b_n^2.
\]
The claim is \(D_n\mid T_n\).

## Exact finite boundary

The following pair is the factorial specialization of Feng–Hou, arXiv:2506.19221v1, proof of Theorem 1.2 (5). For integers \(n\ge1\), \(0\le k\le n\), put
\[
C(n,k)=\frac{(-1)^{n+k}(3n+k-1)!(2n+2k)!(2n)!^2}
{64^n4^k(n-k)!(n+k)!^4 n!^4},\qquad
\alpha(n,k)=28n^3+28n^2k+18n^2+8nk^2+12nk+3n+2k^2+k.
\]
Set \(F(n,k)=n^2(n-k)C(n,k)\), \(G(n,k)=\alpha(n,k)C(n,k)/4\). Take both zero for \(k>n\), and at \(n=0\) take all zero except \(G(0,0)=1/4\). Then
\[
F(n+1,k)-F(n,k)=G(n,k+1)-G(n,k).
\]
For the interior, divide by \(C(n,k)\), put \(L=n+k+1\), \(B=3n+k\) and \(E=2n+2k+1\), and multiply by \(8L^3\). The equality becomes
\[
-B(B+1)(B+2)E(2n+1)^2-8L^3 n^2(n-k)
=-\alpha(n,k+1)BE(n-k)-2\alpha(n,k)L^3,
\]
which follows by expanding the two polynomials. The formulas for the ratios also apply at \(k=n\) by interpreting \(C(n,n+1)/C(n,n)=0\). At \(n=0,k=0\), \(F(1,0)=-1/4\), and all other \(n=0\) identities follow from zero support.

Sum over the square \(0\le j,k\le n-1\). The upper \(G(j,n)\) and the starting \(F(0,k)\) vanish. Also \(G(j,0)=P(j)b_j^4\binom{3j}{j}/[12(-64)^j]\), including \(j=0\). Thus \(\sum_{k=0}^{n-1}F(n,k)=-\sum_{j=0}^{n-1}G(j,0)\). On multiplying by \(-12(-64)^{n-1}\) and dividing by \(D_n\), this gives the exact representation
\[
\frac{T_n}{D_n}=
\frac{3}{16(2n+1)}
\sum_{\ell=n}^{2n-1}(-1/4)^{\ell-n}
\mathcal B(\ell),\qquad
\mathcal B(\ell)=\binom{2n+\ell-1}{2n-\ell-1}\binom{2\ell}{\ell}^2 .\tag{1}
\]
The factorization is from the factorial quotient with \(A=2n-\ell-1\), namely \((2\ell+A)!(2\ell)!/[A!\ell!^4]\).

## Odd primes

By (1) only odd primes dividing \(D=2n+1\) need checking. Fix such a prime \(p\) and put \(a=v_p(D)\). For any \(q=p^j\mid D\), let \(b=\ell\bmod q\) and \(c=A\bmod q\), using least nonnegative residues. Since \(A=D-\ell-2\), \(c\equiv-b-2\bmod q\). In the Legendre sum for \(v_p(\mathcal B(\ell))\), the contribution at \(q\) is
\[
\left\lfloor\frac{2b+c}{q}\right\rfloor+\left\lfloor\frac{2b}{q}\right\rfloor .
\]
It is at least one whenever \(b\ne0,1\): for \(2\le b\le q-2\), \(2b+c=q+b-2\), and for \(b=q-1\) use \(c=q-1\). Contributions at higher powers are nonnegative since both factors of \(\mathcal B\) are binomial integers.

Pair each \(\ell\equiv0\bmod p\) with \(\ell+1\). A paired start cannot be the last index \(2n-1\equiv-2\bmod p\). Write \(d=\min(a,v_p(\ell))\). At every \(q=p^j\) with \(d<j\le a\), the residue of \(\ell\) is neither 0 nor 1, so \(v_p(\mathcal B(\ell))\ge a-d\). The ratio for the paired weighted summands is given by
\[
\frac{\mathcal B(\ell+1)}{4\mathcal B(\ell)}
=\frac{(D+\ell-1)(D-\ell-2)(2\ell+1)}{2(\ell+1)^3}
\equiv 1\pmod{p^d}.
\]
The minus sign between weights produces total valuation at least \(a\) for each pair. An unpaired \(\ell\not\equiv0,1\bmod p\) is already divisible by \(p^a\). The only possible unpaired residue 1 is \(\ell=n\). Since \(2n+1\equiv0\bmod p\), this requires \(p=3\). At \(q=3^j\) for \(j\ge2\), \(n\bmod q=(q-1)/2\ge4\), so \(\mathcal B(n)\) contributes at least \(a-1\) powers of 3. The prefactor 3 in (1) supplies the last factor. This proves \(p\)-integrality of (1) for every odd prime.

## The prime 2

Let \(s_2(j)\) denote the number of ones in the binary expansion. A term of \(T_n\) has valuation at least \(6(n-1-j)+4s_2(j)\ge 4s_2(n-1)\), using \(v_2(b_j)=s_2(j)\) and the fact that one increment raises \(s_2\) by at most one. On the other hand
\[
v_2(D_n)=2v_2(n)+2s_2(n)=2+2s_2(n-1).
\]
For \(n>1\), \(s_2(n-1)\ge1\) and the required inequality follows. This completes all-prime integrality in the original modulus.

## Sources and checks

- [Sun A40(ii), arXiv:0911.5665v59 p.34](https://arxiv.org/pdf/0911.5665v59#page=34), [EJC #P9, Conjecture 8(ii)](https://doi.org/10.37236/3022), and [Sun 2019 Conjecture 30, final divisibility display](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences). The rendered PDF shows the 2 as a superscript of n.
- [Feng–Hou, arXiv:2506.19221v1, (20) and the proof of (5)](https://arxiv.org/pdf/2506.19221v1#page=12) give the WZ pair and evaluate a half-width rectangle for prime cutoff modulo \(p^2\). The finite square in (1) uses its exact boundary for every integer \(n\) and the additional divisibility comes from the paired terms. [Chu, Kodai Math. J. 41 (2018), Example 14](https://www.jstage.jst.go.jp/article/kodaimath/41/3/41_512/_pdf/-char/en#page=14) proves the reciprocal real sibling, after reindexing.
- A symbolic expansion replayed the certificate. Exact rational replay of (1) passed for \(1\le n\le80\); direct integer replay at the printed modulus passed for \(2\le n\le1000\).
