# one Dyck/permutation bijection that sends Möbius paths to double avoidance

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/one-dyck-permutation-bijection-that-sends-m-bius-paths-to-double-avoidance-aa079c98-08b.md)

**Independently checked answer**

## Original problem

Find a natural bijection of all ordinary Dyck paths DP(n) with Av_n(tau) for some pattern tau of length 3 which restricts to a bijection from the original Möbius subfamily CMP(n) to Av_n(tau,tau prime) for a further pattern.

Every n>=1, original ordinary Dyck paths and self-compatible Möbius paths from the square convention, preserving one map, forward and inverse; no ordering enumeration or unrelated rank matching.

[Published Problem 1, p.10, and Lemma 10 / §2.2 specifying the square Möbius subfamily by self-pairs of ordinary Dyck paths.](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p16/pdf/#page=10)

## Result

Original: Alexandersson–Linusson–Potka, *The Cyclic Sieving Phenomenon on Circular Dyck Paths*, EJC 26(4) #P4.16, [Problem 1, p.10 of the published PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p16/pdf/#page=10). It asks for a natural bijection from $\mathrm{DP}(n)$ to $\mathrm{Av}_n(\tau)$, for a length-three $\tau$, whose restriction to the original $\mathrm{CMP}(n)$ maps bijectively onto $\mathrm{Av}_n(\tau,\tau')$ for another length-three pattern. We give $\tau=321,\ \tau'=231$ for all $n\ge1$. It is the same deterministic path transform and completion on every path, with an explicit inverse.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
