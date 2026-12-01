# WNT 024:15, subquestion 2. A finite replacement for 40 when the radix retains a coprime part

**Partial progress**

## Original problem

After stating the modulus-40 rule for leading to 1 in decimal multiplication and division by 3 on a consecutive digit block, the source asks what happens to 40 as 10 and 3 vary.

Replace 10 by an integer radix q>=2 and 3 by an integer multiplier m>=2; the block value B with r places to its right changes n to n+(m−1)Bq^r, or to n−(m−1)(B/m)q^r when m divides B. This is the same fixed-place carry-and-padding interpretation as the printed examples. The source gives no coprimality assumption.

[https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=5](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=5)

## Result

For $q=10,m=3$, $q_0=1,R=4$ and every $A_s=A'_s=40$, exactly the finite modulus in the first problem. For the genuinely noncoprime example $q=6,m=2$, the two active digits are $2,4$, both $A_s=6$ and $A'_s=3$. Multiplying the whole number by 2 joins the two active residues modulo 3. Thus $a\to1$ holds exactly when $3\nmid a$ in that example.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
