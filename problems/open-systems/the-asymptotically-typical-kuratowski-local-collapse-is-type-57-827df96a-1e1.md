# The asymptotically typical Kuratowski local collapse is type 57

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-asymptotically-typical-kuratowski-local-collapse-is-type-57-827df96a-1e1.md)

**Independently checked answer**

## Original problem

For each integer n >= 1, choose one representative X of every homeomorphism class of n-point topological spaces and, over all pairs (X,A) with A subseteq X, let p_n^psi(j) and p_n^phi(k) be the relative frequencies of psi(A)=j (1 <= j <= 70) and phi(A)=k (1 <= k <= 30). Here b is closure, i is interior, f is boundary, and operator products denote composition; phi(A) is the local-collapse number of the closure-complement operator family K^0={id,b,i,bi,ib,bib,ibi}, and psi(A) is the local-collapse number of K^0 together with the boundary operators. In particular, psi(A)=38 iff phi(A)=11, namely bib A != bA, ibi A != iA, bib A != biA, bib A=ibA, and ibi A=biA; psi(A)=49 iff phi(A)=18, namely A != iA, ibi A != iA, bib A != ibA, and bi A=bA; and psi(A)=50 iff phi(A)=19, namely A != bA, bib A != bA, ibi A != biA, and ib A=iA. Is it true that, as n tends to infinity, p_n^psi(38) is asymptotically no greater than p_n^psi(j) for every 1 <= j <= 70, while p_n^psi(49)=p_n^psi(50) is asymptotically no smaller than p_n^psi(j) for every 1 <= j <= 70; and, equivalently at the corresponding closure-collapse level, p_n^phi(11) is asymptotically no greater than p_n^phi(k) for every 1 <= k <= 30, while p_n^phi(18)=p_n^phi(19) is asymptotically no smaller than p_n^phi(k) for every 1 <= k <= 30?

[Section 4.1](https://arxiv.org/abs/2210.10928)

## Result

Use precisely one representative of every n-point homeomorphism class, then all equally weighted subsets of the chosen representative. As n→∞, the single types \psi=57 and \phi=24 each have probability tending to 1, and all other types have probability tending to 0. In particular the commonest-type prediction is false, in the limiting, eventual comparison, and leading-probability senses. Complement gives exact equality between types 49 and 50 (and 18 and 19) for each n. Type 38 and type 11 tie at zero with all other nonmodal types in the limit; this result does not compare their smaller-probability scales or decide eventual rarest rankings.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
