# Sun Conjecture 4.29 from a normalized alternating Dougall sum

**Mathematics checked, prior coverage under review**

## Original problem

Prove that, with H_n:=sum_{j=1}^n 1/j for every integer n>=0 (so H_0=0) and P(k):=896k^3+992k^2+296k+21, the convergent series identity sum_{k=0}^infinity [((P(k)(4H_{4k}-4H_{2k}+3H_k)-576k^2-544k-110) binom{3k}{k} binom{4k}{k}^2)/((3k+1)(3k+2)(-2^14)^k)] = -256 log(2)/pi holds.

H_n^{(m)}=Σ_{j≤n}j^{−m}, H_0=0.

[Section 4, Conjecture 4.29](https://arxiv.org/abs/2307.03086)

## Result

Take real $a,b,c$ near $1/2$. Put $\beta=b-n$ and define

$$
T_\beta(j)=
 \frac{(-1)^j(a+2j)\Gamma(a+j)\Gamma(\beta+j)\Gamma(c+j)
                 \Gamma(1+a-\beta-c)}
 {\Gamma(\beta)\Gamma(c)\Gamma(1+j)
                 \Gamma(1+a-\beta+j)\Gamma(1+a-c+j)} .
$$

We use integer $n,j\ge0$, with $j\ge2n$ in each tail. About $a,b,c=1/2$ the displayed Gamma functions are finite in the ranges used, including the intermediate $\beta-1$ at $n=0,j=0$. The alternating very-well-poised ${}_4F_3(-1)$ summation of Dougall [Bailey §4.4 as written in Li–Chu §2.6](https://www.degruyterbrill.com/document/doi/10.1515/dema-2025-0278/html) yields

$$
\sum_{j\ge0}T_b(j)=1,\qquad
 K=\frac{\Gamma(1+a-b)\Gamma(1+a-c)}
          {\Gamma(a)\Gamma(1+a-b-c)} .
$$

Here $K T_b(j)=(-1)^j(a+2j)(a)_j(b)_j(c)_j/[j!(1+a-b)_j(1+a-c)_j]$. Dougall precisely asserts that its sum is $K$. Its convergence condition $\operatorname{Re}(1+a/2-b-c)>0$ holds in a neighborhood of the base point.

Evidence · Proof checked independently within the stated scope.

The 2014 publisher's parameter version behind Example 97 is inaccessible, so a same-contract real specialization remains to be ruled out

[Browse topics](../README.md)
