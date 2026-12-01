# WNT 024:15, subquestion 1. The exact classes for decimal block multiplication and division by three

[Read the full proof](../../proof-notes/2026-12-01/arithmetic/wnt-024-15-subquestion-1-the-exact-classes-for-decimal-block-multiplication-and-division-5e8faa03-2b0.md)

**Independently checked answer**

## Original problem

For which positive integers a,b can a be taken to b by finitely many operations that multiply or divide by 3 the value of a consecutive block of digits in its base-10 expansion? In the source, a leads to 1 iff a ≡1,3,9,27 mod 40 is given as an example.

Block placement is fixed by place value. For block B with r digits to its right, the move changes n to n +(3B−B)10^r; or if 3|B, n +(B/3−B)10^r. This implements all three printed examples, including carry into a left prefix and zero padding when dividing. Use the ordinary decimal expansion anew after each move. States are positive integers, with directed paths if an individual multiplication overflows its block.

[https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=5](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=5)

## Result

Every reachability in this statement holds in both directions, despite an individual overflowing multiplication not generally having a one-block inverse. In particular $a$ leads to $1$ precisely for the four printed classes $a\bmod40\in\{1,3,9,27\}$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
