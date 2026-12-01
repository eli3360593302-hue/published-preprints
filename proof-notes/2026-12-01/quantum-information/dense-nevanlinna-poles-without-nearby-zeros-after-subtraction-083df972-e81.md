# dense Nevanlinna poles without nearby zeros after subtraction

[Research question card](../../../problems/quantum-information/dense-nevanlinna-poles-without-nearby-zeros-after-subtraction-083df972-e81.md)

## Original problem

For meromorphic Nevanlinna functions m_j with pole count in every nondegenerate J⊂I tending to infinity, and complex analytic g near I, must the number of zeros of m_j−g in each open complex neighborhood U of J within that domain tend to infinity?

Fixed sequence and analytic g; I and J real intervals. Require U where g is defined. Counts of poles without cancellation since g holomorphic.

[Marco Marletta, CTU 2015-22, AIM workshop PDF §12.1(i)](https://nsa.fjfi.cvut.cz/problems/04_AIM_2015/2015-22/2015-22_AIM_Marletta.pdf)

## Result

Take $J=(-1/2,1/2)$ and the fixed open complex neighborhood $U=\{z:|z|<3/4\}$ of its closure. Both (i) and (ii) fail: the zero count is always zero while the pole count in $U$ grows linearly. The result is the same for multiplicity counting. One common counterexample answers the two closely linked statements; count once, tied to #4943, with #4944 the companion discrepancy card.

## Proof and verification

[Marco Marletta, AIM 2015, §12.1(i)–(ii)](https://aimath.org/pastworkshops/nonselfadjointproblems.pdf#page=5), also on the [CTU author-problem sheet](https://nsa.fjfi.cvut.cz/problems/04_AIM_2015/2015-22/2015-22_AIM_Marletta.pdf), asks for growing zero counts and bounded zero–pole discrepancy in complex neighborhoods after subtracting a complex-analytic function from a sequence of Nevanlinna functions with diverging local pole counts. Both answers are negative as written, by the same witness. The sequence can be the normalized Weyl functions of a single free half-line Jacobi operator's finite sections. The source's final remark about existence of the normalized pole count is also insufficient in the literal contract, because in this example those limits exist and are strictly positive on every nondegenerate subinterval.

## Certified free Jacobi example

For \(n\ge1\), let \(J_n\) be the real symmetric \(n\times n\) matrix with zero diagonal and ones on the adjacent off-diagonals, and \(m_n(z)=e_1^*(J_n-zI)^{-1}e_1\). Put \(m_0=0\) only as an initializer. The normalized sine eigenvectors have strictly positive squared first component at every eigenvalue \(\lambda_{n,k}=2\cos(k\pi/(n+1))\), \(k=1,\ldots,n\). In fact the \(j\)-th component before normalization is \(\sin(jk\pi/(n+1))\), and the first is nonzero for every \(k\). Thus \(m_n(z)=\sum_k c_{n,k}/(\lambda_{n,k}-z)\), with \(c_{n,k}>0\) and \(\sum_k c_{n,k}=1\). Its imaginary part has the prescribed strict sign in each nonreal half-plane, and the real simple poles are exactly those listed. Let \(I=(-1,1)\). For each nondegenerate interval with endpoints \(-1\le a<b\le1\), counting the equally spaced angles gives
\[
 \#\{\lambda_{n,k}\in (a,b)\}
 =\frac{n+1}{\pi}\big[\arccos(a/2)-\arccos(b/2)\big]+O(1).
\]
Including either endpoint changes the count by at most two. In particular the normalized limits for all these intervals exist, are finite and strictly positive.

Let \(\Omega=\{z:|z|<3/2\}\) and
\[
 g(z)=\frac{-z+i\sqrt{4-z^2}}{2}
\]
where the square root is holomorphic with positive value at \(z=0\). The principal root works since \(\operatorname{Re}(4-z^2)>0\) on \(\Omega\). This fixed analytic function satisfies \(g(z)^2+zg(z)+1=0\), so it is finite, nonzero, and fixed by the Möbius automorphism \(M_z(w)=-1/(z+w)\) of the Riemann sphere. The finite Jacobi Schur complement gives \(m_{n+1}(z)=M_z(m_n(z))\). The identity holds also at poles when interpreted as a meromorphic identity into the sphere. If \(m_n(z)=g(z)\) at any point of \(\Omega\), applying the inverse automorphism \(n\) times gives \(0=m_0(z)=g(z)\), a contradiction. Therefore \(m_n-g\) has **zero zeros** throughout \(\Omega\) for every \(n\). It has all the poles of \(m_n\) there, since \(g\) is holomorphic.

Take \(J=(-1/2,1/2)\) and the fixed open complex neighborhood \(U=\{z:|z|<3/4\}\) of its closure. Both (i) and (ii) fail: the zero count is always zero while the pole count in \(U\) grows linearly. The result is the same for multiplicity counting. One common counterexample answers the two closely linked statements; count once, tied to #4943, with #4944 the companion discrepancy card.

One can see the mechanism also without matrix inversion. On \(\Omega\) the other fixed point is \(h=1/g\), and the exact quotient
\[
 \frac{M_z(w)-g}{M_z(w)-h}=g^2\,\frac{w-g}{w-h}
\]
follows from \(M_z(w)-g=-g(w-g)/(z+w)\). Iterating at \(w=0\) gives a nonzero quotient \(g^{2n+2}\) wherever evaluated projectively. The matched holomorphic subtractor is the continuation of the free infinite-tail Weyl function from above the real interval, and the finite iterations never take that fixed value. The argument is unchanged by the presence of many real poles.

## Scope checks and prior

If one instead requires \(g\) to take real values on the real interval, then (i) follows by interlacing: on every interval between two consecutive simple poles the negative-residue Nevanlinna function tends to \(-\infty\) just right of the first pole, and \(+\infty\) just left of the second. Subtracting a bounded real continuous function on the closed intervening interval preserves the opposite signs and gives a real zero by continuity. That reality condition is absent in the AIM and CTU statements, and the proof above uses their literal complex-analytic contract.

The closest original method is [Marletta–Naboko, Mathematika 60 (2014), pp. 415–443](https://doi.org/10.1112/S0025579314000126), [author accepted version Lemma 6 and Proposition 4](https://orca.cardiff.ac.uk/id/eprint/59700/1/sergnew-dec2013.pdf#page=14). It counts zeros of \(m_M-f\) for their specific finite-section boundary function \(f=v'(N)/v(N)\), on selected contours crossing gaps and with uniform boundary separation estimates. The \(g\) quantified in their Proposition 4 is an analytic test function *in the sums* over those already chosen zeros and poles. Those results have different assumptions and do not cover arbitrary analytic subtraction on each local \(U\). Duy [Osaka J. Math. 55 (2018), §3 Eq. (8), p. 606](https://ir.library.osaka-u.ac.jp/repo/ouka/all/70813/ojm55_04_595.pdf#page=13) gives the standard Jacobi stripping and infinite free quadratic identities. The finite Möbius fixed-value exclusion with the same analytic continuation and the local positive pole-count limit are the counterexample here. Checked the original AIM and CTU public sources, the author's Cardiff output list, arXiv and related journal precedents, exact-problem GitHub/Lean and Hexagon searches; no matching counterexample to the literal scope was verified.
