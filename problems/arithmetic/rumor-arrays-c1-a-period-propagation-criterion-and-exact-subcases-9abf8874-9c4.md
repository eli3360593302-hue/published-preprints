# Rumor Arrays C1: a period propagation criterion and exact subcases

**Partial progress**

## Original problem

For every positive integer b and every n≥1, take z_{b,c,0}=0 and let z_{b,c,j} be the least nonnegative residue of b z_{b,c,j-1}+c modulo j for c≥0. Write k=max{d≤n:d divides b}. The least positive period in c of z_{b,c,n} is lcm(k,k+1,…,n).

The question under the in-text working convention has b≥1, n≥1 and c ranges over all nonnegative integers. The abstract also permits b=0, for which k=n since every positive integer divides 0. Carry this trivial edge if relevant. Theorem 2 states period lcm(1,…,n) for b≥2.

[https://cs.uwaterloo.ca/journals/JIS/VOL16/Dearden/dearden4.pdf#page=5](https://cs.uwaterloo.ca/journals/JIS/VOL16/Dearden/dearden4.pdf#page=5)

## Result

If that translation were nonzero, its ordinary integer difference would have two values separated by $m/D$ as $Q(c)$ runs through its full range. Thus $z_m(c+t)-z_m(c)$ would have two values separated by $m$. Equation (3) would force $j\mid bm$, and therefore $j\mid b$, excluded by $j>k$. When $m/D=1$, the quotient is identically zero. This establishes

$$
Q(c+t)=Q(c)\quad\hbox{for all }c.
\tag{4}
$$

Together, (3) and (4) give the exact criterion

$$
t\in{\rm Per}(z_j)
 \iff
 \left\{\,Q(c+t)=Q(c),\quad b(U(c+t)-U(c))+t\equiv0\pmod j
          \text{ for every }c\,\right\}.
\tag{5}
$$

Sufficiency follows by substituting (2) in the defining equation. This criterion holds for every $b,n,j>k$, independently of the next bound.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
