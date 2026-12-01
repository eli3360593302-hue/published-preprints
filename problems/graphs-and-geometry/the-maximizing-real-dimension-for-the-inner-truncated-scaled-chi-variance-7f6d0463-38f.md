# The maximizing real dimension for the inner-truncated scaled chi variance

**Independently checked answer**

## Original problem

Fix a finite mean M>0. For r<0, n in R, and the inner-truncated scaled chi law on R in [a,infinity) with density g(R;sigma,r,n)=2 exp(-R^2/(2 sigma^2)) R^(n-1)/((sqrt(2)sigma)^n Gamma(n/2,r^2/2)), where Gamma(s,x) is the upper incomplete Gamma function, a=-r sigma>=0, and sigma=M Gamma(n/2,r^2/2)/(sqrt(2) Gamma((n+1)/2,r^2/2)) so that E[R]=M (hence M>a), let V(n,r)=M^2[Gamma(n/2,r^2/2) Gamma((n+2)/2,r^2/2)/Gamma((n+1)/2,r^2/2)^2-1], and let n_vmx(r) be a real n attaining the maximum of V(n,r) over n in R. Prove or disprove that, as |r| tends to 0, max_{n in R} V(n,r) tends to infinity and n_vmx(r) tends to -1; moreover, determine whether there is an epsilon>0 such that, for every r with 0<|r|<epsilon, V(n,r) has a local maximum with respect to n at n=-1.

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 7.1, Variance in the inner truncation case, R in \[a, infinity); quote: "Hence, for UTSCDs with distributional dimensions or degrees of freedom, n in R, the maximal variance appears to be theoretically unbounded as the number of dimensions approaches -1. Although it appears true that n_vmx -> -1 as beta -> 0 for all M, there seems to be a local maximum in Var with respect to n at n_vmx for any sufficiently small value of beta."](https://arxiv.org/abs/2511.11566)

## Result

All fixed $M>0$ and $r<0$ sufficiently close to zero. Put $\epsilon=|r|$ and $A=\log(1/\epsilon)$. The global real-dimension maximizer $n_*(r)$ exists and is unique for all sufficiently small $\epsilon$, and

$$
\max_{n\in\mathbb R}V(n,r)\sim
    \frac{M^2\sqrt{\pi/2}}{\epsilon A^2},\qquad
 n_*(r)=-1+\frac{6(1-\log2)}{A^2}+o(A^{-2}).
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
