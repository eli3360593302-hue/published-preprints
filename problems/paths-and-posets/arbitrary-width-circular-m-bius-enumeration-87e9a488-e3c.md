# arbitrary-width circular Möbius enumeration

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/arbitrary-width-circular-m-bius-enumeration-87e9a488-e3c.md)

**Independently checked answer**

## Original problem

Derive analogous enumeration expressions for the subset CMP(n,w) of CDP(n,w) cut out by the complementary-half condition b_i=1-b_(n+i) from (4), now for arbitrary width w.

Every n,w>=1, original labelled cyclic area sequences, original binary boundary words with n east and n north steps and last bit 1. All admissible positions within the strip are counted; no uniqueness of starting placement assumed for arbitrary width.

[Published §9 third paragraph p.30 and exact Möbius restriction (4) from Section 2.2.](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p16/pdf/#page=30)

## Result

Let $U_\ell,D_\ell$ have a 1 for an allowed increasing or decreasing step, respectively. The count in the layer is $\operatorname{tr}(A_\ell^{n-1}U_\ell R_\ell)$. Conjugating by $R_\ell$ exchanges $U_\ell,D_\ell$, leaves $A_\ell$ fixed and preserves trace. Since $A_\ell=U_\ell+D_\ell$, this gives half the trace in (1). The vectors with coordinates $\sin(\pi jt/(\ell+1))$, $t=1,\ldots,\ell$, are an eigenbasis for $A_\ell$ by the sine sum formula and the two zero boundary values. Reflection multiplies vector $j$ by $(-1)^{j+1}$. Each length $1,\ldots,w$ occurs for two distinct $C$, and $w+1$ occurs for $C=w+2$ only. Summing gives (2).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
