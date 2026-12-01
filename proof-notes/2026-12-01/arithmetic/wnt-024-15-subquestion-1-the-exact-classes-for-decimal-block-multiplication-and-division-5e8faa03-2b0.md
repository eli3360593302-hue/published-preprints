# WNT 024:15, subquestion 1. The exact classes for decimal block multiplication and division by three

[Research question card](../../../problems/arithmetic/wnt-024-15-subquestion-1-the-exact-classes-for-decimal-block-multiplication-and-division-5e8faa03-2b0.md)

## Original problem

For which positive integers a,b can a be taken to b by finitely many operations that multiply or divide by 3 the value of a consecutive block of digits in its base-10 expansion? In the source, a leads to 1 iff a ≡1,3,9,27 mod 40 is given as an example.

Block placement is fixed by place value. For block B with r digits to its right, the move changes n to n +(3B−B)10^r; or if 3|B, n +(B/3−B)10^r. This implements all three printed examples, including carry into a left prefix and zero padding when dividing. Use the ordinary decimal expansion anew after each move. States are positive integers, with directed paths if an individual multiplication overflows its block.

[https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=5](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=5)

## Result

Every reachability in this statement holds in both directions, despite an individual overflowing multiplication not generally having a one-block inverse. In particular $a$ leads to $1$ precisely for the four printed classes $a\bmod40\in\{1,3,9,27\}$.

## Proof and verification

**Scope.** 原十进制第 1 子问的所有正整数 \(a,b\)。Let \(t_a,t_b\) be the counts of final decimal zeros of \(a,b\) and put \(a'=a/10^{t_a}, b'=b/10^{t_b}\). Then \(a\) leads to \(b\) if and only if \(t_a=t_b\) and \(a',b'\) reduce modulo \(40\) to the same row of this table.

| Class | Residues modulo \(40\) after removing all final zeros |
| --- | --- |
| 1 | \(1,3,9,27\) |
| 2 | \(2,6,14,18,22,26,34,38\) |
| 3 | \(4,8,12,16,24,28,32,36\) |
| 4 | \(5,15,25,35\) |
| 5 | \(7,21,23,29\) |
| 6 | \(11,13,17,19,31,33,37,39\) |

Every reachability in this statement holds in both directions, despite an individual overflowing multiplication not generally having a one-block inverse. In particular \(a\) leads to \(1\) precisely for the four printed classes \(a\bmod40\in\{1,3,9,27\}\).

Source [Alexander Ganahl via Evan O'Dorney, WNT 2024, 024:15 subquestion 1, PDF p. 5](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=5). The source gives the destination \(1\) example. The bounded author, exact numeric example, GitHub issue/PR/Lean, and literature search found no coverage of the arbitrary-pair classification. The separate question about other bases and multipliers is outside this proof.

## 1. Place value and final zeros

If the chosen block has integer value \(B\), width \(w\ge1\) and \(r\ge0\) digits to its right, write
\[
n=10^{r+w}P+10^rB+A,\qquad 0\le A<10^r,\quad 0\le B<10^w.
\]
The two moves are
\[
n\longmapsto n+2B10^r,\qquad
n\longmapsto n-2(B/3)10^r\quad(3\mid B).
\tag{1}
\]
They handle carry into the prefix and division with zero padding just as in the three source examples. They use the ordinary decimal expansion for the next move. Division means exact integer division of the block.

The number \(t\) of final zeros is invariant. Index the decimal places starting from 0 at the units digit. A block below place \(t\) has value zero. A block strictly above place \(t\) leaves places \(0,\ldots,t\) unchanged. If a block contains place \(t\), its value is \(10^{t-r}B'\) with \(10\nmid B'\). Multiplication or exact division by 3 preserves this factor of 10, since \(\gcd(3,10)=1\), and changes the digit at place \(t\) by multiplication by \(3\) or \(3^{-1}\bmod10\). Thus it remains nonzero. Removing the \(t\) zeros leaves precisely the same operation on the part of the chosen block in the remaining integer, except for a wholly zero block which does nothing. Conversely every operation on the normalized integer lifts by shifting the chosen block \(t\) places. From now on, assume the units digit is nonzero.

## 2. Every pair in a single residue modulo \(40\) is mutually reachable

Multiplying the units digit by 3 changes \(n\) by \(2s\), where \(s\) is its units digit. The successive four values of \(s\) follow multiplication by 3 modulo 10. Their sum is 20 in every nonzero orbit: in \(\{1,3,9,7\}\) or \(\{2,6,8,4\}\) all four values occur, and in the fixed digit \(5\) the sum is \(4\cdot5\). Therefore four successive units moves send \(n\) exactly to \(n+40\).

Let \(a\equiv b\bmod40\) with both last digits nonzero. Since \(81\equiv1\bmod40\), for large \(h\ge0\) the integer \(81^h b\) is at least \(a\) and congruent to it modulo 40. Use the preceding increase repeatedly to reach \(81^h b\), then make \(4h\) legal divisions of the entire number by 3. This returns exactly \(b\). No inverse is required for the overflowing units steps.

## 3. Exhausting original moves on residues

Let \(x=n\bmod40\) be taken in \(0,\ldots,39\). On the 36 residues with nonzero units digit, consider the maps
\[
M(x)=3x,\qquad
U(x)=x+2(x\bmod10),\qquad
T(x)=x+20(\lfloor x/10\rfloor\bmod2)
\pmod {40}.
\]
They are respectively realized by multiplying the whole number, its units digit, or its tens digit by 3. To realize \(T\) we may first move to a larger number of the same residue by §2, so that it has a tens digit. The maps have \(M^4=U^4=T^2=\mathrm{id}\). The identity for \(U\) follows from the exact four-unit increase, that for \(M\) from \(3^4\equiv1\bmod40\), and that for \(T\) because adding 20 preserves the tens digit's parity.

Every original move induces one of these maps, their inverses, or the identity:

- If \(r\ge2\) then the two possible increments in (1) are multiples of \(200\), hence vanish modulo 40.
- If \(r=1\) then the increment is \(20B\) or \(-20(B/3)\). In the exact-division case \(B/3\) has the same parity as \(B\). In both cases \(B\) has the parity of \(\lfloor n/10\rfloor\), so the effect is \(T\).
- If \(r=0,w\ge2\), multiplication gives \(n'=3n-2P10^w\), and exact division gives \(3n'=n+2P10^w\). Because \(40\mid 2\cdot10^w\), the effects are \(M\) and \(M^{-1}\), respectively.
- If \(r=0,w=1\), multiplication gives \(U\). A legal division of the units digit changes it from \(s\) to \(s/3\) with no borrow, and multiplying that new digit by 3 returns the original digit with no carry. This move therefore induces \(U^{-1}\).

It follows that any original path stays in the orbit of its starting residue. Conversely, all moves by \(M,U,T\) are real moves up to the equal-residue routing of §2, and a word involving inverses can use the corresponding positive powers. Once in the destination residue, §2 gives an exact path to the specified target integer. This proves equality between reachability and the six finite orbits.

For verification of the displayed orbit table, take the least unlisted residue \(r\) with \(10\nmid r\), place it in a queue, and for each newly seen \(x\) add \((3x)\bmod40\), \((x+2(x\bmod10))\bmod40\) and \((x+20(\lfloor x/10\rfloor\bmod2))\bmod40\) if unseen. The queue closes after respectively 4, 8, 8, 4, 4, and 8 distinct residues starting at \(1,2,4,5,7,11\). Their union has 36 entries, the entire permitted residue set. This finite calculation is on the exact quotient whose lift was proved above, with no cutoff on input magnitude.
